# Top-Conference Figure Style & Anti-AI Grammar Guide

This guide codifies the reference-matching, visual, typographic, and geometric
rules behind human-drafted CVPR / ICML / NeurIPS / ICLR Oral architecture
figures curated at **`https://topconf-paper-figure-gallery.cn/`**.

---

## 0. Reference-Driven Style Matching (`topconf-paper-figure-gallery.cn`)

Always start by browsing **`https://topconf-paper-figure-gallery.cn/`** and
selecting **1–2 real top-conference figures** whose structural topology best
fits the target paper's method:

| Paper Method Topology | What to Look For in the Gallery | Visual Idioms to Emulate |
|---|---|---|
| **Multi-Stage Pipeline (Train + Deploy)** | Left-to-right 3–4 stage dashed macro frames with a shaded right-hand inference column | Dashed vertical stage dividers, bottom stage headers `(I)–(IV)`, clean deployment zone |
| **Teacher–Student / Distillation** | Stacked parallel backbone rows sharing inputs/weights and feeding joint loss blocks | Equal-width stacked core blocks, vertical `shared W_0` tie, rose backprop rail |
| **Recurrent / Iterative / Looped Models** | Compact cycle enclosures with explicit loop-back arrows and `× K` / `× k` tags | Dash-dot core box, orthogonal loop arrow, contrasting `+(K−k)` vs. `K−k skip` blocks |
| **Contrastive / Counterfactual / Multi-View** | Paired real vs. masked/perturbed inputs routing to token-level or distribution plots | Identical-size input squares, compact bar/PMI micro-plots, dashed auxiliary wires |
| **Gated / Verified / Selective Filtering** | Decision gates or routing switches feeding downstream losses | Shield-badged 3-row `✓`/`✗` traffic-light decision table instead of nested `if` formulas |

**What to emulate:** macro framing, whitespace ratio, line-weight contrast,
low-saturation pastel balance, tensor/operator conventions, and legend rhythm.
**What never to copy:** unrelated components, text, datasets, or equations.

### Layout Architecture Matrix (6 Top-Conference Patterns: A–F)

Never force every paper into one rigid box grid. Pick the layout whose
topology matches your paper's exact story so readers grasp the method in 0.5 s
while reviewers inspect full mathematical depth:

| Layout Pattern | Best Fit (Paper Types) | Structure & Visual Rhythm |
|---|---|---|
| **A. Top Macro Spine + Bottom Twin Micro Panels** | Distillation, looped/recurrent compression, dual-objective CV/VLM | Top `(a)` carries one uninterrupted left-to-right main spine; bottom `(b)` & `(c)` zoom cleanly into geometry, attention maps, and gates via orthogonal dashed leaders |
| **B. Left Macro Overview + Right Micro Zoom-In** | Single-block innovations (U-Net skip gate, MoE router, calibration head) | Left ~58% shows the clean end-to-end spine; right ~42% expands the proposed mechanism and loss geometry in fine detail |
| **C. Compact 3–4 Stage Horizontal Flow** | Linear multimodal, clinical triage, or embodied/robot diffusion policy | Uniform horizontal dashed stages with concrete visual anchors (real photo / MRI / 3D robot), focal micro-plots, and a shaded right-hand deployment/control column |
| **D. Top Overview/Inference + Bottom 2-Stage Training** | Video/world models, EBM/LoRA generators, flow-matching distillation, decoupled train vs. test | Top full-width frame shows complete inference/overview; bottom splits cleanly into `Stage 1` (left) + `Stage 2` (right) training pipelines |
| **E. Top Full-Width Spine + Bottom Deep-Module / Feature-Evolution Strip** | Repeated backbone blocks (3D point cloud), quantization/spectral whitening | Top full-width backbone with twin angled dashed zoom lines pulling down into a full-width module dissection or 4-step matrix/eigenspectrum evolution strip |
| **F. Vertical Multi-Column Swimlanes** | Multi-view RGB-D reconstruction, surgical/3D point tracking, geometric consistency | 4–5 vertical rounded columns with flat pastel header banners (`stage_banner_box`), stacked multi-frame/multi-view thumbnails (`Frame 1…n`, `View 1…V`), joined by thick neutral `block_arrow` connectors |

