# Install, configure, and remove skills

Use this guide to install the skills, change their settings, update the local clone, or remove an installation. For assistant-specific discovery paths and Windows notes, see [harness.md](harness.md).

## Choose settings

Detect the operating system and coding assistant before asking questions. Confirm the assistant with the user. Ask one decision at a time. Explain each choice in plain language and give concrete options.

1. **Assistant and operating system.** Confirm the detected assistant. If it is not listed in [harness.md](harness.md), ask which skills directory it uses.
2. **Install scope.** Choose user-global for all repositories or project-local for one repository. Ask for the target path for a project-local install.
3. **Update method.** Choose a live link to the clone or a static copy. A live link receives updates after `git pull`.
4. **Delegation.** Choose `adaptive`, `single-agent`, or `always-delegate`. Explain the effect on helper agents and token use.
5. **Parallel work.** Choose a count from 1 to 3. The default is 2. This affects `/arena`, `/interrogate`, and other workflows that start helper agents.
6. **Model values.** Inspect the assistant's subagent tool or model list before asking for model names. Use the supported values in [config-and-subagents.md](../skills/develop/references/config-and-subagents.md). Set all effort tiers to `inherit` when the tool has no model selector.
7. **Automatic context guides.** Read the live guide catalog in [context/SKILL.md](../skills/context/SKILL.md). Choose `auto`, `none`, or specific guides from that catalog.

If the assistant cannot start subagents, skip the delegation, parallel-work, and model questions. Set `delegation_policy: single-agent`, `parallel_subagents: 2`, and all three model tiers to `inherit`.

Use a structured question tool when available. It can present three or four separate decisions together. Do not combine unrelated decisions into one question.

## Save settings

Save user-global settings in `~/.agents/develop-config.md`. If that file does not exist, Claude Code can fall back to `~/.claude/rules/develop-config.md`. Use a project-local `.agents/develop-config.md` only for settings that should override the global values.

Use this schema for a full configuration:

```markdown
# develop configuration
# Read by /develop, /context, /create-context-guide, /reflect, and subagent skills.

## Installation
harness: <antigravity | copilot | claude-code | cursor | other>
repo_path: <absolute path to this clone>
install_scope: <user-global | project-local>
install_method: <skills-json | symlink | junction | copy>

## Subagent Delegation & Parallelism
delegation_policy: <adaptive | single-agent | always-delegate>
parallel_subagents: <integer>

## Subagent Models
high_effort_model: <inherit | assistant-accepted value>
medium_effort_model: <inherit | assistant-accepted value>
low_effort_model: <inherit | assistant-accepted value>

## Context Guides
default_contexts: <auto | none | comma-separated slugs>
```

Keep machine-specific paths and personal settings out of shared commits. Add a project-local config to `.gitignore` or `.git/info/exclude` when it contains personal values.

## Register the skills

Register all skill directories under `skills/` using the method supported by the assistant. The paths and Windows-specific rules are listed in [harness.md](harness.md).

- For Antigravity, add an entry for the absolute path to `skills/` in `skills.json`. On Windows, use forward slashes. Merge the entry into the existing `entries` list; do not replace other entries.
- On Windows, use directory junctions for assistants that follow linked directories. Do not use junctions for Antigravity's skills scanner.
- On macOS or Linux, use symbolic links when the assistant supports them.
- Copy skill directories only when links or manifests are not available. Check for existing destinations first. Do not overwrite user-authored skill folders.

For Antigravity, merge this entry into the existing `entries` list in `skills.json`:

```json
{
	"entries": [
		{ "path": "<ABSOLUTE_PATH>/skills" }
	]
}
```

On Windows, use an absolute path with forward slashes. Preserve all other manifest entries.

For Windows junctions, create one junction per skill directory. Stop and inspect any existing destination before continuing:

```powershell
$destination = "<DEST>"
New-Item -ItemType Directory -Force -Path $destination | Out-Null
Get-ChildItem -Directory "<REPO>\skills" | ForEach-Object {
		$link = Join-Path $destination $_.Name
		if (Test-Path -LiteralPath $link) {
				throw "Inspect existing destination before replacing it: $link"
		}
		New-Item -ItemType Junction -Path $link -Target $_.FullName | Out-Null
}
```

For macOS or Linux symbolic links, stop if a destination already exists:

```bash
mkdir -p "$DEST"
for source in "$REPO"/skills/*/; do
		[[ -d "$source" ]] || continue
		name="$(basename "$source")"
		link="$DEST/$name"
		if [[ -e "$link" || -L "$link" ]]; then
				printf 'Inspect existing destination before replacing it: %s\n' "$link" >&2
				exit 1
		fi
		ln -s "${source%/}" "$link"
done
```

Never edit files under `skills/` as part of installation. Keep local settings in `develop-config.md` so `git pull` can update the skill source cleanly.

For user-global Claude Code installs, link or copy `~/.agents/develop-config.md` to `~/.claude/rules/develop-config.md` so Claude Code loads the settings.

## Validate the installation

Run the checks in [validation.md](validation.md). Report the full PASS, WARN, and FAIL results. Start a new chat or reload the IDE so the assistant discovers the installed skills.

Point the user to the [system overview](overview.md), [command reference](quick-reference.md), and [printable handout](handouts/agent-skills-handout.pdf). Also mention that in any project repository where they want automated end-to-end proof, they can run `/create-verification-skill` once and keep it current with `/maintain-verification-skill`.

## Update or change settings

Run `git pull` in the clone to update the skills. Re-run the checks in [validation.md](validation.md).

Edit `~/.agents/develop-config.md` to change models or delegation. Run `/context configure` to change automatic context guides. Re-run Suite 2 after changing settings. Re-run Suite 3, Check 5 after changing model values.

## Remove an installation

Read `develop-config.md` to confirm the repository path, install scope, and install method before removing anything.

1. For `skills-json`, remove only the entry that points to this clone's `skills/` directory. Keep all other entries.
2. For symlinks or junctions, remove only links that point into this clone. Do not delete non-link directories or unrelated skills.
3. For copied skill folders, ask whether the user has local edits before deleting them.
4. Remove the Claude Code rule link or copy if this installation created it. Remove custom agent wrappers only if this installation created them.
5. Remove the relevant `develop-config.md` file after checking that no other installation uses it.
6. Start a new chat or reload the IDE so the assistant drops the removed skills.