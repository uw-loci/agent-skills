---
name: diagram
description: "Create or review readable technical diagrams, architecture overviews, annotated schematics, and reference sheets with clear flow, restraint, and colorblind-safe encoding (draft). Pass the topic, source files, or existing visual after /diagram."
disable-model-invocation: true
---

# Diagram

Make a visual a tired reader can scan in ten seconds.

Skip the figure when two plain sentences answer the question faster.

## Frame the visual first

Before choosing a layout or drawing boxes, establish four things whether or not the user supplied a starting visual. Infer obvious answers from context, and ask briefly when an answer is ambiguous or the user invoked `/diagram` bare.

- **Audience.** Identify who reads the figure first and what technical terms will intimidate or slow them down. Non-technical domain users need plain concepts and familiar names. Developers can inspect class names, protocols, and transports in a separate technical figure.
- **Central visual message.** Name the one takeaway the reader should grasp immediately. Let that message anchor the layout through size, central placement, or gentle framing while supporting elements stay visually quiet.
- **Scope boundary.** Decide what belongs in this figure and what belongs in surrounding prose or a follow-up diagram. Leave planned roadmap notes, edge cases, and implementation trivia off an overview even when they are accurate. For a focused zoom-in, drop surrounding overview boxes and connectors instead of repeating the full context.
- **Theme and setting.** Match the viewing medium, such as slide projection distance and deck palette, Markdown light and dark themes, or print column width and grayscale legibility.

## Pick the format first

- **Mermaid.** Default for flows, dependencies, state machines, and repository maps in Markdown. Automatic layout prevents overlapping arrows and keeps the diagram editable as plain text.
- **SVG or HTML.** Use for spatial architecture, layered stacks, annotated schematics, and printable handouts where exact alignment, grouping, typography, or vector export for papers matters.
  - Keep repository SVGs self-contained with inline styles, system fonts, inline icons, and an explicit light background card so Markdown proxies and dark themes render them cleanly.
  - Keep one editable SVG source in version control, and export high-DPI raster PNGs outside git when a slide tool rejects SVG imports.
  - Prefer plain product names and neutral icons over third-party commercial logos inside permissively licensed repositories. Reserve unaltered official brand marks for standalone slide decks when needed.
- **Raster image generation.** Use only when an image tool is available for physical setups, conceptual illustrations, or whiteboard sketches that need few words. Keep generated text to short labels. Fall back to SVG, Mermaid, or ASCII when no image tool is available.

## Structure flow and density

- **One question per figure.** If a figure tries to explain two distinct concerns, such as a user overview and release packaging, split it into separate figures or an incremental sequence.
- **One reading path.** Flow left to right or top to bottom. Align peer items along shared axes, match spacing across peer columns, and minimize crossing arrows.
- **Keep labels sparse at every zoom level.** Use concise noun phrases on overviews, and label an arrow only when its direction or meaning is not obvious. Even in a zoom-in, leave self-explanatory names bare, cap secondary nodes at one short line, and keep internal implementation details and multi-sentence explanations in surrounding prose.
- **At most three visual tiers.** Separate title, group or node label, and brief annotation by clear size or weight steps.
- **Keep open whitespace.** Put breathing room around groups, between boxes, and around connectors rather than leaving dead empty strips inside over-wide cards. Fit container widths to their copy or tighten the canvas width instead of stretching tiles to fill the frame.
- **Design for final viewing size.** Paper columns, slides, and printed handouts shrink text quickly. Size fonts and spacing for the final print or viewport width rather than zoomed-in editor scale.
- **Subtract before finishing.** Follow [Minimize Reader Load](../develop/references/principles/minimize-reader-load.md). Test every border, wrapper container, subtitle, badge, arrow label, and legend item. If removing it leaves the central message intact, cut it. Favor alignment, whitespace, and subtle inset grouping over extra walls or explanatory prose, and terminate connectors cleanly without slicing awkwardly across unrelated borders.

## Use color and encoding with restraint

- **Do not color decoratively.** If uniform boxes already read clearly, leave them uniform. Add color only to encode a real boundary such as runtime layer, ownership, or status.
- **Limit the palette.** Use two or three semantic accents plus neutrals.
- **Never rely on color alone.** Pair color with position, grouping, shape, line style, or text so colorblind readers and grayscale printouts lose zero meaning. Prefer colorblind-safe palettes such as Okabe-Ito or Tol, and avoid red versus green as the sole cue.
- **Keep high text contrast.** Place dark text on light neutral fills or white text on deep saturated fills. Avoid thin colored text on pastel fills.

## Render, compare, and inspect the real output

Follow [Prove It Works](../develop/references/principles/prove-it-works.md). Writing raw SVG, HTML, or markup without checking the rendered output is not proof.

- For SVG, HTML, or PDF outputs, render to an image or open the rendered artifact and inspect it for text clipping, box overflow, colliding labels, uneven spacing, and tiny text. Fix visual defects before finishing.
- When spatial balance, connector routing, or grouping style has competing visual options, render quick side-by-side variants, or run [arena](../arena/SKILL.md) for larger layout forks, and judge the rendered images instead of debating coordinates in prose.
- For Mermaid or ASCII figures without a local renderer, check node counts, label lengths, and arrow crossings carefully so the layout stays compact.

## Text hygiene and draft feedback

- Read and apply [unslop](../unslop/SKILL.md) to titles, node labels, and captions so wording stays concrete and plain.
- **State each fact once.** Do not echo group headings in the main title, and do not repeat the same qualifier, address, or anchor word across sibling nodes, annotations, and edges. Give each element a distinct role and cut redundant secondary connectors when the primary link already implies them.
- **Ground claims in the real system.** Verify every capability, safeguard, and constraint against source files or artifacts. Prefer details distinctive to the system over generic framework traits or terms with competing meanings in the same domain.
- This skill is a draft. If the user had to steer layout, density, or format choices repeatedly during the session, suggest running [reflect](../reflect/SKILL.md) after finishing the visual so durable lessons feed back into this skill.
