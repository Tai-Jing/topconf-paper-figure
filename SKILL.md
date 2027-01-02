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
  version: "3.3.0"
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
3. **Zero-AI-look academic dual-style craft** — supports both **Style 1
   (Crisp Technical, `rx <= 3`, ICML/NeurIPS)** and **Style 2 (Soft Academic
   Container, `rx = 8–10` outer frames + flat pastel stage banners + thick
   macro block arrows, CVPR/AAAI/MICCAI/IJCV)**, while strictly banning
   rasterized `<filter>` drop shadows, hollow SaaS text cards, and inconsistent
   colors.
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
- [Evidence & Purpose Decisions](references/figure_decisions.md) &
  [Figure Plan Contracts](references/figure_plan.py) — lightweight triage
  before layout selection (`motivation`, `mechanism`, `comparison`, `evidence`,
  `concept`, `quantitative`), fair slot-aligned Baseline-vs-Ours comparisons
  (`aligned_methods`), RAG read/write edge separation (`retrieval_edges`), and
  grayscale-safe text/code locators (`excerpt`).
- [Reusable SVG Vector Primitives](references/svg_primitives.py) — **48 pure-vector
  Python helpers** covering every mainstream LLM & multimodal research subfield:
  - *Core LLM & Architectures:* `causal_attention_mask` (`causal` / `sink_window`
    / `tiled` FlashAttention), `rope_freq_spectrum`, `moe_router_bank` (Router +
    inline softmax histogram + active/inactive + shared experts),
    `ssm_chunk_matrix` (Mamba/SSD), `module_block` (decoupled box/trapezoid shape
    & explicit training state), `trapezoid_module` (Encoder/Decoder + corner
    `❄️`/`🔥` badges), `lora_bowtie` (with optional `directed=True` `A→B`), `cycle_slab`.
  - *Inference Efficiency & Compression:* `kv_cache_grid` (`streaming` / `paged`
    / `quantized`), `speculative_verify_strip` (draft tokens + `✓`/`✗` + bonus),
    `sparsity_24_grid` (2:4 pruning + 2-bit index), `memory_hierarchy_bar`
    (SRAM ↔ HBM wall), `voxel_cube_3d` (`feature` / `quantized` / `wireframe`).
  - *Post-Training, Alignment & RL Reasoning:* `grpo_group_rollout` (group
    rollouts + rewards + advantage), `mcts_search_tree` (MCTS/ToT/PRM),
    `preference_pair_fork` (DPO `y_w`/`y_l`), `dual_pdf_fusion`,
    `gaussian_bell_curve`, `energy_landscape`, `slider_gate`.
  - *RAG, Memory & Agents:* `agent_mark` (`human` / `assistant` / `policy` /
    `member` / `router`), `vector_db_cylinder`, `doc_stack_icon`,
    `knowledge_graph_mini` (GraphRAG), `tool_pill` (`search` / `code` / `db` /
    `calculator` / `tool` + optional `✓`/`✗` execution status),
    `react_cycle_ring` (Think–Act–Obs–Plan with empty/text/role center), `step_badge`.
  - *Multimodal, Scientific & Layout Chrome:* `interleaved_modal_ribbon`,
    `matrix_heatmap` (`full` / `lower_tri` / `diag` / `block_diag`, supporting
    both symmetric schematics and measured `values` + shared `limits`),
    `diagnostic_sparkline` (`eigenspectrum` / `inflection` / `sparkline`, or
    measured `values` series),
    `token_strip`, `block_arrow`, `stage_banner_box(highlight=...)`,
    `highlight_frame` (Tier-1 Core Innovation double-layer halo + bold stroke),
    `corner_badge`, `tensor_slices`, `op_circle`, plus academic mascots/icons
    (`owl`, `cat`, `fox`, `robot`, `teacher`, `student`, `doctor`, `❄`, `🔥`,
    `🛡`, `✓/✗`, `⚡`, MRI/ECG).
- [SVG Export, Layer Audit & QA CLI](scripts/svg_tool.py) (powered by
  [svg_audit.py](scripts/svg_audit.py)) — multi-command helper (`lint`,
  `export`, `render-png`, `density`, `zoom`, `check-pdf`) with placement-aware
  nested-transform font checking (`--width`, `--width-source`, `--strict`),
  PDF searchable-text & bitmap-layer auditing (`--pdf`), cross-platform export
  fallback (macOS/Linux/Windows `Chrome/Edge -> Inkscape -> rsvg-convert -> CairoSVG`),
  and automatic whitespace-density checking.

## Workflow

