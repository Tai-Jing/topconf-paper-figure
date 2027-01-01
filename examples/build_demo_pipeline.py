#!/usr/bin/env python3
"""Generate Example 1: Open-Vocabulary Grounding & Referring Mask Segmentation (Layout A — CVPR Oral Grade).

Rich, publication-grade classic CVPR architecture showcasing:
  - Top Macro Spine (a): Real tabletop photo + text query -> Multi-Scale FPN Pyramid (P3, P4, P5) + Text Encoder
    -> Bi-Directional Cross-Modal Fusion (V↔L, N layers) -> Top-K Language-Guided Query Selection
    -> Dual Decoder Heads (Box Regression b̂ + Dynamic Pixel Mask M̂ = Z_obj · P3) -> Grounded Box + Mask Overlay.
  - Bottom Left Micro Panel (b): Unboxed 4x4 Patch-Word Attention Heatmap + Multi-Head Cross-Attn Residual Flow
    + crisp formula `H' = LN(H + Softmax(QKᵀ/√d)V)`.
  - Bottom Right Micro Panel (c): Hungarian Bipartite Matching Graph (Queries ↔ GT Objects/∅)
    + GIoU Box Convergence Diagram + complete multi-task objective `ℒ = ℒ_cls + λ_b ℒ_GIoU + λ_m ℒ_Mask`.
  - 100% pure-vector SVG (zero <filter> tags) + 1 real tabletop photo, calibrated to 1080 x 512 px.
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
        f'<rect x="{22+i*12.2:.1f}" y="131" width="9.8" height="9.8" rx="1" fill="url(#hatch-blue)" stroke="{ink}" stroke-width="0.7"/>'
        for i in range(5)
    )
    tok_txt = "".join(
        f'<rect x="{28+i*12.2:.1f}" y="198" width="9.8" height="9.8" rx="1" fill="url(#hatch-slate)" stroke="{ink}" stroke-width="0.7"/>'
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
    gx0, gy0, step = 84.0, 298.0, 27.0
    for r, rlbl in enumerate(row_lbls):
        attn_svg.append(
            f'<text x="{gx0-8:.1f}" y="{gy0+r*step+16.5:.1f}" text-anchor="end" font-family="Helvetica, Arial, sans-serif" font-size="11.8" font-weight="700" fill="{ink}">{rlbl}</text>'
        )
        for c in range(4):
            w = attn_w[r][c]
            fill = P["blue_deep"] if w > 0.75 else (P["blue_mid"] if w > 0.30 else P["blue_f"])
            attn_svg.append(
                f'<rect x="{gx0+c*step:.1f}" y="{gy0+r*step:.1f}" width="24.0" height="24.0" rx="1.4" fill="{fill}" stroke="{ink}" stroke-width="0.7"/>'
            )
    for c, clbl in enumerate(col_lbls):
        attn_svg.append(
            f'<text x="{gx0+c*step+12.0:.1f}" y="{gy0+4*step+15.0:.1f}" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.6" font-style="italic" font-weight="700" fill="{ink}">{clbl}</text>'
        )

    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="512" viewBox="0 0 1080 512">
  <defs>
    {standard_defs()}
    <clipPath id="clip-scene-in"><rect x="22" y="42" width="80" height="80" rx="2.5"/></clipPath>
    <clipPath id="clip-scene-out"><rect x="810" y="48" width="102" height="102" rx="2.5"/></clipPath>
  </defs>
  <rect width="1080" height="512" fill="#FFFFFF"/>

  <!-- PANEL (a): TOP MACRO SPINE — MULTI-SCALE OPEN-VOCABULARY GROUNDING & MASK DECODING -->
  <g id="layer-macro-frame">
    <rect x="786" y="10" width="282" height="222" fill="#F4FBF8"/>
    <rect x="12" y="10" width="1056" height="222" rx="3" fill="none" stroke="{ink}" stroke-width="1.05" stroke-dasharray="5,3"/>
    <line x1="786" y1="10" x2="786" y2="232" stroke="{ink}" stroke-width="1.25" stroke-dasharray="6,3.5"/>

    <text x="24" y="30" font-family="Times New Roman, serif" font-size="16.2" font-weight="700" fill="{P['blue_deep']}">(a) Multi-Scale Open-Vocab Grounding &amp; Mask</text>
    <text x="927" y="30" text-anchor="middle" font-family="Times New Roman, serif" font-size="16.2" font-weight="700" fill="{P['teal_deep']}">Grounded Box &amp; Mask</text>
  </g>

  <!-- ZONE A1: REAL SCENE INPUT + TEXT QUERY -->
  <g id="layer-inputs">
    <image href="{vqa_uri}" x="22" y="42" width="80" height="80" preserveAspectRatio="xMidYMid slice" clip-path="url(#clip-scene-in)"/>
    <rect x="22" y="42" width="80" height="80" rx="2.5" fill="none" stroke="{ink}" stroke-width="1.15"/>
    {tok_vis}

    <rect x="22" y="158" width="96" height="34" rx="2.2" fill="{P['slate_f']}" stroke="{ink}" stroke-width="1.0"/>
    <text x="70" y="179.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.0" font-style="italic" font-weight="700" fill="{ink}">“Find red mug”</text>
    {tok_txt}

    <path d="M 102,82 L 138,82" fill="none" stroke="{ink}" stroke-width="1.25" marker-end="url(#arr)"/>
    <path d="M 118,175 L 138,175" fill="none" stroke="{ink}" stroke-width="1.25" marker-end="url(#arr)"/>
  </g>

  <!-- ZONE A2: MULTI-SCALE FPN PYRAMID + TEXT ENC -> BI-DIRECTIONAL FUSION -> TOP-K QUERY DECODER -> DUAL HEADS -->
  <g id="layer-core">
    <!-- Vision Backbone -> Stepped FPN Pyramid (P3, P4, P5) -->
    {icon_owl(154, 46, scale=1.14)}
    {icon_snowflake(220, 46, r=4.8)}
    {cycle_slab(142, 58, 86, 48, P["blue_f"], "Swin / ViT", 'F<tspan dy="2" font-size="9.6" font-style="normal">vis</tspan>')}

    <!-- Stepped Multi-Scale FPN Pyramid Bars (P3 tall, P4 mid, P5 compact) -->
    <path d="M 234,82 L 246,82" fill="none" stroke="{P['blue_deep']}" stroke-width="1.15" marker-end="url(#arr-sm)"/>
    <rect x="249" y="54" width="16" height="56" rx="1.5" fill="{P['blue_f']}" stroke="{P['blue_deep']}" stroke-width="0.9"/>
    <text x="257" y="122" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="9.8" font-weight="700" fill="{P['blue_deep']}">P3</text>
    <rect x="269" y="63" width="15" height="47" rx="1.5" fill="{P['blue_mid']}" stroke="{P['blue_deep']}" stroke-width="0.9"/>
    <text x="276.5" y="122" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="9.8" font-weight="700" fill="{P['blue_deep']}">P4</text>
    <rect x="288" y="73" width="14" height="37" rx="1.5" fill="{P['blue_deep']}" stroke="{ink}" stroke-width="0.8"/>
    <text x="295" y="122" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="9.8" font-weight="700" fill="{P['blue_deep']}">P5</text>

    <!-- High-Res P3 Mask Skip Rail arching cleanly over top -> Dynamic Mask Product ⊗ (zero wire/box crossings) -->
    <path d="M 257,54 L 257,43 L 668,43 L 668,70" fill="none" stroke="{P['blue_deep']}" stroke-width="1.15" stroke-dasharray="4,2.2" marker-end="url(#arr-navy)"/>
    <text x="530" y="38" text-anchor="middle" font-family="Times New Roman, serif" font-size="11.8" font-style="italic" font-weight="700" fill="{P['blue_deep']}">High-res pixel feature map P<tspan dy="1.6" font-size="8.4" font-style="normal">3</tspan></text>

    <!-- Text Encoder Slab -->
    {icon_cat(154, 139, fill=P["amber_f"], scale=1.14)}
    {icon_snowflake(220, 139, r=4.8)}
    {cycle_slab(142, 151, 86, 48, P["amber_f"], "Text Enc.", 'H<tspan dy="2" font-size="9.6" font-style="normal">txt</tspan>', stroke=P["amber_deep"])}

    <!-- Orthogonal routing into Bi-Directional Fusion Stack -->
    <path d="M 302,91 L 328,91 L 328,108 L 344,108" fill="none" stroke="{P['blue_deep']}" stroke-width="1.25" marker-end="url(#arr-navy)"/>
    <path d="M 234,175 L 328,175 L 328,142 L 344,142" fill="none" stroke="{P['amber_deep']}" stroke-width="1.25" marker-end="url(#arr-amber)"/>

    <!-- Bi-Directional Cross-Modal Fusion (N Layers, Trainable Rose) -->
    {icon_flame(446, 68)}
    <text x="392" y="73" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="12.2" font-weight="700" fill="{P['rose_deep']}">N × Bi-Fusion</text>
    {cycle_slab(348, 84, 102, 74, P["rose_f"], "V ↔ L Attn", 'H<tspan dy="2" font-size="9.4" font-style="normal">v</tspan><tspan dy="-2"> ↔ H</tspan><tspan dy="2" font-size="9.4" font-style="normal">t</tspan>', stroke=P["rose_deep"])}

    <!-- Language-Guided Top-K Query Selector -> DETR Decoder -->
    <path d="M 456,121 L 472,121" fill="none" stroke="{ink}" stroke-width="1.25" marker-end="url(#arr-sm)"/>
    <polygon points="476,94 504,104 504,138 476,148" fill="{P['amber_f']}" stroke="{P['amber_deep']}" stroke-width="1.0"/>
    <text x="490" y="119" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="9.6" font-weight="700" fill="{P['amber_deep']}">Top</text>
    <text x="490" y="132" text-anchor="middle" font-family="Times New Roman, serif" font-size="11.4" font-style="italic" font-weight="700" fill="{P['amber_deep']}">K</text>
    <path d="M 504,121 L 520,121" fill="none" stroke="{ink}" stroke-width="1.25" marker-end="url(#arr-sm)"/>

    <!-- Multi-Layer Transformer Decoder Slab -->
    {cycle_slab(524, 84, 90, 74, P["blue_f"], "Decoder", 'Z<tspan dy="2" font-size="9.6" font-style="normal">obj</tspan>')}

    <!-- Dual Prediction Heads: Dynamic Mask Dot-Product (top, zero-crossing from P3) & Box Head (bottom) -->
    <path d="M 620,121 L 636,121" fill="none" stroke="{ink}" stroke-width="1.25"/>
    <circle cx="636" cy="121" r="2.6" fill="{ink}"/>
    <path d="M 636,121 L 636,84 L 654,84" fill="none" stroke="{P['blue_deep']}" stroke-width="1.25" marker-end="url(#arr-navy)"/>
    <path d="M 636,121 L 636,158 L 664,158" fill="none" stroke="{P['rose_deep']}" stroke-width="1.25" marker-end="url(#arr-rose)"/>

    <!-- Head 1 (Top): Dynamic Mask Head (Z_obj ⊗ P3 -> M̂) -->
    {op_circle(668, 84, "⊗", r=10.5, fill=P["teal_f"])}
    <path d="M 678.5,84 L 696,84" fill="none" stroke="{P['teal_deep']}" stroke-width="1.25" marker-end="url(#arr-sm)"/>
    {tensor_slices(700, 69, 48, 30, P["teal_f"],
                   f'<text x="724" y="89" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.8" font-weight="700" font-style="italic" fill="{P["teal_deep"]}">M̂</text>')}

    <!-- Head 2 (Bottom): Box + Class MLP -->
    {tensor_slices(668, 143, 66, 31, P["rose_f"],
                   f'<text x="701" y="163.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.6" font-weight="700" font-style="italic" fill="{ink}">b̂, ĉ</text>')}

    <!-- Outputs join -> Grounded Box & Mask Zone -->
    <path d="M 754,84 L 772,84 L 772,102 L 804,102" fill="none" stroke="{ink}" stroke-width="1.3" marker-end="url(#arr)"/>
    <path d="M 740,158 L 772,158 L 772,102" fill="none" stroke="{ink}" stroke-width="1.2"/>

    <!-- Orthogonal Zoom Leaders down to Panel (b) & Panel (c) -->
    <path d="M 399,158 L 399,248" fill="none" stroke="{P['blue_deep']}" stroke-width="1.3" stroke-dasharray="4,2.5" marker-end="url(#arr-navy)"/>
    <path d="M 701,174 L 701,248" fill="none" stroke="{P['amber_deep']}" stroke-width="1.3" stroke-dasharray="4,2.5" marker-end="url(#arr-amber)"/>
  </g>

  <!-- ZONE A3: GROUNDED BOX + SILHOUETTE MASK OUTPUT -->
  <g id="layer-output">
    <image href="{vqa_uri}" x="810" y="48" width="102" height="102" preserveAspectRatio="xMidYMid slice" clip-path="url(#clip-scene-out)"/>
    <rect x="810" y="48" width="102" height="102" rx="2.5" fill="none" stroke="{ink}" stroke-width="1.15"/>
    <!-- Translucent teal referring mask over red mug + crisp green bounding box -->
    <rect x="824" y="79" width="32" height="47" rx="6" fill="#14B8A6" fill-opacity="0.34" stroke="#14B8A6" stroke-width="1.1"/>
    <rect x="816" y="76" width="44" height="53" rx="1.5" fill="none" stroke="#10B981" stroke-width="2.1"/>
    <rect x="816" y="64" width="44" height="12" rx="1" fill="#10B981"/>
    <text x="838" y="73.2" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="8.6" font-weight="700" fill="#FFFFFF">mug 0.96</text>

    <!-- Structured Dual Readout -->
    <text x="988" y="72" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.8" font-weight="700" fill="{P['teal_deep']}">Box &amp; Mask</text>
    <rect x="926" y="82" width="126" height="28" rx="2" fill="{P['teal_f']}" stroke="{P['teal_deep']}" stroke-width="1.0"/>
    <text x="989" y="101" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.0" font-weight="700" font-style="italic" fill="{ink}">b̂ = [x, y, w, h]</text>
    <rect x="926" y="118" width="126" height="28" rx="2" fill="#FFFFFF" stroke="{P['teal_deep']}" stroke-width="0.95"/>
    <text x="989" y="137" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.8" font-weight="700" fill="{P['teal_deep']}">M̂ = σ(Z<tspan dy="1.8" font-size="8.8">obj</tspan><tspan dy="-1.8">·P</tspan><tspan dy="1.8" font-size="8.8">3</tspan><tspan dy="-1.8">)</tspan></text>

    <line x1="804" y1="168" x2="1050" y2="168" stroke="#BFE2D9" stroke-width="0.95" stroke-dasharray="3,2"/>
    <g transform="translate(830,193) scale(1.30) translate(-830,-193)">{icon_bolt(830, 193)}</g>
    <text x="940" y="197.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="16.2" font-weight="700" fill="{P['teal_deep']}">Unified Grounding</text>
    <text x="927" y="218" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="11.8" font-weight="600" fill="{sub}">Open-vocab  ·  Box + Pixel Mask</text>
  </g>

  <!-- PANEL (b): MICRO ANATOMY — BI-DIRECTIONAL CROSS-MODAL ATTENTION -->
  <g id="layer-panel-b">
    <rect x="12" y="252" width="514" height="226" rx="3" fill="#FAFCFF" stroke="{P['blue_deep']}" stroke-width="1.05"/>
    <text x="24" y="274" font-family="Times New Roman, serif" font-size="16.2" font-weight="700" fill="{P['blue_deep']}">(b) Bi-Directional Patch-Word Attention</text>
    <line x1="22" y1="282" x2="516" y2="282" stroke="#CBD5E1" stroke-width="0.75"/>

    <!-- Left: Unboxed 4x4 Attention Matrix -->
    {"".join(attn_svg)}

    <line x1="214" y1="292" x2="214" y2="466" stroke="#D8E3F0" stroke-width="0.85" stroke-dasharray="3,2"/>

    <!-- Right: Explicit Multi-Head Cross-Attn + Residual LayerNorm Flow -->
    <text x="366" y="305" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.8" font-weight="700" fill="{ink}">Residual Cross-Attention Block</text>

    <rect x="228" y="324" width="44" height="28" rx="2" fill="{P['blue_f']}" stroke="{P['blue_deep']}" stroke-width="0.95"/>
    <text x="250" y="343" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.6" font-weight="700" font-style="italic" fill="{P['blue_deep']}">Q<tspan dy="2" font-size="9.2" font-style="normal">v</tspan></text>
    {op_circle(292, 338, "×", r=9.5, fill="#FFFFFF")}
    <rect x="312" y="324" width="44" height="28" rx="2" fill="{P['amber_f']}" stroke="{P['amber_deep']}" stroke-width="0.95"/>
    <text x="334" y="343" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.6" font-weight="700" font-style="italic" fill="{P['amber_deep']}">K<tspan dy="-5" font-size="9.0" font-style="normal">⊤</tspan></text>
    <path d="M 356,338 L 382,338" fill="none" stroke="{ink}" stroke-width="1.2" marker-end="url(#arr-sm)"/>
    <rect x="386" y="324" width="54" height="28" rx="2" fill="{P['rose_f']}" stroke="{P['rose_deep']}" stroke-width="0.95"/>
    <text x="413" y="343" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.0" font-weight="700" font-style="italic" fill="{P['rose_deep']}">A·V<tspan dy="2" font-size="9.0" font-style="normal">t</tspan></text>
    <path d="M 440,338 L 460,338" fill="none" stroke="{ink}" stroke-width="1.2" marker-end="url(#arr-sm)"/>
    {op_circle(472, 338, "+", r=9.5, fill=P["blue_f"])}
    <!-- Residual skip arc from Q_v over top into + -->
    <path d="M 250,324 L 250,314 L 472,314 L 472,326" fill="none" stroke="{P['blue_deep']}" stroke-width="1.15" stroke-dasharray="3.5,2" marker-end="url(#arr-navy)"/>
    <text x="498" y="343" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="11.6" font-weight="700" fill="{P['blue_deep']}">LN</text>

    <!-- Deformable Multi-Scale Note -->
    <text x="366" y="380" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.8" fill="{sub}">
      Symmetric <tspan font-style="italic" font-weight="700" fill="{P['blue_deep']}">V→L</tspan> &amp; <tspan font-style="italic" font-weight="700" fill="{P['amber_deep']}">L→V</tspan> alignment across P<tspan dy="1.8" font-size="9.2">3..5</tspan>
    </text>
    <text x="366" y="405" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.4" font-style="italic" fill="{sub}">8 heads  ·  Deformable reference sampling</text>

    <rect x="228" y="425" width="286" height="40" rx="2.5" fill="{P['loss_f']}"/>
    <text x="371" y="451" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.4" font-weight="700" fill="{ink}">
      H<tspan dy="-4.2" font-size="10.0">′</tspan><tspan dy="4.2"> = LN(H + softmax(QK</tspan><tspan dy="-4.2" font-size="9.6">⊤</tspan><tspan dy="4.2">/√d) V)</tspan>
    </text>
  </g>

  <!-- PANEL (c): MICRO ANATOMY — HUNGARIAN BIPARTITE MATCHING & MULTI-TASK LOSS -->
  <g id="layer-panel-c">
    <rect x="548" y="252" width="520" height="226" rx="3" fill="#FFFDF9" stroke="{P['amber_deep']}" stroke-width="1.05"/>
    <text x="560" y="274" font-family="Times New Roman, serif" font-size="16.2" font-weight="700" fill="{P['amber_deep']}">(c) Hungarian Matching &amp; Multi-Task Objective</text>
    <line x1="558" y1="282" x2="1058" y2="282" stroke="#E5D5BE" stroke-width="0.75"/>

    <!-- Left Pillar: Bipartite Assignment Graph (Queries q1..q3 <-> GT / No-Object) -->
    <text x="668" y="303" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.8" font-weight="700" fill="{ink}">Bipartite Match (<tspan font-style="italic">σ̂</tspan>)</text>

    <!-- Query nodes (Left column) -->
    <circle cx="598" cy="326" r="12" fill="{P['rose_f']}" stroke="{P['rose_deep']}" stroke-width="1.1"/>
    <text x="598" y="330.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.2" font-weight="700" font-style="italic" fill="{P['rose_deep']}">q₁</text>
    <circle cx="598" cy="362" r="12" fill="{P['rose_f']}" stroke="{P['rose_deep']}" stroke-width="1.1"/>
    <text x="598" y="366.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.2" font-weight="700" font-style="italic" fill="{P['rose_deep']}">q₂</text>
    <circle cx="598" cy="398" r="12" fill="{P['slate_f']}" stroke="{P['gray_line']}" stroke-width="1.0"/>
    <text x="598" y="402.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.2" font-weight="700" font-style="italic" fill="{sub}">q₃</text>

    <!-- Target GT nodes (Right column) -->
    <rect x="698" y="314" width="60" height="24" rx="2" fill="{P['teal_f']}" stroke="{P['teal_deep']}" stroke-width="1.0"/>
    <text x="728" y="330.5" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="11.4" font-weight="700" fill="{P['teal_deep']}">Mug GT</text>
    <rect x="698" y="350" width="60" height="24" rx="2" fill="{P['blue_f']}" stroke="{P['blue_deep']}" stroke-width="1.0"/>
    <text x="728" y="366.5" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="11.4" font-weight="700" fill="{P['blue_deep']}">Apple</text>
    <rect x="698" y="386" width="60" height="24" rx="2" fill="{P['slate_f']}" stroke="{P['gray_line']}" stroke-width="0.9" stroke-dasharray="3,2"/>
    <text x="728" y="402.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.6" font-weight="700" fill="{sub}">∅</text>

    <!-- Optimal assignment edges (bold solid) + candidate edges (faint dashed) -->
    <line x1="610" y1="326" x2="695" y2="360" stroke="#CBD5E1" stroke-width="0.9" stroke-dasharray="2.5,2"/>
    <line x1="610" y1="362" x2="695" y2="328" stroke="#CBD5E1" stroke-width="0.9" stroke-dasharray="2.5,2"/>
    <path d="M 610,326 L 694,326" fill="none" stroke="{P['teal_deep']}" stroke-width="1.8" marker-end="url(#arr-sm)"/>
    <path d="M 610,362 L 694,362" fill="none" stroke="{P['blue_deep']}" stroke-width="1.5" marker-end="url(#arr-sm)"/>
    <path d="M 610,398 L 694,398" fill="none" stroke="{P['gray_line']}" stroke-width="1.2" stroke-dasharray="3,2" marker-end="url(#arr-muted)"/>

    <line x1="780" y1="290" x2="780" y2="414" stroke="#E5D5BE" stroke-width="0.85" stroke-dasharray="3,2"/>

    <!-- Right Pillar: Unboxed GIoU Box Convergence Diagram -->
    <text x="920" y="303" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.8" font-weight="700" fill="{ink}">Box &amp; Mask Regression</text>
    <rect x="816" y="317" width="208" height="92" rx="2" fill="none" stroke="{P['gray_line']}" stroke-width="1.0" stroke-dasharray="3,2.2"/>
    <rect x="828" y="327" width="110" height="70" rx="1.8" fill="{P['teal_f']}" fill-opacity="0.58" stroke="{P['teal_deep']}" stroke-width="1.6"/>
    <rect x="894" y="339" width="116" height="62" rx="1.8" fill="{P['rose_f']}" fill-opacity="0.45" stroke="{P['rose_deep']}" stroke-width="1.5" stroke-dasharray="4,2"/>
    <path d="M 984,370 L 928,361" fill="none" stroke="{P['amber_deep']}" stroke-width="2.1" marker-end="url(#arr-amber)"/>
    <text x="854" y="352" font-family="Times New Roman, serif" font-size="14.8" font-weight="700" font-style="italic" fill="{P['teal_deep']}">b<tspan dy="-4" font-size="9.6" font-style="normal">*</tspan><tspan dy="4">, M</tspan><tspan dy="-4" font-size="9.6" font-style="normal">*</tspan></text>
    <text x="974" y="393" font-family="Times New Roman, serif" font-size="14.8" font-weight="700" font-style="italic" fill="{P['rose_deep']}">b̂, M̂</text>

    <!-- Generous Borderless Multi-Task Objective Strip -->
    <rect x="560" y="425" width="496" height="40" rx="2.5" fill="{P['loss_f']}"/>
    <text x="808" y="451" text-anchor="middle" font-family="Times New Roman, serif" font-size="16.0" font-weight="700" fill="{ink}">
      ℒ = <tspan font-weight="400">ℒ</tspan><tspan dy="2.2" font-size="10.4" font-weight="400">cls</tspan><tspan dy="-2.2" font-weight="400"> + <tspan font-style="italic">λ</tspan></tspan><tspan dy="2.2" font-size="9.8" font-weight="400">b</tspan><tspan dy="-2.2" font-weight="400"> ℒ</tspan><tspan dy="2.2" font-size="10.4" font-weight="400">GIoU</tspan><tspan dy="-2.2" font-weight="400">(<tspan font-style="italic">b̂, b</tspan></tspan><tspan dy="-4.4" font-size="9.8" font-weight="400">*</tspan><tspan dy="4.4" font-weight="400">) + <tspan font-style="italic">λ</tspan></tspan><tspan dy="2.2" font-size="9.8" font-weight="400">m</tspan><tspan dy="-2.2" font-weight="400"> ℒ</tspan><tspan dy="2.2" font-size="10.4" font-weight="400">Mask</tspan><tspan dy="-2.2" font-weight="400">(<tspan font-style="italic">M̂, M</tspan></tspan><tspan dy="-4.4" font-size="9.8" font-weight="400">*</tspan><tspan dy="4.4" font-weight="400">)</tspan>
    </text>
  </g>

  <!-- CENTERED SINGLE-ROW SEMANTIC LEGEND -->
  <g id="layer-legend" transform="translate(24, 0)">
    {icon_snowflake(18, 496.5, r=4.6)}
    <rect x="28" y="490.5" width="12.5" height="11.5" rx="1" fill="{P['blue_f']}" stroke="{ink}" stroke-width="0.85"/>
    <text x="45.5" y="501" font-family="Times New Roman, serif" font-size="14.2" fill="{ink}">Vision FPN</text>

    <rect x="134" y="490.5" width="12.5" height="11.5" rx="1" fill="{P['amber_f']}" stroke="{P['amber_deep']}" stroke-width="0.85"/>
    <text x="151.5" y="501" font-family="Times New Roman, serif" font-size="14.2" fill="{ink}">Text / Top-K Select</text>

    {icon_flame(290, 496.5)}
    <rect x="300" y="490.5" width="12.5" height="11.5" rx="1" fill="{P['rose_f']}" stroke="{P['rose_deep']}" stroke-width="0.85"/>
    <text x="317.5" y="501" font-family="Times New Roman, serif" font-size="14.2" fill="{ink}">Bi-Fusion / Box Head</text>

    <rect x="470" y="490.5" width="12.5" height="11.5" rx="1" fill="{P['loss_f']}" stroke="{P['loss_deep']}" stroke-width="0.85"/>
    <text x="487.5" y="501" font-family="Times New Roman, serif" font-size="14.2" fill="{ink}">Objectives (ℒ)</text>

    <rect x="598" y="490.5" width="12.5" height="11.5" rx="1" fill="{P['teal_f']}" stroke="{P['teal_deep']}" stroke-width="0.85"/>
    <text x="615.5" y="501" font-family="Times New Roman, serif" font-size="14.2" fill="{ink}">Mask &amp; Grounded Box</text>

    <line x1="774" y1="496.5" x2="802" y2="496.5" stroke="{ink}" stroke-width="1.15" stroke-dasharray="4,2.5" marker-end="url(#arr-sm)"/>
    <text x="809" y="501" font-family="Times New Roman, serif" font-size="14.2" fill="{ink}">Skip / Zoom</text>
  </g>
</svg>
'''


def main() -> None:
    out_svg = Path(__file__).resolve().parent / "demo_pipeline.svg"
    out_svg.write_text(build_demo_svg(), encoding="utf-8")
    print(f"Wrote demo SVG (Multi-Scale Open-Vocab Grounding & Mask, Layout A) -> {out_svg}")


if __name__ == "__main__":
    main()
