# Research records, version 1

Use the explicitly approved project destination (suggest `research/` at
project root for cross-session reuse). Otherwise use `research/` beneath the
host-assigned session outputs. Keep data alongside it in `data/`. Resolve
paths relative to that approved base. Capability definitions belong under
project `.github/`, not here. No records are required merely to install skills.

Use UTF-8 strict JSON, no comments, duplicate keys or non-finite values.
Each collection is `{"schemaVersion":1,"items":[]}`. Use immutable unique
string IDs per collection, ISO 8601 timestamps with offset, arrays for
references, `null` for unknown measurements, and `TBD` for unresolved criteria.
Don't reuse retired IDs. Link by ID, not title. Store only necessary metadata.

| Collection | Required fields per item |
|---|---|
| `purpose.json` | `id`, `title`, `statement`, `scope`, `constraints`, `citations`, `status` (one active) |
| `sources.json` | `id`, `kind`, `location`, `sensitivity`, `status`, `evidence`; add `sha256`, `sizeBytes`, `license`, `shelf`, `access`, `owner` when known |
| `outcomes.json` | `id`, `title`, `type`, `evidence`, `citations`, `rubric`, `status`; embed rubric questions and pass criteria |
| `work-plan.json` | `id`, `title`, `kind`, `parentId`, `outcomeId`, `dependsOn`, `sourceIds`, `capabilityIds`, `mode`, `deliverables`, `validation`, `status`; optional `agent`, `review`, `compute` |
| `capabilities.json` | `id`, `name`, `kind`, `need`, `origin`, `version`, `status`, `verification`; include trust review before install |
| `decisions.json` | `id`, `at`, `proposalId`, `revision`, `actor`, `decision`, `operationIds`, `reason`, `result` |

Use `citations` entries with a source ID and locator or a dated user
statement. Keep returned citation metadata. Use `proposed`, `active`,
`superseded`, `retired` for lifecycle unless a skill defines specific states.
Keep optional rubric evaluations in `rubrics/<outcomeId>.json` as a collection
of dated findings with IDs, criterion, evidence, verdict and limitations.
Never mark an outcome achieved from plan approval.

`proposals/<id>.json` uses the [proposal object](proposal-format.md).
`investigations/<workId>.json` is a single object with `schemaVersion: 1`,
`workId`, `objective`, `inputs`, `constraints`, `successCriteria`,
`limitations`, `estimatedCost`, `estimatedTime` and `status: "candidate"`.
No matching run is implied. Use safe filenames, not user-supplied paths.

Example outcome collection (illustrative, not a project default):

```json
{
  "schemaVersion": 1,
  "items": [{
    "id": "O1",
    "title": "Determine whether forecast error improves over baseline",
    "type": "Measurement",
    "evidence": {"artifact":"comparison.csv","metric":"MAE","threshold":null},
    "citations": [{"sourceId":"S1","locator":"Aim 1"}],
    "rubric": [
      {"id":"Q1","question":"Was the same holdout used?","pass":"yes"},
      {"id":"Q2","question":"Does the MAE reduction meet the target?","pass":"TBD"}
    ],
    "status": "proposed"
  }]
}
```
