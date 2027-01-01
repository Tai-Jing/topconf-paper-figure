---
name: topconf-paper-figure
description: >-
  Design, draw, export, and pixel-verify publication-grade, zero-AI-look
  pure-vector architecture and pipeline diagrams (editable SVG to lossless
  vector PDF) for top ML/CV/NLP conferences (ICML, NeurIPS, ICLR, CVPR, ACL).
  Use when creating or redesigning a paper's main method/framework figure,
  converting rough architecture descriptions or LaTeX methodology sections into
  clean human-drafted technical SVG/PDF diagrams, or auditing figure alignment,
  semantic color consistency, print-scale typography, and PDF page budgets.
metadata:
  author: Tai-Jing
  version: "1.0.0"
---

# Top-Conference Paper Architecture Figure (`topconf-paper-figure`)

Produce **human-drafted, Oral / Best-Paper-grade** architecture and pipeline
diagrams as **100% editable pure-vector SVG** and **lossless vector PDF**, with
mandatory print-scale calibration and pixel-by-pixel visual QA.

## Overview

Most AI-generated academic diagrams fail peer-review aesthetics because they
resemble SaaS dashboards (rounded bento cards, drop shadows, colored headers,
rainbow arrows, overloaded symbol soup, or unreadable microscopic text at
two-column print scale).

This skill enforces the authentic **Illustrator / TikZ top-conference visual
grammar** by actively matching and emulating real CVPR / ICML / NeurIPS Oral
diagrams from `https://topconf-paper-figure-gallery.cn/`:

1. **Source-grounded accuracy** — verify real architecture names, modules,
   data flows, and label-isolation boundaries before drawing.
2. **Gallery-matched style emulation** — browse
   `https://topconf-paper-figure-gallery.cn/`, select 1–2 published top-conf
   diagrams whose topology best fits the current paper's method, and emulate
   their visual grammar (framing, line weights, pastel harmony, block idioms).
3. **Zero-AI-look technical style** — pure white canvas, crisp black linework,
   minimal technical corners (`rx <= 3`), zero rasterized drop-shadow filters,
   and strict semantic color unification.
4. **Print-scale exactness** — size the SVG canvas directly to the venue's
   `\textwidth` so every printed label lands at `5.5–7.5 pt` (legible at 100%
   zoom without overflowing page limits).
5. **Pure-vector export & mandatory pixel QA** — lint for rasterized filters,
   export lossless vector PDF, render full + zoomed PNGs, and inspect visually
   before delivery.

## Reference Materials & Tools

- [Style & Anti-AI Grammar Guide](references/style_guide.md) — full rules for
  anti-AI layout, strict semantic color mapping, formula distillation, print
  sizing, and the pixel-QA checklist. Read before designing a new diagram.
- [Reusable SVG Vector Primitives](references/svg_primitives.py) — pure-vector
  Python helpers for 3D stacked tensor slices, diagonal-hatched `<pattern>`
  tokens, mathematical operator circles (`+`, `−`), orthogonal arrows,
  tasteful academic micro-icons & cute vector mascots (wise owl, agile cat,
  clever fox, mini-robot, professor/student/clinician heads, snowflake, flame,
  shield, check/cross, lightning bolt), and domain icons (MRI slice, ECG wave,
  medical cross).
- [SVG Export & QA CLI](scripts/svg_tool.py) — multi-command helper (`lint`,
  `export`, `render-png`, `zoom`, `check-pdf`) with automatic cross-platform
  export fallback (`Chrome/Chromium -> Inkscape -> rsvg-convert -> CairoSVG`).

## Workflow

### Step 1: Ground the Method & Architecture (Strict vs. Flexible)

- **If a LaTeX paper (`.tex`) is provided (strict mode):** Read the method and
  preliminary sections first. Verify exact backbone components (e.g., whether
  blocks use `Attention`, `Linear Attention`, or `SSM` — never guess), exact
  module names, exact mathematical symbols, and strict input/label routing
  (e.g., which branches receive auxiliary inputs or gold labels).
- **If only a text description is provided (flexible mode):** Draft the stage
  structure from the description, but ask one brief clarifying question if any
  backbone name, data-flow split, or training-vs-inference boundary is
  ambiguous. Never invent undefined variables (e.g., mystery `b_1..b_4` labels).

