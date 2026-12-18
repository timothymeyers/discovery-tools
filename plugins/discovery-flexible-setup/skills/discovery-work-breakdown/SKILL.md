---
name: discovery-work-breakdown
description: |
  Cross-domain / Research methodology and experiment design — Use when
  breaking research outcomes into work packages, planning tasks, mapping
  dependencies, reviewing compute needs, identifying human checkpoints or
  drafting investigation candidates.
license: MIT
metadata:
  version: "1.0.0"
  category: "Cross-domain"
  subfield: "Research methodology and experiment design"
---

# Build a research roadmap without scheduling it

Use the [shared adapter](../discovery-project-setup/references/discovery-capabilities.md)
and [JSON records](../discovery-project-setup/references/records.md).
Accept proposed purpose and outcomes from the router, or read approved
records, rubrics, sources, capabilities and existing work. If purpose or
outcomes are missing, request the missing input or route to the relevant
setup step. Never require stored records for a draft.

## Shape `work-plan.json`

- `root`: one overall result with checks against every active outcome.
- `milestone`: one per active outcome, linked by `outcomeId`; translate the
  rubric into validation requirements. Flag missing evidence or thresholds.
- `package`: one independently verifiable deliverable or decision. Include
  data preparation, analysis, independent checks and reporting as applicable.
  Name inputs, source and capability IDs, artifacts and reproducibility checks.
- `review`: a human checkpoint immediately before material cost, sensitive
  data use, safety-sensitive actions or irreversible external decisions.
  Include `review` with trigger, owner, scope, evidence and required decision.
  It depends on the review materials; the gated package depends on it.

Use `parentId` for containment only. Root has null parent and outcome.
Put prerequisites in the dependent item's `dependsOn`. Use only packages
and reviews as dependency endpoints. Check both graphs for missing IDs,
self-edges and cycles. Preserve completed and running work; propose changes
to pending work by stable ID, not title. Retire explicitly, never cascade.

Example package within milestone M1:

```json
{
  "id":"WP2","kind":"package","title":"Compare held-out forecasts",
  "parentId":"M1","outcomeId":"O1","dependsOn":["WP1"],
  "sourceIds":["S1"],"capabilityIds":[],"mode":"deterministic",
  "deliverables":["comparison.csv"],
  "validation":["Report MAE for both models on identical holdout rows with units."],
  "status":"proposed"
}
```

## Execution choices and readiness

Use `deterministic` for specified procedures, `guided` for interactive choices,
`investigation-candidate` for open-ended work with strong validation, and
`null` for summaries and reviews. Recommend an agent only when appropriate;
note unverified access. A candidate brief states the objective, inputs,
constraints, expected evidence, limitations, time and cost, including unknowns.
Do not start or resume investigations. Route a separate explicit request via
the shared adapter.

For heavy compute plan estimate or pilot, cost review, provisioning, run,
cleanup and actual-cost report. Include target, memory, storage, time, quota,
cost range and uncertainty in `compute`. Do not provision resources.

Use `proposed`, `planned`, `running`, `complete` or `retired`. Derive
readiness only for planned packages with complete prerequisites, verified
input and tool access, resolved validation criteria and no unresolved gates.
A review is complete only with an explicit dated decision, approver and
matching scope. Refusals or changed scope block downstream work. A recorded
gate is not runtime enforcement; require actual authorization before action.

Show the tree, dependency edges, changes, unblocked packages, blockers and
the reason for each checkpoint. Proposal-only returns operations in memory;
standalone uses the shared approval cycle. Recompute readiness after applying.

## Red flags

| Temptation | Correction |
|---|---|
| A plan is a queue of jobs | Planning neither schedules nor authorizes execution. |
| A review label protects a risky step | Verify the decision and scope, not just the label. |
