# AI Coding Config

A single, version-controlled source of truth for the agent configuration of **Claude Code, Cursor and Codex** — global rules, skills, subagents, slash commands, hooks, plugins and personal settings — with one CLI to deploy it to a new machine and keep all three tools in sync.

```bash
git clone https://github.com/yuanyunchen/ai-coding-config.git
cd ai-coding-config
./agent-config deploy
```

## Why

Each AI coding tool keeps its own configuration tree (`~/.claude`, `~/.cursor`, `~/.codex`) with slightly different layouts. Maintaining rules and skills by hand across three tools and several machines drifts quickly. This repository solves that with:

- **One snapshot tree** (`config/`) holding real files — no symlinks — so it travels across machines through Git.
- **One canonical runtime** (`~/.claude`) that the other tools are synced from.
- **One entry point** (`./agent-config`) for deploy, pull, cross-tool sync, plugin management and memory sync, every command supporting `--dry-run`.

## How it works

```
                 deploy                      sync
  config/  ─────────────────▶  ~/.claude  ─────────────────▶  ~/.cursor
 (Git snapshot) ◀─────────────── (canonical)                    ~/.codex
                  pull
```

| Command | Direction | Purpose |
|---|---|---|
| `deploy` | `config/` → `~/.claude` (+ sync) | Restore a machine: rules, skills, agents, commands, hooks, plugins, personal settings |
| `pull` | local tools → `config/` | Capture local changes back into the snapshot |
| `sync` | `~/.claude` → Cursor / Codex | Incremental, add-only propagation between tools |
| `plugins` | `pull` · `sync` · `vendor` · `deploy` · `install` · `apply` · `status` | Manage raw plugin packages and enable/disable state |
| `memory` | `setup` · `pull` · `push` · `status` | Register and sync the companion `global-memory` repository |
| `migrate` | `~/.cursor` → `~/.claude` | One-time migration from an existing Cursor setup |

Run `./agent-config <command> -h` for full options. Every command except `pull` writes to the tools' home directories — preview with `--dry-run` first.

### Path mapping per tool

| Category | Claude Code / Cursor | Codex |
|---|---|---|
| Global rules | `AGENTS.md` | `AGENTS.md` |
| Slash commands | `commands/*.md` | `prompts/*.md` |
| Subagents | `agents/*.md` | — (not supported) |
| Skills | `skills/*` (enabled), `skills-disabled/*` (disabled) | same |
| Personal settings | Claude: `settings.json` | `config.toml` |

## What's included

| Path | Contents |
|---|---|
| [`config/AGENTS.md`](config/AGENTS.md) | Global operating rules deployed to every tool (English primary; [Chinese mirror](config/AGENTS-cn.md) kept 1:1) |
| [`config/skills/`](config/skills/) | Enabled skills (flat layout, one directory per skill) |
| `config/skills-disabled/` | Disabled skills, kept as a sibling so tools do not load them |
| [`config/agents/`](config/agents/) | Subagent definitions |
| [`config/commands/`](config/commands/) | Slash commands |
| [`config/hooks/`](config/hooks/) | Self-owned Claude Code hooks, with tests |
| [`config/plugins/`](config/plugins/README.md) | Raw plugin packages per platform and the `manifest.json` that controls enable state |
| `config/claude-personal/`, `config/codex-personal/` | Portable subset of personal settings and status-line layout |
| [`scripts/`](scripts/) | Implementation behind `./agent-config` |
| [`tests/`](tests/) | Tests for settings merging, skill isolation and platform behavior |

### Skills

| Area | Skills |
|---|---|
| Engineering workflow | `coding-partner`, `optimize-partner` (manual), `lean-partner` (manual), `review-partner` (manual), `ponytail`, `webapp-testing`, `claude-delegation`, `codex-delegation` |
| Planning and design | `design-partner`, `grill-me`, `design-principles`, `teach` |
| Agent system management | `harness-management`, `skill-partner` (manual), `memory-management`, `workspace-management`, `project-management`, `claude-md-improver`, `writing-rules` |
| Content extraction | `file-content-extraction`, `webpage-content-extraction`, `pdf` |
| Output and reporting | `frontend-pipeline`, `explainer`, `write-report`, `readme-partner` (manual) |
| Integrations | `slack-bot`, `feishu-task-management`, `bytedcli` |
| Personal | `ethan-job-apply` |

#### Partner skills

Five optional entry points bring workflows from MyCodeAgent into the existing harness. Invoke them by name using your tool's normal skill controls; they do not replace the default coding or harness workflows.

| Manual skill | When to use it | Example request |
|---|---|---|
| [`skill-partner`](config/skills/skill-partner/SKILL.md), formerly `mycode-skill` in MyCodeAgent | Turn a repeatable workflow into an agent guide with actionable steps, acceptance evidence, and handoffs. It uses `harness-management` for placement and approvals. | “Use `skill-partner` to document how to run this pipeline and interpret its results.” |
| [`optimize-partner`](config/skills/optimize-partner/SKILL.md), formerly `myagent-optimize` in MyCodeAgent | Profile a baseline, fix a measured bottleneck, and compare the final candidate against the baseline. A faster path that skips or approximates work stays opt-in until it clears the quality and performance checks. | “Use `optimize-partner` to speed up this pipeline and verify that its outputs still match.” |
| [`lean-partner`](config/skills/lean-partner/SKILL.md), formerly `mycode-lean` in MyCodeAgent | Deliver the simplest complete solution with lean judgment. The `lite`, `full` and `ultra` levels control how far simplification goes; validation, required behavior and verification are never cut. | “Use `lean-partner` (ultra) to trim this module to the simplest complete version.” |
| [`review-partner`](config/skills/review-partner/SKILL.md), formerly `mycode-review` in MyCodeAgent | Independent review of a plan, change or named artifact with explicit goal verdicts, or a post-validation cleanup audit. It never edits files or posts comments; fixes need a separate request. | “Use `review-partner` to audit this change's cleanup before handoff.” |
| [`readme-partner`](config/skills/readme-partner/SKILL.md), formerly `mycode-readme` in MyCodeAgent | Write or revise a concise workflow README grounded in the repository's code, with one Mermaid overview flowchart and a verified example request. | “Use `readme-partner` to write the README for this pipeline.” |

