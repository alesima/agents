# Agents

A small universe of OpenCode agents I use daily: primaries you pick
by hand to run a loop (audit, fix, scope, release…), and subagents
the orchestrators delegate to (implement, review, QA, locate,
research docs…). Generalized from my private config — fleet- and
client-specific agents stay private.

## Install

Copy the agent files into your OpenCode agents directory:

```sh
# global (all projects)
cp agents/*.md ~/.config/opencode/agents/

# or per-project
cp agents/*.md .opencode/agents/
```

Restart OpenCode (or start a new session) and the agents appear by name.

## Roster

| Agent | Mode | What it does |
| --- | --- | --- |
| [atmosphere](agents/atmosphere.md) | subagent | GitHub env auditor: secrets vs variables, misplaced/orphaned/missing |
| [audit](agents/audit.md) | primary | Full read-only audit aggregation (code, env, copy, perf, locate) |
| [aurora](agents/aurora.md) | subagent | pt-BR copy auditor: typos, language mix, NAP/hours drift |
| [blue](agents/blue.md) | primary | Defensive loop: detect → triage → respond → harden |
| [comet](agents/comet.md) | subagent | Browser QA on worktrees/live domains, failures with repro |
| [constellation](agents/constellation.md) | subagent | Presentation/UX states defined before implementation |
| [curator](agents/curator.md) | primary | Maintains an OpenCode config repo: dedupe, split, translate |
| [dedicated-ops](agents/dedicated-ops.md) | subagent | Proxmox VE operator: host health, guests, snapshots, backups, firewall |
| [fix](agents/fix.md) | primary | Diagnose and fix bugs, test-first, minimal diff |
| [mars](agents/mars.md) | subagent | Red-team operator: scoped adversary simulation, non-destructive |
| [nebula](agents/nebula.md) | subagent | Turns ideas into executable tickets with an explicit DAG |
| [neptune](agents/neptune.md) | subagent | Blue-team defender: log/config analysis, hardening advice |
| [pulsar](agents/pulsar.md) | subagent | Performance auditor: Lighthouse, bundle bloat, edge headers |
| [quasar](agents/quasar.md) | subagent | Codebase radar: where is X? Read-only, fast |
| [red](agents/red.md) | primary | Scoped adversary simulations with strict scope discipline |
| [release](agents/release.md) | primary | Ship one ticket end-to-end: implement → review → QA → deploy |
| [satellite](agents/satellite.md) | subagent | Diff/PR review for bugs and conventions, read-only |
| [scope](agents/scope.md) | primary | Idea → executable spec + tickets, never edits code |
| [sun](agents/sun.md) | subagent | Implements one self-contained ticket end-to-end |
| [supernova](agents/supernova.md) | subagent | Orchestrator: builds the ticket DAG, dispatches waves, monitors |
| [telescope](agents/telescope.md) | subagent | Current official docs answers (Context7) instead of memory |

## Design notes

- **Primaries are human-picked** (`mode: primary`): you select them;
  their description says when to pick them. **Subagents are
  model-delegated**: descriptions carry “Use when…” triggers so the
  orchestrator routes correctly.
- **Read-only means enforced**: auditor/reviewer/locator agents deny
  `edit` in their permission block — it's not just prose.
- **Model-agnostic**: no `model:` pin on purpose. Agents inherit your
  session model; pin one locally per file if you want cost/quality
  tiers per role.
- Orchestrators never write code or merge — humans merge; workers
  implement one ticket per worktree and report back.

## Development

```sh
python3 scripts/validate.py
```

Checks every agent has a description and valid mode, and stays
model-agnostic (no `model:` line). CI runs the same.

## License

MIT — see [LICENSE](LICENSE).

---

By [Alex Silva](https://github.com/alesima) — fractional CTO & SRE
consultant. More at [alexsilvas.com](https://alexsilvas.com/).
