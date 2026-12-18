# Gather without changing state

After the [capability check](discovery-capabilities.md), locate the user-designated
research folder or the existing approved [record set](records.md). If none is
designated, look for `research/decisions.json` in the current project's permitted
output locations. Confirm the target if several match. Never silently switch
to another session's output folder. Use earlier approved records as read-only
inputs and propose a new snapshot in the current destination when necessary.

Read the latest decisions and proposals first. Check pending, interrupted and
partial changes against actual records. Parse JSON before using it. Distinguish
missing, inaccessible, malformed and unknown-version records; stop affected
updates on the latter three. Preserve unknown fields. Do not infer empty state
from unavailable APIs, inspect app-private storage or use session todos as project state.

Summarize purpose, active outcomes and rubric gaps, ongoing/completed work,
blocked packages, sources and retrieval evidence, connected versus unverified
capabilities, pending approvals and next manual actions. Cite supplied changes.
