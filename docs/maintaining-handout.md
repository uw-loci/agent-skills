# Maintain the printable handout

Use this guide when you change or rebuild `docs/handouts/agent-skills-handout.pdf`.

## Edit the source

The PDF is generated. Do not edit it by hand. Its inputs are:

- Skill names and invocation modes from `skills/*/SKILL.md` frontmatter.
- Page 1 overview diagram in [assets/architecture-overview.svg](assets/architecture-overview.svg), embedded directly on Page 1.
- Command descriptions and groups in [quick-reference.md](quick-reference.md). Sections before `## Other commands` list the Page 1 commands shown in the SVG. Tables under `## Other commands` render on Page 2.
- The print layout in [the HTML template](../scripts/handout-template.html).

Keep Page 1 and Page 2 disjoint. When you move a command between Page 1 and Page 2, update both [assets/architecture-overview.svg](assets/architecture-overview.svg) and [quick-reference.md](quick-reference.md).

## Build and check

Build the PDF after changing any input:

```bash
uv run --no-project python scripts/build-handouts.py
```

Use `python scripts/build-handouts.py` when Python is available directly. Check that the generated PDF matches its sources:

```bash
uv run --no-project python scripts/build-handouts.py --check
```

The check runs all Suite 1 repository integrity checks from [validation.md](validation.md): skill frontmatter and command parity, playbook/principle/context-guide registration, required support files, exact parity between Page 1 SVG commands and the sections before `## Other commands` in [quick-reference.md](quick-reference.md), SVG structure, document links, stale references, PDF page count, and the source fingerprint.

CI runs the check on pushes and pull requests. It rebuilds the PDF on `main` or when manually dispatched.