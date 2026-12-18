---
name: discovery-curate-bookshelf
description: |
  Cross-domain / Research data management — Use when organizing sources,
  preparing Bookshelf ingestion, importing research datasets, tracking
  external access or checking whether documents can be retrieved.
license: MIT
metadata:
  version: "1.0.0"
  category: "Cross-domain"
  subfield: "Research data management"
---

# Plan and verify source intake

Follow the [shared adapter](../discovery-project-setup/references/discovery-capabilities.md)
and [JSON records](../discovery-project-setup/references/records.md).
Proposal-only: return source and placement operations; no staging or copying.
Standalone: follow the shared approval and verification cycle.

## Inventory

Use `sources.json` for documents, datasets and external references. Include
origin, access, license, sensitivity, size and checksum where available.
Compare checksums to detect duplicate local bytes, not successful indexing.
Explain ambiguous classifications. Keep credentials and sensitive excerpts out.

- Papers, slides, reports and proposals: suggest a matching existing shelf
  or a new grouping by topic or access boundary.
- Tables, structured data and arrays: propose an approved copy under `data/`
  or reference in place. Warn and ask explicitly above 50 MB or if size
  is unknown. If declined, propose a reference only. Never overwrite a
  different file. Verify copied bytes against the original.
- External databases, APIs and stores: record owner, location, required
  packages and `access: "pending"` until actual access is verified.
- Code or tools: route to `discovery-provision-tools`.

Resolve unclear sensitivity first. Obtain explicit authorization for sensitive
data handling, with destination, audience and permitted use, regardless of size.

## Bookshelf handoff

Track `identified`, `approved`, `awaiting-ingestion`, `shelf-confirmed` and
`retrieval-verified` separately per source. If no authorized ingestion tool
exists, show the exact pending document list. For a new shelf, direct the user
to **AI Capabilities** > **Bookshelves** > **New Bookshelf**, enter name and
description, select approved files or folders, review and create. For an
existing shelf, request the user complete the pending intake. Do not simulate it.

After indexing, refresh the shelf catalog. Verify with a targeted question
scoped to that listed shelf, requesting citations. Match the returned document
and passage to the expected source. Record that evidence and date, or explain
what remains unverified. Report manifest changes separately from ingestion.

## Red flags

| Temptation | Correction |
|---|---|
| Empty shelf list means create one silently | Propose placement and a manual handoff. |
| One citation verifies every document | Confirm each source independently. |
