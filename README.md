# topconf-paper-figure

<p align="center">
  <b>English</b> | <a href="README_CN.md">简体中文</a>
</p>

> **Zero-AI-Look, Print-Scale-Exact, Pure-Vector Architecture & Pipeline Diagrams for Top ML/CV/NLP Conferences (ICML · NeurIPS · ICLR · CVPR · ACL)**
>
> **专为顶会论文打造的「零 AI 味」纯矢量主架构图 / 流程图 Agent Skill（可编辑 `.svg` → 100% 无损矢量 `.pdf` + 强制像素级自查闭环）**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Agent Skill](https://img.shields.io/badge/Agent%20Skill-SKILL.md-1B6B5F.svg)](SKILL.md)
[![Pure Vector](https://img.shields.io/badge/Export-100%25%20Vector%20SVG%20%E2%86%92%20PDF-4A3F8C.svg)](scripts/svg_tool.py)

![Showcase 1: Multi-Scale Open-Vocab Grounding & Mask — Layout A (Top Macro Spine + Bottom Twin Micro Panels)](examples/demo_pipeline.png)
*Example 1 — Layout A: Top Macro Spine + Bottom Micro Anatomy ([`examples/build_demo_pipeline.py`](examples/build_demo_pipeline.py)): Multi-scale open-vocabulary grounding & referring mask segmentation (`Swin/ViT + FPN P3–P5 -> N×Bi-Fusion -> Top-K Query Selector -> Decoder -> Dynamic Mask Z_obj ⊗ P3 & Box/Class Heads`), real tabletop photo with translucent mask + bounding box, `4×4` patch-word attention matrix + residual cross-attention block, Hungarian bipartite matching graph, and multi-task GIoU/Mask objective (`188` pure vector paths + 1 scene photo, `0` raster filters).*

![Showcase 2: 4-Scale Hybrid CNN–ViT Brain MRI U-Net — Layout B (Left Macro + Right Micro)](examples/medical_pipeline.png)
*Example 2 — Layout B: Left Macro Spine + Right Micro Dissection ([`examples/build_medical_pipeline.py`](examples/build_medical_pipeline.py)): 4-scale hybrid CNN–Transformer U-Net (`Enc 1–3 -> 3D Swin-ViT Bottleneck -> Dec 3–1`) with 3 spatial attention skip gates (`⊕`), multi-scale deep supervision taps (`ŷ₁, ŷ₂, ŷ₃`), real axial FLAIR MRI lesion mask + epistemic uncertainty halo (`Û`), residual skip-gating block, and overlapping Venn Dice + Hausdorff boundary distance (`d_H`) geometry (`142` vector paths + 1 MRI slice, `0` filters).*

![Showcase 3: FiLM-Conditioned 3D Visuomotor Diffusion Policy with CFG — Layout C (Clean Horizontal Flow)](examples/agent_pipeline.png)
*Example 3 — Layout C: Clean Horizontal Flow ([`examples/build_agent_pipeline.py`](examples/build_agent_pipeline.py)): Embodied 3D visuomotor diffusion policy with hero 3D robot VLA conditioner (`2D+3D Fusion`, `Horizon Window`, `FiLM Proj φ`), multi-view RGB + 3D point-cloud + 6-DoF joint inputs, `N×Diffusion DiT` iterative DDIM denoising (`T -> 0`), classifier-free guidance (`CFG`) vector steering + noise decay schedule, and 6-DoF end-effector trajectory + gripper aperture closed-loop control (`136` vector paths + 2 assets, `0` filters).*

![v2.0 Pure-Vector Scientific Primitives & Style 2 Containers](examples/primitives_gallery.png)
*Built-in Pure-Vector Scientific Primitives — Sheet 1 ([`references/svg_primitives.py`](references/svg_primitives.py) · [`examples/build_primitives_gallery.py`](examples/build_primitives_gallery.py)): 3D feature/quantized/wireframe voxel cubes, trapezoid Encoders/Decoders with embedded corner `❄️`/`🔥` badges, LoRA hourglass bowties, Gaussian priors & downhill energy landscapes, inline Visual Equations with 2D matrix heatmaps (`full`, `lower_tri`, `diag`, `block_diag`), continuous slider gates, special-token strips, two-tier macro/micro arrows, and Style 2 soft academic banner containers (`346` pure vector paths, `0` bitmaps, `0` filters).*

![v3.0 Full-Spectrum LLM Pure-Vector Primitives Catalog](examples/llm_primitives_catalog.png)
*Built-in v3.0 Full-Spectrum LLM Pure-Vector Primitives — Sheet 2 ([`examples/build_llm_primitives_catalog.py`](examples/build_llm_primitives_catalog.py)): 20 LLM-specific pure-vector primitives grounded in accepted NeurIPS / ICML / ICLR / ACL figures — Causal / Sink+Window / Flash-Tiled attention masks, RoPE/MrRoPE spectrum, Mamba/SSD chunked matrices, Top-k MoE + Shared Expert + inline softmax router, StreamingLLM & PagedAttention KV-cache grids, Speculative Decoding verification strips, 2:4 pruning grids, SRAM ↔ HBM memory walls, GRPO group rollouts, MCTS/ToT search trees, DPO preference forks, Dual-PDF fusion, Chunks → Vector DB → GraphRAG KGs, Agent tool pills + ReAct cyclic loops, interleaved multimodal token ribbons, and embedded diagnostic mini-plots (`503` pure vector paths, `0` bitmaps, `0` filters).*

---

## Why This Skill? / 为什么做这个 Skill？

Most AI-generated architecture diagrams immediately scream **"AI-made SaaS dashboard"**: oversized rounded bento cards, drop shadows that rasterize into blurry tiles in PDF, rainbow arrows, overloaded hyperparameter soup inside boxes, and tiny `3 pt` text once LaTeX scales the figure to `\textwidth`.

**`topconf-paper-figure`** turns authentic human-drafted Oral / Best-Paper vector conventions into an executable Agent Skill:

- **6-Pattern Top-Conference Layout Matrix (Layouts A–F)**：Never forces every paper into one rigid box grid — selects across **A (Top Macro Spine + Bottom Twin Micro)**, **B (Left Macro + Right Micro Zoom-In)**, **C (Compact Horizontal Flow)**, **D (Top Overview/Inference + Bottom 2-Stage Training)**, **E (Top Full-Width Spine + Bottom Module/Evolution Strip)**, and **F (Vertical Multi-Column Swimlanes)** using a built-in Paper-Type Quick-Select Table.
- **48 Pure-Vector Scientific & Full-Spectrum LLM Primitives + Inline Visual Equations（48 个全方向 LLM/科学纯矢量原语 + 视觉化公式）**：Grounded in real accepted NeurIPS / ICML / ICLR / ACL diagrams across **all 8 LLM directions** — Attention/RoPE/FlashAttention, Sparse MoE & Mamba/SSM, KV-Cache (`StreamingLLM`/`PagedAttention`) & SRAM/HBM walls, Speculative Decoding & 2:4 Sparsity/Quantization, RLHF/DPO/GRPO & MCTS/ToT search trees, RAG/Vector DB/GraphRAG, Role-Aware ReAct/Tool-Use Agents (`agent_mark`, `calculator`/`tool` pills), and Interleaved Multimodal Ribbons + Schematic/Measured Mini-Plots — plus 3D cubes, decoupled `module_block`/trapezoid Enc/Dec with validated corner `❄️`/`🔥` badges, directed LoRA bowties, and inline symmetric/measured matrix-heatmap visual equations.
- **Gallery-Matched Style Emulation（从顶会图库精准匹配仿照风格）**：Actively browses [topconf-paper-figure-gallery.cn](https://topconf-paper-figure-gallery.cn/) at design time to select 1–2 published CVPR / ICML / NeurIPS diagrams whose structural topology best matches your paper's method, then emulates their visual grammar without copying unrelated content.
- **Dual Authentic Academic Styles — Zero AI Look（双风格去 AI 味）**：Supports both **Style 1 (Crisp Technical, `rx <= 3`, ICML/NeurIPS favorite)** and **Style 2 (Soft Academic Container, `rx = 8–10` outer `stage_banner_box` + flat pastel header bands + thick neutral `block_arrow` macro connectors, CVPR/AAAI/MICCAI/IJCV favorite)**, while strictly forbidding `<filter>` drop shadows, neon gradients, and empty SaaS text cards.
- **Strict Semantic Color Unification（同物同色、异物异色）**：Every muted pastel maps 1-to-1 to a single semantic role (Frozen Backbone = Sky Blue, Trainable Adapter = Soft Rose, Counterfactual Contrast = Warm Amber, Sibling Loss Blocks = Soft Lavender, Merged Deployed Model = Soft Teal), backed by a centered single-row legend.
- **0.5-Second Conceptual Clarity, Concrete Domain Anchors & Pure-Vector Mascots**：Replaces abstract `"Input x"` placeholders with concrete domain scenarios (real VQA photos & Q/A pairs for Vision/VLMs, real MRI/CT slices & ECG waves for Medical AI, prominent robot/fox mascots & concrete tasks for Agent papers), paired with intuitive `✓/✗` gates and visibly sized (`1.2–1.5×`) pure-vector academic mascots (`owl`, `cat`, `fox`, `robot`, `teacher`, `student`, `doctor`, `❄`, `🔥`, `🛡`, `⚡`).
- **Compact Spatial Budget & 3-Tier Visual Weight Hierarchy（紧凑少留白 + 创新点 3 级视觉高亮）**：Targets compact **`1080 × 445–475 px`** two-column canvases (`10–12 px` padding, `8–14 px` gaps) paired with an automated `svg_tool.py density` whitespace checker, while elevating **Tier 1 core innovations** via enlarged `1.35×–1.6×` focal footprints, bold `1.8–2.2 px` double-halo frames (`highlight_frame` / `highlight=True`), and bold `1.9 px` main-spine arrows so reviewers spot the key contribution in 0.5 seconds.
- **Lossless Vector Export, Placement-Aware Audit + Mandatory Pixel QA（无损矢量导出 + 嵌套缩放/单双栏审计 + 强制逐像素验收）**：Includes `scripts/svg_tool.py` & `scripts/svg_audit.py` with automatic cross-platform fallback (macOS/Linux/Windows `Chrome / Edge / Chromium → Inkscape → rsvg-convert → CairoSVG`), full `viewBox` + nested `<g transform>` print-size propagation (`--width 220 --width-source columnwidth --strict`), PDF searchable-text & raster-layer verification (`--pdf`), high-DPI PNG rendering, zoomed wire-junction crops, compiled LaTeX page-count checking, and a 33-test regression suite ([`docs/VALIDATION.md`](docs/VALIDATION.md)).

---

## Quick Install / 一键安装

Compatible with **Antigravity, Claude Code, Codex, Gemini CLI, OpenCode**, and any agent supporting standard `SKILL.md`:

```bash
# Antigravity (global)
git clone https://github.com/Tai-Jing/topconf-paper-figure ~/.gemini/config/skills/topconf-paper-figure

# Claude Code (global)
git clone https://github.com/Tai-Jing/topconf-paper-figure ~/.claude/skills/topconf-paper-figure

# Codex (global)
git clone https://github.com/Tai-Jing/topconf-paper-figure ~/.agents/skills/topconf-paper-figure

# Gemini CLI (global)
git clone https://github.com/Tai-Jing/topconf-paper-figure ~/.gemini/skills/topconf-paper-figure

# OpenCode (global)
git clone https://github.com/Tai-Jing/topconf-paper-figure ~/.config/opencode/skills/topconf-paper-figure
```

Or install project-locally inside any paper workspace:

```bash
git clone https://github.com/Tai-Jing/topconf-paper-figure .agents/skills/topconf-paper-figure
```

---

## Repository Structure / 目录结构

```text
topconf-paper-figure/
├── SKILL.md                        # Agent skill workflow, hard rules, and QA protocol
├── references/
│   ├── style_guide.md              # Anti-AI grammar, semantic palette, print-scale math & QA checklist
│   ├── figure_decisions.md         # Purpose triage, fair aligned comparisons & evidence rules
│   ├── figure_plan.py              # Contracts for figure purpose, aligned panels & traceable excerpts
│   └── svg_primitives.py           # 48 pure-vector SVG components (3D slices, LLM primitives, micro-icons)
├── scripts/
│   ├── svg_tool.py                 # CLI: lint, export (auto-fallback), render-png, density, zoom, check-pdf
│   └── svg_audit.py                # Placement-aware SVG transform/font & PDF layer inspector
├── tests/
│   └── test_acceptance.py          # 33 automated acceptance & regression checks (T01–T09)
└── examples/
    ├── assets/                     # High-contrast royalty-free domain visual anchors (tabletop photo, FLAIR MRI, 3D robot)
    ├── build_demo_pipeline.py      # Example 1 (Layout A · Vision/CV): Multi-Scale Open-Vocab Grounding & Mask
    ├── demo_pipeline.{svg,pdf,png} # Editable SVG, lossless vector PDF & high-DPI preview
    ├── build_medical_pipeline.py   # Example 2 (Layout B · Medical AI): 4-Scale Hybrid Swin-UNet + Deep Sup
    ├── medical_pipeline.{svg,pdf,png}
    ├── build_agent_pipeline.py     # Example 3 (Layout C · Robotics/VLA): FiLM-CFG 3D Diffusion Policy
    ├── agent_pipeline.{svg,pdf,png}
    ├── build_primitives_gallery.py     # Pure-Vector Scientific Primitives Showcase (Sheet 1)
    ├── primitives_gallery.{svg,pdf,png}
    ├── build_llm_primitives_catalog.py # v3.0 Full-Spectrum LLM Primitives Catalog (Sheet 2 · All 8 LLM Subfields)
    └── llm_primitives_catalog.{svg,pdf,png}
```

---

## CLI Utility (`scripts/svg_tool.py`)

Works with `uv run` (PEP 723 inline dependencies) or any Python 3.10+ environment (`pymupdf` & `pillow` for PNG/zoom/PDF checks; stdlib-only for `lint` & `export`):

```bash
# 1. Lint SVG for <filter> rasterization, oversized rx corners, nested transforms & print-scale typography
#    (For single-column figures, pass e.g.: --width 220 --width-source columnwidth --strict)
python3 scripts/svg_tool.py lint --input examples/demo_pipeline.svg --textwidth-pt 486

# 2. Export 100% lossless pure-vector PDF (auto-fallback: Chrome -> Inkscape -> rsvg-convert -> CairoSVG)
python3 scripts/svg_tool.py export --input examples/demo_pipeline.svg --output examples/demo_pipeline.pdf

# 3. Render high-DPI PNG & run automated spatial fill-density check (detects wasted whitespace voids)
python3 scripts/svg_tool.py render-png --input examples/demo_pipeline.pdf --output examples/demo_pipeline.png --dpi 260
python3 scripts/svg_tool.py density --input examples/demo_pipeline.png

# 4. Crop a dense wire corridor (normalized x0,y0,x1,y1) for millimeter-level alignment QA
python3 scripts/svg_tool.py zoom --input examples/demo_pipeline.png --box 0.34,0.0,0.62,1.0 --output /tmp/zoom_qa.png

# 5. Inspect compiled LaTeX paper page and verify main-text page boundary (e.g., ICML 8-page limit)
python3 scripts/svg_tool.py check-pdf --input main.pdf --page 5 --boundary-page 8 --output /tmp/page5.png
```

---

## Usage Prompt Example / 使用示例

Once installed, simply prompt your agent:

> Use `topconf-paper-figure` to design and draw the main architecture diagram (Figure 2) for my paper based on `chapters/methodology.tex`. Output editable `figures/pipeline.svg` and lossless `figures/pipeline.pdf`, recompile `main.pdf`, and verify pixel-level alignment and page budget.

Or in Chinese:

> 请使用 `topconf-paper-figure` 技能，先阅读我的 `chapters/methodology.tex` 核对架构名称与符号，帮我绘制一张顶会无 AI 味纯矢量主架构图（导出可编辑 `.svg` 和无损 `.pdf`），编译进论文并做高清图与局部放大图逐像素验收。

---

## License

MIT © [Tai-Jing](https://github.com/Tai-Jing)
