#!/usr/bin/env python3
"""Visual showcase & self-test of v2.0 pure-vector scientific primitives (Style 2 Soft Academic Containers)."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "references"))
from svg_primitives import (  # noqa: E402
    PALETTE as P,
    block_arrow,
    corner_badge,
    energy_landscape,
    gaussian_bell_curve,
    lora_bowtie,
    matrix_heatmap,
    slider_gate,
    stage_banner_box,
    standard_defs,
    token_strip,
    trapezoid_module,
    voxel_cube_3d,
)


def build_gallery_svg() -> str:
    ink = P["ink"]
    sub = "#2C3540"

    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="440" viewBox="0 0 1080 440">
  <defs>
    {standard_defs()}
  </defs>
  <rect width="1080" height="440" fill="#FFFFFF"/>

  <!-- TOP ROW: 3 STYLE-2 SOFT ACADEMIC CONTAINERS CONNECTED BY MACRO BLOCK ARROWS -->

  <!-- CARD 1: 3D TENSOR CUBES (FEATURE / QUANTIZED / WIREFRAME) -->
  <g id="card-cubes">
    {stage_banner_box(16, 14, 324, 196, "1. 3D Tensor &amp; Quantized Voxel Cubes", header_fill=P["blue_f"], title_color=P["blue_deep"], border=P["blue_deep"])}

    {voxel_cube_3d(38, 66, size=48, nx=3, ny=3, nz=3, mode="feature")}
    <text x="69" y="150" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.2" font-style="italic" font-weight="700" fill="{ink}">Full-Prec. W</text>
    <text x="69" y="168" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.4" fill="{sub}">mode=&quot;feature&quot;</text>

    <path d="M 110,98 L 136,98" fill="none" stroke="{ink}" stroke-width="1.35" marker-end="url(#arr)"/>

    {voxel_cube_3d(142, 66, size=48, nx=3, ny=3, nz=3, mode="quantized")}
    <text x="174" y="150" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.2" font-style="italic" font-weight="700" fill="{P['rose_deep']}">Quantized Ŵ</text>
    <text x="174" y="168" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.4" fill="{sub}">mode=&quot;quantized&quot;</text>

    {voxel_cube_3d(246, 66, size=48, nx=3, ny=3, nz=3, mode="wireframe", stroke=P["loss_deep"])}
    <text x="278" y="150" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.2" font-style="italic" font-weight="700" fill="{P['loss_deep']}">Spatio-Temp.</text>
    <text x="278" y="168" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.4" fill="{sub}">mode=&quot;wireframe&quot;</text>
  </g>

  {block_arrow(346, 112, 372, 112, shaft_w=10, head_w=20, head_len=10, fill="#DCE9F7", stroke=P["blue_deep"])}

  <!-- CARD 2: TRAPEZOID ENCODER / DECODER + CORNER BADGES + LORA BOWTIE -->
  <g id="card-trapezoids">
    {stage_banner_box(378, 14, 324, 196, "2. Trapezoid Enc/Dec &amp; LoRA Hourglass", header_fill=P["rose_f"], title_color=P["rose_deep"], border=P["rose_deep"])}

    {trapezoid_module(398, 66, 76, 86, direction="encode", label="Encoder", sub_label="E(x)", badge="frozen")}
    <path d="M 476,109 L 498,109" fill="none" stroke="{ink}" stroke-width="1.3" marker-end="url(#arr)"/>

    {lora_bowtie(504, 82, w=54, h=54, label="LoRA ΔW=BA")}
    <path d="M 562,109 L 584,109" fill="none" stroke="{ink}" stroke-width="1.3" marker-end="url(#arr)"/>

    {trapezoid_module(590, 66, 76, 86, direction="decode", fill=P["teal_f"], stroke=P["teal_deep"], label="Decoder", sub_label="D(z)", badge="trainable")}

    <text x="540" y="192" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.8" font-weight="600" fill="{sub}">Corner frozen/trainable badges · Shrinking &amp; expanding forms</text>
  </g>

  {block_arrow(708, 112, 734, 112, shaft_w=10, head_w=20, head_len=10, fill="#FAD8E1", stroke=P["rose_deep"])}

  <!-- CARD 3: GAUSSIAN PRIOR + ENERGY LANDSCAPE REFINEMENT -->
  <g id="card-manifolds">
    {stage_banner_box(740, 14, 324, 196, "3. Priors &amp; Energy Landscape Refinement", header_fill=P["loss_f"], title_color=P["loss_deep"], border=P["loss_deep"])}

    {gaussian_bell_curve(760, 74, w=82, h=56, label="p(z | τ)")}
    <path d="M 848,108 L 876,108" fill="none" stroke="{ink}" stroke-width="1.3" marker-end="url(#arr)"/>

    {energy_landscape(882, 68, w=162, h=76, n_steps=4)}
    <text x="963" y="164" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.0" font-style="italic" font-weight="700" fill="{P['loss_deep']}">z<tspan dy="-4.0" font-size="8.6" font-style="normal">(k+1)</tspan><tspan dy="4.0"> = z</tspan><tspan dy="-4.0" font-size="8.6" font-style="normal">(k)</tspan><tspan dy="4.0"> − α ∇Φ(z</tspan><tspan dy="-4.0" font-size="8.6" font-style="normal">(k)</tspan><tspan dy="4.0">)</tspan></text>
    <text x="902" y="192" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="11.0" font-weight="600" fill="{sub}">Pure-vector contour ribbons · Zero &lt;filter&gt; blur</text>
  </g>

  <!-- BOTTOM ROW: VISUAL EQUATION (LEFT) + CONTINUOUS SLIDER GATE & TOKEN STRIPS (RIGHT) -->

  <!-- CARD 4: VISUAL EQUATION WITH 4 MATRIX HEATMAP KINDS -->
  <g id="card-matrices">
    {stage_banner_box(16, 228, 636, 196, "4. Inline Visual Equations &amp; 2D Scientific Matrix Heatmaps", header_fill=P["amber_f"], title_color=P["amber_deep"], border=P["amber_deep"])}

    <!-- Visual Equation: [Full P_s] + [Lower-Tri L_0] + [Diag (1-α)I] = [Block-Diag Z*] -->
    {matrix_heatmap(44, 276, size=62, n=6, kind="full", palette="coolwarm", label='P<tspan dy="2" font-size="9.0" font-style="normal">s</tspan><tspan dy="-2" font-style="normal"> (Full)</tspan>')}
    <text x="128" y="314" text-anchor="middle" font-family="Times New Roman, serif" font-size="22" font-weight="700" fill="{ink}">+</text>

    {matrix_heatmap(150, 276, size=62, n=6, kind="lower_tri", palette="blues", label='L<tspan dy="2" font-size="9.0" font-style="normal">0</tspan><tspan dy="-2" font-style="normal"> (Cholesky)</tspan>')}
    <text x="234" y="314" text-anchor="middle" font-family="Times New Roman, serif" font-size="22" font-weight="700" fill="{ink}">+</text>

    {matrix_heatmap(256, 276, size=62, n=6, kind="diag", palette="coolwarm", label='(1−α)I <tspan font-style="normal">(Diag)</tspan>')}
    <text x="340" y="314" text-anchor="middle" font-family="Times New Roman, serif" font-size="22" font-weight="700" fill="{ink}">=</text>

    {matrix_heatmap(362, 276, size=62, n=6, kind="block_diag", palette="coolwarm", label='Z<tspan dy="-3.6" font-size="9.0" font-style="normal">*</tspan><tspan dy="3.6" font-style="normal"> (Block)</tspan>')}

    <!-- Right summary pill inside Card 4 -->
    <rect x="448" y="274" width="186" height="84" rx="4" fill="{P['loss_f']}" stroke="{P['loss_deep']}" stroke-width="0.9"/>
    {corner_badge(448, 274, 186, kind="trainable")}
    <text x="536" y="302" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.2" font-weight="700" fill="{P['loss_deep']}">Visual Equation</text>
    <text x="541" y="324" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.4" font-style="italic" fill="{ink}">Z<tspan dy="-3.6" font-size="8.6" font-style="normal">*</tspan><tspan dy="3.6"> = P</tspan><tspan dy="2" font-size="8.6" font-style="normal">s</tspan><tspan dy="-2"> + α L</tspan><tspan dy="2" font-size="8.6" font-style="normal">0</tspan><tspan dy="-2"> + (1−α)I</tspan></text>
    <text x="541" y="344" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.4" fill="{sub}">Matrix semantics in 0.5 s</text>

    <text x="334" y="405" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="11.2" font-weight="600" fill="{sub}">Embed mini full / lower-triangular / diagonal / block-diagonal heatmaps directly inside equations</text>
  </g>

  <!-- CARD 5: SLIDER GATE, TOKEN STRIPS & TWO-TIER ARROW HIERARCHY -->
  <g id="card-controls">
    {stage_banner_box(668, 228, 396, 196, "5. Slider Gates, Token Strips &amp; Arrow Tiers", header_fill=P["teal_f"], title_color=P["teal_deep"], border=P["teal_deep"])}

    <!-- Slider Gate -->
    <text x="866" y="274" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.6" font-weight="700" fill="{ink}">Continuous Reliability Gate</text>
    {slider_gate(794, 284, w=144, h=14, pos=0.62, left_label="Reliable", right_label="Fallback", bottom_label="α ∈ [0, 1]")}

    <line x1="688" y1="322" x2="1044" y2="322" stroke="#CBD5E1" stroke-width="0.85" stroke-dasharray="3,2"/>

    <!-- Token Strip with Special Highlighted Token -->
    <text x="772" y="344" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="11.4" font-weight="700" fill="{sub}">Patch + Special Token Strip</text>
    {token_strip(704, 354, n=7, cell=13.5, gap=3.5, highlight_idx=3, ellipsis_after=2)}

    <!-- Two-Tier Arrow Comparison -->
    <text x="954" y="344" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="11.4" font-weight="700" fill="{sub}">Macro vs. Micro Arrows</text>
    {block_arrow(906, 362, 954, 362, shaft_w=9, head_w=17, head_len=9, fill="#CBD5E1", stroke="#475569")}
    <text x="996" y="366" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.4" font-weight="700" fill="{sub}">Macro Stage</text>

    <path d="M 906,386 L 950,386" fill="none" stroke="{ink}" stroke-width="1.3" marker-end="url(#arr)"/>
    <text x="996" y="390" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.4" font-weight="700" fill="{sub}">Micro Wire</text>

    <text x="866" y="411" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.8" font-weight="600" fill="{P['teal_deep']}">Style 2 outer containers (rx=8) + flat pastel banners · Zero shadows</text>
  </g>
</svg>
'''


def main() -> None:
    out_svg = Path(__file__).resolve().parent / "primitives_gallery.svg"
    out_svg.write_text(build_gallery_svg(), encoding="utf-8")
    print(f"Wrote v2.0 primitives gallery SVG -> {out_svg}")


if __name__ == "__main__":
    main()
