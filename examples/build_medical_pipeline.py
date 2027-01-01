#!/usr/bin/env python3
"""Generate a pure-vector Medical Imaging + Physiological Signal Multimodal showcase diagram.

Demonstrates how `topconf-paper-figure` adapts to medical AI / MICCAI / Nature Medicine /
ICML multimodal papers using reusable icons & mascots from `references/svg_primitives.py`.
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
        f'<rect x="{x:.1f}" y="{y:.1f}" width="156" height="84" rx="3" '
        f'fill="#FAFBFC" stroke="{ink}" stroke-width="0.95" stroke-dasharray="5,2.5,1.5,2.5"/>'
        f'{mascot_svg}'
        f'{icon_snowflake(x+142, y+13, r=4.5)}'
        f'<text x="{x+28:.1f}" y="{y+17:.1f}" font-family="Helvetica, Arial, sans-serif" font-size="11.4" font-weight="700" fill="{ink}">{title}</text>'
        f'<rect x="{x+12:.1f}" y="{y+27:.1f}" width="132" height="44" rx="2.2" fill="{P["blue_f"]}" stroke="{ink}" stroke-width="1.0"/>'
        f'<rect x="{x+18:.1f}" y="{y+32:.1f}" width="120" height="14" rx="1" fill="#FFFFFF" stroke="{ink}" stroke-width="0.65"/>'
        f'<text x="{x+78:.1f}" y="{y+42.5:.1f}" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.5" font-weight="600" fill="{ink}">{subtitle}</text>'
        f'<text x="{x+78:.1f}" y="{y+63:.1f}" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.5" font-weight="700" font-style="italic" fill="{P["blue_deep"]}">Frozen Weights</text>'
    )


def build_medical_svg() -> str:
    ink = P["ink"]
    muted = P["muted"]

    # Mini 4x4 cross-modal attention heatmap cells (centered cleanly at x=549!)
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
                f'<rect x="{521+c*14.5:.1f}" y="{322+r*14.5:.1f}" width="13.0" height="13.0" rx="1" '
                f'fill="{fill}" stroke="{ink}" stroke-width="0.6"/>'
            )

    # 4 MoE Expert blocks (Top-2 active in rose, 2 inactive in slate)
    experts = [
        ("E₁", True, 56),
        ("E₂", False, 92),
        ("E₃", True, 128),
        ("E₄", False, 164),
    ]
    moe_svg = []
    for lbl, active, ey in experts:
        efill = P["rose_f"] if active else P["slate_f"]
        estroke = P["rose_deep"] if active else P["gray_line"]
        dash = "" if active else ' stroke-dasharray="3,2"'
        tcol = P["rose_deep"] if active else muted
        moe_svg.append(
            f'<rect x="652" y="{ey}" width="62" height="26" rx="2" fill="{efill}" stroke="{estroke}" stroke-width="0.95"{dash}/>'
            f'<text x="{676 if active else 683}" y="{ey+17.5}" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.5" font-weight="700" fill="{tcol}">{lbl}</text>'
        )
        # Routing wire from Router (x=612) -> Expert (x=652)
        if active:
            moe_svg.append(
                f'<path d="M 612,123 L 632,123 L 632,{ey+13} L 649,{ey+13}" fill="none" stroke="{P["rose_deep"]}" stroke-width="1.2" marker-end="url(#arr-rose)"/>'
                f'<path d="M 714,{ey+13} L 738,{ey+13} L 738,123 L 748,123" fill="none" stroke="{ink}" stroke-width="1.0"/>'
            )
        else:
            moe_svg.append(
                f'<path d="M 612,123 L 632,123 L 632,{ey+13} L 649,{ey+13}" fill="none" stroke="{P["gray_line"]}" stroke-width="0.8" stroke-dasharray="2.5,2"/>'
            )

    # Risk bars in Stage IV
    risk_bars = [
        ("Low", 0.22, P["teal_f"]),
        ("Mid", 0.34, P["amber_mid"]),
        ("High", 0.86, P["rose_mid"]),
    ]
    risk_svg = []
    for i, (rlbl, rv, rcol) in enumerate(risk_bars):
        ry = 304 + i * 17
        bw = rv * 72
        risk_svg.append(
            f'<text x="907" y="{ry+9.5}" font-family="Helvetica, Arial, sans-serif" font-size="10.4" font-weight="600" fill="{ink}">{rlbl}</text>'
            f'<rect x="938" y="{ry}" width="78" height="10" rx="1.2" fill="#F1F5F9" stroke="{P["gray_line"]}" stroke-width="0.5"/>'
            f'<rect x="938" y="{ry}" width="{bw:.1f}" height="10" rx="1.2" fill="{rcol}" stroke="{ink}" stroke-width="0.65"/>'
        )

    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="516" viewBox="0 0 1080 516">
  <defs>{standard_defs()}</defs>
  <rect width="1080" height="516" fill="#FFFFFF"/>

  <!-- LAYER 0: 4-STAGE DASHED MACRO FRAME -->
  <g id="layer-frame">
    <rect x="876" y="10" width="194" height="454" fill="#F5FBF9"/>
    <rect x="10" y="10" width="1060" height="454" fill="none" stroke="{ink}" stroke-width="1.05" stroke-dasharray="5,3"/>
    <line x1="154" y1="10" x2="154" y2="464" stroke="{ink}" stroke-width="0.95" stroke-dasharray="4,3"/>
    <line x1="444" y1="10" x2="444" y2="464" stroke="{ink}" stroke-width="0.95" stroke-dasharray="4,3"/>
    <line x1="876" y1="10" x2="876" y2="464" stroke="{ink}" stroke-width="1.25" stroke-dasharray="6,3.5"/>

    <text x="82" y="483" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.8" font-weight="700" fill="{ink}">(I) Clinical Inputs</text>
    <text x="299" y="483" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.8" font-weight="700" fill="{ink}">(II) Frozen Modality Encoders</text>
    <text x="660" y="483" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.8" font-weight="700" fill="{ink}">(III) Modality-Aware MoE &amp; Calibration</text>
    <text x="973" y="483" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.8" font-weight="700" fill="{ink}">(IV) Clinical Decision</text>
  </g>

  <!-- STAGE I: MULTIMODAL CLINICAL INPUTS (x=10..154) -->
  <g id="layer-stage1">
    <!-- 1. Medical MRI Slice -->
    {icon_mri_slice(50, 38, size=64)}
    <text x="82" y="120" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.8" font-weight="700" fill="{ink}">MRI Scan <tspan font-style="italic">x<tspan dy="2" font-size="9.2" font-style="normal">img</tspan></tspan></text>

    <!-- 2. Physiological ECG Signal -->
    {icon_ecg_wave(36, 174, w=92, h=36)}
    <text x="82" y="229" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.8" font-weight="700" fill="{ink}">ECG Signal <tspan font-style="italic">x<tspan dy="2" font-size="9.2" font-style="normal">sig</tspan></tspan></text>

    <!-- 3. Clinical Query -->
    <rect x="24" y="286" width="116" height="44" rx="2.5" fill="{P['slate_f']}" stroke="{ink}" stroke-width="0.95"/>
    <text x="82" y="305" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.8" font-weight="700" fill="{ink}">Query <tspan font-style="italic">q</tspan></text>
    <text x="82" y="322" text-anchor="middle" font-family="Times New Roman, serif" font-size="10.8" font-style="italic" fill="{muted}">“Assess risk?”</text>

    <!-- 4. Ground-Truth Diagnosis Label -->
    <rect x="24" y="370" width="116" height="38" rx="2.5" fill="{P['slate_f']}" stroke="{ink}" stroke-width="1.0"/>
    <text x="82" y="394" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.6" font-weight="700" fill="{ink}">Diagnosis <tspan font-style="italic">y<tspan dy="-5" font-size="9.2" font-style="normal">*</tspan></tspan></text>

    <!-- Orthogonal routing into Stage II -->
    <path d="M 114,70 L 176,70" fill="none" stroke="{ink}" stroke-width="1.1" marker-end="url(#arr)"/>
    <path d="M 128,192 L 176,192" fill="none" stroke="{ink}" stroke-width="1.1" marker-end="url(#arr)"/>
    <path d="M 140,308 L 176,308" fill="none" stroke="{ink}" stroke-width="1.1" marker-end="url(#arr)"/>

    <!-- Diagnosis label rail -> Calibration Loss & Gate -->
    <path d="M 82,408 L 82,452 L 809,452 L 809,418" fill="none" stroke="{ink}" stroke-width="1.05" stroke-dasharray="5,3" marker-end="url(#arr)"/>
    <rect x="196" y="443" width="166" height="16" fill="#FFFFFF"/>
    <text x="279" y="455" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.0" font-style="italic" fill="{ink}">Clinical label y* (train only)</text>
  </g>

  <!-- STAGE II: FROZEN MODALITY ENCODERS (x=154..444) -->
  <g id="layer-stage2">
    <!-- Row 1: Vision Encoder (Owl mascot + snowflake) -->
    {encoder_box(180, 34, "Vision Encoder", "3D / 2D ViT", icon_owl(195, 47, scale=0.85))}
    <path d="M 336,76 L 358,76" fill="none" stroke="{ink}" stroke-width="1.05" marker-end="url(#arr-sm)"/>
    {tensor_slices(362, 61, 56, 30, P["blue_f"],
                   f'<text x="390" y="81" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.6" font-weight="700" font-style="italic" fill="{ink}">f<tspan dy="2" font-size="9.0" font-style="normal">img</tspan></text>')}

    <!-- Row 2: Signal Encoder (Cat mascot + snowflake) -->
    {encoder_box(180, 150, "Signal Encoder", "1D Temporal Conv", icon_cat(195, 163, fill=P["amber_f"], scale=0.85))}
    <path d="M 336,192 L 358,192" fill="none" stroke="{ink}" stroke-width="1.05" marker-end="url(#arr-sm)"/>
    {tensor_slices(362, 177, 56, 30, P["amber_f"],
                   f'<text x="390" y="197" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.6" font-weight="700" font-style="italic" fill="{ink}">f<tspan dy="2" font-size="9.0" font-style="normal">sig</tspan></text>')}

    <!-- Row 3: Clinical Prompt Embedder -->
    <rect x="180" y="280" width="156" height="56" rx="3" fill="{P['slate_f']}" stroke="{ink}" stroke-width="0.95"/>
    <text x="258" y="304" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="11.4" font-weight="700" fill="{ink}">Text Embedder</text>
    <text x="258" y="322" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.2" font-style="italic" fill="{muted}">Prompt &amp; EHR context</text>
    <path d="M 336,308 L 358,308" fill="none" stroke="{ink}" stroke-width="1.05" marker-end="url(#arr-sm)"/>
    {tensor_slices(362, 293, 56, 30, P["slate_f"],
                   f'<text x="390" y="313" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.8" font-weight="700" font-style="italic" fill="{ink}">e<tspan dy="2" font-size="9.0" font-style="normal">q</tspan></text>')}
  </g>

  <!-- STAGE III: MODALITY-AWARE MoE & CALIBRATION (x=444..876) -->
  <g id="layer-stage3">
    <line x1="482" y1="226" x2="862" y2="226" stroke="#CBD5E1" stroke-width="0.95" stroke-dasharray="4,3"/>

    <!-- ==================== A. SPARSE MoE ADAPTER (TOP) ==================== -->
    <text x="482" y="33" font-family="Times New Roman, serif" font-size="15.0" font-weight="700" fill="{P['blue_deep']}">A. Modality-Aware Sparse MoE Adapter</text>

    <!-- Separated parallel routing from Stage II: x=452 (e_q), x=462 (f_sig), x=472 (f_img) -->
    <path d="M 424,76 L 472,76 L 472,110 L 516,110" fill="none" stroke="{ink}" stroke-width="1.05" marker-end="url(#arr-sm)"/>
    <circle cx="472" cy="110" r="2.3" fill="{ink}"/>
    <path d="M 472,110 L 472,318 L 480,318" fill="none" stroke="{ink}" stroke-width="1.0" stroke-dasharray="3.5,2" marker-end="url(#arr-sm)"/>

    <path d="M 424,192 L 462,192 L 462,136 L 516,136" fill="none" stroke="{ink}" stroke-width="1.05" marker-end="url(#arr-sm)"/>
    <circle cx="462" cy="192" r="2.3" fill="{ink}"/>
    <path d="M 462,192 L 462,356 L 480,356" fill="none" stroke="{ink}" stroke-width="1.0" stroke-dasharray="3.5,2" marker-end="url(#arr-sm)"/>

    <path d="M 424,308 L 452,308 L 452,386 L 480,386" fill="none" stroke="{ink}" stroke-width="1.05" marker-end="url(#arr-sm)"/>

    <!-- Router Box with clever Fox mascot -->
    <rect x="520" y="78" width="92" height="90" rx="3" fill="#FFFDF8" stroke="{ink}" stroke-width="1.0"/>
    {icon_fox(566, 102, scale=1.18)}
    <text x="566" y="130" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.2" font-weight="700" fill="{ink}">Top-2 Router</text>
    <text x="566" y="147" text-anchor="middle" font-family="Times New Roman, serif" font-size="11.4" font-style="italic" fill="{P['amber_deep']}">g(f<tspan dy="1.8" font-size="8.0" font-style="normal">img</tspan><tspan dy="-1.8">, f</tspan><tspan dy="1.8" font-size="8.0" font-style="normal">sig</tspan><tspan dy="-1.8">)</tspan></text>
    <text x="566" y="162" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.2" font-weight="600" fill="{muted}">sparse gating</text>

    <!-- 4 Experts (2 active rose, 2 inactive dashed) -->
    {"".join(moe_svg)}
    {icon_flame(701, 69)}
    {icon_flame(701, 141)}

    <!-- Sum operator & Fused Latent Token -->
    {op_circle(758, 123, "+", r=10.0, fill=P["rose_f"])}
    <path d="M 768,123 L 792,123" fill="none" stroke="{ink}" stroke-width="1.1" marker-end="url(#arr)"/>
    {tensor_slices(796, 108, 56, 30, P["rose_f"],
                   f'<text x="824" y="128" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.6" font-weight="700" font-style="italic" fill="{ink}">z<tspan dy="2" font-size="9.0" font-style="normal">fused</tspan></text>')}

    <!-- Forward wire z_fused -> Stage IV Clinical LLM -->
    <path d="M 858,123 L 902,123" fill="none" stroke="{ink}" stroke-width="1.15" marker-end="url(#arr)"/>

    <!-- ==================== B. CROSS-MODAL ALIGNMENT & CALIBRATION (BOTTOM) ==================== -->
    <text x="482" y="248" font-family="Times New Roman, serif" font-size="14.6" font-weight="700" fill="{P['amber_deep']}">B. Cross-Modal Alignment &amp; Clinical Calibration</text>

    <!-- Left: Cross-Modal Alignment Heatmap (x=482..616, y=266..414) -->
    <rect x="482" y="266" width="134" height="148" rx="2.5" fill="#FAFCFF" stroke="{ink}" stroke-width="0.95"/>
    <text x="549" y="286" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.6" font-weight="700" fill="{ink}">Cross-Modal Align</text>
    <text x="549" y="302" text-anchor="middle" font-family="Times New Roman, serif" font-size="11.0" font-style="italic" fill="{muted}">Scan ↔ Signal ↔ Query</text>
    {"".join(heat_cells)}
    <text x="549" y="403" text-anchor="middle" font-family="Times New Roman, serif" font-size="11.4" font-style="italic" fill="{P['blue_deep']}">Sim(f<tspan dy="1.8" font-size="8.0" font-style="normal">img</tspan><tspan dy="-1.8">, f</tspan><tspan dy="1.8" font-size="8.0" font-style="normal">sig</tspan><tspan dy="-1.8">)</tspan></text>

    <path d="M 616,340 L 636,340" fill="none" stroke="{ink}" stroke-width="1.05" marker-end="url(#arr-sm)"/>

    <!-- Middle: Unified Loss Block (lavender fill, x=640..736, y=266..414) -->
    <rect x="640" y="266" width="96" height="148" rx="3" fill="{P['loss_f']}" stroke="{ink}" stroke-width="1.1"/>
    <text x="688" y="290" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.5" font-weight="700" fill="{ink}">ℒ<tspan dy="2" font-size="10.5">total</tspan></text>
    <line x1="650" y1="299" x2="726" y2="299" stroke="{ink}" stroke-width="0.65" stroke-opacity="0.35"/>
    <text x="688" y="328" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.8" fill="{ink}">ℒ<tspan dy="2" font-size="8.6">risk</tspan><tspan dy="-2">(<tspan font-style="italic">ŷ, y</tspan></tspan><tspan dy="-5" font-size="8.6">*</tspan><tspan dy="5">)</tspan></text>
    <text x="688" y="357" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.8" fill="{ink}">+ ℒ<tspan dy="2" font-size="8.6">align</tspan></text>
    <text x="688" y="386" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.8" fill="{ink}">+ ℒ<tspan dy="2" font-size="8.6">bal</tspan></text>

    <!-- Right: Clinical Confidence Gate (x=756..862, y=266..414) -->
    <rect x="756" y="266" width="106" height="148" rx="2.5" fill="{P['slate_f']}" stroke="{ink}" stroke-width="1.0"/>
    {icon_shield_check(770, 282)}
    <text x="816" y="286.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.6" font-weight="700" fill="{ink}">Quality Gate</text>
    <line x1="762" y1="294" x2="856" y2="294" stroke="{ink}" stroke-width="0.6" stroke-opacity="0.35"/>

    <rect x="762" y="302" width="94" height="27" rx="2" fill="#E6F6EF" stroke="#4CA68A" stroke-width="0.85"/>
    {icon_check(774, 315.5, r=4.8)}
    <text x="818" y="319.5" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.4" font-weight="700" fill="{P['teal_deep']}">Aligned · ↑</text>

    <rect x="762" y="334" width="94" height="26" rx="2" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="0.8"/>
    <text x="809" y="351" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.2" font-weight="600" fill="{ink}">Missing → Route</text>

    <rect x="762" y="365" width="94" height="26" rx="2" fill="#FDF0F2" stroke="#E0A1AE" stroke-width="0.8"/>
    {icon_cross(774, 378, r=4.8)}
    <text x="818" y="382" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.4" font-weight="700" fill="{P['rose_deep']}">Noisy · 0×</text>

    <text x="809" y="406" text-anchor="middle" font-family="Times New Roman, serif" font-size="11.0" font-style="italic" fill="{muted}">Modality-aware weight</text>

    <path d="M 756,340 L 740,340" fill="none" stroke="{ink}" stroke-width="1.05" marker-end="url(#arr-sm)"/>

    <!-- Zero-crossing gradient rail updating MoE Experts (routed cleanly around right edge x=869!) -->
    <path d="M 688,414 L 688,434 L 869,434 L 869,208 L 683,208 L 683,194" fill="none" stroke="{P['rose_deep']}" stroke-width="1.35" marker-end="url(#arr-rose)"/>
    <rect x="708" y="425" width="134" height="16" fill="#FFFFFF"/>
    <text x="775" y="437" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.2" font-weight="700" fill="{P['rose_deep']}">∇<tspan dy="2" font-size="8.4" font-style="italic">θ</tspan><tspan dy="-2">ℒ</tspan><tspan dy="2" font-size="8.4">total</tspan><tspan dy="-2"> → MoE θ</tspan></text>
  </g>

  <!-- STAGE IV: CLINICAL DECISION & RATIONALE (x=876..1070) -->
  <g id="layer-stage4">
    <!-- Clinical Foundation LLM with Robot mascot + LoRA -->
    <rect x="906" y="68" width="134" height="106" rx="3" fill="{P['teal_f']}" stroke="{ink}" stroke-width="1.05"/>
    {icon_robot(932, 95, fill="#FFFFFF", scale=1.12)}
    {icon_snowflake(1024, 84, r=4.4)}
    <text x="984" y="99" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="11.8" font-weight="700" fill="{ink}">Clinical LLM</text>
    <rect x="920" y="114" width="106" height="22" rx="2" fill="#FFFFFF" stroke="{ink}" stroke-width="0.7"/>
    <text x="973" y="129" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.0" font-style="italic" fill="{ink}">z<tspan dy="2" font-size="8.4" font-style="normal">fused</tspan><tspan dy="-2"> + Query q</tspan></text>
    <rect x="932" y="143" width="82" height="22" rx="2" fill="{P['rose_f']}" stroke="{P['rose_deep']}" stroke-width="0.85"/>
    <text x="965" y="158" text-anchor="middle" font-family="Times New Roman, serif" font-size="11.6" font-weight="700" fill="{P['rose_deep']}">LoRA <tspan font-style="italic">θ</tspan></text>
    {icon_flame(1002, 154)}

    <path d="M 973,174 L 973,204" fill="none" stroke="{ink}" stroke-width="1.15" marker-end="url(#arr)"/>

    <!-- Clinician-facing Output Card with Doctor mascot -->
    <rect x="896" y="208" width="154" height="62" rx="2.5" fill="#FFFFFF" stroke="{P['teal_deep']}" stroke-width="1.0"/>
    {icon_doctor(912, 229, scale=1.02)}
    {icon_medical_cross(1036, 228, r=5.0)}
    <text x="975" y="232.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.2" font-weight="700" fill="{P['teal_deep']}">Clinical Rationale</text>
    <text x="973" y="256" text-anchor="middle" font-family="Times New Roman, serif" font-size="11.0" font-style="italic" fill="{ink}">“Focal ROI + ST elevation”</text>

    <path d="M 973,270 L 973,286" fill="none" stroke="{ink}" stroke-width="1.0" marker-end="url(#arr-sm)"/>

    <!-- Risk Stratification Bar Card -->
    <rect x="896" y="290" width="154" height="74" rx="2.5" fill="#FFFFFF" stroke="{ink}" stroke-width="0.95"/>
    {"".join(risk_svg)}

    <line x1="896" y1="384" x2="1050" y2="384" stroke="#BFE2D9" stroke-width="0.9" stroke-dasharray="3,2"/>
    <text x="973" y="408" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.2" font-weight="700" fill="{P['teal_deep']}">Interpretable Triage</text>
    <text x="973" y="428" text-anchor="middle" font-family="Times New Roman, serif" font-size="11.8" font-style="italic" fill="{muted}">Modality-robust prediction</text>
  </g>

  <!-- CENTERED SINGLE-ROW SEMANTIC LEGEND -->
  <g id="layer-legend" transform="translate(86, 0)">
    {icon_snowflake(22, 502.5, r=4.3)}
    <rect x="31" y="497" width="12" height="11" rx="1" fill="{P['blue_f']}" stroke="{ink}" stroke-width="0.8"/>
    <text x="48" y="507" font-family="Times New Roman, serif" font-size="12.6" fill="{ink}">Frozen Encoder</text>

    {icon_flame(152, 502.5)}
    <rect x="161" y="497" width="12" height="11" rx="1" fill="{P['rose_f']}" stroke="{ink}" stroke-width="0.8"/>
    <text x="178" y="507" font-family="Times New Roman, serif" font-size="12.6" fill="{ink}">Active MoE / LoRA</text>

    <rect x="304" y="497" width="12" height="11" rx="1" fill="{P['amber_f']}" stroke="{ink}" stroke-width="0.8"/>
    <text x="321" y="507" font-family="Times New Roman, serif" font-size="12.6" fill="{ink}">Physio Signal / Router</text>

    <rect x="466" y="497" width="12" height="11" rx="1" fill="{P['loss_f']}" stroke="{ink}" stroke-width="0.8"/>
    <text x="483" y="507" font-family="Times New Roman, serif" font-size="12.6" fill="{ink}">Objectives (ℒ)</text>

    <rect x="582" y="497" width="12" height="11" rx="1" fill="{P['teal_f']}" stroke="{ink}" stroke-width="0.8"/>
    <text x="599" y="507" font-family="Times New Roman, serif" font-size="12.6" fill="{ink}">Clinical LLM / Output</text>

    <line x1="744" y1="502.5" x2="770" y2="502.5" stroke="{ink}" stroke-width="1.05" stroke-dasharray="4,2.5" marker-end="url(#arr-sm)"/>
    <text x="777" y="507" font-family="Times New Roman, serif" font-size="12.6" fill="{ink}">Cross-Modal / Label</text>
  </g>
</svg>
'''


def main() -> None:
    out_svg = Path(__file__).resolve().parent / "medical_pipeline.svg"
    out_svg.write_text(build_medical_svg(), encoding="utf-8")
    print(f"Wrote medical SVG -> {out_svg}")


if __name__ == "__main__":
    main()