### Scientific Visual Primitives & Visual Equations (Draw Objects, Not Text Boxes)

Authentic human-drawn top-conference diagrams stand out because they replace
generic text-wrapped rectangles with **recognizable scientific visual objects**
and **visualized equations** directly inside the flow:

| ML / Math Concept | Avoid (Flat Box-Spam) | Use Pure-Vector Primitive (`svg_primitives.py`) |
|---|---|---|
| **3D / Spatiotemporal Tensor or Quantization** | Plain rectangle `"Quantized W"` | `voxel_cube_3d(..., mode="feature" \| "quantized" \| "wireframe")` — e.g., blue 3D grid `W` → multi-color Rubik cube `Ŵ` |
| **Encoder / Decoder** | Inferring compression or frozen state from name alone | `module_block(..., shape="box")` for equal-dimension peers; `trapezoid_module(..., direction="encode" \| "decode")` for bottlenecks; pin `❄️`/`🔥` only for confirmed states |
| **LoRA / Low-Rank Adapter** | Generic rectangle `"LoRA"` | `lora_bowtie(...)` — classic paired hourglass bottleneck |
| **Hessian / Cholesky / Prior / Block-Sparse Matrix** | Text label `"L_0"`, `"A_block"` | `matrix_heatmap(..., kind="full" \| "lower_tri" \| "diag" \| "block_diag")` |
| **Matrix / Spectral Equation** | Dense raw LaTeX string only | **Visual Equation:** place mini `matrix_heatmap` tiles directly inline between `+` and `=` operators (e.g., `[P_s] + [α·P_b] + [(1-α)P_b] = [Z*]`) |
| **Latent Prior / Energy Refinement** | Text box `"Prior"` / `"EBM"` | `gaussian_bell_curve(...)` and `energy_landscape(...)` showing downhill trajectory `z^(0) → … → z^(K)` |
| **Continuous Gate (`α ∈ [0, 1]`)** | Plain rectangle `"Reliability Gate"` | `slider_gate(..., left_label, right_label, bottom_label="α ∈ [0,1]")` |
| **Special vs. Patch Tokens** | Label `"Tokens"` | `token_strip(..., highlight_idx=..., ellipsis_after=...)` |
| **Recurrent / Skipped Depth** | Identical boxes differing only by `"×K"` | `cycle_slab(..., with_lora=..., ghost=...)` — tall 3D stack vs. short stack + crossed-out dashed ghost slab |
| **Macro Stage vs. Micro Wire** | Same thin line everywhere | Thick neutral `block_arrow` (`➡`) between major stages; thin crisp `1.0–1.3 px` orthogonal arrows (`→`) inside stages |
| **Frozen / Trainable Status** | Floating icon drifting above box | `corner_badge(..., kind="frozen" \| "trainable")` pinned neatly inside the upper-right corner of the module |
| **Multi-Frame / Multi-View Input** | One lone thumbnail | 2–3 slightly offset stacked video frames (`F frames`) or `RGB + Depth + Mask` triplets |
| **Low-Value Edge Micro-Notes** | `"Zoom-In:"`, `"direct exit"`, pale gray prose | **Delete any text adding no information beyond shapes/symbols**; keep all retained ink dark (`#1A1A1A` / `#2C3540`) |

### LLM-Wide Domain Primitive Map (All 8 Mainstream LLM Subfields)

Grounded in real accepted **NeurIPS / ICML / ICLR / ACL** diagrams from
`topconf-paper-figure-gallery.cn` and frontier LLM papers, use these exact
pure-vector helpers from `references/svg_primitives.py` instead of generic boxes:

| LLM Research Direction | Recurring Visual Elements in Accepted Papers | Ready-to-Use Helpers (`svg_primitives.py`) |
|---|---|---|
| **1. Core Attention & Position** | Lower-triangular causal mask, Attention Sink + sliding window, FlashAttention SRAM tiles, RoPE multi-band frequency bars | `causal_attention_mask(mode="causal" \| "sink_window" \| "tiled")`, `rope_freq_spectrum(...)` |
| **2. Sparse MoE & SSM / Mamba** | Router + inline softmax bars, solid active vs. dashed inactive experts, always-on Shared Expert, chunked SSD lower-triangular recurrence | `moe_router_bank(shared=True/False)`, `ssm_chunk_matrix(...)` |
| **3. KV-Cache & Systems Memory** | StreamingLLM sink/evicted/window slots, PagedAttention non-contiguous physical pages, mixed-precision KV tiers, SRAM ↔ HBM wall | `kv_cache_grid(mode="streaming" \| "paged" \| "quantized")`, `memory_hierarchy_bar(...)` |
| **4. Speculative, Pruning & Quant** | Parallel target verification ticks (`✓ ✓ ✓ ✗` + bonus token), 2:4 pruning + 2-bit index, full-precision vs. quantized Rubik 3D cubes | `speculative_verify_strip(...)`, `sparsity_24_grid(...)`, `voxel_cube_3d(mode="quantized")` |
| **5. RLHF, DPO & GRPO / RLVR** | GRPO group rollouts + reward scores + `(r_i − μ)/σ` advantage, DPO `y_w ✓` / `y_l ✗` preference fork, RL inflection mini-plot | `grpo_group_rollout(...)`, `preference_pair_fork(...)`, `diagnostic_sparkline(mode="inflection")` |
| **6. Test-Time Search & Reasoning** | MCTS / ToT / PRM colored search tree (feasible, bold-ring selected, pruned, dashed backprop), numbered step badges (`1..N`) | `mcts_search_tree(...)`, `step_badge(...)` |
| **7. RAG, Knowledge Graphs & Memory** | Stacked retrieved chunks, 3D Vector DB cylinder, GraphRAG multi-hop subgraph, overlapping RAG vs. LLM token distribution fusion | `doc_stack_icon(...)`, `vector_db_cylinder(...)`, `knowledge_graph_mini(...)`, `dual_pdf_fusion(...)` |
| **8. Agents, Tool-Use & Multimodal** | Role-specific actor marks (`human`/`assistant`/`policy`/`member`/`router`), typed tool pills (`Search`, `</>` Code, `SQL DB`, `Calculator`, `Tool`), cyclic `Think–Act–Obs–Plan` ring, interleaved modal token ribbons | `agent_mark(...)`, `tool_pill(...)`, `react_cycle_ring(...)`, `interleaved_modal_ribbon(...)`, `diagnostic_sparkline(...)` |

### Visual Impact & Domain-Authentic Visual Anchors

A great conference figure arrests the reviewer's eye within 0.5 seconds on a
dense printed page. Create **immediate visual impact** by anchoring the pipeline
with vivid, high-contrast domain imagery, bold semantic focal points (e.g.,
vector geometry, attention heatmaps, traffic-light gates), and visibly sized
(`1.2–1.5×`) pure-vector mascots — never dry generic `"Input x"` boxes:

| Research Domain | Concrete Input & Visual Anchor to Embed | Recommended Icons / Mascots |
|---|---|---|
| **Vision / Multimodal VLM** | Real cropped VQA photo (`base64` inside `<clipPath>`) + concrete question (*"Where is the mint?"*) & concrete answer (*"C"*) | `icon_owl` (Teacher), `icon_cat` (Student), `❄`, `🔥` |
| **Medical Imaging & Clinical AI** | Real anonymized MRI/CT/X-ray/pathology slice (or crisp vector `icon_mri_slice`) + ECG/PPG waveform (`icon_ecg_wave`) + concrete clinical rationale | `icon_doctor`, `icon_medical_cross`, `icon_robot` (Clinical LLM), `icon_fox` (MoE Router) |
| **LLM Agents / Tool-Use / Embodied** | Concrete user task prompt, environment screenshot/state, and concrete tool call + observation trace | `icon_robot` (Agent), `icon_fox` (Planner/Router), `icon_shield_check` (Verifier) |
| **NLP / Reasoning / Distillation** | Concrete short QA/math prompt + real words on token sensitivity bars (*"The / cube / is / ... / red"*) | `icon_teacher`, `icon_student`, `icon_check` / `icon_cross` |