### Step 1: Identify Figure Purpose & Ground the Method (Strict vs. Flexible)

- **First, confirm what question the requested figure answers** (see
  [references/figure_decisions.md](references/figure_decisions.md) &
  [references/figure_plan.py](references/figure_plan.py)):
  - **Method / Architecture Overview (`mechanism`):** Proceed directly into
    Steps 2–6 (Layouts A–F).
  - **Baseline vs. Ours Comparison (`comparison`):** Keep shared input, crop,
    scale, and column slots identical across compared methods (`aligned_methods`);
    do not add sequential cross-panel arrows between independent alternatives.
  - **Motivation / Text-Code Evidence / Concept Graph / Quantitative:** Keep
    decisive words/line numbers (`excerpt`), allow diagonal/curved arrows on
    conceptual variable DAGs, and **never substitute schematic presets for
    missing experimental data** (`source="measured"` requires real values).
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

### Step 3: Plan Layout (6-Pattern Matrix), Academic Style & Print-Scale Canvas

Consult [references/style_guide.md](references/style_guide.md) and select the
layout and visual style that give a **0.5-second intuitive impression** while
delivering publication-grade technical depth:

1. **Choose from the 6-Layout Matrix using this Paper-Type Quick-Select Table:**

   | Paper Method Topology | Recommended Layout | Structural Blueprint |
   |---|---|---|
   | **Distillation, looped/recurrent models, dual-objective CV/VLM** | **Layout A — Top Macro Spine + Bottom Twin Micro Panels** | Top `(a)` carries one uninterrupted left-to-right spine; bottom `(b)` & `(c)` zoom into geometry, attention maps, and gates via orthogonal dashed leaders |
   | **Single core module innovation (U-Net skip, MoE router, calibration head)** | **Layout B — Left Macro Overview + Right Micro Zoom-In** | Left ~58% shows the clean end-to-end spine; right ~42% dissects the proposed block and loss geometry |
   | **Linear multimodal, medical triage, or embodied/robot diffusion policy** | **Layout C — Compact 3–4 Stage Horizontal Flow** | Uniform horizontal dashed stages with concrete visual anchors and a shaded right-hand deployment/control column |
   | **Training vs. inference asymmetry or 2-stage training (video/world model, EBM, flow matching)** | **Layout D — Top Overview/Inference + Bottom 2-Stage Training** | Top full-width zone shows the complete inference/overview flow; bottom splits cleanly into `Stage 1` (left) + `Stage 2` (right) training panels |
   | **Repeated backbone block or feature-evolution walkthrough (3D point cloud, quantization/spectral)** | **Layout E — Top Full-Width Spine + Bottom Deep-Module Zoom / Evolution Strip** | Top shows the multi-stage backbone; bottom spans full width with twin angled dashed zoom lines dissecting one repeated block or a 4-step visual matrix/spectrum evolution strip |
   | **Multi-view RGB-D reconstruction, surgical/3D tracking, multi-step geometric pipeline** | **Layout F — Vertical Multi-Column Swimlanes** | 4–5 vertical rounded columns with flat pastel header banners (`stage_banner_box`), stacked multi-frame/multi-view thumbnails, connected by thick neutral `block_arrow` transitions |

2. **Choose between the 2 Authentic Academic Visual Styles (both 100% zero-AI-look):**
   - **Style 1 — Crisp Technical (`rx <= 3`, ICML / NeurIPS / ICLR favorite):**
     Pure white canvas, crisp `#1A1A1A` strokes, dashed macro dividers, flat
     pastel modules, no header bars.
   - **Style 2 — Soft Academic Container (`rx = 8–10` outer frames, CVPR / AAAI /
     MICCAI / IJCV favorite):** Gently rounded outer stage containers
     (`stage_banner_box`) with flat low-saturation header bands and thick
     neutral stage-transition arrows (`block_arrow`) separating stages, while
     inner data flows use crisp thin `1.0–1.3 px` wires. **Still strictly
     forbids `<filter>` drop shadows, neon gradients, and empty text-only SaaS
     cards** — the interior must be dense with authentic scientific objects.

