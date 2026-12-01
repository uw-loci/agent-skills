# Maintain the printable handout

Use this guide when you change or rebuild `docs/handouts/agent-skills-handout.pdf`.

## Edit the source

The PDF is generated. Do not edit it by hand. Its inputs are:

- Skill names and invocation modes from `skills/*/SKILL.md` frontmatter.
- Command descriptions and groups in [quick-reference.md](quick-reference.md).
- The overview diagram in [assets/architecture-overview.svg](assets/architecture-overview.svg).
- The print layout in [the HTML template](../scripts/handout-template.html).
- The version in `plugin.json`.

## Build and check

Build the PDF after changing any input:

```bash
uv run --no-project python scripts/build-handouts.py
```

Use `python scripts/build-handouts.py` when Python is available directly. Check that the generated PDF matches its sources:

```bash
uv run --no-project python scripts/build-handouts.py --check
```

The check verifies command parity, SVG structure, document links, stale references, the PDF page count, and the source fingerprint. Run Suite 1 in [validation.md](validation.md) before shipping repository changes.

CI runs the check on pushes and pull requests. It rebuilds the PDF on `main` or when manually dispatched.