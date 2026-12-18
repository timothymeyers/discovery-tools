---
name: discovery-define-outcomes
description: |
  Cross-domain / Research methodology and experiment design — Use when
  defining or revising research outcomes, success criteria, evidence
  thresholds, evaluation rubrics or replacements for obsolete goals.
license: MIT
metadata:
  version: "1.0.0"
  category: "Cross-domain"
  subfield: "Research methodology and experiment design"
---

# Define independently assessable results

Follow the [shared adapter](../discovery-project-setup/references/discovery-capabilities.md)
and [JSON records](../discovery-project-setup/references/records.md).
Use the draft purpose, supplied evidence and user goals or gather approved
records. If the question is missing, clarify it rather than inventing scope.
Return proposed `outcomes.json` operations without writes when composing a
plan. Standalone changes use the shared approval and verification cycle.

1. Draft distinct results, not activities. Four or five is a starting point,
   never a quota. Classify each as Artifact, Measurement, Decision, Knowledge
   or Capability. Explain links to the purpose with traceable citations.
2. Specify what evidence would demonstrate or contradict the result. Name
   the artifact, applicable baseline, metric, units, thresholds and uncertainty.
   Separate scientific validity from administrative delivery. Record external
   validation as a dependency with an owner, not an available local operation.
3. Embed a rubric, normally two to four independently checkable questions
   with IDs, required answers or explicit scale and passing rules. Mark unknown
   criteria `TBD`, numeric values `null`; flag them for clarification, never
   infer a passing score. A null finding can meet a well-designed research goal.
4. Show keep, create, before/after update or [supersession](../discovery-project-setup/references/retirement.md)
   with reasons and affected work links. Preserve graded versions; a changed
   scientific criterion requires a replacement, not rewriting past evidence.

## Red flags

| Temptation | Correction |
|---|---|
| Infer a target from a convenient example | Ask for support or leave it unresolved. |
| Count a submitted file as scientific validation | Specify its necessary evidence and checks. |
