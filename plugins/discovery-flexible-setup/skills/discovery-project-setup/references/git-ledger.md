# Decision history; Git optional

Use append-only entries in `research/decisions.json` per [records](records.md)
for authorization and results, tied to proposal ID and revision. Store concise,
non-sensitive reasons. If history cannot be written, disclose this before applying;
return a draft instead of proceeding without the agreed audit trail.

Git is never required. Only on explicit request, review the diff and commit
exact approved project artifacts, excluding unrelated or already staged changes.
No implicit initialization, push, ignore-rule changes or staging whole folders.
Exclude app state, logs, telemetry, conversations, credentials, caches, raw
datasets and extracted documents from the ledger.
