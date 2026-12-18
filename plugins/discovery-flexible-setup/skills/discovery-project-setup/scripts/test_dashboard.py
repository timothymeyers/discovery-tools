import copy
import json
import shutil
import tempfile
import unittest
from pathlib import Path

import dashboard

STATE = Path(__file__).resolve().parents[1] / "assets" / "setup-state.json"


class DashboardTest(unittest.TestCase):
    def setUp(self):
        self.dir = Path(tempfile.mkdtemp())
        self.state = self.dir / "setup-state.json"
        shutil.copy(STATE, self.state)

    def tearDown(self):
        shutil.rmtree(self.dir)

    def test_rerender_replaces_managed_dashboard(self):
        self.assertIn("0/6 resolved", dashboard.update(self.state))
        data = json.loads(self.state.read_text())
        data["stages"][0]["status"] = "Complete"
        data["current"] = 2
        self.state.write_text(json.dumps(data))
        self.assertIn("1/6 resolved", dashboard.update(self.state))

    def test_refuses_to_overwrite_unmanaged_file(self):
        (self.dir / "setup-dashboard.html").write_text("<html>user file</html>")
        with self.assertRaises(FileExistsError):
            dashboard.update(self.state)

    def test_escapes_state_text(self):
        data = json.loads(self.state.read_text())
        data["attention"] = ["<script>alert(1)</script>"]
        page, _ = dashboard.render(data)
        self.assertNotIn("<script>alert(1)</script>", page)

    def test_rejects_current_on_resolved_stage(self):
        data = json.loads(self.state.read_text())
        bad = copy.deepcopy(data)
        bad["stages"][0]["status"] = "Complete"
        with self.assertRaises(ValueError):
            dashboard.render(bad)


if __name__ == "__main__":
    unittest.main()
