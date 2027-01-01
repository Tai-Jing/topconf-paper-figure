#!/usr/bin/env python3
"""Generate Example 1: Open-Vocabulary Visual Grounding (Layout A: Top Macro Spine + Bottom Twin Micro Panels).

Classic CVPR-style computer vision architecture showcasing:
  - Top Macro Spine (a): Real tabletop scene photo (with red bounding box on target mug) + text query
    -> Dual 3D Encoder Slabs (ViT + Text Transformer) -> Cross-Modal Fusion Stack -> Grounded Box & Mask Output.
  - Bottom Left Micro Panel (b): Unboxed 4x4 Patch-to-Word Cross-Attention Heatmap + large Scaled Dot-Product Attention formula.
  - Bottom Right Micro Panel (c): Unboxed GIoU Box Convergence Diagram + Region-Text Similarity Bars + large borderless objective.
  - 100% pure-vector SVG (zero <filter> tags) + 1 royalty-free tabletop photo, calibrated to 1080 x 506 px.
"""
from __future__ import annotations

import base64
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "references"))

from svg_primitives import (  # noqa: E402
    PALETTE as P,
    cycle_slab,
    icon_bolt,
    icon_cat,
    icon_flame,
    icon_owl,
    icon_snowflake,
    op_circle,
    standard_defs,
    tensor_slices,
)


def _img_data_uri(path: Path) -> str:
    b64 = base64.b64encode(path.read_bytes()).decode("ascii")
    mime = "image/png" if path.suffix.lower() == ".png" else "image/jpeg"
    return f"data:{mime};base64,{b64}"


