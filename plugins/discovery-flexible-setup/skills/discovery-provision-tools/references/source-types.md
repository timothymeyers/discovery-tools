# Supported placement and verification

| Source | Route | Confirm |
|---|---|---|
| `SKILL.md` | Review all referenced files and scripts. Vendor approved contents under `.github/skills/<name>/` with dependencies intact. | Parse metadata, match name and directory, check description length, links and actual runtime visibility. |
| Plugin or tool folder | Use supported Discovery import from GitHub URL or local folder. If no import tool is exposed, hand off to the user. | Confirm imported inventory and selected-agent access. |
| MCP | Connect through Discovery or import the tool/plugin folder containing `.github/mcp.json`. | Check active tool bindings, then the intended read-only behavior with permission. Arbitrary project configuration is not auto-loaded. |
| Agent or catalog manifest | Use `discovery-add-agents` for catalog adaptation, `agent-create` for local authoring. | Separate file, catalog, activation and test results. |
| Prompt or instruction | Use `.github/prompts/<name>.prompt.md` or `.github/instructions/<name>.instructions.md`. | Report file authoring only unless explicit use is confirmed. |
| API or database without connector | Propose an adapter as separate work. | Keep access pending. |

For vendored items record origin, path, approved commit or immutable package
version, license and fetched date in `capabilities.json`. Compare local edits
and upstream changes before proposing upgrades. Preserve user files; no
global installation, private content cache or implicit execution.