---

## 1. Anti-AI Visual Rules & Dual Academic Style Spectrum

Real top-conference papers span **two authentic academic aesthetic styles**
(both 100% pure-vector, zero `<filter>` drop shadows, and zero empty SaaS
text cards):

- **Style 1 — Crisp Technical (`ICML / NeurIPS / ICLR` favorite):** Pure white
  canvas, sharp or subtle technical corners (`rx = 1.5–3.0`), crisp `#1A1A1A`
  dashed outer zones, no header bands.
- **Style 2 — Soft Academic Container (`CVPR / AAAI / MICCAI / IJCV`
  favorite):** Gently rounded outer stage containers (`rx = 8–10`,
  `stage_banner_box`) with flat low-saturation pastel top title bands, subtle
  `rx = 3–5` inner modules, and thick neutral `block_arrow` connectors between
  stages. **Why it never looks like an AI dashboard:** zero drop shadows, zero
  dark-mode/neon gradients, thin crisp `1.0–1.2 px` borders, Times New Roman
  math typography, and an interior packed with real scientific objects (3D
  cubes, heatmaps, trapezoids, curves, real imagery).

| Avoid (AI / SaaS Dashboard Tells) | Use Instead (Authentic Academic Vector — Style 1 or Style 2) |
|---|---|
| Oversized SaaS bento pills (`rx > 12`) filled with bullet text & emojis | **Style 1:** `rx = 1.5–3.0` dashed frames; **Style 2:** `rx = 8–10` outer `stage_banner_box` packed with dense scientific primitives |
| Drop shadows (`feDropShadow`, PPT shadows) & glossy/neon gradients | Pure `#FFFFFF` canvas, flat crisp strokes (`0.9–1.15 pt`), **zero `<filter>` tags** |
| Dark CTA pill buttons & status badges | Clean editorial callouts, inline `corner_badge` (`❄️`/`🔥`), or `slider_gate` gauges |
| Rainbow arrows (every wire a random hue) | Pure black / semantic-accent 90° orthogonal wires inside stages + optional neutral `block_arrow` between macro stages |
| Verbose micro-copy ("No router · No overhead...") | Visual cues (`K−k skip`, `✓`/`✗` table, visual equations) + one concise takeaway |
| Raw OS emojis (inconsistent cross-platform fonts) | Hand-crafted pure-vector SVG primitives & mascots (`svg_primitives.py`) |

---

## 2. Semantic Color Unification ("One Color = One Meaning")

Use low-saturation, paper-harmonized editorial pastels so black ink and math
symbols maintain high contrast in both digital PDFs and grayscale printing:

| Semantic Role | Fill Hex | Accent / Stroke | Typical Usage |
|---|---|---|---|
| **Frozen Backbone / Real State** | `#DCE9F7` (Sky) | `#143973` (Navy) | Frozen weights $W_0$, real-input hidden states $h_T, h_0$ |
| **Trainable Module / Gradient** | `#FAD8E1` (Rose) | `#B83B57` (Crimson) | Trainable adapter $\theta$, student states $h_\theta$, $\nabla_\theta$ rail |
| **Contrastive / Auxiliary Signal** | `#FCE8C7` (Amber) | `#B3620A` (Ochre) | Counterfactual/blank branch $p_T(I_{\text{null}})$, contrast bars |
| **Training Objectives (Losses)** | `#EAE7F7` (Lavender) | `#4A3F8C` (Indigo) | ALL sibling loss blocks ($\mathcal{L}_{\text{lat}}, \mathcal{L}_{\text{out}}$) share this fill |
| **Merged / Deployed Model** | `#D4EFE8` (Teal) | `#1B6B5F` (Deep Teal) | Offline-merged weights $W'$, inference core, final prediction |
| **Neutral Gate / Label / Skipped** | `#F2F4F7` (Slate) | `#555E6B` (Muted) | Gold label box, verification container, dashed `skip` blocks |

**Strict semantic rules:**
1. Sibling loss blocks MUST share the same Objective fill (`#EAE7F7`) rather
   than borrowing Frozen Blue or Contrast Amber.
