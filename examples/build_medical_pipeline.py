#!/usr/bin/env python3
"""Generate Example 2: 3D Hybrid CNN-Transformer U-Net with Deep Supervision (Layout B — MICCAI Oral Grade).

Rich, publication-grade classic medical segmentation architecture showcasing:
  - Left Panel (a): Real axial FLAIR Brain MRI -> 4-Scale Hybrid Hourglass Pyramid
    (3D Conv Enc-1 H×W -> Enc-2 H/2 -> Enc-3 H/4 -> Shifted-Window ViT Bottleneck H/8 -> Dec-3 -> Dec-2 -> Dec-1)
    with 3 Attention Skip Bridges (⊕) AND Multi-Scale Deep Supervision taps (ŷ₃, ŷ₂, ŷ₁)
    -> Right Teal Column showing (1) Glowing Lesion Mask Overlay, (2) Epistemic Uncertainty Halo, (3) 3D Volume.
  - Right Panel (b): Spatial-Channel Skip Gate (with residual bypass ⊕) + Region Dice & Hausdorff Boundary Distance
    Geometry (M̂ ∩ M* & d_H(∂M̂, ∂M*)) + Deep Supervision Multi-Scale Loss Strip.
  - 100% pure-vector SVG (zero <filter> tags) + 1 realistic FLAIR Brain MRI slice, calibrated to 1080 x 512 px.
"""
from __future__ import annotations

import base64
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "references"))

from svg_primitives import (  # noqa: E402
    PALETTE as P,
    icon_doctor,
    icon_flame,
    icon_medical_cross,
    icon_owl,
    op_circle,
    standard_defs,
)


def _img_data_uri(path: Path) -> str:
    b64 = base64.b64encode(path.read_bytes()).decode("ascii")
    mime = "image/png" if path.suffix.lower() == ".png" else "image/jpeg"
    return f"data:{mime};base64,{b64}"


def res_slab(x: float, y: float, w: float, h: float, fill: str, stroke: str, lbl: str, sub_txt: str = "") -> str:
    """Draw a 3D multi-scale feature map slab whose size visually encodes spatial resolution."""
    parts = []
    for k in (2, 1):
        ox, oy = k * 2.8, -k * 2.0
        bf = "#EDF4FC" if fill == P["blue_f"] else ("#FCEAF0" if fill == P["rose_f"] else "#E6F5F0")
        parts.append(
            f'<rect x="{x+ox:.1f}" y="{y+oy:.1f}" width="{w:.1f}" height="{h:.1f}" rx="2" '
            f'fill="{bf}" stroke="{stroke}" stroke-width="0.72"/>'
        )
    parts.append(
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="2" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="1.05"/>'
    )
    if sub_txt:
        parts.append(
            f'<text x="{x+w/2:.1f}" y="{y+h/2-2:.1f}" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="11.6" font-weight="700" fill="{P["ink"]}">{lbl}</text>'
            f'<text x="{x+w/2:.1f}" y="{y+h/2+14:.1f}" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.0" font-style="italic" font-weight="700" fill="{stroke}">{sub_txt}</text>'
        )
    else:
        parts.append(
            f'<text x="{x+w/2:.1f}" y="{y+h/2+4.2:.1f}" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="11.8" font-weight="700" fill="{P["ink"]}">{lbl}</text>'
        )
    return "\n    ".join(parts)