### Step 2: Select & Emulate a Matched Style from `topconf-paper-figure-gallery.cn`

Before sketching any layout, inspect **`https://topconf-paper-figure-gallery.cn/`**
(via browser/web tools, or ask the user to pick/share a preferred reference
screenshot if web access is unavailable):

1. **Match by method topology, not just aesthetics:** Filter/browse by venue or
   diagram type to find **1–2 published top-conference figures** whose logical
   structure closely matches the current paper's method (e.g., Teacher–Student
   distillation, recurrent/iterative depth loop, dual-branch contrastive
   alignment, or offline-training + zero-overhead-deployment split). See the
   matching guide in [references/style_guide.md](references/style_guide.md).
2. **Extract the target visual grammar to emulate:** Note the matched
   reference's macro zone framing (dashed outer containers vs. clean shaded
   sub-panels), stroke weight hierarchy, muted pastel palette, tensor/block
   notation (3D slices, hatched tokens, operator circles), arrow routing rhythm,
   and legend placement.
3. **Emulate style, never copy content:** Adapt that visual grammar strictly to
   the current paper's verified modules, symbols, and data flow from Step 1.

### Step 3: Plan the Layout Architecture (Macro–Micro Spine or Horizontal) & Print-Scale Canvas

Consult [references/style_guide.md](references/style_guide.md) and choose the
layout architecture that gives a **0.5-second intuitive impression** ("even a
non-expert immediately grasps what the method does") while preserving
publication-grade technical depth:

1. **Choose the best layout structure for the paper's topology (not one-size-fits-all):**
   - **Layout A — Top Macro Spine + Bottom Micro Dissections *(recommended for
     distillation, recurrent/iterative models, or dual-objective methods)*:**
     One unmistakable left-to-right main spine across the top panel `(a)`
     (inputs → physical core transformation → deployed output), paired with
     1–2 spacious local anatomy panels `(b)` / `(c)` underneath connected by
     clean orthogonal dashed leaders.
   - **Layout B — Left Macro Overview + Right Micro Zoom-In *(best for single
     core module innovations, e.g., novel attention/router/block)*:** Main
     end-to-end flow on the left (~55–60%), with the single proposed module
     pulled out and dissected in detail on the right (~40–45%).
   - **Layout C — Compact 3–4 Stage Horizontal Flow *(best for linear
     multi-modal or agent pipelines with uniform stage depth)*:** Classic
     horizontal dashed stages with a shaded right-hand deployment column.
2. **Use visual morphology instead of "boxes wrapping text" (fewer boxes, richer intuition):**
   - Avoid wrapping every label, intermediate summary, plot, or formula in its
     own heavy rectangle (box-spam makes diagrams look scattered).
   - Express **how the method physically works** through shape & structure:
     3D layered slabs (`cycle_slab`) for depth/cycles (tall/long stack vs.
     short stack + crossed-out dashed ghost slab for skipped compute), direct
     mathematical operator circles (`⊖`, `⊕`) instead of redundant middleman
     summary boxes, unboxed geometric vector plots breathing directly on a
     lightly tinted panel, borderless soft-tint strips for final objectives,
     and quiet hairlines instead of nested boxes-inside-boxes.
3. **Exact print-scale canvas & generous formula/text sizing:**
   - Two-column full-width figure (ICML / CVPR / ACL, `\textwidth = 6.75–7.0 in`):
     use **`1080 × 480–512 px`** (`~0.45×` print scale).
   - Single-column width (NeurIPS / ICLR, `\textwidth = 5.5 in`):
     use **`920 × 420–460 px`** (`~0.43×` print scale).
   - **Make equations and text generously large (effortlessly readable at 100% PDF zoom):**
     - Panel / stage headers: **`15.5–16.5 px`** (`7.0–7.4 pt` printed)
     - Core equations & main symbols ($\mathcal{L}$, $\Delta$, $h$): **`15.0–17.0 px`** (`6.8–7.6 pt` printed)
     - Module labels, gate rows, bottom legend: **`13.0–14.5 px`** (`5.8–6.5 pt` printed)
     - Smallest body labels: **`>= 11.5–12.0 px`** (`>= 5.2 pt` printed; only subscripts/superscripts at `8.5–10.5 px`).
   - **Balanced spatial distribution (no excessive empty voids):** Distribute
     panel areas proportionally so there are **no large awkward blank gaps**;
     enlarge fonts, plots, or visual slabs rather than leaving dead space.
4. **Strict 1-to-1 semantic color table:** Assign each muted pastel fill to
   **one and only one** entity class (e.g., Frozen weights = sky blue,
   Trainable adapter = soft rose, Contrastive/auxiliary signal = warm amber,
   Objectives = soft lavender, Merged/deployed model = soft teal).
   Never reuse one fill for two unrelated meanings.

### Step 4: Prune Non-Essential Text & Ground with Concrete Visual Anchors

- **Ruthlessly delete low-value text & pale edge micro-notes:**
  - If a caption or edge note adds no information beyond the arrows, shapes, or
    symbols (e.g., `"Zoom-In:"`, `"direct exit"`, `"same shared..."`, `"Answer"`,
    or prose explanations duplicating `✓/✗` icons), **delete it**.
  - Avoid washed-out pale gray commentary; keep every retained label in crisp
    dark ink (`#1A1A1A` / `#2C3540`) or its semantic deep accent.
  - Architecture figure != hyperparameter dump: keep conceptual equations that
    map 1-to-1 to arrows; leave scalar hyperparameters ($\lambda_1, \mu, \beta$)
    in the text.
- **Create immediate visual impact with concrete, domain-authentic visual
  anchors (never flat abstract `"Input x"` boxes):**
  - Anchor the reader's eye on first glance using high-contrast, recognizable
    real-world artifacts and visibly sized (`1.2–1.5×`) mascots/icons so the
    figure stands out immediately on a dense two-column conference page:
  - **Vision / VLM papers:** Embed a real, vivid cropped VQA photo/scene +
    concrete question (e.g., *"Where is the mint?"*) and concrete predicted
    answer, paired with an identical-size blank/masked image when contrasting.
  - **Medical imaging / clinical AI:** Embed a real high-contrast anonymized
    medical scan slice (MRI/CT/X-ray/pathology) and/or physiological waveform
    (ECG/PPG) + concrete clinical query and rationale, paired with prominent
    clinician/medical icons.
  - **LLM Agents / Multi-Agent / Tool-Use:** Represent the Agent/Router with a
    prominent robot (`icon_robot`) or fox (`icon_fox`) mascot, concrete user
    instruction, and concrete tool/environment feedback steps.
  - **NLP / Reasoning / Code:** Use a concrete short prompt and actual
    highlighted words in token-level charts instead of `"tok_1, tok_2"`.
- **Replace opaque logic with visual micro-diagrams:** Use intuitive 3-row
  check/cross (`✓`/`✗`) decision tables, compact bar charts, or geometric
  vector plots instead of dense conditional formulas.
- **Eliminate clutter & orphan punctuation:**
  - Delete redundant taglines or repeated disclaimers.
  - Keep all symbols centered cleanly inside their boxes — never hang an
    orphaned comma (`, p_T`) outside a graphical box edge.
  - Keep paired visual inputs (e.g., real image vs. same-resolution blank
    image) **strictly identical in pixel dimensions**, and render blank images
    cleanly without stray diagonal marks.
- **Keep Deployment / Inference ultra-clean:** One cohesive top-to-bottom flow
  (`Merge -> Test Input -> Static Core -> Output -> Speedup callout`), not
  disconnected widgets.

### Step 5: Generate Pure-Vector SVG Using Primitives

Write a deterministic Python generator script that imports helpers from
[references/svg_primitives.py](references/svg_primitives.py) and writes the
editable `.svg` file.

- **Zero `<filter>` tags:** Never use `feDropShadow` or Gaussian blur filters;
  headless browsers rasterize filtered SVG groups into blurry bitmap tiles
  inside PDF.
- **Swiss-precision alignment & vertical clearance:**
  - Sibling blocks in the same row/column must share exact width, top `y`,
    bottom `y`, and center axis.
  - Anchor combining brackets (`]`) and horizontal arrows to the **exact
    vertical midpoints** of their flanking micro-charts/histograms so no
    arrow or bracket looks optically shifted.
  - Leave **`>= 6–8 px` vertical white clearance** below glyph descenders
    (`p, g, y, q`) and subscripts (`p̃_T`, `h_0^(k)`) before any shaded
    formula bar, row border, or divider line — never let a subscript graze
    a colored strip edge.
  - Route all wires strictly orthogonally (90°) with evenly spaced parallel
    rails (`10–12 px` apart). Never let two distinct signals share the same
    horizontal/vertical segment (short-circuit illusion).
  - Never let a white text halo cut across a dashed stage divider line.
  - Reorder sub-modules horizontally when doing so eliminates wrap-around wires
    and wire crossings.

### Step 6: Lint, Export Lossless PDF & Run Mandatory Pixel QA

Run [scripts/svg_tool.py](scripts/svg_tool.py) (with `uv run` or `python3`):

```bash
# 1. Lint SVG for rasterized filters, bad rx, or syntax issues
python3 scripts/svg_tool.py lint --input diagram.svg --output /tmp/lint.json

# 2. Export 100% lossless pure-vector PDF (auto-fallback across Chrome/Inkscape/rsvg/CairoSVG)
python3 scripts/svg_tool.py export --input diagram.svg --output diagram.pdf --report /tmp/export.json

# 3. Render high-DPI PNG + zoomed crops of dense wire junctions for visual inspection
python3 scripts/svg_tool.py render-png --input diagram.pdf --output diagram.png --dpi 260
python3 scripts/svg_tool.py zoom --input diagram.png --box 0.32,0.0,0.58,1.0 --output /tmp/zoom_junction.png

# 4. (If integrated into a LaTeX paper) Render the compiled PDF page & check total page count
python3 scripts/svg_tool.py check-pdf --input main.pdf --page 5 --output /tmp/page5.png --report /tmp/page5.json
```

**MANDATORY visual inspection:** Open `diagram.png`, zoomed crops of **both**
dense wire junctions **and** dense micro-plot / formula-strip boundaries (e.g.,
brackets, histograms, subscripts right above shaded loss bars), and (when
applicable) the compiled LaTeX page PNG with your image-reading tool and verify
every item in the [QA Checklist](references/style_guide.md#pixel-qa-checklist):
- Zero text overlap, zero clipping, zero descender/subscript grazing against
  shaded formula bars (`>= 6–8 px` vertical clearance), and **no awkward empty
  voids** (balanced spatial density across all stages)
- Exact vertical midpoint alignment between brackets (`]`), arrows, and
  flanking micro-charts/histograms
- Zero merged/short-circuited wires and zero broken dashed dividers
- Exact alignment across rows, columns, and bottom legend
- Strict 1-to-1 semantic color consistency
- Crisp legibility at 100% zoom on the compiled paper page without overflowing
  the conference page limit

Iterate until zero defects remain.

## Common Mistakes

1. **Drawing on an oversized canvas (e.g., `1600 × 600 px`) or leaving huge
   empty voids:** Wide canvases shrink `12 px` labels to an unreadable `3.5 pt`
   at `\textwidth`, while poorly proportioned stages leave wasted dead space.
   Always design around `1080 px` width for two-column venues, keep readable
   fonts `>= 10.5–11 px`, and distribute modules evenly across the canvas.
2. **Using SVG `<filter>` drop shadows:** Makes the figure look AI-generated
   AND forces Chrome/Inkscape to embed rasterized bitmap boxes inside the PDF.
3. **Overloading one color across different concepts:** E.g., using warm amber
   for blank-image contrast, an output loss box, AND a positive-boost gate
   confuses readers. Keep every color strictly 1-to-1 with the legend.
4. **Dumping every hyperparameter into figure boxes:** Architecture diagrams
   communicate data flow and conceptual roles; equations with $\lambda, \mu,
   \beta$ belong in the text.
5. **Skipping zoomed inspection of wire corridors:** At full-page zoom, two
   overlapping wires at the same `y` coordinate or a white label halo cutting a
   dashed divider are easy to miss; always inspect a cropped zoom.
