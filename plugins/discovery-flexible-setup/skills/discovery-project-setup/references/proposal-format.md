# Reviewable operations

Present a concise summary, concrete before/after changes, evidence, dependencies,
manual actions, unresolved decisions and destinations. Use unique operation IDs
distinct from record IDs. Example:

```json
{
  "schemaVersion": 1,
  "id": "P1",
  "revision": 1,
  "mode": "guided",
  "status": "pending",
  "operations": [{
    "id": "A1",
    "action": "create",
    "route": "file",
    "target": "research/purpose.json",
    "before": null,
    "after": {"id":"R1","title":"Forecasts","statement":"Compare forecast errors","scope":"Held-out observations","constraints":[],"citations":[{"statement":"Compare forecast errors","date":"2026-01-01"}],"status":"active"},
    "why": "User-defined question",
    "dependsOn": [],
    "decision": "pending",
    "result": "pending"
  }]
}
```

Actions: create, keep, update, copy, retire, supersede, verify, import, install.
Routes: file, native, manual, blocked. Keep manual requirements visible.
Keep drafts in chat unless saving a proposal was requested or approved.
Include proposal and decision record writes in the scope shown for approval.

Use `ask_user` for a decision on the displayed revision. Accept approve all,
explicit IDs/ranges, exclusions, changes or rejection. Reject ambiguous IDs;
confirm unclear selections. No implicit approval of prerequisites. Exclude
dependent operations transitively and explain why. For revisions increment
the revision, show the diff and renew approval. Separate installation consent
from planning. Preserve previous decisions without copying private conversation.