3. **Express mechanisms with Scientific Primitives & Visual Equations (fewer boxes, richer intuition):**
   - **Draw the scientific object itself instead of a box wrapping text:** Use
     `voxel_cube_3d` (feature / quantized Rubik / wireframe) for 3D tensors and
     quantization, `trapezoid_module` for Encoders/Decoders, `lora_bowtie` for
     LoRA adapters, `matrix_heatmap` (full / lower-triangular / diagonal /
     block-diagonal) for matrix ops, `gaussian_bell_curve` for priors,
     `energy_landscape` for EBM/diffusion refinement, `slider_gate` for
     continuous `[0, 1]` gates, `token_strip` for `[CLS]`/scale vs. patch
     tokens, and `cycle_slab` for depth/recurrent stacks.
   - **Visual Equations:** Whenever an equation combines matrices, spectra, or
     distributions, embed mini `matrix_heatmap` or curve primitives **directly
     inline inside the equation** (e.g., `[Matrix P_s] + [Matrix α·P_b] +
     [Diag (1-α)P_b] = [Matrix Z*]`) so readers understand the math in 0.5 s.
   - **Pin `🔥`/`❄️` badges inside module corners only when update state is confirmed:** Use `corner_badge(..., kind="frozen"|"trainable")` (or `module_block(..., shape="box"|"encode"|"decode", state=...)`) tucked neatly inside the upper corner; omit badges when update state is unknown or mixed across phases, and use equal boxes for peer modules vs. trapezoids for actual dimensional bottlenecks.
   - **Two-tier arrow hierarchy:** Use thick neutral `block_arrow` (`➡`) for
     coarse stage-to-stage transitions (especially in Layouts D/E/F) and thin
     crisp `1.0–1.3 px` orthogonal wires (`→`) for fine tensor data flow.

4. **Compact Print-Scale Canvas & 3-Tier Visual Weight Hierarchy (Less Whitespace, Bold Innovation C-Spot):**
   - **Compact canvas budget (trim wasted height):**
     - Two-column full-width figure (ICML / CVPR / ACL, `\textwidth = 6.75–7.0 in`):
       target **`1080 × 445–475 px`** (`~0.45×` print scale) instead of overly tall `520+ px` canvases.
     - Single-column width (NeurIPS / ICLR, `\textwidth = 5.5 in`):
       use **`920 × 400–440 px`** (`~0.43×` print scale).
     - Keep container padding tight (**`10–12 px`**) and inter-module gaps compact (**`8–14 px`**); reinvest every saved pixel into **enlarging core innovative modules, micro-plots, and equations (+15%–25%)**.
   - **3-Tier Visual Weight Hierarchy (never give every box equal weight):**
     - **Tier 1 · Core Innovation (1–2 hero modules):** Enlarge **1.35×–1.6×** so they anchor **45%–55%** of visual focus; emphasize with **bold accent border (`1.8–2.2 px`) + pure-vector soft outer halo (`highlight_frame` or `highlight=True`) + bold `1.8–2.0 px` main-spine arrows** (optional restrained `Core` / `Proposed` pill tag on 1–2 focal modules).
     - **Tier 2 · Standard Backbones / Aux Modules:** Keep compact (`30%–40%` smaller), lighter borders (**`0.8–0.95 px`**), muted tint/white fill so they stay subordinate.
     - **Tier 3 · Inputs / Auxiliary Chrome:** Minimal `0.65–0.8 px` hairlines or unboxed ink.
   - **Make equations and text generously large (effortlessly readable at 100% PDF zoom):**
     - Panel / stage headers: **`15.5–16.5 px`** (`7.0–7.4 pt` printed)
     - Core equations & main symbols ($\mathcal{L}$, $\Delta$, $h$): **`15.0–17.0 px`** (`6.8–7.6 pt` printed)
     - Module labels, gate rows, bottom legend: **`13.0–14.5 px`** (`5.8–6.5 pt` printed)
     - Smallest body labels: **`>= 11.5–12.0 px`** (`>= 5.2 pt` printed; only subscripts/superscripts at `8.5–10.5 px`).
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
# 1. Lint SVG for rasterized filters, bad rx, nested-transform print scale & PDF layers
#    (Pass --width 220 --width-source columnwidth --strict for single-column slots)
python3 scripts/svg_tool.py lint --input diagram.svg --textwidth-pt 486 --output /tmp/lint.json

# 2. Export 100% lossless pure-vector PDF (auto-fallback across Chrome/Edge/Inkscape/rsvg/CairoSVG)
python3 scripts/svg_tool.py export --input diagram.svg --output diagram.pdf --report /tmp/export.json
python3 scripts/svg_tool.py lint --input diagram.svg --pdf diagram.pdf --output /tmp/lint_pdf.json

# 3. Render high-DPI PNG + check spatial fill density + zoomed crops of dense wire junctions
python3 scripts/svg_tool.py render-png --input diagram.pdf --output diagram.png --dpi 260
python3 scripts/svg_tool.py density --input diagram.png --output /tmp/density.json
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
