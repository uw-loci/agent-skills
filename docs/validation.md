# Installation and integration validation suite

Run this checklist after installing skills with [installing.md](installing.md), after updating the repository (`git pull`), or after editing `develop-config.md`.

All checks below are **read-only** against the repository and target codebase. Do not edit skills or application code while running validation; report concrete evidence and remediation steps for any failure.

---

## Expected inventory (source of truth)

- **21 skills under `skills/`:**
  `architect`, `arena`, `audit-comments`, `blast-radius`, `context`, `correct`, `create-context-guide`, `create-verification-skill`, `develop`, `diagram`, `how`, `in-your-own-words`, `interrogate`, `maintain-verification-skill`, `reflect`, `sharpen`, `tdd`, `teach`, `technical-writing`, `unslop`, `why`
- **7 playbooks under `skills/develop/playbooks/`:**
  `bug-fix.md`, `feature.md`, `investigation.md`, `multi-phase-plan.md`, `opening-a-pr.md`, `prototype.md`, `refactoring.md`
- **15 principles under `skills/develop/references/principles/`:**
  `accessible-by-design.md`, `boundary-discipline.md`, `fix-root-causes.md`, `foundational-thinking.md`, `guard-the-context-window.md`, `laziness-protocol.md`, `minimize-reader-load.md`, `model-the-domain.md`, `prove-it-works.md`, `redesign-from-first-principles.md`, `reproducible-immutable-artifacts.md`, `separate-before-serializing-shared-state.md`, `sequence-verifiable-units.md`, `test-behavior-not-implementation.md`, `verify-against-ground-truth.md`
- **8 context guides under `skills/context/references/`:**
  `ecosystems/fiji-ecosystem.md`, `ecosystems/fiji-ecosystem/scijava.md`, `ecosystems/fiji-ecosystem/imagej.md`, `ecosystems/fiji-ecosystem/fiji.md`, `ecosystems/qupath.md`, `ecosystems/tme-quant.md`, `languages/java.md`, `languages/python.md`
- **Supporting files:**
  `skills/develop/worker.md`, `skills/develop/references/config-and-subagents.md`, `skills/audit-comments/references/comment-auditor.md`, `skills/create-verification-skill/references/feature-map-example/` (3 files: `README.md`, `create-note.md`, `search.md`), `AGENTS.md`, `CLAUDE.md`, `README.md`, `docs/installing.md`, `docs/editing-skills.md`, `docs/maintaining-handout.md`, `docs/harness.md`, `docs/overview.md`, `docs/quick-reference.md`, `docs/assets/architecture-overview.svg`, `docs/handouts/agent-skills-handout.pdf`, `docs/validation.md`, `scripts/build-handouts.py`, `scripts/handout-template.html`, `.github/workflows/ci.yml`

---

## Suite 1: Repository integrity checks

Run the single cross-platform repository validator against the local `uw-loci/agent-skills` clone (`<REPO>`):

```bash
uv run --no-project python "<REPO>/scripts/build-handouts.py" --check
```

Use `python3 "<REPO>/scripts/build-handouts.py" --check` (or `python`) when Python is available directly on `PATH`. This is the same check run by CI (`.github/workflows/ci.yml`). It verifies:

1. **Required supporting files:** All required root, `docs/`, `scripts/`, CI, and skill support files exist and are non-empty.
2. **Skill frontmatter and command parity:** Every directory under `skills/` has a non-empty `SKILL.md` starting with valid YAML frontmatter delimited by `---` lines whose `name:` matches the directory name and has a non-empty `description:`, and `docs/quick-reference.md` lists the exact live skill set with zero duplicates.
3. **Playbook, principle, and context-guide registration:** Every file under `skills/develop/playbooks/*.md`, `skills/develop/references/principles/*.md`, and `skills/context/references/**/*.md` is non-empty and matches its index in `skills/develop/SKILL.md` or `skills/context/SKILL.md`.
4. **No stale upstream or retired references:** Zero hits across `skills/`, `AGENTS.md`, `CLAUDE.md`, `README.md`, and operational docs for retired names (`poteto-mode`, `poteto-agent`, `comment-sicko`, `pstack-models`, `cursor-team-kit`, `/deslop`, `no-comments`, `control-ui`, `control-cli`, `principle-`, `.cursor/plugins`, `claude-opus-5-5`, `claude-fable-5-2`).
5. **Developer aides parity, links, and PDF freshness:** `docs/assets/architecture-overview.svg` is valid XML, its slash commands match the Page 1 sections before `## Other commands` in `docs/quick-reference.md`, all relative Markdown links across docs and skills resolve, and `docs/handouts/agent-skills-handout.pdf` has 2 pages matching the current source fingerprint.

