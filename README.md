# discovery-tools

**Agents, skills, and starter kits for [Microsoft Discovery](https://azure.microsoft.com/en-us/products/microsoft-discovery) — the AI for Science platform.**

This repo is a catalog. It is simultaneously:

- a **Copilot CLI plugin marketplace** — `copilot plugin marketplace add timothymeyers/discovery-tools`
- a **Claude Code plugin marketplace** — `/plugin marketplace add timothymeyers/discovery-tools`
- an **[Agent Skills](https://agentskills.io/specification)** source — every skill is
  individually installable into ~50 agent hosts with `gh skill install`

Start with a [plugin](#plugins) or a [starter kit](#starter-kits). Each skill lives in
exactly one plugin, at `plugins/<plugin>/skills/<skill>/`, and the `discovery-tools`
plugin installs all of them.

---

## Catalog

### Skills

Every skill declares a scientific **category** and **subfield**, both in its
`metadata:` block and as a leading cue in its `description`, so installing users
and agents can tell at a glance whether it is relevant to their domain.

#### Life sciences

| Skill | Plugin | Ver | Subfield | Also relevant to | What it does |
|---|---|---|---|---|---|
| [`alphafold-structure-provenance`](plugins/life-sciences-labs/skills/alphafold-structure-provenance) | [`life-sciences-labs`](plugins/life-sciences-labs) | 1 | Structural and computational biology | Biophysics (diffusion values computed from structures) | Taxon-scoped UniProt lookup plus version-aware AlphaFold DB retrieval. Keeps pLDDT/PAE triage separate from assembly flags and records which structure version a derived quantity came from. |
| [`biochemical-identifier-crosswalk`](plugins/life-sciences-labs/skills/biochemical-identifier-crosswalk) | [`life-sciences-labs`](plugins/life-sciences-labs) | 1 | Biochemistry / bioinformatics | Chemistry (formula, charge and mass balance checks) | Reconciles reactions, compounds, proteins, and taxa across Rhea, ChEBI, MetaNetX, and UniProt without collapsing ambiguity. Verifies mass and charge balance. |
| [`biocyc-network-context`](plugins/life-sciences-labs/skills/biocyc-network-context) | [`life-sciences-labs`](plugins/life-sciences-labs) | 1 | Systems biology / metabolic networks | Genomics (gene-reaction links) | Bounded BioCyc/EcoCyc/CyanoCyc traversal: reaction → enzyme/complex → gene → pathway. Preserves isoenzymes, expands complexes, distinguishes a missing frame from a gated one. |
| [`brenda-enzyme-data`](plugins/life-sciences-labs/skills/brenda-enzyme-data) | [`life-sciences-labs`](plugins/life-sciences-labs) | 1 | Enzymology | — | Extracts and canonicalizes enzyme kinetics from a **caller-supplied licensed** BRENDA bulk JSON. Never bundles, downloads, or accepts the license for any dump. |
| [`sabio-rk-kinetics`](plugins/life-sciences-labs/skills/sabio-rk-kinetics) | [`life-sciences-labs`](plugins/life-sciences-labs) | 1 | Enzymology / biochemical kinetics | Physical sciences (chemical kinetics) | Ingests SABIO-RK kinetic laws with organism/genus/EC query tiering and taxid-ancestry fallback. Never conflates a confirmed-empty result with a transport or auth failure. |

#### Cross-domain

| Skill | Plugin | Ver | Subfield | Also relevant to | What it does |
|---|---|---|---|---|---|
| [`discovery-add-agents`](plugins/discovery-flexible-setup/skills/discovery-add-agents) | [`discovery-flexible-setup`](plugins/discovery-flexible-setup) | 2.0.0 | Research platform engineering | — | Reviews `microsoft/discovery` catalog agents against the project's actual tools and Bookshelves, then adapts approved ones into local `.github/agents/<name>.agent.md` definitions for Discovery 1.1.1, with provenance and a verification check. Does not deploy to Azure. |
| [`discovery-clarify-project`](plugins/discovery-flexible-setup/skills/discovery-clarify-project) | [`discovery-flexible-setup`](plugins/discovery-flexible-setup) | 2 | Research methodology and experiment design | — | Pre-flights a Discovery project: checks purpose, outcomes, rubrics, and evidence against sources, then asks at most 5 ranked, decision-changing questions one at a time (none if already clear). Read-only. |
| [`discovery-curate-bookshelf`](plugins/discovery-flexible-setup/skills/discovery-curate-bookshelf) | [`discovery-flexible-setup`](plugins/discovery-flexible-setup) | 1.0.0 | Research data management | — | Inventories sources in `sources.json`: documents to Bookshelf via a manual handoff, datasets copied or referenced under `data/` (asks above 50 MB), external stores with pending access. Verifies retrieval per source with a scoped, cited Bookshelf query. |
| [`discovery-dashboard`](plugins/discovery-tim-labs/skills/discovery-dashboard) | [`discovery-tim-labs`](plugins/discovery-tim-labs) | 2 | Research platform observability | — | Read-only live operations dashboard for a Discovery workspace: progress, work front, engine liveness, agent runs, CLIO investigations, and an explicit coverage panel. |
| [`chat-session-experimental`](plugins/discovery-tim-labs/skills/chat-session-experimental) | [`discovery-tim-labs`](plugins/discovery-tim-labs) | 0.1.0-experimental | Research platform observability | — | Finds, views, and archives the Copilot chat sessions (VS Code / Discovery App and Copilot CLI/SDK/engine) that belong to a project; renders any session as a single-page chat viewer. |
| [`discovery-define-outcomes`](plugins/discovery-flexible-setup/skills/discovery-define-outcomes) | [`discovery-flexible-setup`](plugins/discovery-flexible-setup) | 1.0.0 | Research methodology and experiment design | — | Drafts, revises, or supersedes measurable Outcomes in `outcomes.json`, each with a type, evidence and thresholds, citations, and an embedded rubric (`TBD` rather than invented criteria). Never deletes. |
| [`discovery-project-setup`](plugins/discovery-flexible-setup/skills/discovery-project-setup) | [`discovery-flexible-setup`](plugins/discovery-flexible-setup) | 1.2.0 | Research platform engineering | — | Sets up or re-plans a Discovery 1.1.1 project with propose → approve → apply over versioned JSON research records and an append-only decision log (Git optional), plus a six-stage progress dashboard. Full, guided, update, or narrow routes. Never deletes. |
| [`discovery-provision-tools`](plugins/discovery-flexible-setup/skills/discovery-provision-tools) | [`discovery-flexible-setup`](plugins/discovery-flexible-setup) | 1.0.0 | Research platform engineering | — | Matches research needs to skills, agents, plugins, MCP connections, and A2A agents. Shows a pinned-revision trust review, installs only with separate approval, and tracks each capability through verified behavior in `capabilities.json`. |
| [`engine-chat-experimental`](plugins/discovery-project-bundle/skills/engine-chat-experimental) | [`discovery-project-bundle`](plugins/discovery-project-bundle) | 0.2.0-experimental | Research platform observability | — | Installs and launches a local, read-only Engine Chat view for Discovery engine runs, including per-agent session views, status-first reuse/repair flows, and integrated-browser routing. |
| [`discovery-design-tasks`](plugins/discovery-cape-labs/skills/discovery-design-tasks) | [`discovery-cape-labs`](plugins/discovery-cape-labs) | 1 | Research methodology and experiment design | — | Generates a Discovery `task-design.md` using the Deterministic, Guided Exploration, or Autonomous Research investigation patterns. Never overwrites an existing design. |
| [`discovery-gather-exhaust`](plugins/discovery-project-bundle/skills/discovery-gather-exhaust) | [`discovery-project-bundle`](plugins/discovery-project-bundle) | 1 | Research platform observability | — | Gathers a project's exhaust from outside the project folder (Copilot session transcripts, editor chats, process/app logs, telemetry) into `.discovery/exhaust/`, scrubs it to a chosen privacy level, handles large files, and commits it. Dry run by default; never deletes or pushes. |
| [`discovery-project-story`](plugins/discovery-tim-labs/skills/discovery-project-story) | [`discovery-tim-labs`](plugins/discovery-tim-labs) | 1 | Research communication and storytelling | Research platform observability | Turns a Discovery project's own record into an evidence-true, animated, self-contained HTML replay of how the work happened. Scene count comes from the evidence and needs approval; every human quote is exact and re-verified at build time. |
| [`discovery-status-board`](plugins/discovery-project-bundle/skills/discovery-status-board) | [`discovery-project-bundle`](plugins/discovery-project-bundle) | 1 | Research platform observability | — | Read-only status board for a Discovery project: outcome chips colored red/yellow/green from their latest rubric grade, plus a kanban of leaf tasks in swimlanes that follow the task hierarchy, with waiting reasons and not-ready dependencies. |
| [`discovery-token-usage`](plugins/discovery-project-bundle/skills/discovery-token-usage) | [`discovery-project-bundle`](plugins/discovery-project-bundle) | 1 | Research platform observability | — | Mines a Discovery workspace's `.discovery/` exhaust for token usage across engines, models, and interactive chat. Handles seven known data-quality traps. Cost reporting is opt-in. |
| [`discovery-work-breakdown`](plugins/discovery-flexible-setup/skills/discovery-work-breakdown) | [`discovery-flexible-setup`](plugins/discovery-flexible-setup) | 1.0.0 | Research methodology and experiment design | — | Builds or re-plans `work-plan.json`: root, one milestone per outcome, verifiable packages, and human review gates before cost or safety risks, with validated dependency graphs, execution modes, compute plans, and derived readiness. Plans only; never schedules or runs work. |
| [`osti-literature-search`](plugins/general-science-labs/skills/osti-literature-search) | [`general-science-labs`](plugins/general-science-labs) | 1 | Scientific literature retrieval | — | Searches and retrieves DOE-funded literature from OSTI.GOV. **Pointer skill** — drives the external `osti-axi` CLI, which is not bundled here. |
| [`scientific-database-access`](plugins/general-science-labs/skills/scientific-database-access) | [`general-science-labs`](plugins/general-science-labs) | 1 | Research data access and provenance | Life sciences (current source cards are bio databases) | Establishes a working, authorized, versioned route to a scientific database **before** declaring it inaccessible. Use before writing an adapter or designing a fallback. |
| [`scientific-evidence-qc`](plugins/general-science-labs/skills/scientific-evidence-qc) | [`general-science-labs`](plugins/general-science-labs) | 1 | Data quality and reproducibility | Life sciences (examples use reaction evidence) | Auditable append-only observation layer and coverage/QC reporting over merged scientific evidence. Use before trusting an existing "N/N passed" QC summary. |

### External tools

Tools this catalog makes discoverable but does **not** bundle. No third-party
source code is vendored in this repository — each entry is a pointer plus the
metadata an agent needs to evaluate, install, and drive the tool.

Listing is **not** an endorsement. These are third-party tools, unreviewed and
caveat emptor — nothing here is warranted to work as documented. Each entry's
`verified.scope` tells you how far the checking actually went: `tested` means
the pinned install was run and verified, `metadata-only` means the entry was
derived from reading the pinned tree and nothing was executed.

| Tool | Author | License | Pointer skill |
|---|---|---|---|
| [`hullrad-axi`](https://github.com/davenovelli-pnnl/hullrad-axi) — hydrodynamic properties (mass, translational/rotational diffusion) from a PDB or mmCIF structure, wrapping HullRad 10.2 | Dave Novelli (PNNL) | MIT AND Unlicense | — |
| [`osti-axi`](https://github.com/davenovelli-pnnl/osti-axi) — OSTI.GOV search and full-text retrieval CLI for agents | Dave Novelli (PNNL) | MIT | [`osti-literature-search`](plugins/general-science-labs/skills/osti-literature-search) |

The machine-readable registry is [`tools/external-tools.json`](tools/external-tools.json).
It is the source of truth: it carries the pinned commit, runtime prerequisites,
verified install steps, and safety metadata, and CI enforces that any pointer
skill agrees with it.

> [!WARNING]
> External tools are **third-party code executed on the user's machine**, and
> are not reviewed or warranted by this catalog. Every entry is marked
> `requiresConfirmation: true` — agents must obtain explicit user consent
> before installing one. Installing this catalog's plugin does **not** install
> any external tool.

### External catalogs

Other people's skill catalogs that this one makes discoverable. Same rule as
above — nothing is vendored here, and installing this catalog's plugin installs
nothing from them.

| Catalog | Author | License | Layout |
|---|---|---|---|
| [`genesis-skills`](https://gitlab.osti.gov/genesis/genesis-skills/) — Agent Skills for science and engineering from the DOE **Genesis Mission**: HPC job submission (Slurm, PBS, Aurora, Frontier, Perlmutter), plasma simulation (Gkeyll, GS2), scientific-data metadata and schemas, AI evaluation, AI safety, research data-movement APIs, literature search, multi-agent systems | ModCon / Genesis Mission | **Mixed — per skill** (root BSD-2-Clause) | Mostly scoped (`skills/<scope>/<skill>/`), some flat — `gh skill install`-able (29 of 36) |
| [`microsoft-discovery`](https://github.com/microsoft/discovery) — Microsoft's public Discovery catalog: 120+ containerized science agents, domain starter kits, QuickStart scenarios, and nine Agent Skills (agent and kit deployers, QuickStart runner, token estimator, paper builder) | Microsoft | MIT | Flat `skills/<skill>/` plus hidden `.github/skills/<skill>/` (needs `--allow-hidden-dirs`) — `gh skill install`-able |

The link above is the OSTI GitLab project, which is a **read-only mirror**. Its
own README designates [`AI-ModCon/genesis-skills`](https://github.com/AI-ModCon/genesis-skills)
on GitHub as the authoritative upstream for development, forks, issues, and
pull requests — file things there. Both resolve to the same commit at the ref
pinned in the registry.

**Check the license of the individual skill, not the catalog.** The root is
BSD-2-Clause, but upstream's [`NOTICE`](https://github.com/AI-ModCon/genesis-skills/blob/b7e8434f3cd15a0c8cb6cb0313942cd4b1d06cee/NOTICE)
makes a subtree's own LICENSE authoritative over the root. At the pinned ref,
`academy`, `baseeval-skills`, `hpc-skills`, and `literature-search` are
Apache-2.0; `amsc-data-movement-api` declares MIT; and `basedata-skills` had no
explicit license at all. Read the NOTICE before adopting a skill.

Most skills are grouped by domain one level below `skills/`, which is the scoped
`skills/<scope>/<name>/SKILL.md` convention — supported by `gh skill` alongside
the flat form. Install one skill by its exact path:

```bash
gh skill install AI-ModCon/genesis-skills skills/hpc-skills/slurm --pin b7e8434f3cd15a0c8cb6cb0313942cd4b1d06cee
```

**Pass `--pin`.** An unpinned install resolves the latest release tag and falls
back to the default branch; upstream has no tags and no releases, so without it
you silently track a moving `main`.

Seven of the 36 skills are the exception: the `lm-eval-harness-skills` group
sits *three* levels below `skills/`, and `gh skill` handles one level of scope,
not two. Those seven need `unpack.sh` or `skill-search`. The other 29 install
normally.

Upstream also ships two routes of its own: `unpack.sh`, which flattens *every*
skill into your agent's skills directory, and a bundled `skill-search` skill
that explores the catalog in place without copying anything. **Prefer a
per-skill `gh skill install`, or `skill-search` when you only want to look** —
installing 36 unreviewed skills to obtain one is not a reasonable trade.

**microsoft-discovery** overlaps with this catalog. Upstream `build-research-paper`
is now the canonical version, and this catalog retired its copy in 0.9.0 (see
[Retired skills](#retired-skills)). Upstream `discovery-design-tasks` matches
ours (prefer ours for now). Our `discovery-add-agents` 2.0.0 no longer mirrors
upstream `add-example-agents`: it adapts catalog agents for local use in Discovery
1.1.1 and does not deploy to Azure, so use upstream's for cloud deployment.
The [`discovery-project-starter`](starter-kits/discovery-project-starter) kit links
this catalog at
[`d424c9e`](https://github.com/microsoft/discovery/tree/d424c9e7e6b769fdfdbe0c63bea4ad8ff7a82ecf)
and installs nothing from it.

The machine-readable registry is [`tools/external-catalogs.json`](tools/external-catalogs.json),
which carries the pinned refs, the per-subtree licensing notes, the domain
inventory, and safety metadata.

> [!CAUTION]
> A third-party **skill catalog is a wider surface than a third-party tool**.
> Every `SKILL.md` is a prompt your agent loads and follows, and skills may ship
> scripts your agent executes — so the risk includes prompt injection and
> hidden instructions, not just code execution. Nothing in an external catalog
> is reviewed or warranted here.
>
> - **Do not let an agent run `unpack.sh` autonomously.** It copies skills into
>   your agent's skills directory, or (with `--mode symlink`) links a live clone
>   into it, after which a later `git pull` silently changes what your agent
>   runs. It also replaces existing same-named entries — run `./unpack.sh --list`
>   first and check for collisions.
> - **Review the individual skill you want**, not the catalog as a whole.
>   Installing 35+ unreviewed skills to get one is not a reasonable trade.

### Agents

None yet. Custom agents will live in `agents/` as `*.agent.md`.

### Plugins

Each skill belongs to exactly one plugin. Plugins can't depend on each other, so
`discovery-tools` is the one that installs everything; to combine a few, use a
[starter kit](#starter-kits).

| Plugin | Status | Skills | For |
|---|---|---|---|
| [`discovery-project-bundle`](plugins/discovery-project-bundle) | Stable | `discovery-status-board`, `engine-chat-experimental`, `discovery-token-usage`, `discovery-gather-exhaust` | Running one Discovery project: watch it and keep its records |
| [`discovery-flexible-setup`](plugins/discovery-flexible-setup) | Stable | `discovery-project-setup`, `discovery-curate-bookshelf`, `discovery-define-outcomes`, `discovery-provision-tools`, `discovery-work-breakdown`, `discovery-clarify-project`, `discovery-add-agents` | Setting up or re-planning a project in Discovery 1.1.1: Purpose, data, Outcomes, tasks, and agents/tools, propose-then-apply over JSON records |
| [`discovery-tim-labs`](plugins/discovery-tim-labs) | Labs | `discovery-dashboard`, `discovery-project-story`, `chat-session-experimental` | Skills being tried out; they move to a stable plugin once proven |
| [`discovery-cape-labs`](plugins/discovery-cape-labs) | Labs | `discovery-design-tasks` | Designing one investigation in detail for a specific agent set |
| [`life-sciences-labs`](plugins/life-sciences-labs) | Labs | `sabio-rk-kinetics`, `brenda-enzyme-data`, `biocyc-network-context`, `alphafold-structure-provenance`, `biochemical-identifier-crosswalk` | Life-sciences data |
| [`general-science-labs`](plugins/general-science-labs) | Labs | `scientific-database-access`, `scientific-evidence-qc`, `osti-literature-search` | Database access, evidence QC, and literature search in any field |
| `discovery-tools` | — | All of the above | Everything in this catalog |

When a labs skill is promoted, it moves to its new plugin and the release notes
say so. If you installed the labs plugin, install the new one to keep the skill.

### Starter kits

| Kit | What it sets up |
|---|---|
| [`discovery-project-starter`](starter-kits/discovery-project-starter) | Turns on `discovery-project-bundle` for the project, and links the microsoft/discovery and genesis-skills catalogs at their pinned commits |

### Retired skills

| Skill | Retired in | Use instead |
|---|---|---|
| `build-research-paper` | 0.9.0 | The canonical version in [microsoft/discovery](https://github.com/microsoft/discovery/tree/d424c9e7e6b769fdfdbe0c63bea4ad8ff7a82ecf/skills/build-research-paper): `gh skill install microsoft/discovery skills/build-research-paper --pin d424c9e7e6b769fdfdbe0c63bea4ad8ff7a82ecf` |

---

## Install

> [!IMPORTANT]
> **For AI agents asked to "install a plugin" from this repo:** install it through
> the host's plugin system, using the steps for your host below. **Do not copy
> `plugins/<plugin>/skills/` folders into the project.** A copy is not a plugin: it
> won't update, can't be disabled as a unit, and duplicates skills if the plugin is
> installed later. Copy skills only when the user explicitly asks for a manual copy.

### Microsoft Discovery App / VS Code — plugins

The Discovery App is built on VS Code, which installs agent plugins from marketplaces
listed in the **user** setting `chat.plugins.marketplaces`. Workspace settings and
`.github/copilot/settings.json` are not read for this.

1. Add this marketplace to your user `settings.json` (Command Palette →
   **Preferences: Open User Settings (JSON)**), keeping the defaults:

   ```json
   "chat.plugins.marketplaces": [
     "github/copilot-plugins",
     "github/awesome-copilot#marketplace",
     "timothymeyers/discovery-tools"
   ]
   ```

   To try an unreleased branch, use `timothymeyers/discovery-tools#<branch>`.
2. Command Palette → **Chat: Plugins** (or search `@agentPlugins` in the Extensions
   view), find the plugin, for example `discovery-project-bundle`, and install it.

### Any agent — individual skills

Works with GitHub Copilot, Claude Code, Cursor, Codex, Gemini CLI, opencode, Warp, and
others. Requires **GitHub CLI 2.90.0+**.

```bash
# Browse what's here
gh skill search discovery --owner timothymeyers

# ALWAYS inspect before installing
gh skill preview timothymeyers/discovery-tools discovery-token-usage

# Install one skill
gh skill install timothymeyers/discovery-tools discovery-token-usage

# ...or everything
gh skill install timothymeyers/discovery-tools --all

# Target a different agent host
gh skill install timothymeyers/discovery-tools discovery-token-usage \
  --agent claude-code --scope user

# Keep up to date
gh skill update --all
```

### GitHub Copilot CLI — full plugin

Installs every skill (and, later, agents and MCP servers) as one bundle.

```bash
copilot plugin marketplace add timothymeyers/discovery-tools
copilot plugin browse discovery-tools          # optional
copilot plugin install discovery-tools@discovery-tools
```

Or skip the marketplace entirely:

```bash
copilot plugin install timothymeyers/discovery-tools
```

In the Discovery App or VS Code, see [Microsoft Discovery App / VS Code — plugins](#microsoft-discovery-app--vs-code--plugins).

### GitHub Copilot CLI — one plugin

Pick a plugin from the [Plugins](#plugins) table:

```bash
copilot plugin marketplace add timothymeyers/discovery-tools
copilot plugin install discovery-project-bundle@discovery-tools
```

### Claude Code — full plugin

```
/plugin marketplace add timothymeyers/discovery-tools
/plugin install discovery-tools@discovery-tools
```

### Team-wide (no per-developer commands)

Commit this to your own repo at `.github/copilot/settings.json`. Copilot CLI, the Copilot
cloud agent, and Copilot code review all pick it up automatically. Turn on any plugins
from the [Plugins](#plugins) table, or start from a [starter kit](#starter-kits):

```json
{
  "extraKnownMarketplaces": {
    "discovery-tools": {
      "source": { "source": "github", "repo": "timothymeyers/discovery-tools" }
    }
  },
  "enabledPlugins": {
    "discovery-project-bundle@discovery-tools": true
  }
}
```

### Manual (only when asked)

This is a copy, not a plugin install; prefer the plugin routes above. Copy any
`plugins/<plugin>/skills/<name>/` directory into one of the locations your agent scans:

| Scope | Locations |
|---|---|
| Project | `.github/skills/`, `.claude/skills/`, `.agents/skills/` |
| Personal | `~/.copilot/skills/`, `~/.agents/skills/` |

Then run `/skills reload` in Copilot CLI.

---

## Security

> [!WARNING]
> Agent skills are **not verified by GitHub**. A skill is a prompt plus executable code
> that your agent will run on your machine. Skills from any source — including this one —
> can contain prompt injections, hidden instructions, or malicious scripts.

Before installing anything from this or any other catalog:

1. Run `gh skill preview OWNER/REPO SKILL` and actually read the output.
2. Read any files under `scripts/`.
3. Prefer pinning to a release tag: `gh skill install ... discovery-token-usage@v0.1.0`.

Skills in this repo do not pre-approve any tools via `allowed-tools`; your agent will
prompt you before running anything. Report issues per [SECURITY.md](SECURITY.md).

---

## Repo layout

```
discovery-tools/
├── plugin.json                       # the discovery-tools plugin: lists every plugins/*/skills/
├── plugins/<plugin>/
│   ├── plugin.json                   # one installable plugin
│   ├── README.md
│   └── skills/<skill>/SKILL.md       # each skill lives in exactly one plugin
├── starter-kits/<kit>/               # project templates that turn on several plugins
├── tools/external-tools.json         # registry of external tools (pointers, never vendored)
├── tools/external-catalogs.json      # registry of external skill catalogs (pointers too)
├── agents/<name>.agent.md            # custom agents (none yet)
├── .github/plugin/marketplace.json   # Copilot CLI marketplace manifest
├── .claude-plugin/marketplace.json   # byte-identical copy for Claude Code; CI enforces sync
└── .github/copilot/settings.json     # this repo dogfoods its own plugin
```

`gh skill install` finds skills nested under `plugins/<plugin>/skills/`, so
`gh skill install timothymeyers/discovery-tools <skill>` works by name.

Why `.claude-plugin/marketplace.json` is a real file rather than a symlink (which is what
`github/copilot-plugins` uses): git symlinks degrade to plain text files on Windows clones
and in downloaded ZIPs. CI asserts the two files stay byte-identical.

## Versioning

Two different things carry versions here, and they are not the same:

- **The catalog** (`plugin.json` + both `marketplace.json` files) is versioned with
  semver, in lockstep with the git tag. This is what `copilot plugin install` sees.
- **Each skill** carries `metadata.version` in its `SKILL.md` frontmatter — a simple
  integer that increments when the skill's behavior changes materially.

> [!IMPORTANT]
> Skill versions go under `metadata:`, **never** as a top-level `version:` key.
> The Agent Skills spec defines an allow-list of exactly six top-level fields
> (`name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools`).
> The spec's reference validator and Anthropic's packaging script both treat any
> other top-level key as a **hard error rather than ignoring it**, so a stray
> `version:` breaks `.skill` packaging and claude.ai upload. `metadata` is the
> spec's designated extension point: a string → string map that clients ignore.

```yaml
---
name: my-skill
description: |
  ...
metadata:
  version: "1"
---
```

Note the quotes — `metadata` values must be **strings**, not numbers.

For consumers, the version of record is still the **git tag**: `gh skill install`
resolves `skill@v1.2.0` from releases, not from frontmatter.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). New skills go in
`plugins/<plugin>/skills/<name>/SKILL.md` with the `name` field matching the directory
name. New, unproven skills usually start in a labs plugin.

## Why not GitHub Marketplace?

[GitHub Marketplace](https://docs.github.com/en/apps/publishing-apps-to-github-marketplace/github-marketplace-overview/about-github-marketplace)
lists **Actions and Apps only** — there is no listing category for Agent Skills, custom
agents, or plugins. Distribution for those happens through the plugin-marketplace system,
`gh skill search` (which searches `SKILL.md` content via code search), and repo topics.

## License

[MIT](LICENSE)
