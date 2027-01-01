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
- **Recommended canvas:** `1080 × 480–520 px` (`scale = 486 / 1080 = 0.45×`).
- **Stage headers (`(I)–(IV)` & section titles):** `14.5–15.5 px` → `6.5–7.0 pt` printed.
- **Module titles, math equations, legend:** `12.5–14.5 px` → `5.6–6.5 pt` printed.
- **Micro-labels (`Attention`, `FFN`, bar ticks, gate tags):** **`>= 10.2–11.5 px`** → **`>= 4.6–5.2 pt`** printed (**never shrink readable text below `4.5 pt` printed**; only math subscripts/superscripts may sit at `8.0–9.0 px`).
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

---

## 5. Pixel QA Checklist

Inspect `diagram.png`, cropped dense-junction zooms, and the compiled LaTeX
page PNG against every item below before declaring completion:

- [ ] **Zero `<filter>` rasterization:** `svg_tool.py lint` passes and `export`
      reports crisp vector drawings (`drawings > 50`, `images <=` number of
      intentional embedded photos).
- [ ] **Zero overlaps or clipping:** No text touches a border, arrow tip, or
      adjacent label; no subscript/superscript collides across lines.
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
