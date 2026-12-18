---
name: discovery-add-agents
description: |
  Cross-domain / Research platform engineering — Use when selecting Microsoft
  Discovery catalog agents, adapting supplied research agents for a local
  project, or reviewing existing local agent definitions for an approved
  update.
license: MIT
metadata:
  version: "2.0.0"
  category: "Cross-domain"
  subfield: "Research platform engineering"
---

# Adapt catalog agents for local Discovery

Use the [shared adapter](../discovery-project-setup/references/discovery-capabilities.md)
and the app's `agent-create` guidance for local authoring. This workflow does
not deploy cloud resources, promote local agents to cloud services or install
their tool dependencies. Treat those as separate requests.

1. Establish objective, inputs, expected evidence, constraints and evaluation
   criteria. Check available agents and existing definitions. Prefer reuse.
2. For catalog requests, review `microsoft/discovery` or the supplied source
   through an available reader. Locate current agent definitions rather than
   assuming a layout. Record origin, path, exact revision, license, role
   and dependencies. Report missing access; never infer catalog contents.
3. Compare each candidate against actual tools, permissions and listed
   Bookshelves. Identify unavailable dependencies, external data flow and
   unsupported service features. Route gaps to `discovery-provision-tools`.
   Recommendation-only stops here; never fetch and execute bundled code.
4. Adapt the role to a focused prompt using confirmed bindings only. Include
   inputs, units, assumptions, workflow, outputs, citations, evidence versus
   interpretation, uncertainty, reproducibility, validation and failure
   behavior. Preserve attribution and licensing. Show the proposed definition
   and diff. Proposal-only returns operations without applying.
5. Standalone follows the shared approval cycle. Check name collisions and
   obtain explicit permission before any replacement, including previous
   imports. Use an authorized app authoring tool if available, otherwise
   write `.github/agents/<name>.agent.md` with `name` and `description` in
   the required frontmatter and the reviewed instructions as its body. If
   neither is possible, return the draft and blocker.
6. Verify the saved definition, catalog discovery and active session separately.
   When catalog tools exist, list then get and compare the instructions.
   If unavailable, state discovery is unverified. Never recreate an existing
   agent to force activation. New or resumed sessions load current definitions.
   With approval, test one representative case and one missing-input or
   unavailable-tool case. Report actual outputs, remaining gaps and evidence
   in the capability record.

## Red flags

| Temptation | Correction |
|---|---|
| Copy every catalog dependency | Only use reviewed, permitted local capabilities. |
| A file grants tools or switches agents | Confirm availability and access independently. |
