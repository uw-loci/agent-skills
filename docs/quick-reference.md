# Quick reference

All 21 `/` commands exposed after installing `uw-loci/agent-skills`. For an overview, see [How uw-loci/agent-skills works](overview.md). For the printable version, open [agent-skills-handout.pdf](handouts/agent-skills-handout.pdf).

Install the skills by opening this repository in your coding assistant and saying, "Read AGENTS.md and install these skills." Start a new chat when the setup is done. Most tasks start with `/develop`.

Each command's menu description says what it needs. Run a command alone if you are unsure.

## Start here

| Command | Use when |
|---|---|
| `/develop` | Plan or carry out a bug fix, feature, refactor, investigation, prototype, or PR |
| `/context` | Load matching repo maps and language guides automatically, or change them with `/context configure` |

## Define trust (optional, recommended)

Run these inside a target project repository so `/develop` can launch, drive, and verify your real software.

| Command | Use when |
|---|---|
| `/create-verification-skill` | Create and prove a repo-specific `verify-<app>` skill once per repository |
| `/maintain-verification-skill` | Audit and update a repo's `verify-<app>` skill and feature map when the code changes |

## Other commands

### Understand the code

| Command | Use when |
|---|---|
| `/how` | Trace how a subsystem works or where code belongs |
| `/why` | Find why the code took its current shape |
| `/teach` | Get a step-by-step explanation of a concept or code path |

### Shape the task

| Command | Use when |
|---|---|
| `/in-your-own-words` | Check that the agent understood your goal before it edits |
| `/sharpen` | Make a rough request clear and testable |
| `/architect` | Compare designs for shared code boundaries |

### Build and check

| Command | Use when |
|---|---|
| `/tdd` | Write a failing test, then fix the behavior |
| `/arena` | Compare independent solutions to a hard task |
| `/blast-radius` | Check what else a change could break |
| `/interrogate` | Review a diff and keep findings backed by run evidence |
| `/audit-comments` | Find stale comments and risky lint or type suppressions |

### Write and edit

| Command | Use when |
|---|---|
| `/technical-writing` | Write or edit docs, RFCs, PR descriptions, or commit messages |
| `/unslop` | Remove filler and vague wording from prose |
| `/diagram` | Create or review readable diagrams, schematics, and visual overviews (draft) |

### Create and update skills and guides

| Command | Use when |
|---|---|
| `/create-context-guide` | Add a repo map or language guide for your team |
| `/correct` | Add a lasting check for a repeat agent mistake |
| `/reflect` | Review this chat session for lessons and suggest skill edits |

## Settings (`develop-config.md`)

Edit `~/.agents/develop-config.md` (global base) or `<repo>/.agents/develop-config.md` (optional per-repo overlay). Changes take effect without touching `skills/`.

| Key | Default and options |
|---|---|
| `delegation_policy` | `adaptive` (default), `single-agent` (no helper subagents), or `always-delegate` |
| `parallel_subagents` | `2` (default; `1` to `3` fan-out for `/interrogate`, `/arena`, `/maintain-verification-skill`) |
| `high`, `medium`, `low_effort_model` | `inherit` (default; reuses active chat model) or assistant-accepted model values |
| `default_contexts` | `auto` (default), `none`, or pinned slugs (change interactively with `/context configure`) |

For supported model values per coding assistant and fallback rules, see [config-and-subagents.md](../skills/develop/references/config-and-subagents.md).
