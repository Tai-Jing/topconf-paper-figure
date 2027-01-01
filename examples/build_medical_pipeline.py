#!/usr/bin/env python3
"""Generate Example 2: 3D Hybrid CNN-Transformer U-Net with Deep Supervision (Layout B — Compact 3-Tier Oral Grade).

Compact 1080 x 468 px architecture showcasing 3-Tier Visual Weight Hierarchy:
  - Tier 1 (Core Innovations, bold 1.9px double-halo highlight + enlarged focal area):
    `3D Swin-ViT Bottleneck (W-MSA + FFN)` & `Gated Skip Fusion (α_s)` + `Hausdorff Boundary Distance (d_H)`.
  - Tier 2 (Standard Conv Enc/Dec slabs, compact 0.85px strokes): tightened horizontal span between Enc and Dec.
  - 100% pure-vector SVG (zero <filter> tags) + 1 realistic FLAIR Brain MRI slice.
"""
from __future__ import annotations

import base64
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "references"))

from svg_primitives import (  # noqa: E402
    PALETTE as P,
    highlight_frame,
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


def res_slab(
    x: float,
    y: float,
    w: float,
    h: float,
    fill: str,
    stroke: str,
    lbl: str,
    sub_txt: str = "",
    highlight: bool = False,
) -> str:
    """Draw a 3D multi-scale feature map slab; `highlight=True` enables Tier-1 double-halo bold framing."""
    parts = []
    if highlight:
        parts.append(
            f'<rect x="{x-3.5:.1f}" y="{y-7.0:.1f}" width="{w+12.5:.1f}" height="{h+10.5:.1f}" rx="4.5" '
            f'fill="{stroke}" fill-opacity="0.11" stroke="{stroke}" stroke-width="0.6" stroke-opacity="0.28"/>'
        )
    for k in (2, 1):
        ox, oy = k * 2.6, -k * 1.9
        bf = "#EDF4FC" if fill in (P["blue_f"], P["blue_mid"]) else ("#FCEAF0" if fill == P["rose_f"] else "#E6F5F0")
        parts.append(
            f'<rect x="{x+ox:.1f}" y="{y+oy:.1f}" width="{w:.1f}" height="{h:.1f}" rx="2" '
            f'fill="{bf}" stroke="{stroke}" stroke-width="{0.92 if highlight else 0.65:.2f}"/>'
        )
    parts.append(
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="2" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="{1.95 if highlight else 0.88:.2f}"/>'
    )
    if sub_txt:
        parts.append(
            f'<text x="{x+w/2:.1f}" y="{y+h/2-2.5:.1f}" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="{12.6 if highlight else 11.4:.1f}" font-weight="700" fill="{P["ink"]}">{lbl}</text>'
            f'<text x="{x+w/2:.1f}" y="{y+h/2+13.5:.1f}" text-anchor="middle" font-family="Times New Roman, serif" font-size="{12.6 if highlight else 11.8:.1f}" font-style="italic" font-weight="700" fill="{stroke}">{sub_txt}</text>'
        )
    else:
        parts.append(
            f'<text x="{x+w/2:.1f}" y="{y+h/2+4.2:.1f}" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="11.6" font-weight="700" fill="{P["ink"]}">{lbl}</text>'
        )
    return "\n    ".join(parts)


def build_medical_svg() -> str:
    ink = P["ink"]
    sub = "#2C3540"
    mri_uri = _img_data_uri(Path(__file__).resolve().parent / "assets" / "brain_mri.jpg")

    mx1, my1, ms = 20.0, 56.0, 86.0
    mx2, my2 = 528.0, 48.0
    lx2, ly2 = mx2 + ms * 0.617, my2 + ms * 0.339

    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="468" viewBox="0 0 1080 468">
  <defs>
    {standard_defs()}
    <clipPath id="clip-mri-in"><rect x="{mx1:.1f}" y="{my1:.1f}" width="{ms:.1f}" height="{ms:.1f}" rx="2.5"/></clipPath>
    <clipPath id="clip-mri-out"><rect x="{mx2:.1f}" y="{my2:.1f}" width="{ms:.1f}" height="{ms:.1f}" rx="2.5"/></clipPath>
  </defs>
  <rect width="1080" height="468" fill="#FFFFFF"/>

  <!-- PANEL (a): COMPACT LEFT MACRO SPINE (x=10..646, y=8..438) -->
  <g id="layer-panel-a">
    <rect x="504" y="8" width="142" height="430" fill="#F4FBF8"/>
    <rect x="10" y="8" width="636" height="430" rx="3" fill="none" stroke="#334155" stroke-width="1.0" stroke-dasharray="5,3"/>
    <line x1="504" y1="8" x2="504" y2="438" stroke="#334155" stroke-width="1.15" stroke-dasharray="6,3.5"/>

    <text x="20" y="27" font-family="Times New Roman, serif" font-size="16.0" font-weight="700" fill="{P['blue_deep']}">(a) 4-Scale Hybrid CNN–ViT U-Net Spine</text>
    <text x="575" y="27" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.8" font-weight="700" fill="{P['teal_deep']}">Mask &amp; Uncertainty</text>
  </g>

  <!-- ZONE A1: REAL FLAIR MRI VOLUME INPUT -->
  <g id="layer-input">
    <image href="{mri_uri}" x="{mx1:.1f}" y="{my1:.1f}" width="{ms:.1f}" height="{ms:.1f}" preserveAspectRatio="xMidYMid slice" clip-path="url(#clip-mri-in)"/>
    <rect x="{mx1:.1f}" y="{my1:.1f}" width="{ms:.1f}" height="{ms:.1f}" rx="2.5" fill="none" stroke="#334155" stroke-width="1.05"/>
    <text x="63" y="162" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.0" font-weight="700" fill="{ink}">3D FLAIR MRI</text>
    <text x="63" y="180" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.8" font-style="italic" fill="{sub}">X ∈ ℝ<tspan dy="-4" font-size="8.8" font-style="normal">D×H×W</tspan></text>

    <rect x="18" y="202" width="90" height="38" rx="2" fill="{P['slate_f']}" stroke="#475569" stroke-width="0.85"/>
    <text x="63" y="218" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.2" font-weight="700" fill="{P['blue_deep']}">Z-Norm + Patch</text>
    <text x="63" y="233" text-anchor="middle" font-family="Times New Roman, serif" font-size="11.4" font-style="italic" fill="{sub}">128³ voxel crop</text>
    <path d="M 106,96 L 132,96" fill="none" stroke="{ink}" stroke-width="1.5" marker-end="url(#arr)"/>
  </g>

  <!-- ZONE A2: TIGHTENED 4-SCALE HOURGLASS + TIER-1 HIGHLIGHTED 3D SWIN-ViT BOTTLENECK -->
  <g id="layer-unet">
    {icon_owl(146, 46, scale=1.10)}
    <text x="162" y="51" font-family="Helvetica, Arial, sans-serif" font-size="12.2" font-weight="700" fill="{P['blue_deep']}">3D Conv Enc.</text>

    {icon_flame(448, 46)}
    <text x="400" y="51" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="12.2" font-weight="700" fill="{P['rose_deep']}">Decoder</text>

    <!-- Scale 1: H x W (tightened gap: Enc x=136..212, Gate cx=292, Dec x=372..448) -->
    {res_slab(136, 62, 76, 60, P["blue_f"], P["blue_deep"], "Enc-1", "H × W")}
    {res_slab(372, 62, 76, 60, P["rose_f"], P["rose_deep"], "Dec-1", "H × W")}
    <path d="M 218,92 L 278,92" fill="none" stroke="{P['amber_deep']}" stroke-width="1.45" stroke-dasharray="4,2" marker-end="url(#arr-amber)"/>
    {op_circle(292, 92, "⊕", r=10.5, fill=P["amber_f"])}
    <path d="M 302.5,92 L 368,92" fill="none" stroke="{P['amber_deep']}" stroke-width="1.45" marker-end="url(#arr-amber)"/>
    <text x="292" y="76" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.0" font-style="italic" font-weight="700" fill="{P['amber_deep']}">Skip Gate 1</text>

    <!-- Down/Up 1 <-> 2 -->
    <path d="M 174,122 L 174,148" fill="none" stroke="{P['blue_deep']}" stroke-width="1.35" marker-end="url(#arr-navy)"/>
    <text x="165" y="139" text-anchor="end" font-family="Helvetica, Arial, sans-serif" font-size="10.2" font-weight="700" fill="{P['blue_deep']}">↓2×</text>
    <path d="M 410,152 L 410,126" fill="none" stroke="{P['rose_deep']}" stroke-width="1.35" marker-end="url(#arr-rose)"/>
    <text x="419" y="142" font-family="Helvetica, Arial, sans-serif" font-size="10.2" font-weight="700" fill="{P['rose_deep']}">↑2×</text>

    <!-- Scale 2: H/2 -->
    {res_slab(142, 152, 72, 50, P["blue_f"], P["blue_deep"], "Enc-2", "H/2")}
    {res_slab(370, 152, 72, 50, P["rose_f"], P["rose_deep"], "Dec-2", "H/2")}
    <path d="M 220,177 L 278,177" fill="none" stroke="{P['amber_deep']}" stroke-width="1.45" stroke-dasharray="4,2" marker-end="url(#arr-amber)"/>
    {op_circle(292, 177, "⊕", r=10.0, fill=P["amber_f"])}
    <path d="M 302,177 L 366,177" fill="none" stroke="{P['amber_deep']}" stroke-width="1.45" marker-end="url(#arr-amber)"/>
    <text x="292" y="162" text-anchor="middle" font-family="Times New Roman, serif" font-size="11.8" font-style="italic" font-weight="700" fill="{P['amber_deep']}">Skip Gate 2</text>

    <!-- Down/Up 2 <-> 3 -->
    <path d="M 178,202 L 178,228" fill="none" stroke="{P['blue_deep']}" stroke-width="1.35" marker-end="url(#arr-navy)"/>
    <path d="M 406,232 L 406,206" fill="none" stroke="{P['rose_deep']}" stroke-width="1.35" marker-end="url(#arr-rose)"/>

    <!-- Scale 3: H/4 -->
    {res_slab(148, 232, 66, 44, P["blue_f"], P["blue_deep"], "Enc-3", "H/4")}
    {res_slab(368, 232, 66, 44, P["rose_f"], P["rose_deep"], "Dec-3", "H/4")}
    <path d="M 220,254 L 278,254" fill="none" stroke="{P['amber_deep']}" stroke-width="1.35" stroke-dasharray="4,2" marker-end="url(#arr-amber)"/>
    {op_circle(292, 254, "⊕", r=9.5, fill=P["amber_f"])}
    <path d="M 301.5,254 L 364,254" fill="none" stroke="{P['amber_deep']}" stroke-width="1.35" marker-end="url(#arr-amber)"/>

    <!-- Bold Tier-1 Main-Spine Arrows into & out of 3D Swin-ViT Bottleneck -->
    <path d="M 181,276 L 181,334 L 204,334" fill="none" stroke="{P['blue_deep']}" stroke-width="1.85" marker-end="url(#arr-navy)"/>
    <path d="M 382,334 L 401,334 L 401,280" fill="none" stroke="{P['rose_deep']}" stroke-width="1.85" marker-end="url(#arr-rose)"/>

    <!-- TIER 1 CORE INNOVATION #1: ENLARGED DOUBLE-HALO 3D Swin-ViT Bottleneck -->
    {res_slab(210, 304, 162, 60, P["blue_mid"], P["blue_deep"], "3D Swin-ViT Bottleneck", "W-MSA + FFN  (H/8)", highlight=True)}
    <rect x="330" y="290" width="44" height="15" rx="3" fill="{P['blue_deep']}"/>
    <text x="352" y="300.5" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="8.8" font-weight="700" fill="#FFFFFF">Core</text>

    <!-- Deep Supervision Multi-Scale Taps -->
    <path d="M 440,254 L 470,254 L 470,398" fill="none" stroke="{P['loss_deep']}" stroke-width="1.2" stroke-dasharray="3.5,2"/>
    <path d="M 448,177 L 470,177" fill="none" stroke="{P['loss_deep']}" stroke-width="1.2" stroke-dasharray="3.5,2"/>
    <circle cx="470" cy="177" r="2.4" fill="{P['loss_deep']}"/>
    <circle cx="470" cy="254" r="2.4" fill="{P['loss_deep']}"/>
    <text x="480" y="181" font-family="Times New Roman, serif" font-size="11.6" font-style="italic" font-weight="700" fill="{P['loss_deep']}">ŷ₂</text>
    <text x="480" y="258" font-family="Times New Roman, serif" font-size="11.6" font-style="italic" font-weight="700" fill="{P['loss_deep']}">ŷ₃</text>

    <!-- Multi-Scale Deep Supervision Bar -->
    <rect x="136" y="392" width="352" height="34" rx="2.5" fill="{P['loss_f']}"/>
    <text x="312" y="414" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.0" font-weight="700" fill="{P['loss_deep']}">
      Deep Supervision: <tspan font-style="italic">ŷ₁ (1×), ŷ₂ (½×), ŷ₃ (¼×)</tspan> → ℒ<tspan dy="2" font-size="9.4">seg</tspan>
    </text>

    <!-- Bold Forward wire Dec-1 -> Mask Output -->
    <path d="M 454,92 L 522,92" fill="none" stroke="{ink}" stroke-width="1.85" marker-end="url(#arr)"/>
  </g>

  <!-- ZONE A3: LESION MASK + EPISTEMIC UNCERTAINTY HALO + CLINICAL VOLUME -->
  <g id="layer-output">
    <image href="{mri_uri}" x="{mx2:.1f}" y="{my2:.1f}" width="{ms:.1f}" height="{ms:.1f}" preserveAspectRatio="xMidYMid slice" clip-path="url(#clip-mri-out)"/>
    <rect x="{mx2:.1f}" y="{my2:.1f}" width="{ms:.1f}" height="{ms:.1f}" rx="2.5" fill="none" stroke="{P['teal_deep']}" stroke-width="1.4"/>
    <circle cx="{lx2:.1f}" cy="{ly2:.1f}" r="7.0" fill="#14B8A6" fill-opacity="0.76" stroke="#FBBF24" stroke-width="1.4"/>
    <text x="571" y="152" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.2" font-weight="700" fill="{P['teal_deep']}">Pred Mask <tspan font-style="italic">M̂</tspan></text>

    <line x1="518" y1="164" x2="632" y2="164" stroke="#BFE2D9" stroke-width="0.9" stroke-dasharray="3,2"/>

    <rect x="528" y="176" width="94" height="74" rx="2.5" fill="#1E293B" stroke="{ink}" stroke-width="0.95"/>
    <path d="M 552,215 C 547,194 570,182 590,190 C 607,197 610,222 593,235 C 575,245 556,233 552,215 Z"
          fill="{P['amber_mid']}" fill-opacity="0.48" stroke="#FBBF24" stroke-width="1.5" stroke-dasharray="3,2"/>
    <path d="M 559,214 C 556,200 572,192 585,197 C 597,202 599,218 587,227 C 575,234 562,226 559,214 Z"
          fill="#14B8A6" fill-opacity="0.88" stroke="#FFFFFF" stroke-width="1.0"/>
    <text x="575" y="268" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.8" font-weight="700" fill="{ink}">Uncertainty <tspan font-style="italic">Û</tspan></text>
    <text x="575" y="284" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.2" font-weight="600" fill="{sub}">core vs. rim entropy</text>

    <line x1="518" y1="298" x2="632" y2="298" stroke="#BFE2D9" stroke-width="0.9" stroke-dasharray="3,2"/>

    {icon_doctor(550, 328, scale=1.36)}
    {icon_medical_cross(600, 328, r=7.0)}
    <text x="575" y="364" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.6" font-weight="700" fill="{P['teal_deep']}">Lesion Report</text>
    <text x="575" y="385" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="12.6" font-weight="700" fill="{ink}">Vol: 1.84 cm³</text>
    <text x="575" y="405" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.4" font-style="italic" fill="{sub}">HD95 &lt; 1.2 mm</text>
    <text x="575" y="425" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="11.0" font-weight="700" fill="{P['teal_deep']}">Verified ROI</text>
  </g>

  <!-- CROSS-PANEL ZOOM CALLOUT (a -> b) -->
  <path d="M 646,92 L 660,92" fill="none" stroke="{P['amber_deep']}" stroke-width="1.5" stroke-dasharray="4,2.2" marker-end="url(#arr-amber)"/>

  <!-- PANEL (b): COMPACT & HIGHLIGHTED MICRO ANATOMY (x=662..1070, y=8..438) -->
  <g id="layer-panel-b">
    <rect x="662" y="8" width="408" height="430" rx="3" fill="#FAFCFF" stroke="{P['blue_deep']}" stroke-width="1.1"/>
    <text x="676" y="29" font-family="Times New Roman, serif" font-size="16.0" font-weight="700" fill="{P['blue_deep']}">(b) Attention Skip &amp; Boundary Loss</text>
    <line x1="674" y1="38" x2="1058" y2="38" stroke="#CBD5E1" stroke-width="0.8"/>

    <!-- TIER 1 CORE INNOVATION #2: HIGHLIGHTED GATED SKIP FUSION -->
    {highlight_frame(676, 52, 380, 126, accent=P["amber_deep"], fill="#FFFDF8", rx=4.5, tag="Core Gate")}
    <text x="844" y="72" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.0" font-weight="700" fill="{P['amber_deep']}">Gated Skip Fusion (<tspan font-style="italic">α<tspan dy="1.8" font-size="9.6" font-style="normal">s</tspan></tspan><tspan dy="-1.8">)</tspan></text>

    <rect x="688" y="88" width="44" height="27" rx="2" fill="{P['blue_f']}" stroke="{P['blue_deep']}" stroke-width="0.95"/>
    <text x="710" y="106.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.2" font-weight="700" font-style="italic" fill="{P['blue_deep']}">x<tspan dy="2" font-size="9.2" font-style="normal">l</tspan></text>

    <rect x="688" y="136" width="44" height="27" rx="2" fill="{P['rose_f']}" stroke="{P['rose_deep']}" stroke-width="0.95"/>
    <text x="710" y="154.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.2" font-weight="700" font-style="italic" fill="{P['rose_deep']}">g<tspan dy="2" font-size="9.2" font-style="normal">l+1</tspan></text>

    <path d="M 732,101.5 L 758,101.5 L 758,114" fill="none" stroke="{P['blue_deep']}" stroke-width="1.25" marker-end="url(#arr-sm)"/>
    <path d="M 732,149.5 L 758,149.5 L 758,136" fill="none" stroke="{P['rose_deep']}" stroke-width="1.25" marker-end="url(#arr-sm)"/>
    {op_circle(758, 125.0, "+", r=9.5, fill="#FFFFFF")}

    <path d="M 767.5,125.0 L 784,125.0" fill="none" stroke="{ink}" stroke-width="1.4" marker-end="url(#arr-sm)"/>
    <rect x="788" y="110.5" width="88" height="29" rx="2.2" fill="{P['amber_f']}" stroke="{P['amber_deep']}" stroke-width="1.35"/>
    <text x="832" y="129.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.2" font-weight="700" fill="{P['amber_deep']}">σ(1×1 Conv)</text>

    <path d="M 876,125.0 L 902,125.0" fill="none" stroke="{P['amber_deep']}" stroke-width="1.6" marker-end="url(#arr-amber)"/>
    <text x="889" y="117.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.6" font-style="italic" font-weight="700" fill="{P['amber_deep']}">α</text>

    <path d="M 710,88 L 710,80 L 916,80 L 916,112" fill="none" stroke="{P['blue_deep']}" stroke-width="1.15" stroke-dasharray="3.5,2" marker-end="url(#arr-navy)"/>
    {op_circle(916, 125.0, "×", r=10.0, fill=P["amber_f"])}

    <path d="M 926,125.0 L 948,125.0" fill="none" stroke="{ink}" stroke-width="1.4" marker-end="url(#arr-sm)"/>
    {op_circle(960, 125.0, "+", r=9.5, fill=P["blue_f"])}
    <path d="M 916,80 L 960,80 L 960,113" fill="none" stroke="{P['blue_deep']}" stroke-width="1.15" stroke-dasharray="3.5,2" marker-end="url(#arr-navy)"/>

    <path d="M 969.5,125.0 L 992,125.0" fill="none" stroke="{ink}" stroke-width="1.5" marker-end="url(#arr-sm)"/>
    <rect x="996" y="110.5" width="48" height="29" rx="2.2" fill="{P['teal_f']}" stroke="{P['teal_deep']}" stroke-width="1.25"/>
    <text x="1020" y="129.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.6" font-weight="700" font-style="italic" fill="{P['teal_deep']}">x̂<tspan dy="2" font-size="9.4" font-style="normal">l</tspan></text>

    <text x="866" y="170" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.8" font-weight="700" fill="{sub}">
      <tspan font-style="italic">x̂<tspan dy="1.8" font-size="9.2" font-style="normal">l</tspan></tspan><tspan dy="-1.8"> = (1 + </tspan><tspan font-style="italic">α</tspan>) ⊙ <tspan font-style="italic">x<tspan dy="1.8" font-size="9.2" font-style="normal">l</tspan></tspan><tspan dy="-1.8" font-weight="400" font-style="italic">  (residual gating)</tspan>
    </text>

    <!-- LOWER: ENLARGED REGION DICE + HAUSDORFF BOUNDARY DISTANCE GEOMETRY -->
    <text x="866" y="206" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.2" font-weight="700" fill="{ink}">Region Dice &amp; Boundary Distance (<tspan font-style="italic">d<tspan dy="1.8" font-size="9.6" font-style="normal">H</tspan></tspan><tspan dy="-1.8">)</tspan></text>

    <circle cx="830" cy="280" r="59" fill="{P['blue_f']}" fill-opacity="0.70" stroke="{P['blue_deep']}" stroke-width="1.95"/>
    <circle cx="898" cy="280" r="59" fill="{P['rose_f']}" fill-opacity="0.64" stroke="{P['rose_deep']}" stroke-width="1.95" stroke-dasharray="4.5,2.5"/>
    <text x="796" y="285" text-anchor="middle" font-family="Times New Roman, serif" font-size="16.4" font-weight="700" font-style="italic" fill="{P['blue_deep']}">M<tspan dy="-4.5" font-size="10.4" font-style="normal">*</tspan></text>
    <text x="932" y="285" text-anchor="middle" font-family="Times New Roman, serif" font-size="16.4" font-weight="700" font-style="italic" fill="{P['rose_deep']}">M̂</text>
    <text x="864" y="285" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.2" font-weight="700" fill="{ink}">M̂∩M<tspan dy="-3.8" font-size="9.4">*</tspan></text>

    <!-- Bold Hausdorff Distance exactly spanning ∂M* to ∂M̂ at y=238 (dy=-42, sqrt(59^2-42^2)=41.4) -->
    <path d="M 874,238 L 937,238" fill="none" stroke="{P['amber_deep']}" stroke-width="2.1" marker-start="url(#arr-amber)" marker-end="url(#arr-amber)"/>
    <text x="998" y="242" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.6" font-style="italic" font-weight="700" fill="{P['amber_deep']}">d<tspan dy="1.8" font-size="9.0" font-style="normal">H</tspan><tspan dy="-1.8">(∂M̂,∂M</tspan><tspan dy="-3.8" font-size="9.0" font-style="normal">*</tspan><tspan dy="3.8">)</tspan></text>

    <text x="866" y="366" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.6" font-weight="700" fill="{sub}">
      Dice = 2|M̂ ∩ M<tspan dy="-4" font-size="9.6">*</tspan><tspan dy="4">| / (|M̂| + |M</tspan><tspan dy="-4" font-size="9.6">*</tspan><tspan dy="4">|)</tspan>
    </text>

    <rect x="678" y="386" width="376" height="40" rx="2.5" fill="{P['loss_f']}"/>
    <text x="866" y="412" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.8" font-weight="700" fill="{ink}">
      ℒ<tspan dy="2.2" font-size="10.4">seg</tspan><tspan dy="-2.2"> = ∑</tspan><tspan dy="2.2" font-size="9.8" font-style="italic">s</tspan><tspan dy="-2.2" font-weight="400"> <tspan font-style="italic">w</tspan></tspan><tspan dy="2.2" font-size="9.6" font-style="italic" font-weight="400">s</tspan><tspan dy="-2.2" font-weight="400">(ℒ</tspan><tspan dy="2.2" font-size="10.0" font-weight="400">Dice</tspan><tspan dy="-2.2" font-weight="400">+ℒ</tspan><tspan dy="2.2" font-size="10.0" font-weight="400">BCE</tspan><tspan dy="-2.2" font-weight="400">) + ℒ</tspan><tspan dy="2.2" font-size="10.0" font-weight="400">Bdry</tspan>
    </text>
  </g>

  <!-- COMPACT CENTERED SINGLE-ROW SEMANTIC LEGEND -->
  <g id="layer-legend" transform="translate(30, 0)">
    <rect x="18" y="447.5" width="12.5" height="11.5" rx="1" fill="{P['blue_mid']}" stroke="{P['blue_deep']}" stroke-width="1.35"/>
    <text x="35.5" y="458" font-family="Times New Roman, serif" font-size="14.0" font-weight="700" fill="{ink}">3D Swin-ViT (Core)</text>

    {icon_flame(180, 453.5)}
    <rect x="190" y="447.5" width="12.5" height="11.5" rx="1" fill="{P['rose_f']}" stroke="{P['rose_deep']}" stroke-width="0.85"/>
    <text x="207.5" y="458" font-family="Times New Roman, serif" font-size="14.0" fill="{ink}">Decoder Pyramid</text>

    <rect x="330" y="447.5" width="12.5" height="11.5" rx="1" fill="{P['amber_f']}" stroke="{P['amber_deep']}" stroke-width="1.35"/>
    <text x="347.5" y="458" font-family="Times New Roman, serif" font-size="14.0" font-weight="700" fill="{ink}">Skip Gate / <tspan font-style="italic">d<tspan dy="1.8" font-size="9.4" font-style="normal">H</tspan></tspan><tspan dy="-1.8"> (Core)</tspan></text>

    <rect x="506" y="447.5" width="12.5" height="11.5" rx="1" fill="{P['loss_f']}" stroke="{P['loss_deep']}" stroke-width="0.85"/>
    <text x="523.5" y="458" font-family="Times New Roman, serif" font-size="14.0" fill="{ink}">Deep Sup. (ℒ)</text>

    <rect x="632" y="447.5" width="12.5" height="11.5" rx="1" fill="{P['teal_f']}" stroke="{P['teal_deep']}" stroke-width="0.85"/>
    <text x="649.5" y="458" font-family="Times New Roman, serif" font-size="14.0" fill="{ink}">Mask / Uncertainty</text>

    <line x1="788" y1="453.5" x2="816" y2="453.5" stroke="{ink}" stroke-width="1.15" stroke-dasharray="4,2.5" marker-end="url(#arr-sm)"/>
    <text x="823" y="458" font-family="Times New Roman, serif" font-size="14.0" fill="{ink}">Skip / Sup.</text>
  </g>
</svg>
'''


def main() -> None:
    out_svg = Path(__file__).resolve().parent / "medical_pipeline.svg"
    out_svg.write_text(build_medical_svg(), encoding="utf-8")
    print(f"Wrote compact Tier-1 highlighted medical SVG (1080x468) -> {out_svg}")


if __name__ == "__main__":
    main()