def build_medical_svg() -> str:
    ink = P["ink"]
    sub = "#2C3540"
    mri_uri = _img_data_uri(Path(__file__).resolve().parent / "assets" / "brain_mri.jpg")

    mx1, my1, ms = 24.0, 64.0, 84.0
    mx2, my2 = 542.0, 60.0
    lx2, ly2 = mx2 + ms * 0.617, my2 + ms * 0.339

    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="512" viewBox="0 0 1080 512">
  <defs>
    {standard_defs()}
    <clipPath id="clip-mri-in"><rect x="{mx1:.1f}" y="{my1:.1f}" width="{ms:.1f}" height="{ms:.1f}" rx="2.5"/></clipPath>
    <clipPath id="clip-mri-out"><rect x="{mx2:.1f}" y="{my2:.1f}" width="{ms:.1f}" height="{ms:.1f}" rx="2.5"/></clipPath>
  </defs>
  <rect width="1080" height="512" fill="#FFFFFF"/>

  <!-- PANEL (a): LEFT MACRO SPINE (61% WIDTH) — 4-SCALE HYBRID CNN-TRANSFORMER U-NET -->
  <g id="layer-panel-a">
    <rect x="518" y="10" width="142" height="468" fill="#F4FBF8"/>
    <rect x="12" y="10" width="648" height="468" rx="3" fill="none" stroke="{ink}" stroke-width="1.05" stroke-dasharray="5,3"/>
    <line x1="518" y1="10" x2="518" y2="478" stroke="{ink}" stroke-width="1.15" stroke-dasharray="6,3.5"/>

    <text x="24" y="30" font-family="Times New Roman, serif" font-size="16.2" font-weight="700" fill="{P['blue_deep']}">(a) 4-Scale Hybrid CNN–ViT U-Net Spine</text>
    <text x="589" y="30" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.8" font-weight="700" fill="{P['teal_deep']}">Mask &amp; Uncertainty</text>
  </g>

  <!-- ZONE A1: REAL FLAIR MRI VOLUME INPUT -->
  <g id="layer-input">
    <image href="{mri_uri}" x="{mx1:.1f}" y="{my1:.1f}" width="{ms:.1f}" height="{ms:.1f}" preserveAspectRatio="xMidYMid slice" clip-path="url(#clip-mri-in)"/>
    <rect x="{mx1:.1f}" y="{my1:.1f}" width="{ms:.1f}" height="{ms:.1f}" rx="2.5" fill="none" stroke="{ink}" stroke-width="1.15"/>
    <text x="66" y="168" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.2" font-weight="700" fill="{ink}">3D FLAIR MRI</text>
    <text x="66" y="187" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.0" font-style="italic" fill="{sub}">X ∈ ℝ<tspan dy="-4" font-size="9.0" font-style="normal">D×H×W</tspan></text>

    <!-- Patch / Voxel Intensity Strip -->
    <rect x="20" y="212" width="92" height="40" rx="2" fill="{P['slate_f']}" stroke="{ink}" stroke-width="0.9"/>
    <text x="66" y="229" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.2" font-weight="700" fill="{P['blue_deep']}">Z-Norm + Patch</text>
    <text x="66" y="245" text-anchor="middle" font-family="Times New Roman, serif" font-size="11.6" font-style="italic" fill="{sub}">128³ voxel crop</text>
    <path d="M 108,106 L 136,106" fill="none" stroke="{ink}" stroke-width="1.3" marker-end="url(#arr)"/>
  </g>

  <!-- ZONE A2: 4-SCALE HOURGLASS PYRAMID + 3 ATTN SKIPS + DEEP SUPERVISION -->
  <g id="layer-unet">
    {icon_owl(150, 50, scale=1.14)}
    <text x="167" y="55" font-family="Helvetica, Arial, sans-serif" font-size="12.6" font-weight="700" fill="{P['blue_deep']}">3D Conv Enc.</text>

    {icon_flame(468, 50)}
    <text x="418" y="55" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="12.6" font-weight="700" fill="{P['rose_deep']}">Decoder</text>

    <!-- Scale 1: H x W -->
    {res_slab(140, 68, 80, 68, P["blue_f"], P["blue_deep"], "Enc-1", "H × W")}
    {res_slab(386, 68, 80, 68, P["rose_f"], P["rose_deep"], "Dec-1", "H × W")}
    <path d="M 226,102 L 290,102" fill="none" stroke="{P['amber_deep']}" stroke-width="1.25" stroke-dasharray="4,2.2" marker-end="url(#arr-amber)"/>
    {op_circle(304, 102, "⊕", r=10.5, fill=P["amber_f"])}
    <path d="M 314.5,102 L 382,102" fill="none" stroke="{P['amber_deep']}" stroke-width="1.25" marker-end="url(#arr-amber)"/>
    <text x="304" y="85" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.2" font-style="italic" font-weight="700" fill="{P['amber_deep']}">Skip Gate 1</text>

    <!-- Down/Up 1 <-> 2 -->
    <path d="M 180,136 L 180,168" fill="none" stroke="{P['blue_deep']}" stroke-width="1.3" marker-end="url(#arr-navy)"/>
    <text x="170" y="156" text-anchor="end" font-family="Helvetica, Arial, sans-serif" font-size="10.4" font-weight="700" fill="{P['blue_deep']}">↓2×</text>
    <path d="M 426,172 L 426,140" fill="none" stroke="{P['rose_deep']}" stroke-width="1.3" marker-end="url(#arr-rose)"/>
    <text x="436" y="159" font-family="Helvetica, Arial, sans-serif" font-size="10.4" font-weight="700" fill="{P['rose_deep']}">↑2×</text>

    <!-- Scale 2: H/2 -->
    {res_slab(148, 172, 74, 56, P["blue_f"], P["blue_deep"], "Enc-2", "H/2")}
    {res_slab(382, 172, 74, 56, P["rose_f"], P["rose_deep"], "Dec-2", "H/2")}
    <path d="M 228,200 L 290,200" fill="none" stroke="{P['amber_deep']}" stroke-width="1.25" stroke-dasharray="4,2.2" marker-end="url(#arr-amber)"/>
    {op_circle(304, 200, "⊕", r=10.0, fill=P["amber_f"])}
    <path d="M 314,200 L 378,200" fill="none" stroke="{P['amber_deep']}" stroke-width="1.25" marker-end="url(#arr-amber)"/>
    <text x="304" y="185" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.0" font-style="italic" font-weight="700" fill="{P['amber_deep']}">Skip Gate 2</text>

    <!-- Down/Up 2 <-> 3 -->
    <path d="M 185,228 L 185,260" fill="none" stroke="{P['blue_deep']}" stroke-width="1.3" marker-end="url(#arr-navy)"/>
    <path d="M 419,264 L 419,232" fill="none" stroke="{P['rose_deep']}" stroke-width="1.3" marker-end="url(#arr-rose)"/>

    <!-- Scale 3: H/4 -->
    {res_slab(156, 264, 68, 48, P["blue_f"], P["blue_deep"], "Enc-3", "H/4")}
    {res_slab(380, 264, 68, 48, P["rose_f"], P["rose_deep"], "Dec-3", "H/4")}
    <path d="M 230,288 L 290,288" fill="none" stroke="{P['amber_deep']}" stroke-width="1.2" stroke-dasharray="4,2.2" marker-end="url(#arr-amber)"/>
    {op_circle(304, 288, "⊕", r=9.5, fill=P["amber_f"])}
    <path d="M 313.5,288 L 376,288" fill="none" stroke="{P['amber_deep']}" stroke-width="1.2" marker-end="url(#arr-amber)"/>

    <!-- Down/Up 3 <-> Bottleneck -->
    <path d="M 190,312 L 190,374 L 232,374" fill="none" stroke="{P['blue_deep']}" stroke-width="1.3" marker-end="url(#arr-navy)"/>
    <path d="M 376,374 L 414,374 L 414,316" fill="none" stroke="{P['rose_deep']}" stroke-width="1.3" marker-end="url(#arr-rose)"/>

    <!-- Scale 4: Global Shifted-Window ViT Bottleneck (H/8) -->
    {res_slab(236, 346, 134, 54, P["blue_mid"], P["blue_deep"], "3D Swin-ViT", "W-MSA + FFN (H/8)")}

    <!-- Deep Supervision Multi-Scale Taps (ŷ3, ŷ2, ŷ1 -> Deep Sup rail) -->
    <path d="M 454,288 L 484,288 L 484,432" fill="none" stroke="{P['loss_deep']}" stroke-width="1.15" stroke-dasharray="3.5,2"/>
    <path d="M 462,200 L 484,200" fill="none" stroke="{P['loss_deep']}" stroke-width="1.15" stroke-dasharray="3.5,2"/>
    <circle cx="484" cy="200" r="2.4" fill="{P['loss_deep']}"/>
    <circle cx="484" cy="288" r="2.4" fill="{P['loss_deep']}"/>
    <text x="494" y="204" font-family="Times New Roman, serif" font-size="11.6" font-style="italic" font-weight="700" fill="{P['loss_deep']}">ŷ₂</text>
    <text x="494" y="292" font-family="Times New Roman, serif" font-size="11.6" font-style="italic" font-weight="700" fill="{P['loss_deep']}">ŷ₃</text>

    <!-- Multi-Scale Deep Supervision Bar at Bottom of Panel (a) -->
    <rect x="140" y="424" width="356" height="36" rx="2.5" fill="{P['loss_f']}"/>
    <text x="318" y="447" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.2" font-weight="700" fill="{P['loss_deep']}">
      Deep Supervision: <tspan font-style="italic">ŷ₁ (1×), ŷ₂ (½×), ŷ₃ (¼×)</tspan> → ℒ<tspan dy="2" font-size="9.6">seg</tspan>
    </text>

    <!-- Forward wire Dec-1 -> Mask Output -->
    <path d="M 472,102 L 537,102" fill="none" stroke="{ink}" stroke-width="1.35" marker-end="url(#arr)"/>
  </g>

  <!-- ZONE A3: LESION MASK + EPISTEMIC UNCERTAINTY HALO + CLINICAL VOLUME -->
  <g id="layer-output">
    <!-- 1. Real MRI + Glowing Lesion Segmentation Mask -->
    <image href="{mri_uri}" x="{mx2:.1f}" y="{my2:.1f}" width="{ms:.1f}" height="{ms:.1f}" preserveAspectRatio="xMidYMid slice" clip-path="url(#clip-mri-out)"/>
    <rect x="{mx2:.1f}" y="{my2:.1f}" width="{ms:.1f}" height="{ms:.1f}" rx="2.5" fill="none" stroke="{P['teal_deep']}" stroke-width="1.3"/>
    <circle cx="{lx2:.1f}" cy="{ly2:.1f}" r="6.8" fill="#14B8A6" fill-opacity="0.74" stroke="#FBBF24" stroke-width="1.35"/>
    <text x="584" y="162" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.2" font-weight="700" fill="{P['teal_deep']}">Pred Mask <tspan font-style="italic">M̂</tspan></text>

    <line x1="534" y1="178" x2="646" y2="178" stroke="#BFE2D9" stroke-width="0.9" stroke-dasharray="3,2"/>

    <!-- 2. Boundary Uncertainty Halo Visualization (high-conf core vs uncertain rim) -->
    <rect x="544" y="192" width="90" height="76" rx="2.5" fill="#1E293B" stroke="{ink}" stroke-width="0.95"/>
    <path d="M 566,232 C 561,211 584,199 604,207 C 621,214 624,239 607,252 C 589,262 570,250 566,232 Z"
          fill="{P['amber_mid']}" fill-opacity="0.45" stroke="#FBBF24" stroke-width="1.5" stroke-dasharray="3,2"/>
    <path d="M 573,231 C 570,217 586,209 599,214 C 611,219 613,235 601,244 C 589,251 576,243 573,231 Z"
          fill="#14B8A6" fill-opacity="0.85" stroke="#FFFFFF" stroke-width="1.0"/>
    <text x="589" y="286" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.8" font-weight="700" fill="{ink}">Uncertainty <tspan font-style="italic">Û</tspan></text>
    <text x="589" y="303" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.4" font-weight="600" fill="{sub}">core vs. rim entropy</text>

    <line x1="534" y1="322" x2="646" y2="322" stroke="#BFE2D9" stroke-width="0.9" stroke-dasharray="3,2"/>

    <!-- 3. Clinician Volume & Boundary Metric -->
    {icon_doctor(564, 356, scale=1.40)}
    {icon_medical_cross(614, 356, r=7.0)}
    <text x="590" y="394" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.6" font-weight="700" fill="{P['teal_deep']}">Lesion Report</text>
    <text x="590" y="416" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="12.6" font-weight="700" fill="{ink}">Vol: 1.84 cm³</text>
    <text x="590" y="437" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.6" font-style="italic" fill="{sub}">HD95 &lt; 1.2 mm</text>
    <text x="590" y="458" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="11.0" font-weight="700" fill="{P['teal_deep']}">Verified ROI</text>
  </g>

  <!-- CROSS-PANEL ZOOM CALLOUT (a -> b) -->
  <path d="M 660,102 L 676,102" fill="none" stroke="{P['amber_deep']}" stroke-width="1.35" stroke-dasharray="4,2.5" marker-end="url(#arr-amber)"/>

  <!-- PANEL (b): RIGHT MICRO ANATOMY — HYBRID SKIP GATE + REGION & HAUSDORFF BOUNDARY GEOMETRY -->
  <g id="layer-panel-b">
    <rect x="678" y="10" width="390" height="468" rx="3" fill="#FAFCFF" stroke="{P['blue_deep']}" stroke-width="1.05"/>
    <text x="692" y="32" font-family="Times New Roman, serif" font-size="16.2" font-weight="700" fill="{P['blue_deep']}">(b) Attention Skip &amp; Boundary Loss</text>
    <line x1="690" y1="41" x2="1056" y2="41" stroke="#CBD5E1" stroke-width="0.8"/>

    <!-- UPPER: HYBRID SPATIAL-CHANNEL ATTENTION GATE WITH RESIDUAL BYPASS -->
    <text x="873" y="65" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.0" font-weight="700" fill="{ink}">Gated Skip Fusion (<tspan font-style="italic">α<tspan dy="1.8" font-size="9.6" font-style="normal">s</tspan></tspan><tspan dy="-1.8">)</tspan></text>

    <rect x="694" y="84" width="46" height="27" rx="2" fill="{P['blue_f']}" stroke="{P['blue_deep']}" stroke-width="0.95"/>
    <text x="717" y="102.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.2" font-weight="700" font-style="italic" fill="{P['blue_deep']}">x<tspan dy="2" font-size="9.2" font-style="normal">l</tspan></text>

    <rect x="694" y="136" width="46" height="27" rx="2" fill="{P['rose_f']}" stroke="{P['rose_deep']}" stroke-width="0.95"/>
    <text x="717" y="154.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.2" font-weight="700" font-style="italic" fill="{P['rose_deep']}">g<tspan dy="2" font-size="9.2" font-style="normal">l+1</tspan></text>

    <path d="M 740,97.5 L 766,97.5 L 766,113" fill="none" stroke="{P['blue_deep']}" stroke-width="1.2" marker-end="url(#arr-sm)"/>
    <path d="M 740,149.5 L 766,149.5 L 766,134" fill="none" stroke="{P['rose_deep']}" stroke-width="1.2" marker-end="url(#arr-sm)"/>
    {op_circle(766, 123.5, "+", r=9.5, fill="#FFFFFF")}

    <path d="M 775.5,123.5 L 792,123.5" fill="none" stroke="{ink}" stroke-width="1.2" marker-end="url(#arr-sm)"/>
    <rect x="796" y="109" width="88" height="29" rx="2" fill="{P['amber_f']}" stroke="{P['amber_deep']}" stroke-width="1.0"/>
    <text x="840" y="128" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.2" font-weight="700" fill="{P['amber_deep']}">σ(1×1 Conv)</text>

    <path d="M 884,123.5 L 908,123.5" fill="none" stroke="{P['amber_deep']}" stroke-width="1.25" marker-end="url(#arr-amber)"/>
    <text x="896" y="116" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.4" font-style="italic" font-weight="700" fill="{P['amber_deep']}">α</text>

    <!-- Multiply bypass x_l * α -->
    <path d="M 717,84 L 717,75 L 922,75 L 922,110" fill="none" stroke="{P['blue_deep']}" stroke-width="1.1" stroke-dasharray="3.5,2" marker-end="url(#arr-navy)"/>
    {op_circle(922, 123.5, "×", r=10.0, fill=P["amber_f"])}

    <!-- Residual add + x_l -->
    <path d="M 932,123.5 L 954,123.5" fill="none" stroke="{ink}" stroke-width="1.2" marker-end="url(#arr-sm)"/>
    {op_circle(966, 123.5, "+", r=9.5, fill=P["blue_f"])}
    <path d="M 922,75 L 966,75 L 966,111" fill="none" stroke="{P['blue_deep']}" stroke-width="1.1" stroke-dasharray="3.5,2" marker-end="url(#arr-navy)"/>

    <path d="M 975.5,123.5 L 998,123.5" fill="none" stroke="{ink}" stroke-width="1.2" marker-end="url(#arr-sm)"/>
    <rect x="1002" y="109" width="48" height="29" rx="2" fill="{P['teal_f']}" stroke="{P['teal_deep']}" stroke-width="1.0"/>
    <text x="1026" y="128" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.6" font-weight="700" font-style="italic" fill="{P['teal_deep']}">x̂<tspan dy="2" font-size="9.4" font-style="normal">l</tspan></text>

    <text x="873" y="182" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.8" font-weight="700" fill="{sub}">
      <tspan font-style="italic">x̂<tspan dy="1.8" font-size="9.2" font-style="normal">l</tspan></tspan><tspan dy="-1.8"> = (1 + </tspan><tspan font-style="italic">α</tspan>) ⊙ <tspan font-style="italic">x<tspan dy="1.8" font-size="9.2" font-style="normal">l</tspan></tspan><tspan dy="-1.8" font-weight="400" font-style="italic">  (residual gating)</tspan>
    </text>

    <line x1="694" y1="201" x2="1052" y2="201" stroke="#CBD5E1" stroke-width="0.85" stroke-dasharray="3,2"/>

    <!-- LOWER: REGION DICE OVERLAP + HAUSDORFF BOUNDARY DISTANCE GEOMETRY -->
    <text x="873" y="226" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.2" font-weight="700" fill="{ink}">Region Dice &amp; Boundary Distance (<tspan font-style="italic">d<tspan dy="1.8" font-size="9.6" font-style="normal">H</tspan></tspan><tspan dy="-1.8">)</tspan></text>

    <!-- Overlapping Venn Circles with explicit Hausdorff Boundary Distance arrow d_H -->
    <circle cx="841" cy="300" r="56" fill="{P['blue_f']}" fill-opacity="0.68" stroke="{P['blue_deep']}" stroke-width="1.75"/>
    <circle cx="905" cy="300" r="56" fill="{P['rose_f']}" fill-opacity="0.62" stroke="{P['rose_deep']}" stroke-width="1.75" stroke-dasharray="4.5,2.5"/>
    <text x="809" y="305" text-anchor="middle" font-family="Times New Roman, serif" font-size="16.0" font-weight="700" font-style="italic" fill="{P['blue_deep']}">M<tspan dy="-4.5" font-size="10.2" font-style="normal">*</tspan></text>
    <text x="937" y="305" text-anchor="middle" font-family="Times New Roman, serif" font-size="16.0" font-weight="700" font-style="italic" fill="{P['rose_deep']}">M̂</text>
    <text x="873" y="305" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.8" font-weight="700" fill="{ink}">M̂∩M<tspan dy="-3.8" font-size="9.2">*</tspan></text>

    <!-- Explicit Hausdorff Surface Distance Callout exactly spanning ∂M* to ∂M̂ at y=260 -->
    <path d="M 883,260 L 941,260" fill="none" stroke="{P['amber_deep']}" stroke-width="1.8" marker-start="url(#arr-amber)" marker-end="url(#arr-amber)"/>
    <text x="996" y="264" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.2" font-style="italic" font-weight="700" fill="{P['amber_deep']}">d<tspan dy="1.8" font-size="8.8" font-style="normal">H</tspan><tspan dy="-1.8">(∂M̂,∂M</tspan><tspan dy="-3.8" font-size="8.8" font-style="normal">*</tspan><tspan dy="3.8">)</tspan></text>

    <text x="873" y="384" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.4" font-weight="700" fill="{sub}">
      Dice = 2|M̂ ∩ M<tspan dy="-4" font-size="9.4">*</tspan><tspan dy="4">| / (|M̂| + |M</tspan><tspan dy="-4" font-size="9.4">*</tspan><tspan dy="4">|)</tspan>
    </text>

    <!-- Generous Borderless Multi-Scale Objective Strip -->
    <rect x="694" y="408" width="358" height="42" rx="2.5" fill="{P['loss_f']}"/>
    <text x="873" y="435" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.6" font-weight="700" fill="{ink}">
      ℒ<tspan dy="2.2" font-size="10.4">seg</tspan><tspan dy="-2.2"> = ∑</tspan><tspan dy="2.2" font-size="9.8" font-style="italic">s</tspan><tspan dy="-2.2" font-weight="400"> <tspan font-style="italic">w</tspan></tspan><tspan dy="2.2" font-size="9.6" font-style="italic" font-weight="400">s</tspan><tspan dy="-2.2" font-weight="400">(ℒ</tspan><tspan dy="2.2" font-size="10.0" font-weight="400">Dice</tspan><tspan dy="-2.2" font-weight="400">+ℒ</tspan><tspan dy="2.2" font-size="10.0" font-weight="400">BCE</tspan><tspan dy="-2.2" font-weight="400">) + ℒ</tspan><tspan dy="2.2" font-size="10.0" font-weight="400">Bdry</tspan>
    </text>
  </g>

  <!-- CENTERED SINGLE-ROW SEMANTIC LEGEND -->
  <g id="layer-legend" transform="translate(34, 0)">
    <rect x="18" y="490.5" width="12.5" height="11.5" rx="1" fill="{P['blue_f']}" stroke="{P['blue_deep']}" stroke-width="0.85"/>
    <text x="35.5" y="501" font-family="Times New Roman, serif" font-size="14.2" fill="{ink}">3D Conv / Swin Enc.</text>

    {icon_flame(184, 496.5)}
    <rect x="194" y="490.5" width="12.5" height="11.5" rx="1" fill="{P['rose_f']}" stroke="{P['rose_deep']}" stroke-width="0.85"/>
    <text x="211.5" y="501" font-family="Times New Roman, serif" font-size="14.2" fill="{ink}">Decoder Pyramid</text>

    <rect x="336" y="490.5" width="12.5" height="11.5" rx="1" fill="{P['amber_f']}" stroke="{P['amber_deep']}" stroke-width="0.85"/>
    <text x="353.5" y="501" font-family="Times New Roman, serif" font-size="14.2" fill="{ink}">Skip Gate / Boundary</text>

    <rect x="504" y="490.5" width="12.5" height="11.5" rx="1" fill="{P['loss_f']}" stroke="{P['loss_deep']}" stroke-width="0.85"/>
    <text x="521.5" y="501" font-family="Times New Roman, serif" font-size="14.2" fill="{ink}">Deep Sup. (ℒ)</text>

    <rect x="630" y="490.5" width="12.5" height="11.5" rx="1" fill="{P['teal_f']}" stroke="{P['teal_deep']}" stroke-width="0.85"/>
    <text x="647.5" y="501" font-family="Times New Roman, serif" font-size="14.2" fill="{ink}">Mask / Uncertainty</text>

    <line x1="788" y1="496.5" x2="816" y2="496.5" stroke="{ink}" stroke-width="1.15" stroke-dasharray="4,2.5" marker-end="url(#arr-sm)"/>
    <text x="823" y="501" font-family="Times New Roman, serif" font-size="14.2" fill="{ink}">Skip / Sup.</text>
  </g>
</svg>
'''


def main() -> None:
    out_svg = Path(__file__).resolve().parent / "medical_pipeline.svg"
    out_svg.write_text(build_medical_svg(), encoding="utf-8")
    print(f"Wrote medical SVG (Hybrid Swin-UNet + Deep Sup, Layout B) -> {out_svg}")


if __name__ == "__main__":
    main()
