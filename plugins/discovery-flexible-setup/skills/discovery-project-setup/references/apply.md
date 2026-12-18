# Apply only authorized changes

1. Require explicit user approval bound to the displayed revision and scope;
   a JSON status alone is not consent. Check the approved destination, current
   record contents, permissions and capability availability again. If inputs
   drift, stop affected changes for re-review. Never execute strings from records.
2. Validate the projected [records](records.md) after exclusions. Require unique
   IDs, resolved references, valid parent and dependency graphs, and no cycles.
   Reject links to missing or declined objects. Group interdependent edits;
   do not persist a dangling reference. Protect in-progress and completed work.
3. Record the decision and pending operations as agreed. Apply approved
   operations in dependency order. Merge by ID; preserve unrelated fields and
   user edits. Use safe replacement within the approved destination, never
   follow a link outside it. Re-read and compare each result with approved data.
4. Record `verified`, `failed` (reason), `manual-pending`, `blocked` or
   `skipped` (prerequisite). Continue independent operations only. Record a
   verified file write separately from unconfirmed runtime activation.
5. Re-gather and report approved, declined, verified, failed, manual and skipped
   IDs, blockers, file links and next action. Set proposal `applied` only
   when all approved changes are confirmed, else `partial`; preserve `rejected`
   when nothing was accepted. Append the outcome to the [ledger](git-ledger.md).

On interruption compare before/after against actual state. Never repeat a
verified operation, silently retry a failure or replay an uncertain external
action. Reconcile ambiguity and obtain approval for remaining changes.
