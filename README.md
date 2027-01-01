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

![Showcase 1: Vision-Language Depth Compression — Macro-Micro Morphology-First Layout](examples/demo_pipeline.png)
*Example 1 — Layout A: Macro Spine + Micro Zoom-In ([`examples/build_demo_pipeline.py`](examples/build_demo_pipeline.py)): Single left-to-right visual spine with 3D stacked depth slabs (`32L -> 8L` + crossed-out `−24L` ghost), direct `⊖` operators replacing middleman summary boxes, unboxed vector geometry, generous `~7.5 pt` printed equations, and real VQA scene photo (`247` pure vector paths + 1 scene photo, `0` raster filters).*

![Showcase 2: Medical Imaging (FLAIR MRI) & Clinical ECG — Layout B (Left Macro + Right Micro)](examples/medical_pipeline.png)
*Example 2 — Layout B: Left Macro Spine + Right Micro Calibration ([`examples/build_medical_pipeline.py`](examples/build_medical_pipeline.py)): Realistic axial FLAIR Brain MRI with crisp vector lesion ROI ring + clinical millimeter-grid ECG strip, 3D frozen encoder slabs, Fox Top-2 sparse MoE fan-out with crossed-out idle experts, unboxed `4×4` similarity heatmap, symbolic Modality Quality Gate, and large `16.4 px` borderless objective strip (`186` vector paths + 1 MRI slice, `0` filters).*

![Showcase 3: Autonomous Tool-Augmented LLM Agent — Layout C (Horizontal Flow, Morphology-First)](examples/agent_pipeline.png)
*Example 3 — Layout C: Clean Horizontal Flow ([`examples/build_agent_pipeline.py`](examples/build_agent_pipeline.py)): Hero 3D AI researcher robot centerpiece, concrete `sales.csv` table, adaptive Fox tool router with dark Python terminal / web sandbox and crossed-out idle SQL DB, unboxed step-credit chart & live YoY growth deliverable, and large `16.0 px` borderless `ℒ_agent` objective (`141` vector paths + 1 robot visual anchor, `0` filters).*

---

## Why This Skill? / 为什么做这个 Skill？

Most AI-generated architecture diagrams immediately scream **"AI-made SaaS dashboard"**: oversized rounded bento cards, drop shadows that rasterize into blurry tiles in PDF, rainbow arrows, overloaded hyperparameter soup inside boxes, and tiny `3 pt` text once LaTeX scales the figure to `\textwidth`.

**`topconf-paper-figure`** turns authentic human-drafted Oral / Best-Paper vector conventions into an executable Agent Skill:

