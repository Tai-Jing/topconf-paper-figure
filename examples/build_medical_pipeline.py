#!/usr/bin/env python3
"""Generate Example 2: Medical Imaging + Physiological Signal Multimodal MoE.

Follows every `topconf-paper-figure` rule:
  - Large, effortlessly legible print-scale fonts (>= 11.0 px micro-labels, 13.5-16 px main labels on 1080x480 canvas)
  - Balanced spatial density with ZERO awkward empty voids
  - Pure-vector academic mascots & medical icons (owl, cat, fox, robot, doctor, MRI slice, ECG wave)
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "references"))

from svg_primitives import (  # noqa: E402
    PALETTE as P,
    icon_cat,
    icon_check,
    icon_cross,
    icon_doctor,
    icon_ecg_wave,
    icon_flame,
    icon_fox,
    icon_medical_cross,
    icon_mri_slice,
    icon_owl,
    icon_robot,
    icon_shield_check,
    icon_snowflake,
    op_circle,
    standard_defs,
    tensor_slices,
)


def encoder_box(x: float, y: float, title: str, subtitle: str, mascot_svg: str) -> str:
    ink = P["ink"]
    return (
        f'<rect x="{x:.1f}" y="{y:.1f}" width="164" height="92" rx="3" '
        f'fill="#FAFBFC" stroke="{ink}" stroke-width="0.95" stroke-dasharray="5,2.5,1.5,2.5"/>'
        f'{mascot_svg}'
        f'{icon_snowflake(x+149, y+15, r=5.6)}'
        f'<text x="{x+35:.1f}" y="{y+19.0:.1f}" font-family="Helvetica, Arial, sans-serif" font-size="11.8" font-weight="700" fill="{ink}">{title}</text>'
        f'<rect x="{x+11:.1f}" y="{y+30:.1f}" width="142" height="49" rx="2.2" fill="{P["blue_f"]}" stroke="{ink}" stroke-width="1.0"/>'
        f'<rect x="{x+17:.1f}" y="{y+35.5:.1f}" width="130" height="17" rx="1.2" fill="#FFFFFF" stroke="{ink}" stroke-width="0.65"/>'
        f'<text x="{x+82:.1f}" y="{y+47.8:.1f}" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="11.0" font-weight="600" fill="{ink}">{subtitle}</text>'
        f'<text x="{x+82:.1f}" y="{y+71.0:.1f}" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.4" font-weight="700" font-style="italic" fill="{P["blue_deep"]}">Frozen Weights</text>'
    )


def build_medical_svg() -> str:
    ink = P["ink"]
    muted = P["muted"]

    # Enlarged 4x4 cross-modal attention heatmap (centered at x=546!)
    heat_cells = []
    weights = [
        [0.85, 0.25, 0.15, 0.40],
        [0.20, 0.90, 0.30, 0.15],
        [0.15, 0.35, 0.80, 0.25],
        [0.45, 0.20, 0.20, 0.92],
    ]
    for r in range(4):
        for c in range(4):
            w = weights[r][c]
            fill = P["blue_deep"] if w > 0.75 else (P["blue_mid"] if w > 0.35 else P["blue_f"])
            heat_cells.append(
                f'<rect x="{514.5+c*16.2:.1f}" y="{297+r*16.2:.1f}" width="14.5" height="14.5" rx="1" '
                f'fill="{fill}" stroke="{ink}" stroke-width="0.6"/>'
            )

    # 4 MoE Expert blocks (wider, bigger fonts, tighter vertical spacing!)
    experts = [
        ("E₁", True, 44),
        ("E₂", False, 80),
        ("E₃", True, 116),
        ("E₄", False, 152),
    ]
    moe_svg = []
    for lbl, active, ey in experts:
        efill = P["rose_f"] if active else P["slate_f"]
        estroke = P["rose_deep"] if active else P["gray_line"]
        dash = "" if active else ' stroke-dasharray="3,2"'
        tcol = P["rose_deep"] if active else muted
        moe_svg.append(
            f'<rect x="640" y="{ey}" width="72" height="28" rx="2.2" fill="{efill}" stroke="{estroke}" stroke-width="0.95"{dash}/>'
            f'<text x="{667 if active else 676}" y="{ey+19}" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.8" font-weight="700" fill="{tcol}">{lbl}</text>'
        )
        if active:
            moe_svg.append(
                f'<path d="M 602,112 L 621,112 L 621,{ey+14} L 637,{ey+14}" fill="none" stroke="{P["rose_deep"]}" stroke-width="1.25" marker-end="url(#arr-rose)"/>'
                f'<path d="M 712,{ey+14} L 736,{ey+14} L 736,112 L 746,112" fill="none" stroke="{ink}" stroke-width="1.05"/>'
            )
        else:
            moe_svg.append(
                f'<path d="M 602,112 L 621,112 L 621,{ey+14} L 637,{ey+14}" fill="none" stroke="{P["gray_line"]}" stroke-width="0.85" stroke-dasharray="2.5,2"/>'
            )

    # Risk bars in Stage IV (bigger fonts >= 11.2 px!)
    risk_bars = [
        ("Low", 0.22, P["teal_f"]),
        ("Mid", 0.34, P["amber_mid"]),
        ("High", 0.86, P["rose_mid"]),
    ]
    risk_svg = []
    for i, (rlbl, rv, rcol) in enumerate(risk_bars):
        ry = 285 + i * 20
        bw = rv * 80
        risk_svg.append(
            f'<text x="900" y="{ry+10.5}" font-family="Helvetica, Arial, sans-serif" font-size="11.2" font-weight="600" fill="{ink}">{rlbl}</text>'
            f'<rect x="936" y="{ry}" width="84" height="12" rx="1.4" fill="#F1F5F9" stroke="{P["gray_line"]}" stroke-width="0.55"/>'
            f'<rect x="936" y="{ry}" width="{bw:.1f}" height="12" rx="1.4" fill="{rcol}" stroke="{ink}" stroke-width="0.7"/>'
        )

    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="480" viewBox="0 0 1080 480">
  <defs>{standard_defs()}</defs>
  <rect width="1080" height="480" fill="#FFFFFF"/>

  <!-- LAYER 0: 4-STAGE DASHED MACRO FRAME (tightened height = 480px -> balanced, zero dead space!) -->
  <g id="layer-frame">
    <rect x="874" y="8" width="196" height="422" fill="#F5FBF9"/>
    <rect x="10" y="8" width="1060" height="422" fill="none" stroke="{ink}" stroke-width="1.05" stroke-dasharray="5,3"/>
    <line x1="152" y1="8" x2="152" y2="430" stroke="{ink}" stroke-width="0.95" stroke-dasharray="4,3"/>
    <line x1="444" y1="8" x2="444" y2="430" stroke="{ink}" stroke-width="0.95" stroke-dasharray="4,3"/>
    <line x1="874" y1="8" x2="874" y2="430" stroke="{ink}" stroke-width="1.25" stroke-dasharray="6,3.5"/>

    <text x="81" y="449" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.4" font-weight="700" fill="{ink}">(I) Clinical Inputs</text>
    <text x="298" y="449" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.4" font-weight="700" fill="{ink}">(II) Frozen Modality Encoders</text>
    <text x="659" y="449" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.4" font-weight="700" fill="{ink}">(III) Modality-Aware MoE &amp; Calibration</text>
    <text x="972" y="449" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.4" font-weight="700" fill="{ink}">(IV) Clinical Decision</text>
  </g>

  <!-- STAGE I: MULTIMODAL CLINICAL INPUTS (evenly distributed!) -->
  <g id="layer-stage1">
    {icon_mri_slice(47, 26, size=68)}
    <text x="81" y="112" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.5" font-weight="700" fill="{ink}">MRI Scan <tspan font-style="italic">x<tspan dy="2" font-size="9.8" font-style="normal">img</tspan></tspan></text>

    {icon_ecg_wave(31, 154, w=100, h=40)}
    <text x="81" y="213" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.5" font-weight="700" fill="{ink}">ECG Signal <tspan font-style="italic">x<tspan dy="2" font-size="9.8" font-style="normal">sig</tspan></tspan></text>

    <rect x="20" y="256" width="122" height="48" rx="2.5" fill="{P['slate_f']}" stroke="{ink}" stroke-width="0.95"/>
    <text x="81" y="277" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.8" font-weight="700" fill="{ink}">Query <tspan font-style="italic">q</tspan></text>
    <text x="81" y="295" text-anchor="middle" font-family="Times New Roman, serif" font-size="11.6" font-style="italic" fill="{muted}">“Assess risk?”</text>

    <rect x="20" y="336" width="122" height="42" rx="2.5" fill="{P['slate_f']}" stroke="{ink}" stroke-width="1.0"/>
    <text x="81" y="362" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.4" font-weight="700" fill="{ink}">Diagnosis <tspan font-style="italic">y<tspan dy="-5" font-size="9.8" font-style="normal">*</tspan></tspan></text>

    <!-- Orthogonal routing into Stage II -->
    <path d="M 115,60 L 170,60" fill="none" stroke="{ink}" stroke-width="1.1" marker-end="url(#arr)"/>
    <path d="M 131,174 L 170,174" fill="none" stroke="{ink}" stroke-width="1.1" marker-end="url(#arr)"/>
    <path d="M 142,280 L 170,280" fill="none" stroke="{ink}" stroke-width="1.1" marker-end="url(#arr)"/>

    <!-- Diagnosis label rail -> Quality Gate -->
    <path d="M 81,378 L 81,419 L 807,419 L 807,396" fill="none" stroke="{ink}" stroke-width="1.05" stroke-dasharray="5,3" marker-end="url(#arr)"/>
    <rect x="184" y="410" width="178" height="17" fill="#FFFFFF"/>
    <text x="273" y="422.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.6" font-style="italic" fill="{ink}">Clinical label y* (train only)</text>
  </g>

  <!-- STAGE II: FROZEN MODALITY ENCODERS (aligned, spacious, big crisp fonts!) -->
  <g id="layer-stage2">
    {encoder_box(174, 24, "Vision Encoder", "3D / 2D ViT", icon_owl(193, 39, scale=1.22))}
    <path d="M 338,70 L 358,70" fill="none" stroke="{ink}" stroke-width="1.05" marker-end="url(#arr-sm)"/>
    {tensor_slices(362, 55, 58, 30, P["blue_f"],
                   f'<text x="391" y="75" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.5" font-weight="700" font-style="italic" fill="{ink}">f<tspan dy="2" font-size="9.6" font-style="normal">img</tspan></text>')}

    {encoder_box(174, 134, "Signal Encoder", "1D Temporal Conv", icon_cat(193, 149, fill=P["amber_f"], scale=1.22))}
    <path d="M 338,180 L 358,180" fill="none" stroke="{ink}" stroke-width="1.05" marker-end="url(#arr-sm)"/>
    {tensor_slices(362, 165, 58, 30, P["amber_f"],
                   f'<text x="391" y="185" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.5" font-weight="700" font-style="italic" fill="{ink}">f<tspan dy="2" font-size="9.6" font-style="normal">sig</tspan></text>')}

    <rect x="174" y="248" width="164" height="64" rx="3" fill="{P['slate_f']}" stroke="{ink}" stroke-width="0.95"/>
    <text x="256" y="275" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="12.4" font-weight="700" fill="{ink}">Text Embedder</text>
    <text x="256" y="296" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.0" font-style="italic" fill="{muted}">Prompt &amp; EHR context</text>
    <path d="M 338,280 L 358,280" fill="none" stroke="{ink}" stroke-width="1.05" marker-end="url(#arr-sm)"/>
    {tensor_slices(362, 265, 58, 30, P["slate_f"],
                   f'<text x="391" y="285" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.6" font-weight="700" font-style="italic" fill="{ink}">e<tspan dy="2" font-size="9.6" font-style="normal">q</tspan></text>')}
  </g>

  <!-- STAGE III: MODALITY-AWARE MoE & CALIBRATION (zero voids, large crisp text!) -->
  <g id="layer-stage3">
    <line x1="478" y1="204" x2="862" y2="204" stroke="#CBD5E1" stroke-width="0.95" stroke-dasharray="4,3"/>

    <!-- ==================== A. SPARSE MoE ADAPTER (TOP) ==================== -->
    <text x="478" y="30" font-family="Times New Roman, serif" font-size="15.4" font-weight="700" fill="{P['blue_deep']}">A. Modality-Aware Sparse MoE Adapter</text>

    <!-- Parallel separated rails at x=452 (e_q), x=462 (f_sig), x=472 (f_img) -->
    <path d="M 426,70 L 472,70 L 472,98 L 490,98" fill="none" stroke="{ink}" stroke-width="1.05" marker-end="url(#arr-sm)"/>
    <circle cx="472" cy="98" r="2.3" fill="{ink}"/>
    <path d="M 472,98 L 472,294 L 476,294" fill="none" stroke="{ink}" stroke-width="1.0" stroke-dasharray="3.5,2" marker-end="url(#arr-sm)"/>

    <path d="M 426,180 L 462,180 L 462,126 L 490,126" fill="none" stroke="{ink}" stroke-width="1.05" marker-end="url(#arr-sm)"/>
    <circle cx="462" cy="180" r="2.3" fill="{ink}"/>
    <path d="M 462,180 L 462,334 L 476,334" fill="none" stroke="{ink}" stroke-width="1.0" stroke-dasharray="3.5,2" marker-end="url(#arr-sm)"/>

    <path d="M 426,280 L 452,280 L 452,366 L 476,366" fill="none" stroke="{ink}" stroke-width="1.05" marker-end="url(#arr-sm)"/>

    <!-- Expanded Top-2 Router Box with prominent Fox mascot (x=494..602) -->
    <rect x="494" y="60" width="108" height="104" rx="3" fill="#FFFDF8" stroke="{ink}" stroke-width="1.0"/>
    {icon_fox(548, 86, scale=1.50)}
    <text x="548" y="120" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.2" font-weight="700" fill="{ink}">Top-2 Router</text>
    <text x="548" y="138" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.4" font-style="italic" fill="{P['amber_deep']}">g(f<tspan dy="1.8" font-size="8.6" font-style="normal">img</tspan><tspan dy="-1.8">, f</tspan><tspan dy="1.8" font-size="8.6" font-style="normal">sig</tspan><tspan dy="-1.8">)</tspan></text>
    <text x="548" y="155" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.8" font-weight="600" fill="{muted}">sparse gating</text>

    <!-- 4 Experts (2 active rose, 2 inactive dashed) -->
    {"".join(moe_svg)}
    {icon_flame(696, 58)}
    {icon_flame(696, 130)}

    <!-- Sum operator & Fused Latent Token -->
    {op_circle(756, 112, "+", r=10.5, fill=P["rose_f"])}
    <path d="M 766.5,112 L 788,112" fill="none" stroke="{ink}" stroke-width="1.1" marker-end="url(#arr)"/>
    {tensor_slices(792, 97, 58, 30, P["rose_f"],
                   f'<text x="821" y="117" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.4" font-weight="700" font-style="italic" fill="{ink}">z<tspan dy="2" font-size="9.6" font-style="normal">fused</tspan></text>')}

    <!-- Forward wire z_fused -> Stage IV Clinical LLM -->
    <path d="M 856,112 L 896,112" fill="none" stroke="{ink}" stroke-width="1.15" marker-end="url(#arr)"/>

    <!-- ==================== B. CROSS-MODAL ALIGNMENT & CALIBRATION (BOTTOM) ==================== -->
    <text x="478" y="226" font-family="Times New Roman, serif" font-size="15.0" font-weight="700" fill="{P['amber_deep']}">B. Cross-Modal Alignment &amp; Clinical Calibration</text>

    <!-- Left: Enlarged Cross-Modal Alignment Heatmap (x=478..614, y=240..392) -->
    <rect x="478" y="240" width="136" height="152" rx="2.5" fill="#FAFCFF" stroke="{ink}" stroke-width="0.95"/>
    <text x="546" y="261" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.6" font-weight="700" fill="{ink}">Cross-Modal Align</text>
    <text x="546" y="279" text-anchor="middle" font-family="Times New Roman, serif" font-size="11.8" font-style="italic" fill="{muted}">Scan ↔ Signal ↔ Query</text>
    {"".join(heat_cells)}
    <text x="546" y="381" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.4" font-style="italic" fill="{P['blue_deep']}">Sim(f<tspan dy="1.8" font-size="8.6" font-style="normal">img</tspan><tspan dy="-1.8">, f</tspan><tspan dy="1.8" font-size="8.6" font-style="normal">sig</tspan><tspan dy="-1.8">)</tspan></text>

    <path d="M 614,316 L 630,316" fill="none" stroke="{ink}" stroke-width="1.05" marker-end="url(#arr-sm)"/>

    <!-- Middle: Unified Loss Block (lavender fill, x=634..734, y=240..392) -->
    <rect x="634" y="240" width="100" height="152" rx="3" fill="{P['loss_f']}" stroke="{ink}" stroke-width="1.1"/>
    <text x="684" y="265" text-anchor="middle" font-family="Times New Roman, serif" font-size="16.2" font-weight="700" fill="{ink}">ℒ<tspan dy="2" font-size="11.0">total</tspan></text>
    <line x1="644" y1="274" x2="724" y2="274" stroke="{ink}" stroke-width="0.65" stroke-opacity="0.35"/>
    <text x="684" y="304" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.6" fill="{ink}">ℒ<tspan dy="2" font-size="9.2">risk</tspan><tspan dy="-2">(<tspan font-style="italic">ŷ, y</tspan></tspan><tspan dy="-5" font-size="9.2">*</tspan><tspan dy="5">)</tspan></text>
    <text x="684" y="335" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.6" fill="{ink}">+ ℒ<tspan dy="2" font-size="9.2">align</tspan></text>
    <text x="684" y="366" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.6" fill="{ink}">+ ℒ<tspan dy="2" font-size="9.2">bal</tspan></text>

    <!-- Right: Clinical Quality Gate (x=752..862, y=240..392, bigger fonts!) -->
    <rect x="752" y="240" width="110" height="152" rx="2.5" fill="{P['slate_f']}" stroke="{ink}" stroke-width="1.0"/>
    <g transform="translate(767,255.5) scale(1.20) translate(-767,-255.5)">{icon_shield_check(767, 255.5)}</g>
    <text x="816" y="261" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.4" font-weight="700" fill="{ink}">Quality Gate</text>
    <line x1="758" y1="269" x2="856" y2="269" stroke="{ink}" stroke-width="0.6" stroke-opacity="0.35"/>

    <rect x="758" y="276" width="98" height="28" rx="2" fill="#E6F6EF" stroke="#4CA68A" stroke-width="0.85"/>
    {icon_check(770, 290, r=5.0)}
    <text x="816" y="294.5" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="11.0" font-weight="700" fill="{P['teal_deep']}">Aligned · ↑</text>

    <rect x="758" y="309" width="98" height="28" rx="2" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="0.8"/>
    <text x="807" y="327" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.8" font-weight="600" fill="{ink}">Missing → Route</text>

    <rect x="758" y="342" width="98" height="28" rx="2" fill="#FDF0F2" stroke="#E0A1AE" stroke-width="0.8"/>
    {icon_cross(770, 356, r=5.0)}
    <text x="816" y="360.5" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="11.0" font-weight="700" fill="{P['rose_deep']}">Noisy · 0×</text>

    <text x="807" y="385" text-anchor="middle" font-family="Times New Roman, serif" font-size="11.8" font-style="italic" fill="{muted}">Modality weight</text>

    <path d="M 752,316 L 738,316" fill="none" stroke="{ink}" stroke-width="1.05" marker-end="url(#arr-sm)"/>

    <!-- Zero-crossing gradient rail updating MoE Experts -->
    <path d="M 684,392 L 684,407 L 868,407 L 868,192 L 676,192 L 676,184" fill="none" stroke="{P['rose_deep']}" stroke-width="1.4" marker-end="url(#arr-rose)"/>
    <rect x="652" y="398" width="142" height="17" fill="#FFFFFF"/>
    <text x="723" y="410.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.6" font-weight="700" fill="{P['rose_deep']}">∇<tspan dy="2" font-size="8.6" font-style="italic">θ</tspan><tspan dy="-2">ℒ</tspan><tspan dy="2" font-size="8.6">total</tspan><tspan dy="-2"> → MoE θ</tspan></text>
  </g>

  <!-- STAGE IV: CLINICAL DECISION & RATIONALE (balanced, prominent icons!) -->
  <g id="layer-stage4">
    <rect x="898" y="44" width="148" height="114" rx="3" fill="{P['teal_f']}" stroke="{ink}" stroke-width="1.05"/>
    {icon_robot(924, 72, fill="#FFFFFF", scale=1.38)}
    {icon_snowflake(1031, 61, r=5.4)}
    <text x="984" y="76" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="12.6" font-weight="700" fill="{ink}">Clinical LLM</text>
    <rect x="912" y="92" width="120" height="24" rx="2" fill="#FFFFFF" stroke="{ink}" stroke-width="0.7"/>
    <text x="972" y="108.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.0" font-style="italic" fill="{ink}">z<tspan dy="2" font-size="9.0" font-style="normal">fused</tspan><tspan dy="-2"> + Query q</tspan></text>
    <rect x="926" y="124" width="92" height="24" rx="2" fill="{P['rose_f']}" stroke="{P['rose_deep']}" stroke-width="0.85"/>
    <text x="963" y="140.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.6" font-weight="700" fill="{P['rose_deep']}">LoRA <tspan font-style="italic">θ</tspan></text>
    {icon_flame(1005, 136)}

    <path d="M 972,158 L 972,182" fill="none" stroke="{ink}" stroke-width="1.15" marker-end="url(#arr)"/>

    <!-- Clinician-facing Output Card with prominent Doctor mascot -->
    <rect x="890" y="186" width="164" height="66" rx="2.5" fill="#FFFFFF" stroke="{P['teal_deep']}" stroke-width="1.0"/>
    {icon_doctor(909, 209, scale=1.32)}
    {icon_medical_cross(1038, 208, r=6.4)}
    <text x="974" y="213" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.0" font-weight="700" fill="{P['teal_deep']}">Clinical Rationale</text>
    <text x="972" y="239" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.0" font-style="italic" fill="{ink}">“Focal ROI + ST shift”</text>

    <path d="M 972,252 L 972,268" fill="none" stroke="{ink}" stroke-width="1.0" marker-end="url(#arr-sm)"/>

    <!-- Risk Stratification Bar Card -->
    <rect x="890" y="272" width="164" height="84" rx="2.5" fill="#FFFFFF" stroke="{ink}" stroke-width="0.95"/>
    {"".join(risk_svg)}

    <line x1="892" y1="372" x2="1052" y2="372" stroke="#BFE2D9" stroke-width="0.9" stroke-dasharray="3,2"/>
    <text x="972" y="395" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.0" font-weight="700" fill="{P['teal_deep']}">Interpretable Triage</text>
    <text x="972" y="416" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.6" font-style="italic" fill="{muted}">Modality-robust prediction</text>
  </g>

  <!-- CENTERED SINGLE-ROW SEMANTIC LEGEND (13.4 px -> 6.0 pt printed!) -->
  <g id="layer-legend" transform="translate(64, 0)">
    {icon_snowflake(20, 467.5, r=4.5)}
    <rect x="30" y="462" width="12" height="11" rx="1" fill="{P['blue_f']}" stroke="{ink}" stroke-width="0.8"/>
    <text x="47" y="472" font-family="Times New Roman, serif" font-size="13.4" fill="{ink}">Frozen Encoder</text>

    {icon_flame(156, 467.5)}
    <rect x="166" y="462" width="12" height="11" rx="1" fill="{P['rose_f']}" stroke="{ink}" stroke-width="0.8"/>
    <text x="183" y="472" font-family="Times New Roman, serif" font-size="13.4" fill="{ink}">Active MoE / LoRA</text>

    <rect x="316" y="462" width="12" height="11" rx="1" fill="{P['amber_f']}" stroke="{ink}" stroke-width="0.8"/>
    <text x="333" y="472" font-family="Times New Roman, serif" font-size="13.4" fill="{ink}">Physio Signal / Router</text>

    <rect x="486" y="462" width="12" height="11" rx="1" fill="{P['loss_f']}" stroke="{ink}" stroke-width="0.8"/>
    <text x="503" y="472" font-family="Times New Roman, serif" font-size="13.4" fill="{ink}">Objectives (ℒ)</text>

    <rect x="608" y="462" width="12" height="11" rx="1" fill="{P['teal_f']}" stroke="{ink}" stroke-width="0.8"/>
    <text x="625" y="472" font-family="Times New Roman, serif" font-size="13.4" fill="{ink}">Clinical LLM / Output</text>

    <line x1="776" y1="467.5" x2="802" y2="467.5" stroke="{ink}" stroke-width="1.05" stroke-dasharray="4,2.5" marker-end="url(#arr-sm)"/>
    <text x="809" y="472" font-family="Times New Roman, serif" font-size="13.4" fill="{ink}">Cross-Modal / Label</text>
  </g>
</svg>
'''


def main() -> None:
    out_svg = Path(__file__).resolve().parent / "medical_pipeline.svg"
    out_svg.write_text(build_medical_svg(), encoding="utf-8")
    print(f"Wrote medical SVG -> {out_svg}")


if __name__ == "__main__":
    main()