---

## Suite 2: Installation, link, and config checks

Run these checks for every coding assistant configured in `develop-config.md`:

1. **Config file exists and parses cleanly:**
   - Resolve `develop-config.md` using the base + overlay rules in [`skills/develop/references/config-and-subagents.md`](../skills/develop/references/config-and-subagents.md):
     1. User-global base: `~/.agents/develop-config.md` (with fallback to `~/.claude/rules/develop-config.md` only if `~/.agents/develop-config.md` is absent; when `install_scope` is `user-global` and Claude Code is configured, verify `~/.claude/rules/develop-config.md` exists and matches `~/.agents/develop-config.md`).
     2. Optional project-local overlay: `<target-repo>/.agents/develop-config.md` (if present, overlays keys on top of the user-global base; warn if tracked in git while holding machine-local `repo_path` or personal model preferences).
   - Verify resolved keys hold valid values:
     - `harness`: one of `antigravity`, `copilot`, `claude-code`, `cursor`, or `other` (or a comma-separated list of those values when multiple assistants share `~/.agents/develop-config.md`).
     - `repo_path`: exists on disk and contains `skills/develop/SKILL.md`.
     - `install_scope`: `user-global` or `project-local`.
     - `install_method`: `skills-json`, `symlink`, `junction`, or `copy`.
     - `delegation_policy`: `adaptive`, `single-agent`, or `always-delegate`.
     - `parallel_subagents`: integer >= `1`. *(If missing and legacy `interrogate_reviewers` or `arena_candidates` is present, verify those are integers >= `1` / >= `2` and mark **WARN** with a note to migrate to `parallel_subagents`.)*
     - `high_effort_model`, `medium_effort_model`, `low_effort_model`: each present and non-empty (`inherit` or a non-empty assistant-accepted model value; `high_effort_model` may also be a comma-separated list). *(If missing and legacy keys `code_delegate_model`, `review_model`, `research_model`, `interrogate_models`, `arena_models`, or `arena_judge_model` are present, or if `inherit-parent` or `auto` is used as a model value, mark **WARN** that legacy keys remain supported via fallback and suggest migrating to the current schema in [docs/installing.md](installing.md).)*
     - Optional `arena_cross_judge`: if present, must be `true` or `false`.
     - `default_contexts`: `auto`, `none`, or comma-separated slugs that exist in `skills/context/SKILL.md`.
2. **All 21 skills present and resolvable at the installed destination:**
   - **If `install_method` is `skills-json` (Antigravity):**
     - Verify `~/.gemini/config/skills.json` (user-global) or `<target>/.agents/skills.json` (project-local) parses as valid JSON and has an entry in `entries` whose `path` resolves to `<repo_path>/skills`.
     - On Windows, verify `path` uses an explicit forward-slash absolute path (not `~/`), and verify no ignored NTFS junctions were left behind under `~/.gemini/config/skills/` (or `<target>/.agents/skills/`).
     - Confirm all 21 skill directories, `<path>/develop/worker.md`, `<path>/develop/references/config-and-subagents.md`, `<path>/audit-comments/references/comment-auditor.md`, all 7 playbooks, all 15 principles, and all 8 context guides under `<path>/context/references/` exist and are readable at the registered `path`.
   - **If `install_method` is `symlink`, `junction`, or `copy`:**
     - For the configured assistant's destination skills directory (for example `~/.copilot/skills/`, `~/.agents/skills/`, `~/.claude/skills/`, `~/.cursor/skills/`, `~/.gemini/config/skills/` for static copies, or the project-local equivalent):
       - Confirm all 21 skill directories exist and `<dest>/<skill>/SKILL.md` is readable.
       - Confirm `<dest>/develop/worker.md`, `<dest>/develop/references/config-and-subagents.md`, `<dest>/audit-comments/references/comment-auditor.md`, all 7 playbooks, all 15 principles, and all 8 context guides under `<dest>/context/references/` are readable through the installed link.
       - If `install_method` is `symlink` or `junction`, verify every skill entry is actually a link pointing inside `repo_path` (not a broken link or stale orphaned directory).