2. Positive/neutral/negative decision rows inside a verification gate use an
   intuitive traffic-light triad: **Mint Green (`#E6F6EF`, boost) / White
   (`#FFFFFF`, keep) / Blush Red (`#FDF0F2`, drop)** — never amber.
3. Every fill color used on boxes must appear in the centered single-row bottom
   legend with an exact matching swatch or icon.

---

## 3. Compact Spatial Budget, 3-Tier Visual Hierarchy & Print-Scale Typography

Calculate the exact printed scale factor **before** choosing SVG coordinates:

$$\text{scale} = \frac{\text{LaTeX } \backslash\text{textwidth (pt)}}{\text{SVG width (px)} \times 0.75} \quad \text{or directly} \quad \text{pt}_{\text{printed}} \approx \text{px}_{\text{svg}} \times \frac{\backslash\text{textwidth (pt)}}{\text{SVG width (px)}}$$

### Compact Whitespace Budget (Tight, Full, Zero Dead Voids)
- **Recommended two-column canvas (ICML / CVPR / ACL, `\textwidth = 6.75 in = 486 pt`):**
  **`1080 × 445–475 px`** (`scale = 0.45×`) — trim unused vertical padding rather than stretching to `520+ px`.
- **Tight padding & gaps:** Panel internal padding **`10–12 px`**; inter-module horizontal/vertical gaps **`8–14 px`**. Reinvest saved space by enlarging core innovative blocks, micro-plots, and equations (`+15%–25%`).
- **Automated density check:** Run `python3 scripts/svg_tool.py density --input diagram.png` to verify bounding-box fill (`>= 84%`), visual ink coverage (`>= 22%`), and zero empty void tiles.

### 3-Tier Visual Weight Hierarchy (Highlight Core Innovation Immediately)

Avoid visual egalitarianism (every box drawn at the same size and stroke width).
Structure every diagram into **3 deliberate visual tiers**:

| Tier | Target Modules | Size / Area Weight | Border & Wire Weight | Emphasis Craft (`svg_primitives.py`) |
|---|---|---|---|---|
| **Tier 1 · Core Innovation (1–2 heroes)** | The paper's actual proposed mechanism(s) | **Enlarged `1.35×–1.6×`** (~45%–55% visual focus) | **Bold accent stroke `1.8–2.2 px`**; primary flow arrows **`1.8–2.0 px`** | Pure-vector double-layer soft halo + bold frame (`highlight_frame(...)` or `highlight=True`), larger bold title, optional restrained `Core` / `Proposed` corner pill |
| **Tier 2 · Standard Backbones / Aux** | Frozen ViT/LLM, standard Conv/Decoder, regular Loss | **Compact (`30%–40%` smaller)** | Fine stroke **`0.80–0.95 px`**; secondary wires `1.1–1.2 px` | Soft low-saturation fill or clean white so it recedes behind Tier 1 |
| **Tier 3 · Inputs / Auxiliary Chrome** | Preprocessing tags, axes, legend | Minimal footprint | **`0.65–0.80 px`** hairlines or unboxed | Neutral slate/dark ink |

### Print-Scale Font Targets (`scale = 0.45×` at `1080 px` width)
- **Panel / stage headers (`(a)–(c)` or `(I)–(IV)`):** **`15.5–16.5 px`** → **`7.0–7.4 pt`** printed.
- **Core equations & primary vector/math symbols:** **`15.0–17.0 px`** → **`6.8–7.6 pt`** printed (effortlessly legible at 100% zoom without zooming in!).
- **Module titles, gate rows, bottom legend:** **`13.0–14.5 px`** → **`5.8–6.5 pt`** printed.
- **Smallest body labels (`Cycle 1`, `Blank`, bar ticks, tags):** **`>= 11.5–12.5 px`** → **`>= 5.2–5.6 pt`** printed (**avoid sub-`11 px` body text**; only math subscripts/superscripts sit at `8.5–10.5 px`).
- **Academic mascots & vector icons (`owl`, `cat`, `fox`, `robot`, `doctor`, `❄`, `🛡`, `⚡`):** Size visibly at **`scale = 1.20–1.50`** (`~18–26 px` on a `1080 px` canvas) so character expressions and icons stay crisp and recognizable at print scale rather than turning into tiny specks.
- **Font pairing:** `Times New Roman, serif` (with italic math variables) for
  titles, equations, and legend; `Helvetica, Arial, sans-serif` (weight 600–700)
  for compact block tags (`Attention`, `FFN`, `skip`, `Blank`).

