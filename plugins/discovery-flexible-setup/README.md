# discovery-flexible-setup

Set up a Microsoft Discovery project, or re-plan one when new information
arrives. Updated for **Discovery App v1.1.1**. `discovery-project-setup` is the
entry point: it gathers the current state, shows a six-stage setup dashboard,
writes a proposal, waits for your approval, applies only the approved changes,
and verifies them. Project state lives in versioned JSON records under
`research/` (`purpose`, `sources`, `outcomes`, `work-plan`, `capabilities`,
`decisions`); every decision is appended to `research/decisions.json`, and Git
commits happen only when you ask. It never deletes; retired items are marked
instead.

It works four ways: **full** (propose the whole project from a grant,
proposal, papers or datasets), **guided** (one step at a time), **update**
(a minimal diff after new evidence), or **narrow** (a single step skill).

| Step | Skill | What it does |
|---|---|---|
| Entry point | [`discovery-project-setup`](skills/discovery-project-setup) | Routes each step below; owns the Discovery 1.1.1 capability adapter, JSON record contract, proposal format, apply, decision log, retirement rules, and the setup dashboard |
| 1. Purpose | `discovery-project-setup` | Drafts the Purpose, citing the documents you supplied |
| 2. Data intake | [`discovery-curate-bookshelf`](skills/discovery-curate-bookshelf) | Inventories sources in `sources.json`, hands Bookshelf ingestion to you, places datasets under `data/`, and verifies retrieval with a cited query |
| 3. Outcomes | [`discovery-define-outcomes`](skills/discovery-define-outcomes) | Measurable outcomes (4–5 is a start, not a quota), each with a type, evidence, citations, and an embedded rubric |
| 3b. Pre-flight (optional) | [`discovery-clarify-project`](skills/discovery-clarify-project) | At most 5 ranked, decision-changing questions, one at a time; read-only |
| 4. Tasks | [`discovery-work-breakdown`](skills/discovery-work-breakdown) | `work-plan.json`: milestones per outcome, verifiable packages, review gates before cost or safety risks, dependency checks, execution modes, compute plans, and readiness. Never schedules or runs work |
| 4b. Investigation design (optional) | `discovery-design-tasks`, from [`discovery-cape-labs`](../discovery-cape-labs) | Detailed design of one milestone for a specific agent set, after agents are installed |
| 5. Agents, skills, tools | [`discovery-provision-tools`](skills/discovery-provision-tools) | Recommends agents, skills, plugins, MCP connections, and A2A agents with a trust review; installs only with separate approval and verifies behavior |
| 5, agents | [`discovery-add-agents`](skills/discovery-add-agents) | Adapts microsoft/discovery catalog agents into local `.github/agents/` definitions. No Azure deployment (2.0.0 removed it; use upstream `add-example-agents`) |
| 6. Assign and finalize | `discovery-project-setup` | Assigns agents to tasks and suggests next steps |

The step skills also run on their own, reusing the entry point's
`references/`, so they ship together in this plugin.

```bash
copilot plugin marketplace add timothymeyers/discovery-tools
copilot plugin install discovery-flexible-setup@discovery-tools
copilot plugin install discovery-cape-labs@discovery-tools   # optional, step 4b
```

For other agent hosts, install skills one at a time with
`gh skill install timothymeyers/discovery-tools <skill>`, and install the
`discovery-project-setup` family together.
