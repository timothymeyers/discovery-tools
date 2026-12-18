"""Render the router's current JSON state into one self-contained dashboard."""
import json
import argparse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from datetime import datetime
from html import escape
from pathlib import Path
from string import Template
from tempfile import NamedTemporaryFile

NAMES = ("Purpose & context", "Knowledge & data", "Research outcomes",
         "Work breakdown", "Agents & tools", "Review & finalize")
RESOLVED = {"Complete", "Not needed"}
STATUSES = RESOLVED | {"Pending", "In progress", "Awaiting approval", "Blocked"}
MARKER = "<!doctype html><!-- discovery-setup -->"


def render(state, now=None):
    stages, current = state["stages"], state["current"]
    if state["schemaVersion"] != 1 or len(stages) != 6:
        raise ValueError("Expected a version 1 snapshot with six stages")
    if current is not None and (type(current) is not int or not 1 <= current <= 6):
        raise ValueError("Invalid current stage")
    rows = []
    count = 0
    for i, (name, stage) in enumerate(zip(NAMES, stages), 1):
        status = stage["status"]
        if status not in STATUSES:
            raise ValueError(f"Unknown status for stage {i}: {status}")
        count += status in RESOLVED
        active = ' open aria-current="step"' if current == i else ''
        marker = {"Complete": "✓", "Not needed": "–"}.get(status, f"{i:02}")
        rows.append(f'<details data-status="{status}"{active}><summary>'
                    f'<b>{marker}</b><span>{escape(name)}</span>'
                    f'<small>{status}</small></summary><p>{escape(stage["detail"])}</p></details>')
    if (current is None) != (count == 6) or (current and stages[current-1]["status"] in RESOLVED):
        raise ValueError("Current stage does not match unresolved work")
    focus = NAMES[current-1] if current else "Setup reviewed"
    sections = {}
    for key, empty in (("attention", "No open decisions."),
                       ("inventory", "Verified resources will appear here."),
                       ("changes", "No setup changes recorded yet.")):
        items = state[key]
        if not isinstance(items, list):
            raise ValueError(f"Expected an array for {key}")
        entries = "".join(f"<li>{escape(item)}</li>" for item in items)
        sections[key] = f"<ul>{entries}</ul>" if entries else f"<p>{empty}</p>"
    template = Path(__file__).resolve().parents[1] / "assets" / "dashboard.html"
    now = now or datetime.now().astimezone()
    page = Template(template.read_text(encoding="utf-8")).substitute(
        title=escape(state["title"]), focus=escape(focus), action=escape(state["next"]),
        stage=f"Stage {current:02} / 06" if current else "All stages resolved",
        rows="".join(rows), percent=round(100 * count / 6), count=count,
        alerts=len(state["attention"]), updated=now.strftime("%d %b · %H:%M:%S"),
        revision=now.isoformat(), **sections)
    return page, f"**Project setup · {count}/6 resolved · {focus}**"


def update(path):
    page, summary = render(json.loads(path.read_text(encoding="utf-8")))
    target = path.with_name("setup-dashboard.html")
    if target.is_symlink() or (target.exists() and not target.read_text(encoding="utf-8").lower().startswith(MARKER)):
        raise FileExistsError(f"Not a managed dashboard: {target}")
    with NamedTemporaryFile(dir=path.parent, delete=False, mode="w", encoding="utf-8") as output:
        output.write(page)
    Path(output.name).replace(target)
    return summary


def serve(path, port):
    if path.name != "setup-state.json" or not path.is_file() or path.is_symlink():
        raise ValueError("Select a regular setup-state.json file")

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            if (self.path != "/setup-dashboard.html" or
                    self.headers.get("Host") != f"127.0.0.1:{self.server.server_port}"):
                self.send_error(404)
                return
            try:
                if path.is_symlink():
                    raise ValueError("Unexpected link")
                stamp = datetime.fromtimestamp(path.stat().st_mtime).astimezone()
                page, _ = render(json.loads(path.read_text(encoding="utf-8")), stamp)
            except (OSError, ValueError, TypeError, KeyError, AttributeError):
                self.send_error(503, "Setup state unavailable or invalid")
                return
            body = page.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)

        def log_request(self, code="-", size="-"):
            if code != 200:
                super().log_request(code, size)

    with ThreadingHTTPServer(("127.0.0.1", port), Handler) as server:
        print(f"http://127.0.0.1:{server.server_port}/setup-dashboard.html", flush=True)
        server.serve_forever()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("state", type=Path)
    parser.add_argument("--serve", action="store_true")
    parser.add_argument("--port", type=int, default=0)
    args = parser.parse_args()
    if args.serve:
        serve(args.state, args.port)
    else:
        print(update(args.state))