def build_demo_svg() -> str:
    ink = P["ink"]
    sub = "#2C3540"
    vqa_uri = _img_data_uri(Path(__file__).resolve().parent / "assets" / "vqa_scene.jpg")

    # Visual & text token patches beneath input image
    tok_vis = "".join(
        f'<rect x="{26+i*12.5:.1f}" y="138" width="10.2" height="10.2" rx="1" fill="url(#hatch-blue)" stroke="{ink}" stroke-width="0.75"/>'
        for i in range(5)
    )
    tok_txt = "".join(
        f'<rect x="{32+i*12.5:.1f}" y="202" width="10.2" height="10.2" rx="1" fill="url(#hatch-slate)" stroke="{ink}" stroke-width="0.75"/>'
        for i in range(4)
    )

    # Panel (b) Left: Unboxed 4x4 Patch-to-Word Cross-Attention Matrix
    row_lbls = ["Mug", "Apple", "Lemon", "Desk"]
    col_lbls = ["Find", "the", "red", "mug"]
    attn_w = [
        [0.18, 0.12, 0.88, 0.96],
        [0.14, 0.10, 0.22, 0.18],
        [0.12, 0.10, 0.16, 0.14],
        [0.10, 0.14, 0.12, 0.10],
    ]
    attn_svg = []
    gx0, gy0, step = 92.0, 298.0, 27.0
    for r, rlbl in enumerate(row_lbls):
        attn_svg.append(
            f'<text x="{gx0-8:.1f}" y="{gy0+r*step+16.5:.1f}" text-anchor="end" font-family="Helvetica, Arial, sans-serif" font-size="12.0" font-weight="700" fill="{ink}">{rlbl}</text>'
        )
        for c in range(4):
            w = attn_w[r][c]
            fill = P["blue_deep"] if w > 0.75 else (P["blue_mid"] if w > 0.30 else P["blue_f"])
            attn_svg.append(
                f'<rect x="{gx0+c*step:.1f}" y="{gy0+r*step:.1f}" width="24.0" height="24.0" rx="1.5" fill="{fill}" stroke="{ink}" stroke-width="0.7"/>'
            )
    for c, clbl in enumerate(col_lbls):
        attn_svg.append(
            f'<text x="{gx0+c*step+12.0:.1f}" y="{gy0+4*step+15.0:.1f}" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.8" font-style="italic" font-weight="700" fill="{ink}">{clbl}</text>'
        )

    # Panel (c) Right: Region-Text Cosine Similarity Bars
    sim_bars = [
        ("red mug", 0.95, P["teal_deep"]),
        ("apple", 0.22, P["blue_mid"]),
        ("lemon", 0.15, P["slate_f"]),
    ]
    sim_svg = []
    for i, (lbl, v, col) in enumerate(sim_bars):
        ry = 314 + i * 31
        bw = v * 124.0
        sim_svg.append(
            f'<text x="822" y="{ry+12.5}" font-family="Helvetica, Arial, sans-serif" font-size="12.4" font-weight="700" fill="{ink}">{lbl}</text>'
            f'<rect x="886" y="{ry}" width="128" height="16" rx="1.8" fill="#F1F5F9" stroke="{P["gray_line"]}" stroke-width="0.65"/>'
            f'<rect x="886" y="{ry}" width="{bw:.1f}" height="16" rx="1.8" fill="{col}" stroke="{ink}" stroke-width="0.8"/>'
            f'<text x="1046" y="{ry+12.5}" text-anchor="end" font-family="Times New Roman, serif" font-size="12.8" font-weight="700" fill="{ink}">{v:.2f}</text>'
        )

    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="506" viewBox="0 0 1080 506">
  <defs>
    {standard_defs()}
    <clipPath id="clip-scene-in"><rect x="24" y="44" width="84" height="84" rx="2.5"/></clipPath>
    <clipPath id="clip-scene-out"><rect x="814" y="54" width="96" height="96" rx="2.5"/></clipPath>
  </defs>
  <rect width="1080" height="506" fill="#FFFFFF"/>

  <!-- PANEL (a): TOP MACRO SPINE — OPEN-VOCABULARY VISUAL GROUNDING -->
  <g id="layer-macro-frame">
    <rect x="786" y="10" width="282" height="218" fill="#F4FBF8"/>
    <rect x="12" y="10" width="1056" height="218" rx="3" fill="none" stroke="{ink}" stroke-width="1.05" stroke-dasharray="5,3"/>
    <line x1="786" y1="10" x2="786" y2="228" stroke="{ink}" stroke-width="1.25" stroke-dasharray="6,3.5"/>

    <text x="24" y="30" font-family="Times New Roman, serif" font-size="16.2" font-weight="700" fill="{P['blue_deep']}">(a) Open-Vocabulary Grounding Pipeline</text>
    <text x="927" y="30" text-anchor="middle" font-family="Times New Roman, serif" font-size="16.2" font-weight="700" fill="{P['teal_deep']}">Grounded Output</text>
  </g>

  <!-- ZONE A1: REAL SCENE INPUT + TEXT QUERY -->
  <g id="layer-inputs">
    <image href="{vqa_uri}" x="24" y="44" width="84" height="84" preserveAspectRatio="xMidYMid slice" clip-path="url(#clip-scene-in)"/>
    <rect x="24" y="44" width="84" height="84" rx="2.5" fill="none" stroke="{ink}" stroke-width="1.15"/>
    {tok_vis}

    <rect x="24" y="162" width="104" height="34" rx="2.2" fill="{P['slate_f']}" stroke="{ink}" stroke-width="1.0"/>
    <text x="76" y="183.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.2" font-style="italic" font-weight="700" fill="{ink}">“Find red mug”</text>
    {tok_txt}

    <path d="M 108,86 L 160,86" fill="none" stroke="{ink}" stroke-width="1.3" marker-end="url(#arr)"/>
    <path d="M 128,179 L 160,179" fill="none" stroke="{ink}" stroke-width="1.3" marker-end="url(#arr)"/>
  </g>

  <!-- ZONE A2: DUAL 3D ENCODER SLABS -> CROSS-MODAL FUSION STACK -> DECODER QUERIES -->
  <g id="layer-core">
    <!-- Vision Backbone Slab -->
    {icon_owl(178, 47, scale=1.18)}
    {icon_snowflake(254, 47, r=5.0)}
    {cycle_slab(164, 60, 102, 50, P["blue_f"], "Image ViT", 'F<tspan dy="2" font-size="10.0" font-style="normal">vis</tspan>')}

    <!-- Text Backbone Slab -->
    {icon_cat(178, 141, fill=P["amber_f"], scale=1.18)}
    {icon_snowflake(254, 141, r=5.0)}
    {cycle_slab(164, 154, 102, 50, P["amber_f"], "Text Enc.", 'F<tspan dy="2" font-size="10.0" font-style="normal">txt</tspan>', stroke=P["amber_deep"])}

    <!-- Orthogonal Fusion into Cross-Modal Operator -->
    <path d="M 272,85 L 302,85 L 302,118 L 320,118" fill="none" stroke="{P['blue_deep']}" stroke-width="1.3" marker-end="url(#arr-navy)"/>
    <path d="M 272,179 L 302,179 L 302,144 L 320,144" fill="none" stroke="{P['amber_deep']}" stroke-width="1.3" marker-end="url(#arr-amber)"/>

    <!-- Stacked Cross-Modal Fusion Blocks (N Layers, Trainable Rose) -->
    {icon_flame(420, 68)}
    <text x="378" y="73" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="12.6" font-weight="700" fill="{P['rose_deep']}">N Layers</text>
    {cycle_slab(324, 84, 108, 76, P["rose_f"], "Cross-Attn", 'Q<tspan dy="2" font-size="9.6" font-style="normal">vis</tspan><tspan dy="-2"> ↔ K</tspan><tspan dy="2" font-size="9.6" font-style="normal">txt</tspan>', stroke=P["rose_deep"])}

    <path d="M 438,122 L 468,122" fill="none" stroke="{ink}" stroke-width="1.35" marker-end="url(#arr)"/>

    <!-- Multi-Scale Object Queries 3D Stack -->
    {cycle_slab(472, 84, 102, 76, P["blue_f"], "DETR Dec.", 'Z<tspan dy="2" font-size="9.8" font-style="normal">obj</tspan>', with_lora=False)}

    <path d="M 580,122 L 614,122" fill="none" stroke="{ink}" stroke-width="1.35" marker-end="url(#arr)"/>

    <!-- Output Head Tensor Stacks: Box Coords + Region Embeddings -->
    <path d="M 614,122 L 614,82 L 634,82" fill="none" stroke="{P['rose_deep']}" stroke-width="1.25" marker-end="url(#arr-rose)"/>
    <path d="M 614,122 L 614,158 L 634,158" fill="none" stroke="{P['blue_deep']}" stroke-width="1.25" marker-end="url(#arr-navy)"/>
    <circle cx="614" cy="122" r="2.8" fill="{ink}"/>

    {tensor_slices(638, 66, 72, 32, P["rose_f"],
                   f'<text x="674" y="87" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.8" font-weight="700" font-style="italic" fill="{ink}">b̂ <tspan font-style="normal" font-size="11.6">(box)</tspan></text>')}
    {tensor_slices(638, 142, 72, 32, P["blue_f"],
                   f'<text x="674" y="163" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.8" font-weight="700" font-style="italic" fill="{ink}">v<tspan dy="2" font-size="9.6" font-style="normal">i</tspan><tspan dy="-2" font-style="normal" font-size="11.6"> (emb)</tspan></text>')}

    <!-- Forward wire into Grounded Output Zone -->
    <path d="M 716,82 L 748,82 L 748,102 L 808,102" fill="none" stroke="{ink}" stroke-width="1.3" marker-end="url(#arr)"/>
    <path d="M 716,158 L 748,158 L 748,102" fill="none" stroke="{ink}" stroke-width="1.2"/>

    <!-- Clean Orthogonal Zoom Leaders down to Panel (b) and Panel (c) -->
    <path d="M 378,160 L 378,244" fill="none" stroke="{P['blue_deep']}" stroke-width="1.3" stroke-dasharray="4,2.5" marker-end="url(#arr-navy)"/>
    <path d="M 674,174 L 674,244" fill="none" stroke="{P['amber_deep']}" stroke-width="1.3" stroke-dasharray="4,2.5" marker-end="url(#arr-amber)"/>
  </g>

  <!-- ZONE A3: GROUNDED DETECTION OUTPUT (TEAL ZONE) -->
  <g id="layer-output">
    <!-- Real scene photo with crisp glowing bounding box tightly around the red mug! -->
    <image href="{vqa_uri}" x="814" y="54" width="96" height="96" preserveAspectRatio="xMidYMid slice" clip-path="url(#clip-scene-out)"/>
    <rect x="814" y="54" width="96" height="96" rx="2.5" fill="none" stroke="{ink}" stroke-width="1.15"/>
    <!-- Tight detection box around the red ceramic mug -->
    <rect x="819" y="80" width="42" height="50" rx="1.5" fill="none" stroke="#10B981" stroke-width="2.2"/>
    <rect x="819" y="68" width="42" height="12" rx="1" fill="#10B981"/>
    <text x="840" y="77.2" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="8.6" font-weight="700" fill="#FFFFFF">mug 0.96</text>

    <!-- Structured Prediction Readout beside image -->
    <text x="988" y="80" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.0" font-weight="700" fill="{P['teal_deep']}">Predicted Box</text>
    <rect x="926" y="92" width="124" height="30" rx="2.2" fill="{P['teal_f']}" stroke="{P['teal_deep']}" stroke-width="1.05"/>
    <text x="988" y="112" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.4" font-weight="700" font-style="italic" fill="{ink}">[x, y, w, h]</text>
    <text x="988" y="143" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="12.6" font-weight="700" fill="{ink}">“red mug” (0.96)</text>

    <line x1="804" y1="168" x2="1050" y2="168" stroke="#BFE2D9" stroke-width="0.95" stroke-dasharray="3,2"/>
    <g transform="translate(834,193) scale(1.30) translate(-834,-193)">{icon_bolt(834, 193)}</g>
    <text x="940" y="197.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="16.2" font-weight="700" fill="{P['teal_deep']}">Zero-Shot Grounding</text>
    <text x="927" y="217" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="12.0" font-weight="600" fill="{sub}">Single-pass  ·  Open-vocabulary</text>
  </g>

  <!-- PANEL (b): MICRO ANATOMY — MULTI-HEAD CROSS-ATTENTION -->
  <g id="layer-panel-b">
    <rect x="12" y="248" width="514" height="224" rx="3" fill="#FAFCFF" stroke="{P['blue_deep']}" stroke-width="1.05"/>
    <text x="24" y="270" font-family="Times New Roman, serif" font-size="16.2" font-weight="700" fill="{P['blue_deep']}">(b) Cross-Modal Patch-Word Attention</text>
    <line x1="22" y1="278" x2="516" y2="278" stroke="#CBD5E1" stroke-width="0.75"/>

    <!-- Left half: Unboxed 4x4 Attention Matrix -->
    {"".join(attn_svg)}

    <line x1="224" y1="288" x2="224" y2="458" stroke="#D8E3F0" stroke-width="0.85" stroke-dasharray="3,2"/>

    <!-- Right half: Visual Q/K/V Operation + Large Borderless Attention Formula -->
    <text x="370" y="308" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.0" font-weight="700" fill="{ink}">Scaled Dot-Product Fusion</text>

    <rect x="248" y="324" width="46" height="28" rx="2" fill="{P['blue_f']}" stroke="{P['blue_deep']}" stroke-width="0.95"/>
    <text x="271" y="343" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.8" font-weight="700" font-style="italic" fill="{P['blue_deep']}">Q<tspan dy="2" font-size="9.4" font-style="normal">vis</tspan></text>
    {op_circle(316, 338, "×", r=10.0, fill="#FFFFFF")}
    <rect x="338" y="324" width="46" height="28" rx="2" fill="{P['amber_f']}" stroke="{P['amber_deep']}" stroke-width="0.95"/>
    <text x="361" y="343" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.8" font-weight="700" font-style="italic" fill="{P['amber_deep']}">K<tspan dy="-5" font-size="9.2" font-style="normal">⊤</tspan></text>
    <path d="M 384,338 L 420,338" fill="none" stroke="{ink}" stroke-width="1.25" marker-end="url(#arr-sm)"/>
    <rect x="424" y="324" width="76" height="28" rx="2" fill="{P['rose_f']}" stroke="{P['rose_deep']}" stroke-width="0.95"/>
    <text x="462" y="343" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.2" font-weight="700" font-style="italic" fill="{P['rose_deep']}">A · V<tspan dy="2" font-size="9.4" font-style="normal">txt</tspan></text>

    <text x="370" y="392" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.6" font-style="italic" fill="{sub}">Highlights visually referred regions</text>

    <rect x="240" y="421" width="268" height="39" rx="2.5" fill="{P['loss_f']}"/>
    <text x="374" y="446.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.8" font-weight="700" fill="{ink}">
      Attn(<tspan font-style="italic">Q, K, V</tspan>) = softmax(<tspan font-style="italic">QK</tspan><tspan dy="-4.5" font-size="10.0">⊤</tspan><tspan dy="4.5">/√</tspan><tspan font-style="italic">d</tspan>) <tspan font-style="italic">V</tspan>
    </text>
  </g>

  <!-- PANEL (c): MICRO ANATOMY — BOX REGRESSION & CONTRASTIVE GROUNDING -->
  <g id="layer-panel-c">
    <rect x="548" y="248" width="520" height="224" rx="3" fill="#FFFDF9" stroke="{P['amber_deep']}" stroke-width="1.05"/>
    <text x="560" y="270" font-family="Times New Roman, serif" font-size="16.2" font-weight="700" fill="{P['amber_deep']}">(c) Box Regression &amp; Region-Text Contrast</text>
    <line x1="558" y1="278" x2="1058" y2="278" stroke="#E5D5BE" stroke-width="0.75"/>

    <!-- Left Pillar: Unboxed GIoU Bounding-Box Convergence Diagram -->
    <text x="676" y="299" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.0" font-weight="700" fill="{ink}">Box Overlap (<tspan font-style="italic">GIoU</tspan>)</text>
    <!-- Enclosing hull C -->
    <rect x="588" y="314" width="174" height="90" rx="2" fill="none" stroke="{P['gray_line']}" stroke-width="1.0" stroke-dasharray="3,2.2"/>
    <!-- Ground-truth box b* -->
    <rect x="598" y="324" width="96" height="68" rx="1.8" fill="{P['teal_f']}" fill-opacity="0.55" stroke="{P['teal_deep']}" stroke-width="1.6"/>
    <!-- Predicted box b^ overlapping -->
    <rect x="652" y="336" width="98" height="62" rx="1.8" fill="{P['rose_f']}" fill-opacity="0.45" stroke="{P['rose_deep']}" stroke-width="1.5" stroke-dasharray="4,2"/>
    <!-- Pull arrow -->
    <path d="M 730,367 L 680,358" fill="none" stroke="{P['amber_deep']}" stroke-width="2.0" marker-end="url(#arr-amber)"/>
    <text x="622" y="346" font-family="Times New Roman, serif" font-size="14.4" font-weight="700" font-style="italic" fill="{P['teal_deep']}">b<tspan dy="-4" font-size="9.6" font-style="normal">*</tspan></text>
    <text x="728" y="390" font-family="Times New Roman, serif" font-size="14.4" font-weight="700" font-style="italic" fill="{P['rose_deep']}">b̂</text>

    <line x1="794" y1="286" x2="794" y2="412" stroke="#E5D5BE" stroke-width="0.85" stroke-dasharray="3,2"/>

    <!-- Right Pillar: Region-Text Similarity Bars -->
    <text x="932" y="299" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.0" font-weight="700" fill="{ink}">Region-Text Similarity</text>
    {"".join(sim_svg)}

    <!-- Generous Borderless Lavender Objective Strip -->
    <rect x="560" y="421" width="496" height="39" rx="2.5" fill="{P['loss_f']}"/>
    <text x="808" y="446.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="16.2" font-weight="700" fill="{ink}">
      ℒ = <tspan font-weight="400">ℒ</tspan><tspan dy="2.2" font-size="10.4" font-weight="400">GIoU</tspan><tspan dy="-2.2" font-weight="400">(<tspan font-style="italic">b̂, b</tspan></tspan><tspan dy="-4.4" font-size="10.0" font-weight="400">*</tspan><tspan dy="4.4" font-weight="400">) + ℒ</tspan><tspan dy="2.2" font-size="10.4" font-weight="400">L1</tspan><tspan dy="-2.2" font-weight="400">(<tspan font-style="italic">b̂, b</tspan></tspan><tspan dy="-4.4" font-size="10.0" font-weight="400">*</tspan><tspan dy="4.4" font-weight="400">) + ℒ</tspan><tspan dy="2.2" font-size="10.4" font-weight="400">InfoNCE</tspan><tspan dy="-2.2" font-weight="400">(<tspan font-style="italic">v, t</tspan>)</tspan>
    </text>
  </g>

  <!-- CENTERED SINGLE-ROW SEMANTIC LEGEND -->
  <g id="layer-legend" transform="translate(26, 0)">
    {icon_snowflake(18, 490.5, r=4.6)}
    <rect x="28" y="484.5" width="12.5" height="11.5" rx="1" fill="{P['blue_f']}" stroke="{ink}" stroke-width="0.85"/>
    <text x="45.5" y="495" font-family="Times New Roman, serif" font-size="14.2" fill="{ink}">Vision Backbone</text>

    <rect x="166" y="484.5" width="12.5" height="11.5" rx="1" fill="{P['amber_f']}" stroke="{P['amber_deep']}" stroke-width="0.85"/>
    <text x="183.5" y="495" font-family="Times New Roman, serif" font-size="14.2" fill="{ink}">Text Encoder</text>

    {icon_flame(288, 490.5)}
    <rect x="298" y="484.5" width="12.5" height="11.5" rx="1" fill="{P['rose_f']}" stroke="{P['rose_deep']}" stroke-width="0.85"/>
    <text x="315.5" y="495" font-family="Times New Roman, serif" font-size="14.2" fill="{ink}">Trainable Fusion / Box</text>

    <rect x="478" y="484.5" width="12.5" height="11.5" rx="1" fill="{P['loss_f']}" stroke="{P['loss_deep']}" stroke-width="0.85"/>
    <text x="495.5" y="495" font-family="Times New Roman, serif" font-size="14.2" fill="{ink}">Objectives (ℒ)</text>

    <rect x="608" y="484.5" width="12.5" height="11.5" rx="1" fill="{P['teal_f']}" stroke="{P['teal_deep']}" stroke-width="0.85"/>
    <text x="625.5" y="495" font-family="Times New Roman, serif" font-size="14.2" fill="{ink}">Grounded Prediction</text>

    <line x1="774" y1="490.5" x2="802" y2="490.5" stroke="{ink}" stroke-width="1.15" stroke-dasharray="4,2.5" marker-end="url(#arr-sm)"/>
    <text x="809" y="495" font-family="Times New Roman, serif" font-size="14.2" fill="{ink}">Zoom / Supervision</text>
  </g>
</svg>
'''


def main() -> None:
    out_svg = Path(__file__).resolve().parent / "demo_pipeline.svg"
    out_svg.write_text(build_demo_svg(), encoding="utf-8")
    print(f"Wrote demo SVG (Open-Vocab Grounding, Layout A) -> {out_svg}")


if __name__ == "__main__":
    main()