The existing skills keep their names and invocation rules:

- [`design-partner`](config/skills/design-partner/SKILL.md) makes the first prototype's decision criteria and limits explicit. Its manual and voice behavior are unchanged.
- [`coding-partner`](config/skills/coding-partner/SKILL.md) adds bug reproduction, focused regression checks, and a verdict for each material acceptance criterion. Its Slack and review rules are unchanged.
- [`grill-me`](config/skills/grill-me/SKILL.md) prioritizes the decisions that matter and closes with decisions and remaining risks. It still asks one question per turn; `--docs` still routes to the glossary and ADR workflow.
- [`harness-management` skill authoring](config/skills/harness-management/subskills/skill-authoring/SKILL.md) adds writing goals (general, clear, simple, consolidated) and guidance on writing executable workflows and checking a normal run and a representative failure. It remains the shared authoring guide.

`ponytail` and `/code-review` are unchanged; `review-partner` is the skill-based counterpart for ad-hoc reviews and cleanup audits and does not alter the command. Adding the skills to this snapshot does not install them into an existing agent home; use the normal deployment workflow when you want to install them.

### Subagents and commands

- **Subagents:** `executor` (hands-on implementation), `verifier` (senior-level code review), `qa-specialist` (output-only quality inspection), `report-writer` (LaTeX reports end to end), `file-extractor` (document and web extraction), `conversation-analyzer` (finds behaviors worth guarding with hooks).
- **Commands:** `/project-init`, `/project-recall`, `/project-update` (orchestrate workspace, memory and harness together), `/qa-loop` (plan → delegate → QA-and-fix until passing), `/code-review`, `/revise-claude-md`.

### Hooks

- `workspace-guard.py` — activates only inside a v4 workspace (nearest `.agents/ws.json`). Injects workspace status on session start, records user prompts verbatim, and requires every subagent dispatch to reference a task file created by `ws dispatch`.
- `discipline-reminders.py` — warn-only `PreToolUse` reminders when an edit touches persistent harness files (rules, skills, scheduled-task prompts) outside the managed update flow.

## Getting started

### 1. Prerequisites

Install each tool you use and **run it at least once** so its home directory exists; `deploy` and `sync` skip tools whose directory is missing.

| Tool | Install |
|---|---|
| Claude Code | `curl -fsSL https://claude.ai/install.sh \| bash`, then `claude` to sign in |
| Codex | `npm install -g @openai/codex` (Node 22+), then `codex` |
| Cursor | Download from [cursor.com](https://cursor.com), sign in, open any folder |
| Status line | `npm i -g ccstatusline` and `brew install jq` |

The full first-time checklist — including Cursor plugin setup and optional dependencies — is in [SETUP.md](SETUP.md).

### 2. Deploy

```bash
./agent-config plugins install     # Claude Code marketplace plugins
./agent-config deploy              # or: deploy --no-sync to touch Claude Code only
```

### 3. Day-to-day

```bash
# After changing configuration in any tool
./agent-config pull
git add -A && git commit -m "sync config" && git push

# On another machine
git pull && ./agent-config deploy
```

If the change was made in Cursor, propagate it first with `./agent-config sync --source cursor`.

## Design decisions

- **Personal settings are deep-merged, never overwritten.** `scripts/settings-personal.py` (Claude) and `scripts/codex-personal.py` (Codex) extract only a declared set of portable keys — default model, reasoning effort, permissions, status line — and merge them back on deploy. Machine-local or secret-bearing keys (`auth`, `mcp_servers`, `enabledPlugins`, third-party hooks) are never touched.
- **Secrets stay out of Git.** Local MCP servers are not synced because their `env`/`headers` commonly carry credentials; re-add them per machine with `claude mcp add`. Account-level connectors follow the signed-in account automatically.
- **Disabling a skill means moving it, not nesting it.** Tools treat every subdirectory of `skills/` as a skill, so a `skills/disabled/` folder would itself be loaded as a skill. Disabled skills live in the sibling `skills-disabled/`.
- **Hook plugins are per platform; portable plugins are synced.** Plugins that register hooks are installed separately on each tool. Prompt-only plugins are vendored from Claude Code and synced to Cursor and Codex. See [config/plugins/README.md](config/plugins/README.md).
- **Sync is add-only.** `sync` never deletes files in a target tool, so a partial run cannot remove working configuration.

## Development

```bash
bash -n scripts/*.sh                              # syntax check
python3 -m pytest tests config/hooks/tests        # test suite (Python 3.11+)
./agent-config deploy --dry-run                   # verify paths before a real deploy
```

`SETUP.md` and the plugin README are currently written in Chinese.

## Related

- **global-memory** — companion repository for long-term agent memory, cloned next to this one and managed with `./agent-config memory`.
