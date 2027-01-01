#!/usr/bin/env python3
"""Generate Example 2: Medical Imaging (FLAIR MRI) + ECG Multimodal MoE (Layout B: Left Macro + Right Micro).

Demonstrates Layout B in `topconf-paper-figure` (Left Macro Spine ~60% + Right Micro Dissections ~40%):
  - Left Panel (a): Real axial FLAIR Brain MRI (with golden vector ROI ring) + clinical millimeter-grid ECG strip
    -> 3D Frozen Encoder Slabs (owl & cat mascots) -> Sparse MoE Fan-Out (Fox router activating E1, E3 vs. crossed-out E2, E4)
    -> Direct ⊕ fusion -> Clinical LLM + Rationale & Risk Triage (unboxed, clean hairline separation).
  - Right Panel (b): Cross-Modal Similarity Matrix (unboxed 4x4 heatmap) + Quality Gate (3 symbolic ✓/✗ rows)
    + generous borderless `ℒ_total` objective strip (`16.0 px`).
  - Zero box-spam, pruned filler text, high-contrast dark ink, generous print-scale typography (1080 x 506 px).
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
    icon_cat,
    icon_check,
    icon_cross,
    icon_doctor,
    icon_flame,
    icon_fox,
    icon_medical_cross,
    icon_owl,
    icon_robot,
    icon_shield_check,
    icon_snowflake,
    op_circle,
    standard_defs,
    tensor_slices,
)


def _img_data_uri(path: Path) -> str:
    b64 = base64.b64encode(path.read_bytes()).decode("ascii")
    mime = "image/png" if path.suffix.lower() == ".png" else "image/jpeg"
    return f"data:{mime};base64,{b64}"


def clinical_ecg_strip(x: float, y: float, w: float = 96.0, h: float = 44.0) -> str:
    """Authentic clinical millimeter-grid ECG strip with 2-beat P-Q-R-S-T trace & ST highlight."""
    ink = P["ink"]
    out = [f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="2" fill="#FFFBF7" stroke="{ink}" stroke-width="1.05"/>']
    gx = x + 12.0
    while gx < x + w - 2:
        out.append(f'<line x1="{gx:.1f}" y1="{y+1:.1f}" x2="{gx:.1f}" y2="{y+h-1:.1f}" stroke="#F6D5DA" stroke-width="0.55"/>')
        gx += 12.0
    gy = y + 11.0
    while gy < y + h - 2:
        out.append(f'<line x1="{x+1:.1f}" y1="{gy:.1f}" x2="{x+w-1:.1f}" y2="{gy:.1f}" stroke="#F6D5DA" stroke-width="0.55"/>')
        gy += 11.0

    out.append(f'<rect x="{x+w*0.55:.1f}" y="{y+5:.1f}" width="{w*0.19:.1f}" height="{h-10:.1f}" rx="1.5" fill="{P["amber_mid"]}" fill-opacity="0.34"/>')
    mid = y + h * 0.58
    pts = [
        (x + 3, mid),
        (x + w * 0.10, mid),
        (x + w * 0.15, mid - h * 0.13),
        (x + w * 0.20, mid),
        (x + w * 0.23, mid + h * 0.16),
        (x + w * 0.28, mid - h * 0.44),
        (x + w * 0.33, mid + h * 0.28),
        (x + w * 0.37, mid - h * 0.08),
        (x + w * 0.43, mid - h * 0.18),
        (x + w * 0.49, mid),
        (x + w * 0.55, mid),
        (x + w * 0.58, mid + h * 0.14),
        (x + w * 0.63, mid - h * 0.46),
        (x + w * 0.68, mid + h * 0.24),
        (x + w * 0.72, mid - h * 0.16),
        (x + w * 0.80, mid - h * 0.22),
        (x + w * 0.88, mid),
        (x + w - 3, mid),
    ]
    d = " ".join(f"{'M' if i == 0 else 'L'} {px:.1f},{py:.1f}" for i, (px, py) in enumerate(pts))
    out.append(f'<path d="{d}" fill="none" stroke="{P["rose_deep"]}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>')
    return "\n    ".join(out)


def build_medical_svg() -> str:
    ink = P["ink"]
    sub = "#2C3540"
    mri_uri = _img_data_uri(Path(__file__).resolve().parent / "assets" / "brain_mri.jpg")

    # MRI in Panel (a) Left: 84x84 at (32, 54) -> focal lesion at u=0.617, v=0.339
    mx, my, ms = 32.0, 54.0, 84.0
    lx, ly = mx + ms * 0.617, my + ms * 0.339

    # MoE Experts inside Left Macro Spine (x=422..498, 4 clean slabs: 2 active rose, 2 crossed-out idle)
    experts = [
        ("E₁", True, 56),
        ("E₂", False, 102),
        ("E₃", True, 148),
        ("E₄", False, 194),
    ]
    moe_svg = []
    for lbl, active, ey in experts:
        if active:
            moe_svg.append(
                f'<rect x="422" y="{ey}" width="74" height="32" rx="2.2" fill="{P["rose_f"]}" stroke="{P["rose_deep"]}" stroke-width="1.05"/>'
                f'<text x="451" y="{ey+21.5}" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.2" font-weight="700" fill="{P["rose_deep"]}">{lbl}</text>'
                f'{icon_flame(479, ey+16)}'
                f'<path d="M 380,141 L 401,141 L 401,{ey+16} L 418,{ey+16}" fill="none" stroke="{P["rose_deep"]}" stroke-width="1.4" marker-end="url(#arr-rose)"/>'
                f'<path d="M 496,{ey+16} L 520,{ey+16} L 520,141 L 531,141" fill="none" stroke="{ink}" stroke-width="1.15"/>'
            )
        else:
            moe_svg.append(
                f'<rect x="422" y="{ey}" width="74" height="32" rx="2.2" fill="#F8FAFC" stroke="{P["gray_line"]}" stroke-width="0.9" stroke-dasharray="3.5,2"/>'
                f'<line x1="428" y1="{ey+6}" x2="490" y2="{ey+26}" stroke="#CBD5E1" stroke-width="0.95"/>'
                f'<line x1="490" y1="{ey+6}" x2="428" y2="{ey+26}" stroke="#CBD5E1" stroke-width="0.95"/>'
                f'<text x="459" y="{ey+21.5}" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.6" font-weight="700" fill="#64748B">{lbl}</text>'
                f'<path d="M 380,141 L 401,141 L 401,{ey+16} L 418,{ey+16}" fill="none" stroke="{P["gray_line"]}" stroke-width="0.9" stroke-dasharray="2.5,2"/>'
            )

    # Risk bars inside Panel (a) bottom-right teal triage zone (unboxed, clean!)
    risk_bars = [
        ("Low", 0.22, P["teal_f"]),
        ("Mid", 0.34, P["amber_mid"]),
        ("High", 0.88, P["rose_mid"]),
    ]
    risk_svg = []
    for i, (rlbl, rv, rcol) in enumerate(risk_bars):
        ry = 382 + i * 23
        bw = rv * 108
        risk_svg.append(
            f'<text x="444" y="{ry+11.5}" font-family="Helvetica, Arial, sans-serif" font-size="12.2" font-weight="700" fill="{ink}">{rlbl}</text>'
            f'<rect x="486" y="{ry}" width="112" height="14" rx="1.6" fill="#F1F5F9" stroke="{P["gray_line"]}" stroke-width="0.6"/>'
            f'<rect x="486" y="{ry}" width="{bw:.1f}" height="14" rx="1.6" fill="{rcol}" stroke="{ink}" stroke-width="0.75"/>'
        )

    # Right Panel (b) Upper: Unboxed 4x4 Cross-Modal Similarity Matrix (x=726..834, y=68..176)
    heat_cells = []
    weights = [
        [0.88, 0.22, 0.14, 0.38],
        [0.20, 0.92, 0.28, 0.14],
        [0.14, 0.34, 0.82, 0.24],
        [0.42, 0.18, 0.20, 0.94],
    ]
    for r in range(4):
        for c in range(4):
            w = weights[r][c]
            fill = P["blue_deep"] if w > 0.75 else (P["blue_mid"] if w > 0.35 else P["blue_f"])
            heat_cells.append(
                f'<rect x="{732+c*24.0:.1f}" y="{76+r*24.0:.1f}" width="21.5" height="21.5" rx="1.4" '
                f'fill="{fill}" stroke="{ink}" stroke-width="0.65"/>'
            )

    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="506" viewBox="0 0 1080 506">
  <defs>
    {standard_defs()}
    <clipPath id="clip-mri-main"><rect x="{mx:.1f}" y="{my:.1f}" width="{ms:.1f}" height="{ms:.1f}" rx="2.5"/></clipPath>
    <clipPath id="clip-mri-mini"><rect x="330" y="387" width="38" height="38" rx="2"/></clipPath>
  </defs>
  <rect width="1080" height="506" fill="#FFFFFF"/>

  <!-- ========================================================================= -->
  <!-- PANEL (a): LEFT MACRO SPINE (61% WIDTH) — END-TO-END CLINICAL PIPELINE   -->
  <!-- ========================================================================= -->
  <g id="layer-panel-a">
    <!-- Subtle teal zone strictly behind Stage-IV Triage output inside bottom of (a) -->
    <rect x="12" y="302" width="646" height="170" rx="0" fill="#F4FBF8"/>
    <rect x="12" y="10" width="646" height="462" rx="3" fill="none" stroke="{ink}" stroke-width="1.05" stroke-dasharray="5,3"/>
    <line x1="12" y1="302" x2="658" y2="302" stroke="{ink}" stroke-width="1.15" stroke-dasharray="6,3.5"/>

    <text x="24" y="31" font-family="Times New Roman, serif" font-size="16.2" font-weight="700" fill="{P['blue_deep']}">(a) Multimodal Sparse-MoE Spine</text>
    <text x="436" y="324" text-anchor="middle" font-family="Times New Roman, serif" font-size="16.0" font-weight="700" fill="{P['teal_deep']}">Interpretable Clinical Triage</text>
  </g>

  <!-- ZONE A1: REAL FLAIR MRI + CLINICAL ECG STRIP -->
  <g id="layer-inputs">
    <image href="{mri_uri}" x="{mx:.1f}" y="{my:.1f}" width="{ms:.1f}" height="{ms:.1f}" preserveAspectRatio="xMidYMid slice" clip-path="url(#clip-mri-main)"/>
    <rect x="{mx:.1f}" y="{my:.1f}" width="{ms:.1f}" height="{ms:.1f}" rx="2.5" fill="none" stroke="{ink}" stroke-width="1.15"/>
    <circle cx="{lx:.1f}" cy="{ly:.1f}" r="9.5" fill="none" stroke="#FBBF24" stroke-width="1.55" stroke-dasharray="2.8,1.8"/>
    <text x="74" y="155.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.2" font-weight="700" fill="{ink}">FLAIR MRI <tspan font-style="italic">x<tspan dy="2" font-size="9.4" font-style="normal">img</tspan></tspan></text>

    {clinical_ecg_strip(26, 178, w=96, h=44)}
    <text x="74" y="240" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.2" font-weight="700" fill="{ink}">ECG <tspan font-style="italic">x<tspan dy="2" font-size="9.4" font-style="normal">sig</tspan></tspan></text>

    <text x="64" y="274" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.4" font-weight="700" fill="{ink}">Query <tspan font-style="italic">q</tspan></text>
    <text x="64" y="291" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.2" font-style="italic" fill="{sub}">“Stroke risk?”</text>

    <!-- Orthogonal forward wires -->
    <path d="M 116,96 L 146,96" fill="none" stroke="{ink}" stroke-width="1.25" marker-end="url(#arr)"/>
    <path d="M 122,200 L 146,200" fill="none" stroke="{ink}" stroke-width="1.25" marker-end="url(#arr)"/>
  </g>

  <!-- ZONE A2: 3D FROZEN ENCODER SLABS + OUTPUT TENSORS -->
  <g id="layer-encoders">
    {icon_owl(166, 58, scale=1.22)}
    {icon_snowflake(228, 58, r=5.0)}
    {cycle_slab(150, 72, 92, 48, P["blue_f"], "Vision ViT", 'f<tspan dy="2" font-size="9.6" font-style="normal">img</tspan>')}

    {icon_cat(166, 162, fill=P["amber_f"], scale=1.22)}
    {icon_snowflake(228, 162, r=5.0)}
    {cycle_slab(150, 176, 92, 48, P["blue_f"], "1D Conv", 'f<tspan dy="2" font-size="9.6" font-style="normal">sig</tspan>')}

    <!-- Forward wires -> Sparse MoE Router (and dashed taps rightward to Panel (b)!) -->
    <path d="M 248,96 L 270,96 L 270,126 L 288,126" fill="none" stroke="{ink}" stroke-width="1.2" marker-end="url(#arr-sm)"/>
    <path d="M 248,200 L 270,200 L 270,156 L 288,156" fill="none" stroke="{ink}" stroke-width="1.2" marker-end="url(#arr-sm)"/>

    <!-- Fox Top-2 Router (clean compact anchor!) -->
    <rect x="292" y="96" width="88" height="90" rx="3" fill="#FFFDF8" stroke="{ink}" stroke-width="1.05"/>
    {icon_fox(336, 122, scale=1.52)}
    <text x="336" y="156" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.4" font-weight="700" fill="{ink}">Top-2</text>
    <text x="336" y="175" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.4" font-style="italic" font-weight="700" fill="{P['amber_deep']}">Router</text>

    <!-- 4 Experts (2 Active Rose, 2 Crossed-Out Idle) -->
    {"".join(moe_svg)}

    <!-- Sum Operator + Fused Tensor Stack z_fused -->
    {op_circle(542, 141, "+", r=11.0, fill=P["rose_f"])}
    <path d="M 553,141 L 570,141" fill="none" stroke="{ink}" stroke-width="1.25" marker-end="url(#arr-sm)"/>
    {tensor_slices(574, 127, 64, 29, P["rose_f"],
                   f'<text x="606" y="147" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.2" font-weight="700" font-style="italic" fill="{ink}">z<tspan dy="2.2" font-size="9.8" font-style="normal">fused</tspan></text>')}

    <!-- z_fused routes cleanly down into Clinical LLM in the Teal Triage Zone -->
    <path d="M 606,156 L 606,274 L 118,274 L 118,338" fill="none" stroke="{ink}" stroke-width="1.3" marker-end="url(#arr)"/>
  </g>

  <!-- ZONE A3: CLINICAL LLM -> RATIONALE -> RISK TRIAGE (BOTTOM OF PANEL a) -->
  <g id="layer-triage">
    <!-- Clinical LLM Slab (Teal + Rose LoRA cap) -->
    <rect x="30" y="342" width="176" height="112" rx="3" fill="{P['teal_f']}" stroke="{P['teal_deep']}" stroke-width="1.1"/>
    {icon_robot(62, 372, fill="#FFFFFF", scale=1.50)}
    {icon_snowflake(188, 360, r=5.4)}
    <text x="132" y="377" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="13.6" font-weight="700" fill="{ink}">Clinical LLM</text>
    <text x="118" y="406" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.2" font-style="italic" font-weight="700" fill="{ink}">z<tspan dy="2" font-size="9.4" font-style="normal">fused</tspan><tspan dy="-2"> + Query q</tspan></text>
    <rect x="52" y="418" width="132" height="25" rx="2" fill="{P['rose_f']}" stroke="{P['rose_deep']}" stroke-width="0.9"/>
    <text x="108" y="435.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.8" font-weight="700" fill="{P['rose_deep']}">LoRA <tspan font-style="italic">θ</tspan></text>
    {icon_flame(164, 430.5)}

    <path d="M 206,398 L 236,398" fill="none" stroke="{ink}" stroke-width="1.3" marker-end="url(#arr)"/>

    <!-- Unboxed Clinical Rationale + MRI-ROI Echo + Risk Bars (separated by crisp vertical hairline!) -->
    {icon_doctor(262, 362, scale=1.40)}
    <text x="336" y="367" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.0" font-weight="700" fill="{P['teal_deep']}">Rationale</text>
    {icon_medical_cross(402, 362, r=6.6)}

    <image href="{mri_uri}" x="330" y="387" width="38" height="38" preserveAspectRatio="xMidYMid slice" clip-path="url(#clip-mri-mini)"/>
    <rect x="330" y="387" width="38" height="38" rx="2" fill="none" stroke="{ink}" stroke-width="0.85"/>
    <circle cx="{330+38*0.617:.1f}" cy="{387+38*0.339:.1f}" r="4.8" fill="none" stroke="#FBBF24" stroke-width="1.2"/>
    <text x="328" y="446" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.4" font-style="italic" font-weight="700" fill="{ink}">“Focal ROI + ST shift”</text>

    <line x1="426" y1="344" x2="426" y2="454" stroke="#BFE2D9" stroke-width="1.0" stroke-dasharray="3,2"/>

    <text x="530" y="366" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.0" font-weight="700" fill="{P['teal_deep']}">Risk Stratification</text>
    {"".join(risk_svg)}
  </g>

  <!-- CROSS-PANEL ZOOM CALLOUT LEADER (a -> b) -->
  <path d="M 644,141 L 674,141" fill="none" stroke="{P['blue_deep']}" stroke-width="1.35" stroke-dasharray="4,2.5" marker-end="url(#arr-navy)"/>

  <!-- ========================================================================= -->
  <!-- PANEL (b): RIGHT MICRO ANATOMY (37% WIDTH) — ALIGNMENT & QUALITY GATE     -->
  <!-- ========================================================================= -->
  <g id="layer-panel-b">
    <rect x="678" y="10" width="390" height="462" rx="3" fill="#FAFCFF" stroke="{P['blue_deep']}" stroke-width="1.05"/>
    <text x="692" y="32" font-family="Times New Roman, serif" font-size="16.2" font-weight="700" fill="{P['blue_deep']}">(b) Cross-Modal Calibration</text>
    <line x1="690" y1="41" x2="1056" y2="41" stroke="#CBD5E1" stroke-width="0.8"/>

    <!-- UPPER HALF OF (b): UNBOXED 4x4 SIMILARITY MATRIX -->
    <text x="873" y="64" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.2" font-weight="700" fill="{ink}">Scan ↔ Signal Alignment</text>
    {"".join(heat_cells)}

    <!-- Clean Axis & Similarity Callout beside Heatmap (zero nested box!) -->
    <text x="716" y="128" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.2" font-style="italic" font-weight="700" fill="{P['blue_deep']}">f<tspan dy="2" font-size="9.4" font-style="normal">img</tspan></text>
    <text x="780" y="191" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.2" font-style="italic" font-weight="700" fill="{P['amber_deep']}">f<tspan dy="2" font-size="9.4" font-style="normal">sig</tspan></text>

    <text x="948" y="114" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.6" font-style="italic" font-weight="700" fill="{P['blue_deep']}">Sim(f<tspan dy="2" font-size="10.0" font-style="normal">img</tspan><tspan dy="-2">, f</tspan><tspan dy="2" font-size="10.0" font-style="normal">sig</tspan><tspan dy="-2">)</tspan></text>
    <text x="948" y="142" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.0" font-weight="700" fill="{ink}">InfoNCE  ℒ<tspan dy="2" font-size="9.4">align</tspan></text>
    <text x="948" y="168" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.4" font-style="italic" fill="{sub}">+ Load-Bal  ℒ<tspan dy="2" font-size="9.0" font-style="normal">bal</tspan></text>

    <line x1="694" y1="208" x2="1052" y2="208" stroke="#CBD5E1" stroke-width="0.85" stroke-dasharray="3,2"/>

    <!-- LOWER HALF OF (b): GOLD DIAGNOSIS + SYMBOLIC QUALITY GATE -->
    <text x="873" y="232" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.8" font-weight="700" fill="{ink}">
      Diagnosis <tspan font-style="italic">y<tspan dy="-4.0" font-size="10.0" font-style="normal">*</tspan></tspan><tspan dy="4.0" font-weight="600" font-style="italic" fill="{sub}">  (train only)</tspan>
    </text>
    <path d="M 873,238 L 873,250" fill="none" stroke="{ink}" stroke-width="1.15" stroke-dasharray="2.5,2" marker-end="url(#arr-sm)"/>

    <g transform="translate(778,266) scale(1.28) translate(-778,-266)">{icon_shield_check(778, 266)}</g>
    <text x="798" y="271.5" font-family="Times New Roman, serif" font-size="15.4" font-weight="700" fill="{ink}">Modality Quality Gate</text>

    <!-- 3 High-Contrast Symbolic Gate Strips -->
    <rect x="704" y="284" width="338" height="30" rx="2.2" fill="#E6F6EF" stroke="#4CA68A" stroke-width="0.9"/>
    {icon_check(726, 299, r=5.6)}
    <text x="822" y="304" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="13.4" font-weight="700" fill="{ink}">MRI + ECG Aligned</text>
    <text x="994" y="304" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="13.6" font-weight="700" fill="{P['teal_deep']}">↑↑ Boost</text>

    <rect x="704" y="322" width="338" height="30" rx="2.2" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="0.85"/>
    <text x="822" y="342" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="13.4" font-weight="600" fill="{ink}">Missing Modality</text>
    <text x="994" y="342" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="13.2" font-weight="700" fill="{P['amber_deep']}">→ Route</text>

    <rect x="704" y="360" width="338" height="30" rx="2.2" fill="#FDF0F2" stroke="#E0A1AE" stroke-width="0.85"/>
    {icon_cross(726, 375, r=5.6)}
    <text x="822" y="380" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="13.4" font-weight="700" fill="{ink}">Artifact / Noisy Scan</text>
    <text x="994" y="380" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="13.6" font-weight="700" fill="{P['rose_deep']}">0× Drop</text>

    <!-- Generous Borderless Lavender Objective Strip (16.4 px!) -->
    <rect x="696" y="408" width="354" height="40" rx="2.5" fill="{P['loss_f']}"/>
    <text x="873" y="434" text-anchor="middle" font-family="Times New Roman, serif" font-size="16.4" font-weight="700" fill="{ink}">
      ℒ<tspan dy="2.2" font-size="10.8">total</tspan><tspan dy="-2.2"> = </tspan><tspan font-weight="400">ℒ</tspan><tspan dy="2.2" font-size="10.4" font-weight="400">risk</tspan><tspan dy="-2.2" font-weight="400">(<tspan font-style="italic">ŷ, y</tspan></tspan><tspan dy="-4.4" font-size="10.0" font-weight="400">*</tspan><tspan dy="4.4" font-weight="400">) + ℒ</tspan><tspan dy="2.2" font-size="10.4" font-weight="400">align</tspan><tspan dy="-2.2" font-weight="400"> + ℒ</tspan><tspan dy="2.2" font-size="10.4" font-weight="400">bal</tspan>
    </text>

    <!-- Rose Gradient Tag Updating MoE + LoRA -->
    <text x="873" y="465" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.4" font-weight="700" fill="{P['rose_deep']}">∇<tspan dy="1.8" font-size="9.0" font-style="italic">θ</tspan><tspan dy="-1.8">ℒ</tspan><tspan dy="1.8" font-size="9.0">total</tspan><tspan dy="-1.8"> → Active MoE &amp; LoRA </tspan><tspan font-style="italic">θ</tspan></text>
  </g>

  <!-- CENTERED SINGLE-ROW SEMANTIC LEGEND (14.2 px!) -->
  <g id="layer-legend" transform="translate(48, 0)">
    {icon_snowflake(18, 490.5, r=4.6)}
    <rect x="28" y="484.5" width="12.5" height="11.5" rx="1" fill="{P['blue_f']}" stroke="{ink}" stroke-width="0.85"/>
    <text x="45.5" y="495" font-family="Times New Roman, serif" font-size="14.2" fill="{ink}">Frozen Encoder</text>

    {icon_flame(164, 490.5)}
    <rect x="174" y="484.5" width="12.5" height="11.5" rx="1" fill="{P['rose_f']}" stroke="{P['rose_deep']}" stroke-width="0.85"/>
    <text x="191.5" y="495" font-family="Times New Roman, serif" font-size="14.2" fill="{ink}">Active MoE / LoRA</text>

    <rect x="334" y="484.5" width="12.5" height="11.5" rx="1" fill="{P['amber_f']}" stroke="{P['amber_deep']}" stroke-width="0.85"/>
    <text x="351.5" y="495" font-family="Times New Roman, serif" font-size="14.2" fill="{ink}">Signal / Router</text>

    <rect x="468" y="484.5" width="12.5" height="11.5" rx="1" fill="{P['loss_f']}" stroke="{P['loss_deep']}" stroke-width="0.85"/>
    <text x="485.5" y="495" font-family="Times New Roman, serif" font-size="14.2" fill="{ink}">Objective (ℒ)</text>

    <rect x="594" y="484.5" width="12.5" height="11.5" rx="1" fill="{P['teal_f']}" stroke="{P['teal_deep']}" stroke-width="0.85"/>
    <text x="611.5" y="495" font-family="Times New Roman, serif" font-size="14.2" fill="{ink}">Clinical LLM / Triage</text>

    <line x1="772" y1="490.5" x2="800" y2="490.5" stroke="{ink}" stroke-width="1.15" stroke-dasharray="4,2.5" marker-end="url(#arr-sm)"/>
    <text x="807" y="495" font-family="Times New Roman, serif" font-size="14.2" fill="{ink}">Calibration / Gate</text>
  </g>
</svg>
'''


def main() -> None:
    out_svg = Path(__file__).resolve().parent / "medical_pipeline.svg"
    out_svg.write_text(build_medical_svg(), encoding="utf-8")
    print(f"Wrote medical SVG (Layout B) -> {out_svg}")


if __name__ == "__main__":
    main()
