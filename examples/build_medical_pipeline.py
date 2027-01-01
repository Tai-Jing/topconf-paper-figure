#!/usr/bin/env python3
"""Generate Example 2: Multi-Scale Brain MRI Segmentation U-Net (Layout B: Left Macro + Right Micro).

Classic MICCAI-style medical image segmentation architecture showcasing:
  - Left Panel (a): Real axial FLAIR Brain MRI -> Physical Hourglass Encoder-Decoder U-Net morphology
    (stepped 3D resolution slabs HxW -> H/2 -> H/4 bottleneck -> H/2 -> HxW with horizontal Skip Connections ⊕)
    -> Predicted Lesion Mask & 3D Volume Output.
  - Right Panel (b): Unboxed Attention Skip-Gate Diagram + Intuitive Overlapping Venn Dice Loss Geometry
    (Pred M̂ ∩ GT M*) + generous 16.4 px borderless segmentation objective strip.
  - 100% pure-vector SVG (zero <filter> tags) + 1 realistic FLAIR Brain MRI slice, calibrated to 1080 x 506 px.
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
    icon_snowflake,
    op_circle,
    standard_defs,
)


def _img_data_uri(path: Path) -> str:
    b64 = base64.b64encode(path.read_bytes()).decode("ascii")
    mime = "image/png" if path.suffix.lower() == ".png" else "image/jpeg"
    return f"data:{mime};base64,{b64}"


def res_slab(x: float, y: float, w: float, h: float, fill: str, stroke: str, lbl: str, sub_txt: str = "") -> str:
    """Draw a 3D multi-scale feature map slab whose height visually encodes spatial resolution."""
    parts = []
    for k in (2, 1):
        ox, oy = k * 3.0, -k * 2.2
        bf = "#EDF4FC" if fill == P["blue_f"] else ("#FCEAF0" if fill == P["rose_f"] else "#E6F5F0")
        parts.append(
            f'<rect x="{x+ox:.1f}" y="{y+oy:.1f}" width="{w:.1f}" height="{h:.1f}" rx="2" '
            f'fill="{bf}" stroke="{stroke}" stroke-width="0.75"/>'
        )
    parts.append(
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="2" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="1.05"/>'
    )
    if sub_txt:
        parts.append(
            f'<text x="{x+w/2:.1f}" y="{y+h/2-2:.1f}" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="12.2" font-weight="700" fill="{P["ink"]}">{lbl}</text>'
            f'<text x="{x+w/2:.1f}" y="{y+h/2+15:.1f}" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.4" font-style="italic" font-weight="700" fill="{stroke}">{sub_txt}</text>'
        )
    else:
        parts.append(
            f'<text x="{x+w/2:.1f}" y="{y+h/2+4.5:.1f}" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="12.2" font-weight="700" fill="{P["ink"]}">{lbl}</text>'
        )
    return "\n    ".join(parts)


def build_medical_svg() -> str:
    ink = P["ink"]
    sub = "#2C3540"
    mri_uri = _img_data_uri(Path(__file__).resolve().parent / "assets" / "brain_mri.jpg")

    # Input MRI (86x86 at x=28, y=72) & Output Segmented MRI (86x86 at x=540, y=72)
    mx1, my1, ms = 28.0, 72.0, 86.0
    mx2, my2 = 540.0, 72.0
    lx1, ly1 = mx1 + ms * 0.617, my1 + ms * 0.339
    lx2, ly2 = mx2 + ms * 0.617, my2 + ms * 0.339

    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="506" viewBox="0 0 1080 506">
  <defs>
    {standard_defs()}
    <clipPath id="clip-mri-in"><rect x="{mx1:.1f}" y="{my1:.1f}" width="{ms:.1f}" height="{ms:.1f}" rx="2.5"/></clipPath>
    <clipPath id="clip-mri-out"><rect x="{mx2:.1f}" y="{my2:.1f}" width="{ms:.1f}" height="{ms:.1f}" rx="2.5"/></clipPath>
  </defs>
  <rect width="1080" height="506" fill="#FFFFFF"/>

  <!-- ========================================================================= -->
  <!-- PANEL (a): LEFT MACRO SPINE (61% WIDTH) — HOURGLASS U-NET SEGMENTATION    -->
  <!-- ========================================================================= -->
  <g id="layer-panel-a">
    <rect x="518" y="10" width="140" height="462" fill="#F4FBF8"/>
    <rect x="12" y="10" width="646" height="462" rx="3" fill="none" stroke="{ink}" stroke-width="1.05" stroke-dasharray="5,3"/>
    <line x1="518" y1="10" x2="518" y2="472" stroke="{ink}" stroke-width="1.15" stroke-dasharray="6,3.5"/>

    <text x="24" y="31" font-family="Times New Roman, serif" font-size="16.2" font-weight="700" fill="{P['blue_deep']}">(a) Multi-Scale U-Net Spine</text>
    <text x="588" y="31" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.8" font-weight="700" fill="{P['teal_deep']}">Mask Output</text>
  </g>

  <!-- ZONE A1: REAL BRAIN FLAIR MRI INPUT -->
  <g id="layer-input">
    <image href="{mri_uri}" x="{mx1:.1f}" y="{my1:.1f}" width="{ms:.1f}" height="{ms:.1f}" preserveAspectRatio="xMidYMid slice" clip-path="url(#clip-mri-in)"/>
    <rect x="{mx1:.1f}" y="{my1:.1f}" width="{ms:.1f}" height="{ms:.1f}" rx="2.5" fill="none" stroke="{ink}" stroke-width="1.15"/>
    <text x="71" y="177" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.4" font-weight="700" fill="{ink}">FLAIR MRI</text>
    <text x="71" y="196" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.4" font-style="italic" fill="{sub}">X ∈ ℝ<tspan dy="-4" font-size="9.4" font-style="normal">H×W</tspan></text>

    <path d="M 114,115 L 146,115" fill="none" stroke="{ink}" stroke-width="1.35" marker-end="url(#arr)"/>
  </g>

  <!-- ZONE A2: PHYSICAL HOURGLASS U-NET MORPHOLOGY (CONTRACTING -> BOTTLENECK -> EXPANDING) -->
  <g id="layer-unet">
    <!-- Encoder Header -->
    {icon_owl(162, 54, scale=1.18)}
    <text x="180" y="59" font-family="Helvetica, Arial, sans-serif" font-size="13.0" font-weight="700" fill="{P['blue_deep']}">Encoder</text>

    <!-- Decoder Header -->
    {icon_flame(478, 54)}
    <text x="434" y="59" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="13.0" font-weight="700" fill="{P['rose_deep']}">Decoder</text>

    <!-- Level 1 (Full Res H x W) -->
    {res_slab(150, 74, 82, 82, P["blue_f"], P["blue_deep"], "Enc-1", "H × W")}
    {res_slab(398, 74, 82, 82, P["rose_f"], P["rose_deep"], "Dec-1", "H × W")}

    <!-- Skip Connection Level 1 with Attention Gate Operator -->
    <path d="M 238,115 L 302,115" fill="none" stroke="{P['amber_deep']}" stroke-width="1.3" stroke-dasharray="4,2.5" marker-end="url(#arr-amber)"/>
    {op_circle(316, 115, "⊕", r=11.0, fill=P["amber_f"])}
    <path d="M 327,115 L 394,115" fill="none" stroke="{P['amber_deep']}" stroke-width="1.3" marker-end="url(#arr-amber)"/>
    <text x="316" y="96" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.6" font-style="italic" font-weight="700" fill="{P['amber_deep']}">Attn Skip 1</text>

    <!-- Downsample 1 -> 2 & Upsample 2 -> 1 -->
    <path d="M 191,156 L 191,206" fill="none" stroke="{P['blue_deep']}" stroke-width="1.35" marker-end="url(#arr-navy)"/>
    <text x="176" y="186" text-anchor="end" font-family="Helvetica, Arial, sans-serif" font-size="11.2" font-weight="700" fill="{P['blue_deep']}">↓2×</text>
    <path d="M 439,210 L 439,160" fill="none" stroke="{P['rose_deep']}" stroke-width="1.35" marker-end="url(#arr-rose)"/>
    <text x="454" y="189" font-family="Helvetica, Arial, sans-serif" font-size="11.2" font-weight="700" fill="{P['rose_deep']}">↑2×</text>

    <!-- Level 2 (Half Res H/2 x W/2) -->
    {res_slab(162, 210, 78, 66, P["blue_f"], P["blue_deep"], "Enc-2", "H/2")}
    {res_slab(390, 210, 78, 66, P["rose_f"], P["rose_deep"], "Dec-2", "H/2")}

    <!-- Skip Connection Level 2 with Attention Gate Operator -->
    <path d="M 246,243 L 302,243" fill="none" stroke="{P['amber_deep']}" stroke-width="1.3" stroke-dasharray="4,2.5" marker-end="url(#arr-amber)"/>
    {op_circle(316, 243, "⊕", r=11.0, fill=P["amber_f"])}
    <path d="M 327,243 L 386,243" fill="none" stroke="{P['amber_deep']}" stroke-width="1.3" marker-end="url(#arr-amber)"/>
    <text x="316" y="226" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.6" font-style="italic" font-weight="700" fill="{P['amber_deep']}">Attn Skip 2</text>

    <!-- Downsample 2 -> Bottleneck & Upsample Bottleneck -> 2 -->
    <path d="M 201,276 L 201,354 L 250,354" fill="none" stroke="{P['blue_deep']}" stroke-width="1.35" marker-end="url(#arr-navy)"/>
    <path d="M 382,354 L 429,354 L 429,280" fill="none" stroke="{P['rose_deep']}" stroke-width="1.35" marker-end="url(#arr-rose)"/>

    <!-- Level 3: Compact Deep Bottleneck (H/4, Context Transformer) -->
    {res_slab(254, 324, 122, 58, P["blue_mid"], P["blue_deep"], "Bottleneck", "Global Context (H/4)")}

    <!-- Subtle note at bottom of U-Net -->
    <text x="315" y="424" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.2" font-style="italic" font-weight="700" fill="{sub}">Multi-scale feature pyramid (1× → 1/4× → 1×)</text>
    <text x="315" y="447" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.4" fill="{P['rose_deep']}">∇<tspan dy="1.8" font-size="9.0" font-style="italic">θ</tspan><tspan dy="-1.8">ℒ</tspan><tspan dy="1.8" font-size="9.0">seg</tspan><tspan dy="-1.8"> updates Encoder, Gates &amp; Decoder</tspan></text>

    <!-- Forward wire Dec-1 -> Mask Output -->
    <path d="M 486,115 L 535,115" fill="none" stroke="{ink}" stroke-width="1.35" marker-end="url(#arr)"/>
  </g>

  <!-- ZONE A3: SEGMENTED LESION MASK & CLINICAL READOUT (RIGHT TEAL COLUMN OF a) -->
  <g id="layer-output">
    <!-- Real MRI with glowing teal predicted lesion segmentation mask + amber contour -->
    <image href="{mri_uri}" x="{mx2:.1f}" y="{my2:.1f}" width="{ms:.1f}" height="{ms:.1f}" preserveAspectRatio="xMidYMid slice" clip-path="url(#clip-mri-out)"/>
    <rect x="{mx2:.1f}" y="{my2:.1f}" width="{ms:.1f}" height="{ms:.1f}" rx="2.5" fill="none" stroke="{P['teal_deep']}" stroke-width="1.3"/>
    <circle cx="{lx2:.1f}" cy="{ly2:.1f}" r="6.8" fill="#14B8A6" fill-opacity="0.72" stroke="#FBBF24" stroke-width="1.35"/>

    <text x="583" y="177" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.4" font-weight="700" fill="{P['teal_deep']}">Pred Mask <tspan font-style="italic">M̂</tspan></text>

    <line x1="534" y1="200" x2="642" y2="200" stroke="#BFE2D9" stroke-width="0.95" stroke-dasharray="3,2"/>

    <!-- Pure-Vector Enlarged Lesion Mask Contour Icon -->
    <rect x="546" y="218" width="84" height="72" rx="2.5" fill="#FFFFFF" stroke="{P['teal_deep']}" stroke-width="0.95"/>
    <path d="M 570,256 C 566,240 584,230 600,236 C 614,242 616,262 602,272 C 588,280 573,270 570,256 Z"
          fill="{P['teal_f']}" stroke="{P['teal_deep']}" stroke-width="1.6"/>
    <path d="M 574,254 C 571,242 586,234 598,239 C 610,244 611,260 599,268 C 587,274 576,266 574,254 Z"
          fill="none" stroke="{P['rose_deep']}" stroke-width="1.2" stroke-dasharray="3,2"/>
    <text x="588" y="309" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.6" font-weight="700" fill="{ink}">Lesion Contour</text>

    <line x1="534" y1="332" x2="642" y2="332" stroke="#BFE2D9" stroke-width="0.95" stroke-dasharray="3,2"/>

    <!-- Clinician Badge -->
    {icon_doctor(564, 368, scale=1.42)}
    {icon_medical_cross(614, 368, r=7.2)}
    <text x="588" y="405" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.6" font-weight="700" fill="{P['teal_deep']}">3D Volume</text>
    <text x="588" y="426" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="12.6" font-weight="700" fill="{ink}">1.84 cm³</text>
    <text x="588" y="448" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.4" font-style="italic" fill="{sub}">Sub-mm ROI</text>
  </g>

  <!-- CROSS-PANEL ZOOM CALLOUT (Skip Gate & Mask -> Panel b) -->
  <path d="M 658,115 L 676,115" fill="none" stroke="{P['amber_deep']}" stroke-width="1.35" stroke-dasharray="4,2.5" marker-end="url(#arr-amber)"/>

  <!-- ========================================================================= -->
  <!-- PANEL (b): RIGHT MICRO ANATOMY (37% WIDTH) — ATTN GATE & DICE GEOMETRY    -->
  <!-- ========================================================================= -->
  <g id="layer-panel-b">
    <rect x="678" y="10" width="390" height="462" rx="3" fill="#FAFCFF" stroke="{P['blue_deep']}" stroke-width="1.05"/>
    <text x="692" y="32" font-family="Times New Roman, serif" font-size="16.2" font-weight="700" fill="{P['blue_deep']}">(b) Attention Skip &amp; Dice Objective</text>
    <line x1="690" y1="41" x2="1056" y2="41" stroke="#CBD5E1" stroke-width="0.8"/>

    <!-- UPPER HALF OF (b): UNBOXED ATTENTION SKIP-GATE FLOW -->
    <text x="873" y="66" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.2" font-weight="700" fill="{ink}">Spatial Attention Gate (<tspan font-style="italic">α</tspan>)</text>

    <!-- Inputs x_l (Encoder) and g (Decoder) -> + -> ReLU -> σ -> ⊗ -->
    <rect x="700" y="84" width="54" height="28" rx="2" fill="{P['blue_f']}" stroke="{P['blue_deep']}" stroke-width="0.95"/>
    <text x="727" y="103" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.6" font-weight="700" font-style="italic" fill="{P['blue_deep']}">x<tspan dy="2" font-size="9.6" font-style="normal">l</tspan></text>

    <rect x="700" y="136" width="54" height="28" rx="2" fill="{P['rose_f']}" stroke="{P['rose_deep']}" stroke-width="0.95"/>
    <text x="727" y="155" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.6" font-weight="700" font-style="italic" fill="{P['rose_deep']}">g<tspan dy="2" font-size="9.6" font-style="normal">l+1</tspan></text>

    <path d="M 754,98 L 784,98 L 784,114" fill="none" stroke="{P['blue_deep']}" stroke-width="1.2" marker-end="url(#arr-sm)"/>
    <path d="M 754,150 L 784,150 L 784,134" fill="none" stroke="{P['rose_deep']}" stroke-width="1.2" marker-end="url(#arr-sm)"/>
    {op_circle(784, 124, "+", r=10.0, fill="#FFFFFF")}

    <path d="M 794,124 L 826,124" fill="none" stroke="{ink}" stroke-width="1.2" marker-end="url(#arr-sm)"/>
    <rect x="830" y="109" width="70" height="30" rx="2" fill="{P['amber_f']}" stroke="{P['amber_deep']}" stroke-width="1.0"/>
    <text x="865" y="129" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.4" font-weight="700" fill="{P['amber_deep']}">σ(Conv)</text>

    <path d="M 900,124 L 932,124" fill="none" stroke="{P['amber_deep']}" stroke-width="1.25" marker-end="url(#arr-amber)"/>
    <text x="916" y="116" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.8" font-style="italic" font-weight="700" fill="{P['amber_deep']}">α</text>

    <!-- Bypass of x_l into multiplication operator ⊗ -->
    <path d="M 727,84 L 727,76 L 946,76 L 946,110" fill="none" stroke="{P['blue_deep']}" stroke-width="1.15" stroke-dasharray="3.5,2" marker-end="url(#arr-navy)"/>
    {op_circle(946, 124, "×", r=10.5, fill=P["amber_f"])}

    <path d="M 956.5,124 L 986,124" fill="none" stroke="{ink}" stroke-width="1.25" marker-end="url(#arr-sm)"/>
    <rect x="990" y="109" width="56" height="30" rx="2" fill="{P['teal_f']}" stroke="{P['teal_deep']}" stroke-width="1.0"/>
    <text x="1018" y="129" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.8" font-weight="700" font-style="italic" fill="{P['teal_deep']}">x̂<tspan dy="2" font-size="9.6" font-style="normal">l</tspan></text>

    <text x="873" y="182" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.8" font-style="italic" fill="{sub}">Suppresses background noise before skip fusion</text>

    <line x1="694" y1="202" x2="1052" y2="202" stroke="#CBD5E1" stroke-width="0.85" stroke-dasharray="3,2"/>

    <!-- LOWER HALF OF (b): INTUITIVE OVERLAPPING VENN DICE GEOMETRY -->
    <text x="873" y="228" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.4" font-weight="700" fill="{ink}">Region &amp; Boundary Overlap</text>

    <!-- Overlapping Venn Circles: GT Mask M* (Blue) & Pred Mask M^ (Rose) — wide 48px intersection lens! -->
    <circle cx="841" cy="300" r="56" fill="{P['blue_f']}" fill-opacity="0.68" stroke="{P['blue_deep']}" stroke-width="1.7"/>
    <circle cx="905" cy="300" r="56" fill="{P['rose_f']}" fill-opacity="0.62" stroke="{P['rose_deep']}" stroke-width="1.7" stroke-dasharray="4.5,2.5"/>
    <text x="810" y="305" text-anchor="middle" font-family="Times New Roman, serif" font-size="16.2" font-weight="700" font-style="italic" fill="{P['blue_deep']}">M<tspan dy="-4.5" font-size="10.4" font-style="normal">*</tspan></text>
    <text x="936" y="305" text-anchor="middle" font-family="Times New Roman, serif" font-size="16.2" font-weight="700" font-style="italic" fill="{P['rose_deep']}">M̂</text>
    <text x="873" y="305" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.8" font-weight="700" fill="{ink}">M̂∩M<tspan dy="-3.8" font-size="9.2">*</tspan></text>

    <!-- Dice Formula directly beneath Venn diagram -->
    <text x="873" y="384" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.6" font-weight="700" fill="{sub}">
      Dice = 2|M̂ ∩ M<tspan dy="-4" font-size="9.6">*</tspan><tspan dy="4">| / (|M̂| + |M</tspan><tspan dy="-4" font-size="9.6">*</tspan><tspan dy="4">|)</tspan>
    </text>

    <!-- Generous Borderless Lavender Objective Strip (16.4 px!) -->
    <rect x="696" y="408" width="354" height="40" rx="2.5" fill="{P['loss_f']}"/>
    <text x="873" y="434" text-anchor="middle" font-family="Times New Roman, serif" font-size="16.4" font-weight="700" fill="{ink}">
      ℒ<tspan dy="2.2" font-size="10.8">seg</tspan><tspan dy="-2.2"> = </tspan><tspan font-weight="400">ℒ</tspan><tspan dy="2.2" font-size="10.4" font-weight="400">Dice</tspan><tspan dy="-2.2" font-weight="400">(<tspan font-style="italic">M̂, M</tspan></tspan><tspan dy="-4.4" font-size="10.0" font-weight="400">*</tspan><tspan dy="4.4" font-weight="400">) + ℒ</tspan><tspan dy="2.2" font-size="10.4" font-weight="400">BCE</tspan><tspan dy="-2.2" font-weight="400"> + ℒ</tspan><tspan dy="2.2" font-size="10.4" font-weight="400">Bdry</tspan>
    </text>
  </g>

  <!-- CENTERED SINGLE-ROW SEMANTIC LEGEND -->
  <g id="layer-legend" transform="translate(54, 0)">
    <rect x="18" y="484.5" width="12.5" height="11.5" rx="1" fill="{P['blue_f']}" stroke="{P['blue_deep']}" stroke-width="0.85"/>
    <text x="35.5" y="495" font-family="Times New Roman, serif" font-size="14.2" fill="{ink}">Encoder Pyramid</text>

    {icon_flame(164, 490.5)}
    <rect x="174" y="484.5" width="12.5" height="11.5" rx="1" fill="{P['rose_f']}" stroke="{P['rose_deep']}" stroke-width="0.85"/>
    <text x="191.5" y="495" font-family="Times New Roman, serif" font-size="14.2" fill="{ink}">Decoder Pyramid</text>

    <rect x="318" y="484.5" width="12.5" height="11.5" rx="1" fill="{P['amber_f']}" stroke="{P['amber_deep']}" stroke-width="0.85"/>
    <text x="335.5" y="495" font-family="Times New Roman, serif" font-size="14.2" fill="{ink}">Attention Skip Gate</text>

    <rect x="478" y="484.5" width="12.5" height="11.5" rx="1" fill="{P['loss_f']}" stroke="{P['loss_deep']}" stroke-width="0.85"/>
    <text x="495.5" y="495" font-family="Times New Roman, serif" font-size="14.2" fill="{ink}">Loss (ℒ<tspan dy="2" font-size="9.4">seg</tspan><tspan dy="-2">)</tspan></text>

    <rect x="588" y="484.5" width="12.5" height="11.5" rx="1" fill="{P['teal_f']}" stroke="{P['teal_deep']}" stroke-width="0.85"/>
    <text x="605.5" y="495" font-family="Times New Roman, serif" font-size="14.2" fill="{ink}">Lesion Mask Output</text>

    <line x1="752" y1="490.5" x2="780" y2="490.5" stroke="{ink}" stroke-width="1.15" stroke-dasharray="4,2.5" marker-end="url(#arr-sm)"/>
    <text x="787" y="495" font-family="Times New Roman, serif" font-size="14.2" fill="{ink}">Skip / Zoom</text>
  </g>
</svg>
'''


def main() -> None:
    out_svg = Path(__file__).resolve().parent / "medical_pipeline.svg"
    out_svg.write_text(build_medical_svg(), encoding="utf-8")
    print(f"Wrote medical SVG (U-Net Segmentation, Layout B) -> {out_svg}")


if __name__ == "__main__":
    main()