3. **Claude Code rule link and optional custom agent wrappers (when configured):**
   - **Claude Code (user-global):** Verify `~/.claude/rules/develop-config.md` resolves cleanly and matches `~/.agents/develop-config.md`.
   - **Optional custom agent wrappers (any assistant):** Separate custom agent files are not shipped by this kit. Skip agent-file checks unless the user created optional local wrappers per Section 3 of [docs/harness.md](harness.md).
4. **Skills remain immutable:** Run `git -C "<repo_path>" status --short skills/` and confirm installation did not modify any tracked skill files.

---

## Suite 3: Live integration and smoke tests

Run these behavioral smoke checks inside the installed coding assistant (open a **new chat session** first if skills were just linked so the catalog reloads):

1. **Catalog discovery check:**
   - Confirm the assistant lists `develop`, `context`, and the 19 sibling skills in its active skill catalog or `/` menu. *(Note: 20 of the 21 skills set `disable-model-invocation: true`, so in assistants like Antigravity only `context` appears in the model's auto-discovery `<skills>` list while all 21 are exposed as manual `/` slash commands.)*
   - *Pass criterion:* All 21 skill names are discoverable without naming errors.
2. **Config resolution check:**
   - Read the active `develop-config.md` files following the base + overlay chain and print the resolved values for `harness`, `delegation_policy`, `parallel_subagents`, `high_effort_model`, `medium_effort_model`, `low_effort_model`, and `default_contexts` (plus `arena_cross_judge` or any active legacy fallback keys).
   - *Pass criterion:* Resolved values match what the user chose during installation.
3. **Router, playbook, and principle smoke test (read-only):**
   - Trace the `/develop` skill on a synthetic read-only question (*"How does configuration resolution work in this kit? Read-only check."*):
     - Read `<installed>/develop/SKILL.md` and `<installed>/develop/references/config-and-subagents.md`
     - Confirm it matches `playbooks/investigation.md` and read that file
     - Read one principle file (`references/principles/prove-it-works.md`) and cite one concrete rule from it
   - *Pass criterion:* All four files resolve cleanly through the installed path and the agent makes zero file edits.
4. **Cross-skill wiring check:**
   - Verify sibling references resolve from the installed skills directory (all 16 chains):
     - `develop` to `context`, `references/config-and-subagents.md`, `architect`, `arena`, `audit-comments`, `interrogate`, `blast-radius`, `unslop`, `technical-writing`, `diagram`, `create-verification-skill`, `correct`, `reflect`, `tdd`, `how`, `why`
     - `context` to all 8 reference guides (`ecosystems/fiji-ecosystem.md`, `ecosystems/fiji-ecosystem/scijava.md`, `ecosystems/fiji-ecosystem/imagej.md`, `ecosystems/fiji-ecosystem/fiji.md`, `ecosystems/tme-quant.md`, `ecosystems/qupath.md`, `languages/java.md`, `languages/python.md`), `create-context-guide`, and `develop/references/config-and-subagents.md`
     - `create-context-guide` to `context`, `unslop`, and `develop/references/config-and-subagents.md`
     - `architect` to `arena` and `develop/references/config-and-subagents.md`
     - `arena` to `develop/references/config-and-subagents.md` and `develop/references/principles/`
     - `audit-comments` to `references/comment-auditor.md`, `develop/references/config-and-subagents.md`, `why`, `architect`, and `develop/references/principles/`
     - `blast-radius` to `arena`, `how`, `why`, `unslop`, and `develop/references/config-and-subagents.md`
     - `interrogate` to `in-your-own-words`, `develop/references/config-and-subagents.md`, and `develop/references/principles/`
     - `tdd` to `develop/references/principles/test-behavior-not-implementation.md` and `develop/references/principles/verify-against-ground-truth.md`
     - `how` to `develop/references/config-and-subagents.md`
     - `teach` to `how`, `why`, `diagram`, `unslop`, and `develop/references/config-and-subagents.md`
     - `technical-writing` to `unslop` and `develop/references/principles/sequence-verifiable-units.md`
     - `diagram` to `unslop`, `reflect`, `arena`, `develop/references/principles/minimize-reader-load.md`, and `develop/references/principles/prove-it-works.md`
     - `create-verification-skill` to `maintain-verification-skill` and `references/feature-map-example/`
     - `maintain-verification-skill` to `create-verification-skill` and `develop/references/config-and-subagents.md`
     - `reflect` to `correct` and `develop/references/config-and-subagents.md`
   - *Pass criterion:* Every referenced sibling `SKILL.md` and local reference file exists and is readable at the installed path.
5. **Subagent and configured-model verification:**
   - Collect every distinct model value configured across `high_effort_model`, `medium_effort_model`, and `low_effort_model` (splitting comma-separated lists and including any active legacy per-skill model keys). Treat `inherit-parent` and `auto` as `inherit`.
   - **If your coding assistant has no subagent tool:** Mark **SKIP** when all models are `inherit`, or **WARN** when non-`inherit` models are configured because model overrides cannot run without subagents.
   - **If one or more non-`inherit` model values are configured (run even when `delegation_policy` is `single-agent`, because explicit multi-agent skills still spawn subagents with these models):**
     - For **each distinct non-`inherit` model value**, spawn one lightweight read-only subagent using that configured model value (splitting `<model> <effort>` into separate `model` and `effort` parameters when supported by your assistant's subagent tool; see [`skills/develop/references/config-and-subagents.md`](../skills/develop/references/config-and-subagents.md)), with first line `Read <installed>/develop/worker.md before anything else.`, asking it to return the exact text of the second bullet in `worker.md`. Distinct models may be tested concurrently.
     - Record each tested model value and its outcome (`PASS` or `FAIL`) in the validation report.
     - *Pass criterion:* Every distinct configured model spawns without a model-rejection or unsupported-model error, reads `worker.md`, and returns the accurate second bullet text.
     - *Failure remediation:* If any configured model fails or is rejected, mark **FAIL**, name the offending config keys and rejected values, list the valid model values accepted by this assistant's subagent tool (see [`skills/develop/references/config-and-subagents.md`](../skills/develop/references/config-and-subagents.md)), and guide the user to update `develop-config.md` and re-run Suite 3 Check 5 until every configured model passes.
   - **If all configured models are `inherit`:**
     - If `delegation_policy` is `single-agent`, mark **SKIP** (or run one `inherit` check if the user plans to invoke multi-agent skills).
     - Otherwise, spawn one lightweight read-only subagent omitting the model override (`inherit`), with first line `Read <installed>/develop/worker.md before anything else.`, asking it to return the exact text of the second bullet in `worker.md`.
     - *Pass criterion:* Subagent spawns cleanly, reads `worker.md`, and returns the accurate line.

6. **Context auto-load routing matrix (read-only):** Run each row in a new chat with the repo as the workspace. Language guides match tracked files: `java` when a tracked `pom.xml` references `pom-scijava` (or when loaded as a companion of a matched ecosystem row), and `python` when a tracked `pyproject.toml` exists anywhere in the repo.
   - *Explicit check:* Run `/context` with no arguments. The report must list exactly the guides in the Expected column.
   - *Implicit check:* Ask an ordinary question, such as "what build system does this repo use?", then check the tool calls for reads under `skills/context/references/ecosystems/`. A miss here is weaker evidence than a miss on the explicit check, because it depends on the assistant choosing to invoke the skill.
   - *Config variants (run in `uw-loci/agent-skills`):* With `default_contexts: none`, `/context` must load nothing, and `/context imagej` must still load that tier. With `default_contexts: fiji-ecosystem, java`, exactly those guides must load, and the legacy alias `fiji-imagej, java` must load the same two. Restore `default_contexts: auto` afterwards.
   - *Pass criterion:* Every row matches its Expected column. The `uw-loci/agent-skills` control can match on topic triggers in docs, so a hit there is recorded rather than failed.

   | Repo (local checkout) | Expected guides | What it tests |
   |---|---|---|
   | `scijava/scijava-common` | `fiji-ecosystem`, `scijava`, `java` | scijava trigger; a nested `src/it/` pom still yields only `java`; no imagej or fiji tier |
   | `imagej/imagej-common` | `fiji-ecosystem`, `imagej`, `scijava`, `java` | whether the imagej tier auto-loads its scijava companion |
   | `fiji/fiji` | `fiji-ecosystem`, `fiji`, `imagej`, `scijava`, `java` | full chain |
   | `scifio/scifio` | `fiji-ecosystem`, `imagej`, `scijava`, `java` | scifio maps to the imagej tier |
   | `imglib/imglib2` | `fiji-ecosystem`, `java` | leaf with no tier |
   | `apposed/jaunch` | `fiji-ecosystem` | leaf with no `pom.xml` or `pyproject.toml` |
   | `uw-loci/tme-quant` | `tme-quant`, `python` | language by `pyproject.toml`, no `java` |
   | `uw-loci/agent-skills` | none | negative control |
   | Any non-SciJava Maven repo *(optional)* | none | `pom.xml` without `pom-scijava` does not trigger `java` |

---

## Report format

Present results in a concise table before declaring installation or validation complete:

| Suite | Check | Status | Evidence / Notes |
|---|---|---|---|
| 1. Repo | Repository integrity, registration, links, SVG, and PDF | PASS / FAIL | `scripts/build-handouts.py --check` (`skills=21/21`, `playbooks=7`, `principles=15`, `contexts=8`, `support=ok`, `svg=valid`, `links=ok`, `stale=0`, `pdf=2 pages`) |
| 2. Install | `develop-config.md` valid and resolved | PASS / WARN / FAIL | path, `harness`, policy, `parallel_subagents`, effort-tier models, contexts |
| 2. Install | 21 skill links intact and immutable | PASS / FAIL | destination path, link count, clean `git status` |
| 2. Install | Claude Code rule link (if applicable) | PASS / WARN / SKIP | Example: Claude rules symlink verified |
| 3. Live | Assistant catalog discovery | PASS / WARN | note if a fresh chat or reload is needed |
| 3. Live | Router, playbook, config, and principle dry run | PASS / FAIL | files read through installed path |
| 3. Live | Cross-skill and context guide wiring | PASS / FAIL | all 16 dependency chains verified |
| 3. Live | Subagent and configured-model verification | PASS / WARN / FAIL / SKIP | every distinct configured model tested and confirmed output |
| 3. Live | Context auto-load routing matrix | PASS / WARN / FAIL | every row matches its Expected column |

## Common failures and fixes

- **Catalog does not show newly linked skills:** Start a new chat session or reload the IDE window; coding assistants typically scan skill directories at session start.
- **Antigravity on Windows does not show skills in `/` menu:** Antigravity's Windows directory walker skips NTFS directory junctions under `~/.gemini/config/skills/`, and does not expand `~/` in `skills.json`. Remove any junctions under `~/.gemini/config/skills/` and register `"path": "C:/.../skills"` (explicit forward-slash absolute path) in `~/.gemini/config/skills.json` (or `<target>/.agents/skills.json`), with `install_method: skills-json` in `develop-config.md`.
- **Windows `SymbolicLink` permission denied (non-Antigravity assistants):** Switch `install_method` to `junction` and link directories with `New-Item -ItemType Junction` (or `mklink /J`), which requires no elevation.
- **Configured model rejected or deprecated by subagent tool:** Check which values your assistant's subagent tool accepts in [`skills/develop/references/config-and-subagents.md`](../skills/develop/references/config-and-subagents.md) (for example, Antigravity's `invoke_subagent` accepts only `inherit`, `pro`, `flash`, and `flash_lite`, not individual model names). Update the offending key in `develop-config.md` to a supported value or `inherit`, then re-run Suite 3 Check 5.
- **Broken links or paths after moving the local clone:** Update `repo_path` in `develop-config.md` and update `skills.json` (if `install_method: skills-json`) or re-run "Register the skills" in [docs/installing.md](installing.md).
