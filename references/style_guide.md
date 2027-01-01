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

### Layout Architecture Matrix (Single Spine + Macro–Micro vs. Horizontal)

Never force every paper into the same 4-column box grid. Pick the structural
pattern that gives a **1-second intuitive impression** while preserving
high-craft academic depth:

| Layout Pattern | Best Fit | Structure & Visual Rhythm |
|---|---|---|
| **A. Top Macro Spine + Bottom Twin Micro Panels** | Distillation, recurrent/looped compression, dual-objective methods | Top `(a)` carries one uninterrupted left-to-right main spine (inputs → physical core transformation → deployment); bottom `(b)` & `(c)` zoom cleanly into geometry, distributions, and gates via orthogonal dashed leaders |
| **B. Left Macro Overview + Right Micro Zoom-In** | Single-block innovations (novel attention, MoE router, calibration head) | Left ~58% shows the clean end-to-end spine (4–6 visual units); right ~42% expands the proposed mechanism in fine detail |
| **C. Compact 3–4 Stage Horizontal Flow** | Linear multimodal, medical triage, or multi-tool Agent pipelines | Uniform horizontal stages with concrete visual anchors (real photo / MRI / 3D robot), 1–2 focal micro-plots, and shaded right-hand deployment |

### Visual Morphology Over "Boxes Wrapping Text" (Fewer Boxes, Richer Intuition)

Scattered diagrams almost always suffer from **box-spam** (20+ tiny rectangles
wrapping text) and **pale edge micro-notes**. Replace redundant boxes with
expressive visual forms:

| Avoid (Scattered Box-Spam & Weak Micro-Text) | Use Instead (Morphology-First Academic Craft) |
|---|---|
| Identical rectangles differing only by `"× K"` vs `"× k"` text | Physical **3D layered slabs (`cycle_slab`)** showing longer/taller compute vs. shorter stack + crossed-out dashed ghost slab for skipped layers/cycles |
| Middleman summary boxes (`"Loss A"`, `"Loss B"`, `"Grad"`) duplicating sub-panels | Direct 3D tensor stacks flowing into crisp **operator circles (`⊖`, `⊕`)** that route straight to the zoomed-in panels `(b)` / `(c)` |
| Wide rectangular text boxes for intermediate references or nested speedup cards | Matching 3D tensor slices tapped directly from the backbone; subtle hairlines (`stroke-dasharray="3,2"`) instead of nested boxes-inside-boxes |
| Inner rectangular borders around vector geometry plots or final loss equations | Let geometric vector manifolds breathe directly on lightly tinted panels; highlight final objectives with **borderless soft-lavender strips** |
| Low-value edge micro-notes (`"Zoom-In:"`, `"direct exit"`, `"Answer"`, pale gray prose) | **Delete any text that adds no new information** beyond shapes/symbols; render all retained labels in crisp dark ink (`#1A1A1A` / `#2C3540`) |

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

## 1. Anti-AI Visual Rules (Hard Constraints)

| Avoid (AI / SaaS Dashboard Tells) | Use Instead (Authentic Academic Vector) |
|---|---|
| 2×3 rounded bento cards (`rx >= 10`) | Sharp corners or subtle technical chamfer (`rx = 1.5–3.0`) |
| Colored card header bars & drop shadows | Pure `#FFFFFF` canvas, flat crisp `#1A1A1A` strokes (`0.9–1.15 pt`), zero `<filter>` |
| Dark CTA pill buttons & status badges | Clean editorial text boxes or thin bordered technical callouts |
| Rainbow arrows (every wire a different color) | Pure black `#1A1A1A` orthogonal 90° arrows; reserve at most 1 accent color for backprop/gradient flow |
| Verbose micro-copy ("No router · No overhead...") | Visual cues (`K−k skip`, `✓`/`✗` table) + one concise metric punchline |
| Raw OS emojis (inconsistent cross-platform fonts) | Hand-crafted pure-vector SVG micro-icons (`svg_primitives.py`) |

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

## 3. Print-Scale Typography & Balanced Spatial Density

Calculate the exact printed scale factor **before** choosing SVG coordinates:

$$\text{scale} = \frac{\text{LaTeX } \backslash\text{textwidth (pt)}}{\text{SVG width (px)} \times 0.75} \quad \text{or directly} \quad \text{pt}_{\text{printed}} \approx \text{px}_{\text{svg}} \times \frac{\backslash\text{textwidth (pt)}}{\text{SVG width (px)}}$$

For **ICML / CVPR / ACL two-column** (`\textwidth = 6.75 in = 486 pt`):
- **Recommended canvas:** `1080 × 480–512 px` (`scale = 486 / 1080 = 0.45×`).
- **Panel / stage headers (`(a)–(c)` or `(I)–(IV)`):** **`15.5–16.5 px`** → **`7.0–7.4 pt`** printed.
- **Core equations & primary vector/math symbols:** **`15.0–17.0 px`** → **`6.8–7.6 pt`** printed (effortlessly legible at 100% zoom without zooming in!).
- **Module titles, gate rows, bottom legend:** **`13.0–14.5 px`** → **`5.8–6.5 pt`** printed.
- **Smallest body labels (`Cycle 1`, `Blank`, bar ticks, tags):** **`>= 11.5–12.5 px`** → **`>= 5.2–5.6 pt`** printed (**avoid sub-`11 px` body text**; only math subscripts/superscripts sit at `8.5–10.5 px`).
- **Academic mascots & vector icons (`owl`, `cat`, `fox`, `robot`, `doctor`, `❄`, `🛡`, `⚡`):** Size visibly at **`scale = 1.20–1.50`** (`~18–26 px` on a `1080 px` canvas) so character expressions and icons stay crisp and recognizable at print scale rather than turning into tiny specks.
- **Balanced spatial density (no excessive empty whitespace):**
  - Allocate column widths and vertical heights proportionally to each stage's
    content so every zone feels cohesive and visually balanced — **avoid large
    empty dead zones** inside stages or between rows.
  - When a stage looks sparse, tighten canvas height/column width or enlarge
    typography and visual micro-diagrams rather than leaving empty voids.
  - Keep consistent inter-block breathing gaps (`10–16 px`) so the figure is
    neither cramped nor hollow.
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

- [ ] **Zero `<filter>` rasterization:** `svg_tool.py lint` passes and `export`
      reports crisp vector drawings (`drawings > 50`, `images <=` number of
      intentional embedded photos).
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
