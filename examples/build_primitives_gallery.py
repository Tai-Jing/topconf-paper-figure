#!/usr/bin/env python3
"""Compact visual showcase & self-test of pure-vector scientific primitives + Tier-1 highlight frames (1080 x 412 px)."""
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
    highlight_frame,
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
<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="412" viewBox="0 0 1080 412">
  <defs>
    {standard_defs()}
  </defs>
  <rect width="1080" height="412" fill="#FFFFFF"/>

  <!-- TOP ROW (y=10..198, compact 188px height, enlarged primitives) -->
  <g id="card-cubes">
    {stage_banner_box(12, 10, 328, 188, "1. 3D Tensor &amp; Quantized Voxel Cubes", header_fill=P["blue_f"], title_color=P["blue_deep"], border=P["blue_deep"])}

    {voxel_cube_3d(30, 56, size=54, nx=3, ny=3, nz=3, mode="feature")}
    <text x="64" y="147" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.4" font-style="italic" font-weight="700" fill="{ink}">Full-Prec. W</text>
    <text x="64" y="164" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.4" fill="{sub}">mode=&quot;feature&quot;</text>

    <path d="M 106,92 L 130,92" fill="none" stroke="{ink}" stroke-width="1.5" marker-end="url(#arr)"/>

    {voxel_cube_3d(136, 56, size=54, nx=3, ny=3, nz=3, mode="quantized")}
    <text x="171" y="147" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.4" font-style="italic" font-weight="700" fill="{P['rose_deep']}">Quantized Ŵ</text>
    <text x="171" y="164" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.4" fill="{sub}">mode=&quot;quantized&quot;</text>

    {voxel_cube_3d(244, 56, size=54, nx=3, ny=3, nz=3, mode="wireframe", stroke=P["loss_deep"])}
    <text x="279" y="147" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.4" font-style="italic" font-weight="700" fill="{P['loss_deep']}">Spatio-Temp.</text>
    <text x="279" y="164" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.4" fill="{sub}">mode=&quot;wireframe&quot;</text>
  </g>

  {block_arrow(345, 104, 370, 104, shaft_w=10, head_w=20, head_len=10, fill="#DCE9F7", stroke=P["blue_deep"])}

  <g id="card-trapezoids">
    {stage_banner_box(376, 10, 328, 188, "2. Trapezoid Enc/Dec &amp; LoRA Hourglass", header_fill=P["rose_f"], title_color=P["rose_deep"], border=P["rose_deep"])}

    {trapezoid_module(392, 54, 80, 92, direction="encode", label="Encoder", sub_label="E(x)", badge="frozen")}
    <path d="M 474,100 L 496,100" fill="none" stroke="{ink}" stroke-width="1.45" marker-end="url(#arr)"/>

    {lora_bowtie(502, 70, w=58, h=58, label="LoRA ΔW=BA")}
    <path d="M 564,100 L 586,100" fill="none" stroke="{ink}" stroke-width="1.45" marker-end="url(#arr)"/>

    {trapezoid_module(592, 54, 80, 92, direction="decode", fill=P["teal_f"], stroke=P["teal_deep"], label="Decoder", sub_label="D(z)", badge="trainable", highlight=True)}

    <text x="540" y="182" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.8" font-weight="600" fill="{sub}">Corner badges · Tier-1 highlight=True on proposed Decoder</text>
  </g>

  {block_arrow(709, 104, 734, 104, shaft_w=10, head_w=20, head_len=10, fill="#FAD8E1", stroke=P["rose_deep"])}

  <g id="card-manifolds">
    {stage_banner_box(740, 10, 328, 188, "3. Priors &amp; Energy Landscape Refinement", header_fill=P["loss_f"], title_color=P["loss_deep"], border=P["loss_deep"])}

    {gaussian_bell_curve(756, 62, w=86, h=62, label="p(z | τ)")}
    <path d="M 846,98 L 872,98" fill="none" stroke="{ink}" stroke-width="1.45" marker-end="url(#arr)"/>

    {energy_landscape(878, 56, w=172, h=82, n_steps=4)}
    <text x="964" y="156" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.2" font-style="italic" font-weight="700" fill="{P['loss_deep']}">z<tspan dy="-4.0" font-size="8.6" font-style="normal">(k+1)</tspan><tspan dy="4.0"> = z</tspan><tspan dy="-4.0" font-size="8.6" font-style="normal">(k)</tspan><tspan dy="4.0"> − α ∇Φ(z</tspan><tspan dy="-4.0" font-size="8.6" font-style="normal">(k)</tspan><tspan dy="4.0">)</tspan></text>
    <text x="904" y="182" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.8" font-weight="600" fill="{sub}">Pure-vector topographic contours · Zero &lt;filter&gt; blur</text>
  </g>

  <!-- BOTTOM ROW (y=210..402, compact 192px height, showcasing highlight_frame) -->
  <g id="card-matrices">
    {stage_banner_box(12, 210, 644, 192, "4. Inline Visual Equations, Matrix Heatmaps &amp; Tier-1 Highlight Frame", header_fill=P["amber_f"], title_color=P["amber_deep"], border=P["amber_deep"])}

    {matrix_heatmap(34, 254, size=68, n=6, kind="full", palette="coolwarm", label='P<tspan dy="2" font-size="9.0" font-style="normal">s</tspan><tspan dy="-2" font-style="normal"> (Full)</tspan>')}
    <text x="122" y="295" text-anchor="middle" font-family="Times New Roman, serif" font-size="22" font-weight="700" fill="{ink}">+</text>

    {matrix_heatmap(142, 254, size=68, n=6, kind="lower_tri", palette="blues", label='L<tspan dy="2" font-size="9.0" font-style="normal">0</tspan><tspan dy="-2" font-style="normal"> (Cholesky)</tspan>')}
    <text x="230" y="295" text-anchor="middle" font-family="Times New Roman, serif" font-size="22" font-weight="700" fill="{ink}">+</text>

    {matrix_heatmap(250, 254, size=68, n=6, kind="diag", palette="coolwarm", label='(1−α)I <tspan font-style="normal">(Diag)</tspan>')}
    <text x="338" y="295" text-anchor="middle" font-family="Times New Roman, serif" font-size="22" font-weight="700" fill="{ink}">=</text>

    {matrix_heatmap(358, 254, size=68, n=6, kind="block_diag", palette="coolwarm", label='Z<tspan dy="-3.6" font-size="9.0" font-style="normal">*</tspan><tspan dy="3.6" font-style="normal"> (Block)</tspan>')}

    <!-- Live showcase of Tier-1 highlight_frame(...) -->
    {highlight_frame(448, 254, 192, 92, accent=P["loss_deep"], fill=P["loss_f"], rx=4.5, tag="Core")}
    <text x="544" y="284" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.6" font-weight="700" fill="{P['loss_deep']}">Visual Equation</text>
    <text x="544" y="308" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.8" font-style="italic" font-weight="700" fill="{ink}">Z<tspan dy="-3.6" font-size="8.6" font-style="normal">*</tspan><tspan dy="3.6"> = P</tspan><tspan dy="2" font-size="8.6" font-style="normal">s</tspan><tspan dy="-2"> + α L</tspan><tspan dy="2" font-size="8.6" font-style="normal">0</tspan><tspan dy="-2"> + (1−α)I</tspan></text>
    <text x="544" y="330" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.4" fill="{sub}">highlight_frame(tag=&quot;Core&quot;)</text>

    <text x="334" y="385" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="11.0" font-weight="600" fill="{sub}">Embed mini full / lower-triangular / diagonal / block-diagonal heatmaps directly inside equations</text>
  </g>

  <g id="card-controls">
    {stage_banner_box(668, 210, 400, 192, "5. Slider Gates, Token Strips &amp; Arrow Tiers", header_fill=P["teal_f"], title_color=P["teal_deep"], border=P["teal_deep"])}

    <text x="868" y="254" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.0" font-weight="700" fill="{ink}">Continuous Reliability Gate</text>
    {slider_gate(794, 264, w=148, h=15, pos=0.62, left_label="Reliable", right_label="Fallback", bottom_label="α ∈ [0, 1]")}

    <line x1="684" y1="302" x2="1052" y2="302" stroke="#CBD5E1" stroke-width="0.85" stroke-dasharray="3,2"/>

    <text x="772" y="324" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="11.6" font-weight="700" fill="{sub}">Patch + Special Token Strip</text>
    {token_strip(698, 336, n=7, cell=14.5, gap=3.5, highlight_idx=3, ellipsis_after=2)}

    <text x="960" y="324" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="11.6" font-weight="700" fill="{sub}">Macro vs. Micro Arrows</text>
    {block_arrow(906, 344, 956, 344, shaft_w=9.5, head_w=18, head_len=9.5, fill="#CBD5E1", stroke="#475569")}
    <text x="1002" y="348" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.6" font-weight="700" fill="{sub}">Macro Stage</text>

    <path d="M 906,368 L 952,368" fill="none" stroke="{ink}" stroke-width="1.4" marker-end="url(#arr)"/>
    <text x="1002" y="372" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.6" font-weight="700" fill="{sub}">Micro Wire</text>

    <text x="868" y="391" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.8" font-weight="600" fill="{P['teal_deep']}">Compact 1080×412 layout · Style 2 banners · Zero shadows</text>
  </g>
</svg>
'''


def main() -> None:
    out_svg = Path(__file__).resolve().parent / "primitives_gallery.svg"
    out_svg.write_text(build_gallery_svg(), encoding="utf-8")
    print(f"Wrote compact primitives gallery SVG (1080x412) -> {out_svg}")


if __name__ == "__main__":
    main()
