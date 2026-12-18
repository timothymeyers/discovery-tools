---
name: discovery-clarify-project
description: |
  Cross-domain / Research methodology and experiment design — Use when a
  researcher wants a pre-flight review, targeted clarifying questions, or a
  challenge to project assumptions before starting work.
license: MIT
metadata:
  version: "2"
  category: "Cross-domain"
  subfield: "Research methodology and experiment design"
---

# Clarify decisions, not preferences

Follow the [shared adapter](../discovery-project-setup/references/discovery-capabilities.md).
Read the supplied draft or [current context](../discovery-project-setup/references/gather-state.md).
Check the question, outcomes, rubric, evidence and work plan against relevant
source passages. Do not require an existing work plan during guided setup.

1. Identify inconsistencies, missing controls, uncertainty tolerance, data rights,
   compute limits, ownership, review gates and assumptions that would change
   the research decision. Drop questions already answered by evidence.
2. Rank by potential to change scope or conclusions. State what was reviewed.
   Ask at most five questions total via `ask_user`, one per call, adapting
   after each answer. If clear, say so and ask none. If non-interactive,
   return prioritized unresolved decisions and their consequences.
3. Return decisions, remaining uncertainty and suggested revisions to the
   caller. No writes, installation, investigation or execution.

## Red flags

| Temptation | Correction |
|---|---|
| Fill all five slots | Stop when the material decisions are clear. |
| Treat clarification as approval | Return a revised draft for review. |
