# Edit skills

Use this guide when you intentionally change the skill sources in this repository. For installation, see [installing.md](installing.md). Installation must not modify the tracked files under `skills/`.

## Keep each source clear

- Each command's instructions live in `skills/<name>/SKILL.md`. Its YAML frontmatter defines its name, description, and whether the assistant can invoke it automatically.
- `/develop` uses the playbooks in `skills/develop/playbooks/` and the principles in `skills/develop/references/principles/`. Read the relevant files before changing the workflow.
- `/context` uses the guide catalog in `skills/context/SKILL.md` and the files under `skills/context/references/`. Update the catalog when you add or rename a guide.
- `docs/quick-reference.md` is the command list. Keep each command there once. Place Page 1 commands before `## Other commands` (matching `docs/assets/architecture-overview.svg`) and Page 2 commands under `## Other commands`. Do not copy the full list into `README.md`.

## Make and verify a change

Read the affected skill and its linked references first. When adding a command, give its folder and YAML `name` the same value and add a non-empty `description`. Update `docs/quick-reference.md` and the expected inventory in `docs/validation.md` when the command count or names change, and register any new playbook, principle, or context guide in `skills/develop/SKILL.md` or `skills/context/SKILL.md`.

Use `/create-context-guide` when adding a repository map or language guide. Use `/technical-writing` and `/unslop` when changing user-facing prose.

Run Suite 1 in [validation.md](validation.md) before shipping skill changes. If a change affects skill frontmatter, the command catalog, or which handout page displays a command, update `docs/assets/architecture-overview.svg` and `docs/quick-reference.md` together, then rebuild and check the printable PDF using [maintaining-handout.md](maintaining-handout.md).