---

## 4. Geometric Alignment & Wire Topology Rules

1. **Equal-width columns & equal-height rows:**
   - Stacked backbone rows (e.g., Teacher / Reference / Student) must share the
     exact same left `x`, right `x`, and core sub-block `x` so vertical
     weight-sharing ties (`shared W_0`) run dead-straight.
   - Adjacent objective modules in the same row must share exact top `y` and
     bottom `y`.
2. **Zero hanging punctuation:**
   - Never place `, p_T(I_i)` or `(I_null)` floating outside a tensor box. Put
     each symbol cleanly centered inside its own uniformly sized 3D slice so
     all outgoing wires start from the exact same `x` coordinate.
3. **Orthogonal wire corridors:**
   - Maintain `10–12 px` spacing between parallel vertical/horizontal rails.
   - Never allow two distinct signals to overlap on the same segment.
   - Place white label halos strictly inside an open stage region — never over
     a dashed vertical stage divider.
   - Prefer reordering blocks (e.g., placing `L_out` between `JSD/PMI` and
     `Verify Gate`, directly aligning `Verify Gate` beneath `L_lat`) to achieve
     straight zero-bend arrows instead of wrap-around detours.

4. **Micro-chart alignment & descender/subscript clearance:**
   - When combining two stacked mini-distributions or micro-charts with a
     bracket (`]`) and horizontal arrow, set the bracket top/bottom to the
     exact vertical centers of the two input charts and align the horizontal
     arrow strictly with the vertical midpoint of the output chart.
   - Always reserve **`>= 6–8 px` of crisp white margin** below glyph
     descenders (`p, q, y`) and subscripts (`p̃_T`, `h_0^(k)`) before any
     shaded objective strip, box edge, or panel border.
   - Keep equal bottom breathing margins across sibling pillars sitting above
     a shared bottom formula strip.

---

## 5. Pixel QA Checklist

Inspect `diagram.png`, cropped zooms of **both** dense wire corridors **and**
micro-chart/formula-strip boundaries, and the compiled LaTeX page PNG against
every item below before declaring completion:

- [ ] **Layer-verified pure-vector & PDF audit:** `svg_tool.py lint --pdf diagram.pdf`
      confirms searchable live text, crisp vector geometry, zero `<filter>`
      rasterization, and every embedded raster corresponds strictly to an
      intentional domain photo/asset (never rely on path count alone).
- [ ] **Zero overlaps, grazing, or clipping:** No text, descender (`p, y`), or
      subscript touches or crowds a border, shaded formula strip (`>= 6–8 px`
      vertical clearance), arrow tip, or adjacent label.
- [ ] **Micro-chart & bracket midpoint precision:** Every bracket (`]`),
      operator circle (`⊖`, `⊕`), and connecting arrow is optically and
      mathematically centered against its flanking histograms/blocks.
- [ ] **Zero wire bugs:** No two signals merge onto one segment; no dashed
      stage divider is erased by a label halo; all arrowheads point cleanly to
      their exact targets.
- [ ] **Ruler alignment:** Paired input images (e.g., real vs. blank) have
      identical pixel dimensions; rows/columns share exact tops, bottoms, and
      axes; bottom legend is symmetrically centered.
- [ ] **Semantic fidelity:** Architecture labels (`Attention` vs. `SSM`),
      symbols, and input/label routing match the paper text 100%, with zero
      undefined variables.
- [ ] **Print legibility, spatial balance & page budget:** All text is clearly
      readable at 100% zoom (`>= 4.6 pt` printed, never microscopic), spatial
      distribution across stages is balanced with zero awkward empty voids, and
      total main-text page count stays strictly within the conference limit.
