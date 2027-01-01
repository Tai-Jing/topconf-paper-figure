#!/usr/bin/env python3
"""Generate Example 1: Open-Vocabulary Grounding & Referring Mask Segmentation (Layout A — Compact 3-Tier Oral Grade).

Compact 1080 x 468 px architecture showcasing 3-Tier Visual Weight Hierarchy:
  - Tier 1 (Core Innovation, bold 1.9px double-halo highlight + bold main-spine arrows):
    `N × Bi-Fusion` (V ↔ L bidirectional attention) & `Dynamic Mask Head` (Z_obj ⊗ P3 -> M̂).
  - Tier 2 (Standard Backbones, compact 0.85px strokes): Frozen Swin/ViT, FPN P3–P5, Text Enc., Decoder.
  - Bottom Panels (b) & (c): Enlarged 4x4 Patch-Word Attention Heatmap, Residual Cross-Attn Block,
    Hungarian Bipartite Matching Graph, and GIoU Box/Mask Regression with tight padding and generous equations.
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
    highlight_frame,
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

    tok_vis = "".join(
        f'<rect x="{20+i*12.0:.1f}" y="118" width="9.6" height="9.6" rx="1" fill="url(#hatch-blue)" stroke="#475569" stroke-width="0.65"/>'
        for i in range(5)
    )
    tok_txt = "".join(
        f'<rect x="{25+i*12.0:.1f}" y="185" width="9.6" height="9.6" rx="1" fill="url(#hatch-slate)" stroke="#475569" stroke-width="0.65"/>'
        for i in range(4)
    )

    # Enlarged 4x4 Patch-to-Word Attention Matrix (fills Panel b left cleanly)
    row_lbls = ["Mug", "Apple", "Lemon", "Desk"]
    col_lbls = ["Find", "the", "red", "mug"]
    attn_w = [
        [0.18, 0.12, 0.88, 0.96],
        [0.14, 0.10, 0.22, 0.18],
        [0.12, 0.10, 0.16, 0.14],
        [0.10, 0.14, 0.12, 0.10],
    ]
    attn_svg = []
    gx0, gy0, step = 76.0, 270.0, 31.0
    for r, rlbl in enumerate(row_lbls):
        attn_svg.append(
            f'<text x="{gx0-8:.1f}" y="{gy0+r*step+18.5:.1f}" text-anchor="end" font-family="Helvetica, Arial, sans-serif" font-size="12.2" font-weight="700" fill="{ink}">{rlbl}</text>'
        )
        for c in range(4):
            w = attn_w[r][c]
            fill = P["blue_deep"] if w > 0.75 else (P["blue_mid"] if w > 0.30 else P["blue_f"])
            attn_svg.append(
                f'<rect x="{gx0+c*step:.1f}" y="{gy0+r*step:.1f}" width="27.5" height="27.5" rx="1.6" fill="{fill}" stroke="#334155" stroke-width="0.65"/>'
            )
    for c, clbl in enumerate(col_lbls):
        attn_svg.append(
            f'<text x="{gx0+c*step+13.8:.1f}" y="{gy0+4*step+15.0:.1f}" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.2" font-style="italic" font-weight="700" fill="{ink}">{clbl}</text>'
        )

    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="468" viewBox="0 0 1080 468">
  <defs>
    {standard_defs()}
    <clipPath id="clip-scene-in"><rect x="20" y="38" width="76" height="76" rx="2.5"/></clipPath>
    <clipPath id="clip-scene-out"><rect x="814" y="42" width="104" height="104" rx="2.5"/></clipPath>
  </defs>
  <rect width="1080" height="468" fill="#FFFFFF"/>

  <!-- PANEL (a): COMPACT TOP MACRO SPINE (y=8..212) -->
  <g id="layer-macro-frame">
    <rect x="794" y="8" width="276" height="204" fill="#F4FBF8"/>
    <rect x="10" y="8" width="1060" height="204" rx="3" fill="none" stroke="#334155" stroke-width="1.0" stroke-dasharray="5,3"/>
    <line x1="794" y1="8" x2="794" y2="212" stroke="#334155" stroke-width="1.2" stroke-dasharray="6,3.5"/>

    <text x="20" y="27" font-family="Times New Roman, serif" font-size="16.0" font-weight="700" fill="{P['blue_deep']}">(a) Multi-Scale Open-Vocab Grounding &amp; Mask</text>
    <text x="932" y="27" text-anchor="middle" font-family="Times New Roman, serif" font-size="16.0" font-weight="700" fill="{P['teal_deep']}">Grounded Box &amp; Mask</text>
  </g>

  <!-- ZONE A1: REAL SCENE INPUT + TEXT QUERY (Tier 3 Compact) -->
  <g id="layer-inputs">
    <image href="{vqa_uri}" x="20" y="38" width="76" height="76" preserveAspectRatio="xMidYMid slice" clip-path="url(#clip-scene-in)"/>
    <rect x="20" y="38" width="76" height="76" rx="2.5" fill="none" stroke="#334155" stroke-width="1.0"/>
    {tok_vis}

    <rect x="20" y="146" width="90" height="33" rx="2.2" fill="{P['slate_f']}" stroke="#475569" stroke-width="0.9"/>
    <text x="65" y="167" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.8" font-style="italic" font-weight="700" fill="{ink}">“Find red mug”</text>
    {tok_txt}

    <path d="M 96,76 L 128,76" fill="none" stroke="#334155" stroke-width="1.15" marker-end="url(#arr-sm)"/>
    <path d="M 110,162 L 128,162" fill="none" stroke="#334155" stroke-width="1.15" marker-end="url(#arr-sm)"/>
  </g>

  <!-- ZONE A2: TIER 2 BACKBONES -> TIER 1 HIGHLIGHTED BI-FUSION & DYNAMIC MASK HEAD -->
  <g id="layer-core">
    <!-- Tier 2: Compact Frozen Vision Backbone + FPN Pyramid -->
    {icon_owl(144, 42, scale=1.08)}
    {icon_snowflake(202, 42, r=4.4)}
    {cycle_slab(132, 53, 78, 46, P["blue_f"], "Swin / ViT", 'F<tspan dy="2" font-size="9.4" font-style="normal">vis</tspan>', stroke="#475569")}

    <path d="M 216,76 L 228,76" fill="none" stroke="{P['blue_deep']}" stroke-width="1.1" marker-end="url(#arr-sm)"/>
    <rect x="231" y="50" width="15" height="52" rx="1.5" fill="{P['blue_f']}" stroke="{P['blue_deep']}" stroke-width="0.85"/>
    <text x="238.5" y="114" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="9.4" font-weight="700" fill="{P['blue_deep']}">P3</text>
    <rect x="249" y="58" width="14" height="44" rx="1.5" fill="{P['blue_mid']}" stroke="{P['blue_deep']}" stroke-width="0.85"/>
    <text x="256" y="114" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="9.4" font-weight="700" fill="{P['blue_deep']}">P4</text>
    <rect x="266" y="68" width="13" height="34" rx="1.5" fill="{P['blue_deep']}" stroke="{ink}" stroke-width="0.75"/>
    <text x="272.5" y="114" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="9.4" font-weight="700" fill="{P['blue_deep']}">P5</text>

    <!-- High-Res P3 Skip Rail -> Tier-1 Dynamic Mask Head (zero wire crossings) -->
    <path d="M 238.5,50 L 238.5,38 L 664,38 L 664,61" fill="none" stroke="{P['blue_deep']}" stroke-width="1.35" stroke-dasharray="4,2.2" marker-end="url(#arr-navy)"/>
    <text x="524" y="33.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="11.8" font-style="italic" font-weight="700" fill="{P['blue_deep']}">High-res pixel feature map P<tspan dy="1.6" font-size="8.4" font-style="normal">3</tspan></text>

    <!-- Tier 2: Compact Frozen Text Encoder -->
    {icon_cat(144, 128, fill=P["amber_f"], scale=1.08)}
    {icon_snowflake(202, 128, r=4.4)}
    {cycle_slab(132, 140, 78, 46, P["amber_f"], "Text Enc.", 'H<tspan dy="2" font-size="9.4" font-style="normal">txt</tspan>', stroke=P["amber_deep"])}

    <!-- Bold Tier-1 Main-Spine Inputs into Bi-Fusion -->
    <path d="M 279,85 L 304,85 L 304,104 L 322,104" fill="none" stroke="{P['blue_deep']}" stroke-width="1.75" marker-end="url(#arr-navy)"/>
    <path d="M 216,163 L 304,163 L 304,136 L 322,136" fill="none" stroke="{P['amber_deep']}" stroke-width="1.75" marker-end="url(#arr-amber)"/>

    <!-- TIER 1 CORE INNOVATION #1: ENLARGED DOUBLE-HALO N × Bi-Fusion -->
    {cycle_slab(328, 76, 118, 82, P["rose_f"], "N × Bi-Fusion", 'H<tspan dy="2" font-size="10.0" font-style="normal">v</tspan><tspan dy="-2"> ↔ H</tspan><tspan dy="2" font-size="10.0" font-style="normal">t</tspan>', stroke=P["rose_deep"], highlight=True)}
    <rect x="404" y="61" width="44" height="15" rx="3" fill="{P['rose_deep']}"/>
    <text x="426" y="71.5" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="8.8" font-weight="700" fill="#FFFFFF">Core</text>
    {icon_flame(342, 65)}
    <text x="386" y="147" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.4" font-weight="700" fill="{P['rose_deep']}">V ↔ L Cross-Attn</text>

    <!-- Bold Main Spine: Bi-Fusion -> Top-K Selector -> Decoder -->
    <path d="M 454,117 L 474,117" fill="none" stroke="{ink}" stroke-width="1.85" marker-end="url(#arr)"/>
    <polygon points="478,90 506,100 506,134 478,144" fill="{P['amber_f']}" stroke="{P['amber_deep']}" stroke-width="1.05"/>
    <text x="492" y="114" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="9.6" font-weight="700" fill="{P['amber_deep']}">Top</text>
    <text x="492" y="128" text-anchor="middle" font-family="Times New Roman, serif" font-size="11.6" font-style="italic" font-weight="700" fill="{P['amber_deep']}">K</text>
    <path d="M 506,117 L 524,117" fill="none" stroke="{ink}" stroke-width="1.85" marker-end="url(#arr)"/>

    <!-- Tier 2: Compact DETR Decoder -->
    {cycle_slab(528, 82, 82, 70, P["blue_f"], "Decoder", 'Z<tspan dy="2" font-size="9.6" font-style="normal">obj</tspan>', stroke="#475569")}

    <!-- Bold Main Spine Split -> Tier 1 Dynamic Mask Head (top) & Box Head (bottom) -->
    <path d="M 616,117 L 632,117" fill="none" stroke="{ink}" stroke-width="1.85"/>
    <circle cx="632" cy="117" r="2.8" fill="{ink}"/>
    <path d="M 632,117 L 632,80 L 648,80" fill="none" stroke="{P['teal_deep']}" stroke-width="1.85" marker-end="url(#arr-sm)"/>
    <path d="M 632,117 L 632,158 L 664,158" fill="none" stroke="{P['rose_deep']}" stroke-width="1.4" marker-end="url(#arr-rose)"/>

    <!-- TIER 1 CORE INNOVATION #2: HIGHLIGHTED DYNAMIC MASK HEAD (Z_obj ⊗ P3 -> M̂) -->
    {highlight_frame(646, 54, 118, 52, accent=P["teal_deep"], fill="#F2FBF8", rx=4.5, tag="Mask Head")}
    {op_circle(664, 80, "⊗", r=10.5, fill=P["teal_f"])}
    <path d="M 674.5,80 L 694,80" fill="none" stroke="{P['teal_deep']}" stroke-width="1.7" marker-end="url(#arr-sm)"/>
    {tensor_slices(698, 66, 52, 29, P["teal_f"],
                   f'<text x="724" y="85.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.2" font-weight="700" font-style="italic" fill="{P["teal_deep"]}">M̂</text>')}

    <!-- Head 2 (Bottom): Compact Box + Class MLP -->
    {tensor_slices(668, 144, 68, 29, P["rose_f"],
                   f'<text x="702" y="163" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.6" font-weight="700" font-style="italic" fill="{ink}">b̂, ĉ</text>')}

    <!-- Bold Outputs Join -> Grounded Box & Mask Zone -->
    <path d="M 764,80 L 780,80 L 780,96 L 808,96" fill="none" stroke="{ink}" stroke-width="1.9" marker-end="url(#arr)"/>
    <path d="M 742,158 L 780,158 L 780,96" fill="none" stroke="{ink}" stroke-width="1.35"/>

    <!-- Orthogonal Zoom Leaders down to Panel (b) & Panel (c) -->
    <path d="M 387,160 L 387,222" fill="none" stroke="{P['blue_deep']}" stroke-width="1.35" stroke-dasharray="4,2.2" marker-end="url(#arr-navy)"/>
    <path d="M 702,174 L 702,222" fill="none" stroke="{P['amber_deep']}" stroke-width="1.35" stroke-dasharray="4,2.2" marker-end="url(#arr-amber)"/>
  </g>

  <!-- ZONE A3: GROUNDED BOX + SILHOUETTE MASK OUTPUT -->
  <g id="layer-output">
    <image href="{vqa_uri}" x="814" y="42" width="104" height="104" preserveAspectRatio="xMidYMid slice" clip-path="url(#clip-scene-out)"/>
    <rect x="814" y="42" width="104" height="104" rx="2.5" fill="none" stroke="{ink}" stroke-width="1.1"/>
    <rect x="828" y="73" width="33" height="48" rx="6" fill="#14B8A6" fill-opacity="0.36" stroke="#14B8A6" stroke-width="1.1"/>
    <rect x="820" y="70" width="45" height="54" rx="1.5" fill="none" stroke="#10B981" stroke-width="2.2"/>
    <rect x="820" y="58" width="45" height="12" rx="1" fill="#10B981"/>
    <text x="842.5" y="67.2" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="8.6" font-weight="700" fill="#FFFFFF">mug 0.96</text>

    <text x="992" y="64" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.8" font-weight="700" fill="{P['teal_deep']}">Box &amp; Mask</text>
    <rect x="930" y="74" width="126" height="28" rx="2" fill="{P['teal_f']}" stroke="{P['teal_deep']}" stroke-width="1.05"/>
    <text x="993" y="93" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.2" font-weight="700" font-style="italic" fill="{ink}">b̂ = [x, y, w, h]</text>
    <rect x="930" y="110" width="126" height="28" rx="2" fill="#FFFFFF" stroke="{P['teal_deep']}" stroke-width="1.0"/>
    <text x="993" y="129" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.8" font-weight="700" fill="{P['teal_deep']}">M̂ = σ(Z<tspan dy="1.8" font-size="8.8">obj</tspan><tspan dy="-1.8">·P</tspan><tspan dy="1.8" font-size="8.8">3</tspan><tspan dy="-1.8">)</tspan></text>

    <line x1="808" y1="158" x2="1054" y2="158" stroke="#BFE2D9" stroke-width="0.95" stroke-dasharray="3,2"/>
    <g transform="translate(836,180) scale(1.26) translate(-836,-180)">{icon_bolt(836, 180)}</g>
    <text x="944" y="184" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.8" font-weight="700" fill="{P['teal_deep']}">Unified Grounding</text>
    <text x="932" y="202" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="11.6" font-weight="600" fill="{sub}">Open-vocab  ·  Box + Pixel Mask</text>
  </g>

  <!-- PANEL (b): ENLARGED BI-DIRECTIONAL CROSS-MODAL ATTENTION (y=226..438) -->
  <g id="layer-panel-b">
    <rect x="10" y="226" width="520" height="212" rx="3" fill="#FAFCFF" stroke="{P['blue_deep']}" stroke-width="1.1"/>
    <text x="22" y="247" font-family="Times New Roman, serif" font-size="16.0" font-weight="700" fill="{P['blue_deep']}">(b) Bi-Directional Patch-Word Attention</text>
    <line x1="20" y1="255" x2="520" y2="255" stroke="#CBD5E1" stroke-width="0.75"/>

    {"".join(attn_svg)}

    <line x1="214" y1="264" x2="214" y2="428" stroke="#D8E3F0" stroke-width="0.85" stroke-dasharray="3,2"/>

    <text x="370" y="276" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.0" font-weight="700" fill="{ink}">Residual Cross-Attention Block</text>

    <rect x="226" y="298" width="46" height="30" rx="2.2" fill="{P['blue_f']}" stroke="{P['blue_deep']}" stroke-width="0.95"/>
    <text x="249" y="318" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.0" font-weight="700" font-style="italic" fill="{P['blue_deep']}">Q<tspan dy="2" font-size="9.4" font-style="normal">v</tspan></text>
    {op_circle(292, 313, "×", r=10.0, fill="#FFFFFF")}
    <rect x="312" y="298" width="46" height="30" rx="2.2" fill="{P['amber_f']}" stroke="{P['amber_deep']}" stroke-width="0.95"/>
    <text x="335" y="318" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.0" font-weight="700" font-style="italic" fill="{P['amber_deep']}">K<tspan dy="-5" font-size="9.2" font-style="normal">⊤</tspan></text>
    <path d="M 358,313 L 384,313" fill="none" stroke="{ink}" stroke-width="1.35" marker-end="url(#arr-sm)"/>
    <rect x="388" y="298" width="58" height="30" rx="2.2" fill="{P['rose_f']}" stroke="{P['rose_deep']}" stroke-width="1.45"/>
    <text x="417" y="318" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.4" font-weight="700" font-style="italic" fill="{P['rose_deep']}">A·V<tspan dy="2" font-size="9.2" font-style="normal">t</tspan></text>
    <path d="M 446,313 L 466,313" fill="none" stroke="{ink}" stroke-width="1.35" marker-end="url(#arr-sm)"/>
    {op_circle(478, 313, "+", r=10.0, fill=P["blue_f"])}
    <path d="M 249,298 L 249,287 L 478,287 L 478,300" fill="none" stroke="{P['blue_deep']}" stroke-width="1.2" stroke-dasharray="3.5,2" marker-end="url(#arr-navy)"/>
    <text x="506" y="318" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="12.0" font-weight="700" fill="{P['blue_deep']}">LN</text>

    <text x="372" y="352" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.0" fill="{sub}">
      Symmetric <tspan font-style="italic" font-weight="700" fill="{P['blue_deep']}">V→L</tspan> &amp; <tspan font-style="italic" font-weight="700" fill="{P['amber_deep']}">L→V</tspan> alignment across P<tspan dy="1.8" font-size="9.4">3..5</tspan>
    </text>
    <text x="372" y="374" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.4" font-style="italic" fill="{sub}">8 heads  ·  Deformable reference sampling</text>

    <rect x="226" y="388" width="292" height="40" rx="2.5" fill="{P['loss_f']}"/>
    <text x="372" y="414" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.8" font-weight="700" fill="{ink}">
      H<tspan dy="-4.2" font-size="10.0">′</tspan><tspan dy="4.2"> = LN(H + softmax(QK</tspan><tspan dy="-4.2" font-size="9.6">⊤</tspan><tspan dy="4.2">/√d) V)</tspan>
    </text>
  </g>

  <!-- PANEL (c): ENLARGED HUNGARIAN MATCHING & MULTI-TASK LOSS (y=226..438) -->
  <g id="layer-panel-c">
    <rect x="544" y="226" width="526" height="212" rx="3" fill="#FFFDF9" stroke="{P['amber_deep']}" stroke-width="1.1"/>
    <text x="556" y="247" font-family="Times New Roman, serif" font-size="16.0" font-weight="700" fill="{P['amber_deep']}">(c) Hungarian Matching &amp; Multi-Task Objective</text>
    <line x1="554" y1="255" x2="1060" y2="255" stroke="#E5D5BE" stroke-width="0.75"/>

    <text x="668" y="274" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.8" font-weight="700" fill="{ink}">Bipartite Match (<tspan font-style="italic">σ̂</tspan>)</text>

    <circle cx="594" cy="298" r="13" fill="{P['rose_f']}" stroke="{P['rose_deep']}" stroke-width="1.25"/>
    <text x="594" y="302.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.8" font-weight="700" font-style="italic" fill="{P['rose_deep']}">q₁</text>
    <circle cx="594" cy="334" r="13" fill="{P['rose_f']}" stroke="{P['rose_deep']}" stroke-width="1.25"/>
    <text x="594" y="338.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.8" font-weight="700" font-style="italic" fill="{P['rose_deep']}">q₂</text>
    <circle cx="594" cy="368" r="12.5" fill="{P['slate_f']}" stroke="{P['gray_line']}" stroke-width="0.95"/>
    <text x="594" y="372.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.6" font-weight="700" font-style="italic" fill="{sub}">q₃</text>

    <rect x="698" y="285" width="66" height="26" rx="2.2" fill="{P['teal_f']}" stroke="{P['teal_deep']}" stroke-width="1.2"/>
    <text x="731" y="302.5" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="11.6" font-weight="700" fill="{P['teal_deep']}">Mug GT</text>
    <rect x="698" y="321" width="66" height="26" rx="2.2" fill="{P['blue_f']}" stroke="{P['blue_deep']}" stroke-width="1.05"/>
    <text x="731" y="338.5" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="11.6" font-weight="700" fill="{P['blue_deep']}">Apple</text>
    <rect x="698" y="356" width="66" height="24" rx="2.2" fill="{P['slate_f']}" stroke="{P['gray_line']}" stroke-width="0.9" stroke-dasharray="3,2"/>
    <text x="731" y="372.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.8" font-weight="700" fill="{sub}">∅</text>

    <line x1="607" y1="298" x2="695" y2="332" stroke="#CBD5E1" stroke-width="0.85" stroke-dasharray="2.5,2"/>
    <line x1="607" y1="334" x2="695" y2="300" stroke="#CBD5E1" stroke-width="0.85" stroke-dasharray="2.5,2"/>
    <path d="M 607,298 L 694,298" fill="none" stroke="{P['teal_deep']}" stroke-width="2.0" marker-end="url(#arr-sm)"/>
    <path d="M 607,334 L 694,334" fill="none" stroke="{P['blue_deep']}" stroke-width="1.5" marker-end="url(#arr-sm)"/>
    <path d="M 607,368 L 694,368" fill="none" stroke="{P['gray_line']}" stroke-width="1.1" stroke-dasharray="3,2" marker-end="url(#arr-muted)"/>

    <line x1="782" y1="264" x2="782" y2="380" stroke="#E5D5BE" stroke-width="0.85" stroke-dasharray="3,2"/>

    <text x="926" y="274" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.8" font-weight="700" fill="{ink}">Box &amp; Mask Regression</text>
    <rect x="802" y="284" width="248" height="94" rx="2.2" fill="none" stroke="{P['gray_line']}" stroke-width="0.95" stroke-dasharray="3,2.2"/>
    <rect x="816" y="294" width="128" height="72" rx="2" fill="{P['teal_f']}" fill-opacity="0.62" stroke="{P['teal_deep']}" stroke-width="1.8"/>
    <rect x="896" y="306" width="138" height="64" rx="2" fill="{P['rose_f']}" fill-opacity="0.48" stroke="{P['rose_deep']}" stroke-width="1.7" stroke-dasharray="4,2"/>
    <path d="M 1004,338 L 938,329" fill="none" stroke="{P['amber_deep']}" stroke-width="2.3" marker-end="url(#arr-amber)"/>
    <text x="844" y="322" font-family="Times New Roman, serif" font-size="15.4" font-weight="700" font-style="italic" fill="{P['teal_deep']}">b<tspan dy="-4" font-size="9.8" font-style="normal">*</tspan><tspan dy="4">, M</tspan><tspan dy="-4" font-size="9.8" font-style="normal">*</tspan></text>
    <text x="984" y="361" font-family="Times New Roman, serif" font-size="15.4" font-weight="700" font-style="italic" fill="{P['rose_deep']}">b̂, M̂</text>

    <rect x="556" y="388" width="502" height="40" rx="2.5" fill="{P['loss_f']}"/>
    <text x="807" y="414" text-anchor="middle" font-family="Times New Roman, serif" font-size="16.2" font-weight="700" fill="{ink}">
      ℒ = <tspan font-weight="400">ℒ</tspan><tspan dy="2.2" font-size="10.4" font-weight="400">cls</tspan><tspan dy="-2.2" font-weight="400"> + <tspan font-style="italic">λ</tspan></tspan><tspan dy="2.2" font-size="9.8" font-weight="400">b</tspan><tspan dy="-2.2" font-weight="400"> ℒ</tspan><tspan dy="2.2" font-size="10.4" font-weight="400">GIoU</tspan><tspan dy="-2.2" font-weight="400">(<tspan font-style="italic">b̂, b</tspan></tspan><tspan dy="-4.4" font-size="9.8" font-weight="400">*</tspan><tspan dy="4.4" font-weight="400">) + <tspan font-style="italic">λ</tspan></tspan><tspan dy="2.2" font-size="9.8" font-weight="400">m</tspan><tspan dy="-2.2" font-weight="400"> ℒ</tspan><tspan dy="2.2" font-size="10.4" font-weight="400">Mask</tspan><tspan dy="-2.2" font-weight="400">(<tspan font-style="italic">M̂, M</tspan></tspan><tspan dy="-4.4" font-size="9.8" font-weight="400">*</tspan><tspan dy="4.4" font-weight="400">)</tspan>
    </text>
  </g>

  <!-- COMPACT CENTERED SINGLE-ROW SEMANTIC LEGEND -->
  <g id="layer-legend" transform="translate(24, 0)">
    {icon_snowflake(18, 453.5, r=4.5)}
    <rect x="28" y="447.5" width="12.5" height="11.5" rx="1" fill="{P['blue_f']}" stroke="#475569" stroke-width="0.85"/>
    <text x="45.5" y="458" font-family="Times New Roman, serif" font-size="14.0" fill="{ink}">Vision FPN</text>

    <rect x="134" y="447.5" width="12.5" height="11.5" rx="1" fill="{P['amber_f']}" stroke="{P['amber_deep']}" stroke-width="0.85"/>
    <text x="151.5" y="458" font-family="Times New Roman, serif" font-size="14.0" fill="{ink}">Text / Top-K Select</text>

    {icon_flame(290, 453.5)}
    <rect x="300" y="447.5" width="12.5" height="11.5" rx="1" fill="{P['rose_f']}" stroke="{P['rose_deep']}" stroke-width="1.35"/>
    <text x="317.5" y="458" font-family="Times New Roman, serif" font-size="14.0" font-weight="700" fill="{ink}">Bi-Fusion (Core)</text>

    <rect x="448" y="447.5" width="12.5" height="11.5" rx="1" fill="{P['loss_f']}" stroke="{P['loss_deep']}" stroke-width="0.85"/>
    <text x="465.5" y="458" font-family="Times New Roman, serif" font-size="14.0" fill="{ink}">Objectives (ℒ)</text>

    <rect x="576" y="447.5" width="12.5" height="11.5" rx="1" fill="{P['teal_f']}" stroke="{P['teal_deep']}" stroke-width="1.35"/>
    <text x="593.5" y="458" font-family="Times New Roman, serif" font-size="14.0" font-weight="700" fill="{ink}">Dynamic Mask Head</text>

    <line x1="744" y1="453.5" x2="772" y2="453.5" stroke="{ink}" stroke-width="1.15" stroke-dasharray="4,2.5" marker-end="url(#arr-sm)"/>
    <text x="779" y="458" font-family="Times New Roman, serif" font-size="14.0" fill="{ink}">Skip / Zoom</text>
  </g>
</svg>
'''


def main() -> None:
    out_svg = Path(__file__).resolve().parent / "demo_pipeline.svg"
    out_svg.write_text(build_demo_svg(), encoding="utf-8")
    print(f"Wrote compact Tier-1 highlighted demo SVG (1080x468) -> {out_svg}")


if __name__ == "__main__":
    main()
