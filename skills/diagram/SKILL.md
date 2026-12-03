---
name: diagram
description: "Create or review readable technical diagrams, architecture overviews, annotated schematics, and reference sheets with clear flow, restraint, and colorblind-safe encoding (draft). Pass the topic, source files, or existing visual after /diagram."
disable-model-invocation: true
---

# Diagram

Make a visual a tired reader can scan in ten seconds.

If the user invokes `/diagram` without naming a topic, source files, or an existing visual, ask what question the figure should answer, who will read it, and where it will appear (Markdown docs, paper figure, slide, or printed handout).

Skip the figure when two plain sentences answer the question faster.

## Pick the format first

- **Mermaid.** Default for flows, dependencies, state machines, and repository maps in Markdown. Automatic layout prevents overlapping arrows and keeps the diagram editable as plain text.
- **SVG or HTML.** Use for spatial architecture, layered stacks, annotated schematics, and printable handouts where exact alignment, grouping, typography, or vector export for papers matters.
- **Raster image generation.** Use only when an image tool is available for physical setups, conceptual illustrations, or whiteboard sketches that need few words. Keep generated text to short labels. Fall back to SVG, Mermaid, or ASCII when no image tool is available.

## Structure flow and density

- **One question per figure.** If a figure tries to explain two distinct concerns, such as runtime data flow and release packaging, split it into separate figures or an incremental sequence.
- **One reading path.** Flow left to right or top to bottom. Align peer items along shared axes and minimize crossing arrows.
- **Short labels, not paragraphs.** Put concise noun phrases in boxes and two-to-four-word verbs on arrows. Move explanations into surrounding text or a short caption.
- **At most three visual tiers.** Separate title, group or node label, and brief annotation by clear size or weight steps.
- **Keep open whitespace.** Leave room around groups and between boxes so structure reads at a glance.
- **Design for final viewing size.** Paper columns, slides, and printed handouts shrink text quickly. Size fonts and spacing for the final print or viewport width rather than zoomed-in editor scale.

## Use color and encoding with restraint

- **Do not color decoratively.** If uniform boxes already read clearly, leave them uniform. Add color only to encode a real boundary such as runtime layer, ownership, or status.
- **Limit the palette.** Use two or three semantic accents plus neutrals.
- **Never rely on color alone.** Pair color with position, grouping, shape, line style, or text so colorblind readers and grayscale printouts lose zero meaning. Prefer colorblind-safe palettes such as Okabe-Ito or Tol, and avoid red versus green as the sole cue.
- **Keep high text contrast.** Place dark text on light neutral fills or white text on deep saturated fills. Avoid thin colored text on pastel fills.

## Render and inspect the real output

Follow [Prove It Works](../develop/references/principles/prove-it-works.md). Writing raw SVG, HTML, or markup without checking the rendered output is not proof.

- For SVG, HTML, or PDF outputs, render to an image or open the rendered artifact and inspect it for text clipping, box overflow, colliding labels, uneven spacing, and tiny text. Fix visual defects before finishing.
- For Mermaid or ASCII figures without a local renderer, check node counts, label lengths, and arrow crossings carefully so the layout stays compact.

## Text hygiene and draft feedback

- Read and apply [unslop](../unslop/SKILL.md) to titles, node labels, and captions so wording stays concrete and plain.
- This skill is a draft. If the user had to steer layout, density, or format choices repeatedly during the session, suggest running [reflect](../reflect/SKILL.md) after finishing the visual so durable lessons feed back into this skill.
