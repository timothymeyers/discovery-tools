---
name: discovery-provision-tools
description: |
  Cross-domain / Research platform engineering — Use when finding or
  installing project skills, agents, plugins, MCP connections or remote
  integrations, or addressing a documented data-access or research capability
  gap.
license: MIT
metadata:
  version: "1.0.0"
  category: "Cross-domain"
  subfield: "Research platform engineering"
---

# Match capabilities to research needs

Follow the [shared adapter](../discovery-project-setup/references/discovery-capabilities.md)
and [JSON records](../discovery-project-setup/references/records.md).
Proposal-only returns recommendations without writes, connections or installs.
Standalone uses the shared approval cycle with a separate installation review.

1. Identify the user's explicit need or affected work and source IDs. Check
   existing tools, skills, agents and selected-agent permissions first.
   Distinguish missing inventory from confirmed absence.
2. Classify [supplied sources](references/source-types.md). For catalog review,
   consider user-specified sources, `timothymeyers/discovery-tools` and
   `microsoft/discovery` as applicable. Use available authorized readers.
   Report unavailable catalogs and unverified revisions; do not require a
   particular client. Deduplicate by origin and version; rank by verified fit.
3. For each proposed installation show destination, exact revision, provenance,
   license, changes to existing files, code entrypoints, hosts, data leaving
   the project, permissions, cost and credential references (never values).
   Resolve unpinned dependencies before installing. Require explicit approval
   for the exact scope and any overwrite. Defer [A2A](references/a2a.md)
   unless compatible transport is verified.
4. Apply approved items via the supported route. Track `required`, `discovered`,
   `reviewed`, `approved`, `installed` or `imported`, `available`, `verified`
   in `capabilities.json`; distinguish blocked/manual steps. Record evidence
   and date for each observed transition. Do not infer intermediate successes.
5. Confirm availability to the selected agent and perform an authorized,
   representative, non-destructive check with non-sensitive inputs. Record
   observed behavior and limitations. Close only the specific access gaps
   demonstrated by that check; propose resulting plan updates separately.

## Red flags

| Temptation | Correction |
|---|---|
| A manifest or tool list demonstrates access | Verify the needed behavior under the intended agent. |
| Tool review implies install consent | Wait for separate approval before import or execution. |