- **Flexible Layout Architecture (Single Spine + Macro–Micro or Horizontal)**：Never forces every paper into a rigid 4-column box grid — chooses between **Layout A (Top Macro Spine + Bottom Twin Micro Dissections)**, **Layout B (Left Macro Overview + Right Micro Zoom-In)**, or **Layout C (Compact 3–4 Stage Horizontal Flow)** so non-experts grasp the method in 0.5 seconds while reviewers see full technical depth.
- **Visual Morphology Over Box-Spam & Ruthless Text Pruning（形态代框 + 去冗余弱字）**：Replaces scattered text-wrapped boxes with expressive visual structures (`cycle_slab` 3D depth stacks, crossed-out dashed ghost skip slabs, direct `⊖`/`⊕` operator circles, unboxed geometric manifolds, and borderless objective highlight strips), deletes low-value edge micro-notes, and renders large, high-contrast formulas (`15–17 px`, `~7 pt` printed) legible at 100% zoom.
- **Gallery-Matched Style Emulation（从顶会图库精准匹配仿照风格）**：Actively browses [topconf-paper-figure-gallery.cn](https://topconf-paper-figure-gallery.cn/) at design time to select 1–2 published CVPR / ICML / NeurIPS diagrams whose structural topology best matches your paper's method, then emulates their visual grammar (framing, stroke hierarchy, pastel balance, block idioms) without copying unrelated content.
- **Zero AI / Dashboard Look（彻底去 AI 味）**：Pure white canvas, crisp `#1A1A1A` technical linework, sharp or micro-chamfered corners (`rx <= 3`), strictly 90° orthogonal routing, and zero `<filter>` drop shadows.
- **Strict Semantic Color Unification（同物同色、异物异色）**：Every muted pastel maps 1-to-1 to a single semantic role (Frozen Backbone = Sky Blue, Trainable Adapter = Soft Rose, Counterfactual Contrast = Warm Amber, Sibling Loss Blocks = Soft Lavender, Merged Deployed Model = Soft Teal), backed by a centered single-row legend.
- **0.5-Second Conceptual Clarity, Concrete Domain Anchors & Pure-Vector Mascots**：Replaces abstract `"Input x"` placeholders with concrete domain scenarios (real VQA photos & Q/A pairs for Vision/VLMs, real MRI/CT slices & ECG waves for Medical AI, prominent robot/fox mascots & concrete tasks for Agent papers), paired with intuitive `✓/✗` gates and visibly sized (`1.2–1.5×`) pure-vector academic mascots (`owl`, `cat`, `fox`, `robot`, `teacher`, `student`, `doctor`, `❄`, `🔥`, `🛡`, `⚡`).
- **Print-Scale Exactness, Readable Font Floor & Balanced Spatial Layout**：Calibrates SVG canvas dimensions directly to `\textwidth` (`1080 × 480–520 px` for `6.75 in` two-column venues) so main labels print at `5.5–7.5 pt` and micro-labels stay `>= 4.6–5.2 pt`, while balancing module proportions evenly with **no awkward empty voids** and no page-budget overflow.
- **Lossless Vector Export + Mandatory Pixel QA（无损矢量导出 + 强制逐像素验收）**：Includes `scripts/svg_tool.py` with automatic cross-platform fallback (`Chrome / Chromium → Inkscape → rsvg-convert → CairoSVG`), automatic `<filter>` rasterization linting, high-DPI PNG rendering, zoomed wire-junction crops, and compiled LaTeX page-count checking.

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
│   └── svg_primitives.py           # Pure-vector SVG components (3D slices, hatches, arrows, micro-icons)
├── scripts/
│   └── svg_tool.py                 # CLI: lint, export (auto-fallback), render-png, zoom, check-pdf
└── examples/
    ├── assets/                     # High-contrast royalty-free domain visual anchors (VQA photo, FLAIR MRI, 3D robot)
    ├── build_demo_pipeline.py      # Example 1 (Vision/VLM): Real VQA scene Teacher–Student Distillation
    ├── demo_pipeline.{svg,pdf,png} # Editable SVG, lossless vector PDF & high-DPI preview
    ├── build_medical_pipeline.py   # Example 2 (Medical AI): Brain FLAIR MRI + Clinical ECG Multimodal MoE
    ├── medical_pipeline.{svg,pdf,png}
    ├── build_agent_pipeline.py     # Example 3 (LLM Agent): Hero Robot + Tool Sandbox + Verifier
    └── agent_pipeline.{svg,pdf,png}
```

---

## CLI Utility (`scripts/svg_tool.py`)

Works with `uv run` (PEP 723 inline dependencies) or any Python 3.10+ environment (`pymupdf` & `pillow` for PNG/zoom/PDF checks; stdlib-only for `lint` & `export`):

```bash
# 1. Lint SVG for <filter> rasterization, oversized rx corners, and print-scale typography
python3 scripts/svg_tool.py lint --input examples/demo_pipeline.svg --textwidth-pt 486

# 2. Export 100% lossless pure-vector PDF (auto-fallback: Chrome -> Inkscape -> rsvg-convert -> CairoSVG)
python3 scripts/svg_tool.py export --input examples/demo_pipeline.svg --output examples/demo_pipeline.pdf

# 3. Render high-DPI PNG for visual inspection
python3 scripts/svg_tool.py render-png --input examples/demo_pipeline.pdf --output examples/demo_pipeline.png --dpi 260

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
