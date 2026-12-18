---
name: discovery-project-setup
description: |
  Cross-domain / Research platform engineering — Use when setting up a
  Discovery project, turning a grant or proposal into a research plan, walking
  through setup, checking what is missing, or replanning after new evidence.
license: MIT
metadata:
  version: "1.2.0"
  category: "Cross-domain"
  subfield: "Research platform engineering"
---

# Flexible project setup for Discovery 1.1.1

Produce an evidence-linked plan, not an execution request. Start with
[current capabilities](references/discovery-capabilities.md) and
[gather state](references/gather-state.md). These instructions also govern
standalone skills in this family. All structured project records use JSON;
see the [record contract](references/records.md).

## Show setup progress in chat

For interactive full, guided or update setup, show the tracker in the first
chat message after gathering state, **before asking the first question**.
Refresh at stage changes, approvals, blockers and wrap-up. On resume reconcile
with actual records and decisions; a snapshot never supplies consent.

1. Keep one dashboard in the current session's `outputs/setup-preview/`.
   Reuse its `setup-state.json`; only on first use adapt [the initial JSON](assets/setup-state.json) to the
   actual six stages in order. Set `current` to 1–6 or null when finished.
   Use `Pending`, `In progress`, `Awaiting approval`, `Blocked`, `Complete`
   or `Not needed`. Count only verified completions and confirmed exclusions
   as resolved. Include brief details, the next action, unresolved decisions,
   verified inventory counts and recent changes. Use arrays of plain strings
   for `attention`, `inventory` and `changes` (newest first). Omit sensitive material.
   After every meaningful setup answer, update the JSON and render again
   before asking the next question. Only update authorized tracker files.
2. Locate this skill's script once per session; never assume an install path:
   `DASH=$(find .github/skills ~/.copilot/skills ~/.copilot/installed-plugins ~/.agents/skills .claude/skills .agents/skills -name dashboard.py -path '*discovery-project-setup/scripts*' 2>/dev/null | head -1)`.
   If empty, report that the renderer is unavailable and use the chat fallback below.
   Run `python3 "$DASH" <session-outputs>/setup-preview/setup-state.json`.
   Post its compact Markdown summary directly in chat. Follow it
   with a workspace-relative link to the generated `setup-dashboard.html`
   and immediately below it: **You can click the pop-out icon (↗) to dock this to the right.**
   When live tracking is authorized, also run that command with `--serve`
   once as a session-attached background process. Verify the printed loopback
   URL and reuse it for this tracker. It reads the same JSON on each request;
   the visible live page checks every three seconds. Never serve a directory.
   Keep the local file link as a fallback; reopen if the preview is cached.
   Report startup failures. Stop the server on request or session exit.
3. For read-only, proposal-only or non-interactive requests do not write files.
   For interactive read-only requests or if rendering fails, show the stage,
   resolved count, next action and any blocker directly in chat. Explain a
   failed preview; never link a missing file. Keep decisions in chat.

## Choose a route

- **Full:** from supplied materials, draft purpose through work plan together.
  Pass proposed records in memory between steps; do not require saved outcomes.
- **Guided:** when walking through setup, review one step at a time. Start
  with the missing research question or decision, not a questionnaire.
- **Update:** show current state, outstanding manual actions, new evidence
  and a minimal diff. Preserve unrelated work. Use [retirement](references/retirement.md).
- **Narrow:** use only the relevant sibling skill. A review or proposal-only
  request produces no writes. Non-interactive callers receive drafts only.

## Compose the proposal

Load each needed sibling by name in proposal-only mode. If unavailable, report
that and consult its installed instructions as guidance if readable; do not
claim runtime activation. Return draft operations to this router, not nested approvals.

1. Draft a purpose: question, scope, conditions, decision and constraints.
   [Extract from documents](references/extract-from-docs.md) with citations.
2. `discovery-curate-bookshelf`: inventory references, datasets and access gaps.
3. `discovery-define-outcomes`: measurable results and rubrics. Offer
   `discovery-clarify-project` when unresolved decisions affect the plan.
4. `discovery-work-breakdown`: review dependencies, validation, human gates,
   resources and investigation candidates. Preview the roadmap and blockers.
5. `discovery-provision-tools`: map unmet needs to existing or proposed tools.
   Use `discovery-add-agents` for catalog adaptations. Review installations
   separately, after the plan; a suggested agent is not an assignment.
6. Reconcile verified capabilities with packages. Summarize ready work,
   pending decisions and manual steps. Stop before research execution.

Use [proposal format](references/proposal-format.md) at each approval boundary,
then [apply and verify](references/apply.md) only the agreed changes.

## Red flags

| Temptation | Correction |
|---|---|
| A new chat means a new project | Locate the approved records first. |
| Approval covers installing tools or starting work | Keep each authorization separate. |
