#!/usr/bin/env python3
"""Generate Example 1: Multimodal Depth Compression (Layout A — Macro Spine + Micro Zoom-In).

Demonstrates the morphology-first Macro-Micro paradigm in `topconf-paper-figure`:
  - Single unmistakable left-to-right visual spine in Panel (a):
      Real VQA Scene Photo -> 3D Stacked Depth Slabs (Deep 32L vs. Compact 8L + crossed-out −24L ghost)
      -> Direct ⊖ Operator Junctions -> Static Merged 8L Deployment
  - Macro-to-Micro Anatomy:
      Panel (b) unboxed vector geometry + token patch alignment + large borderless objective strip;
      Panel (c) Token JSD + Contrastive Target + concise symbolic 3-row Verify Gate.
  - Generous print-scale formulas & text (15.5–17.0 px core formulas -> ~7.5 pt printed at ICML textwidth).
  - 100% pure-vector SVG (zero <filter> tags) + 1 crisp embedded royalty-free VQA scene photo.
"""
from __future__ import annotations

import base64
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "references"))

from svg_primitives import (  # noqa: E402
    PALETTE as P,
    cycle_slab,
    icon_bolt,
    icon_cat,
    icon_check,
    icon_cross,
    icon_flame,
    icon_owl,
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


def build_demo_svg() -> str:
    ink = P["ink"]
    sub = "#2C3540"
    w0 = 'W<tspan dy="2.2" font-size="10.2" font-style="normal">0</tspan>'
    wp = 'W<tspan font-style="normal">′</tspan>'
    vqa_uri = _img_data_uri(Path(__file__).resolve().parent / "assets" / "vqa_scene.jpg")

    # Visual & text patch tokens beneath real VQA photo (centered at x=64)
    tok_vis = "".join(
        f'<rect x="{23.5+i*11.2:.1f}" y="209" width="9.2" height="9.2" rx="0.9" fill="url(#hatch-blue)" stroke="{ink}" stroke-width="0.7"/>'
        for i in range(4)
    )
    tok_txt = "".join(
        f'<rect x="{73.5+i*11.2:.1f}" y="209" width="9.2" height="9.2" rx="0.9" fill="url(#hatch-slate)" stroke="{ink}" stroke-width="0.7"/>'
        for i in range(3)
    )

    # Panel (b): Unboxed Geometric Vector Manifold directly on Panel (b) canvas
    z0x, z0y = 44.0, 440.0
    ox, oy = 114.0, 396.0
    tx, ty = ox + 114.0, oy - 96.0
    sx, sy = ox + 118.0, oy - 38.0
    ix, iy = ox + 100.0, oy + 22.0
    r_arc = 78.0
    ax1, ay1 = ox + r_arc * math.cos(math.radians(-12)), oy - r_arc * math.sin(math.radians(-12))
    ax2, ay2 = ox + r_arc * math.cos(math.radians(39)), oy - r_arc * math.sin(math.radians(39))

    # Panel (c): Token JSD w_tok bars matching real VQA photo ("Color of mug?" -> "red")
    jsd_vals = [
        ("The", 0.14, P["slate_f"]),
        ("mug", 0.78, P["amber_mid"]),
        ("is", 0.15, P["slate_f"]),
        ("...", 0.12, P["slate_f"]),
        ("red", 0.96, P["amber_deep"]),
    ]
    jsd_svg = [f'<line x1="566" y1="330" x2="770" y2="330" stroke="{ink}" stroke-width="0.95"/>']
    for i, (lbl, v, col) in enumerate(jsd_vals):
        bx = 576 + i * 38.5
        bh = v * 28.0
        jsd_svg.append(
            f'<rect x="{bx:.1f}" y="{330-bh:.1f}" width="22.0" height="{bh:.1f}" fill="{col}" stroke="{ink}" stroke-width="0.75"/>'
            f'<text x="{bx+11.0:.1f}" y="344.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.8" font-weight="600" fill="{ink}">{lbl}</text>'
        )

    def mini_dist(x0: float, y0: float, vals: list[float], fills: list[str], scale_h: float = 17.0) -> str:
        s = [f'<line x1="{x0-2:.1f}" y1="{y0:.1f}" x2="{x0+52:.1f}" y2="{y0:.1f}" stroke="{ink}" stroke-width="0.85"/>']
        for i, (v, fl) in enumerate(zip(vals, fills)):
            bh = v * scale_h
            s.append(f'<rect x="{x0+i*12.2:.1f}" y="{y0-bh:.1f}" width="9.0" height="{bh:.1f}" fill="{fl}" stroke="{ink}" stroke-width="0.7"/>')
        return "".join(s)

    pmi_real = mini_dist(578, 385, [0.42, 0.62, 0.26, 0.14], [P["slate_f"], P["blue_mid"], P["slate_f"], P["slate_f"]], 16.0)
    pmi_null = mini_dist(578, 409, [0.88, 0.18, 0.20, 0.12], [P["amber_mid"], P["amber_f"], P["amber_f"], P["amber_f"]], 16.0)
    pmi_out = mini_dist(696, 399, [0.16, 0.96, 0.12, 0.08], [P["slate_f"], P["blue_deep"], P["slate_f"], P["slate_f"]], 18.0)

    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="506" viewBox="0 0 1080 506">
  <defs>
    {standard_defs()}
    <clipPath id="clip-vqa-main"><rect x="31" y="120" width="66" height="66" rx="2"/></clipPath>
    <clipPath id="clip-vqa-deploy"><rect x="780" y="99" width="44" height="44" rx="2"/></clipPath>
  </defs>
  <rect width="1080" height="506" fill="#FFFFFF"/>

  <!-- PANEL (a): MACRO VISUAL SPINE — PHYSICAL DEPTH COMPRESSION + DEPLOYMENT -->
  <g id="layer-macro-frame">
    <rect x="762" y="10" width="306" height="218" fill="#F4FBF8"/>
    <rect x="12" y="10" width="1056" height="218" rx="3" fill="none" stroke="{ink}" stroke-width="1.05" stroke-dasharray="5,3"/>
    <line x1="762" y1="10" x2="762" y2="228" stroke="{ink}" stroke-width="1.25" stroke-dasharray="6,3.5"/>

    <text x="24" y="30" font-family="Times New Roman, serif" font-size="16.2" font-weight="700" fill="{P['blue_deep']}">(a) Depth Compression (Shared Backbone <tspan font-style="italic">W<tspan dy="2.2" font-size="10.4" font-style="normal">0</tspan></tspan><tspan dy="-2.2">)</tspan></text>
    <text x="915" y="30" text-anchor="middle" font-family="Times New Roman, serif" font-size="16.2" font-weight="700" fill="{P['teal_deep']}">Zero-Overhead Deploy</text>
  </g>

  <!-- ZONE A1: PAIRED VISUAL INPUTS -->
  <g id="layer-inputs">
    <rect x="31" y="40" width="66" height="66" rx="2" fill="#E3E7EE" stroke="{ink}" stroke-width="1.0" stroke-dasharray="3.5,2"/>
    <text x="64" y="77.5" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="13.0" font-weight="700" fill="{sub}">Masked</text>
    <text x="105" y="62" font-family="Times New Roman, serif" font-size="14.4" font-style="italic" font-weight="700" fill="{P['amber_deep']}">x̃, q</text>

    <image href="{vqa_uri}" x="31" y="120" width="66" height="66" preserveAspectRatio="xMidYMid slice" clip-path="url(#clip-vqa-main)"/>
    <rect x="31" y="120" width="66" height="66" rx="2" fill="none" stroke="{ink}" stroke-width="1.1"/>
    <text x="64" y="202" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.6" font-style="italic" fill="{ink}">“Color of mug?”</text>
    {tok_vis}
    <line x1="69.5" y1="208" x2="69.5" y2="219" stroke="{P['gray_line']}" stroke-width="0.85" stroke-dasharray="2,1.5"/>
    {tok_txt}
    <text x="105" y="145" font-family="Times New Roman, serif" font-size="14.4" font-style="italic" font-weight="700" fill="{ink}">x, q</text>

    <path d="M 97,70 L 164,70" fill="none" stroke="{P['amber_deep']}" stroke-width="1.25" stroke-dasharray="4,2.5" marker-end="url(#arr-amber)"/>
    <path d="M 97,153 L 138,153" fill="none" stroke="{ink}" stroke-width="1.3"/>
    <circle cx="138" cy="153" r="2.7" fill="{ink}"/>
    <path d="M 138,153 L 138,87 L 164,87" fill="none" stroke="{ink}" stroke-width="1.25" marker-end="url(#arr)"/>
    <path d="M 138,153 L 138,181 L 164,181" fill="none" stroke="{ink}" stroke-width="1.25" marker-end="url(#arr)"/>
  </g>

  <!-- ZONE A2: PHYSICAL 3D STACKED DEPTH SLABS (32L VS 8L + SKIPPED GHOST) -->
  <g id="layer-unrolled-core">
    {icon_owl(180, 44.0, scale=1.18)}
    <text x="197" y="48.5" font-family="Helvetica, Arial, sans-serif" font-size="13.0" font-weight="700" fill="{ink}">Deep Teacher</text>
    {icon_snowflake(296, 44.0, r=5.2)}
    <text x="308" y="48.5" font-family="Times New Roman, serif" font-size="14.2" font-style="italic" font-weight="700" fill="{P['blue_deep']}">L = 32</text>

    {cycle_slab(168, 57, 74, 49, P["blue_f"], "Block 1", w0)}
    <path d="M 248,81.5 L 280,81.5" fill="none" stroke="{ink}" stroke-width="1.25" marker-end="url(#arr-sm)"/>
    <text x="263" y="75" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.5" font-weight="700" fill="{sub}">···</text>

    {cycle_slab(284, 57, 74, 49, P["blue_f"], "Block 8", w0)}
    <path d="M 364,81.5 L 424,81.5" fill="none" stroke="{P['blue_deep']}" stroke-width="1.45" marker-end="url(#arr-navy)"/>

    {cycle_slab(428, 57, 94, 49, P["blue_mid"], "+24L Deep", w0, extra=True)}

    <!-- Early-Exit Tap at Layer 8 -> 3D Tensor Slices h_0 -->
    <circle cx="394" cy="81.5" r="3.0" fill="{P['blue_deep']}"/>
    <path d="M 394,81.5 L 394,126 L 542,126" fill="none" stroke="{P['blue_deep']}" stroke-width="1.25" marker-end="url(#arr-navy)"/>
    <text x="466" y="121" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.2" font-style="italic" font-weight="700" fill="{P['blue_deep']}">Shallow Ref (8L)</text>

    <!-- Aligned Column of 4 3D Output Tensor Stacks -->
    <path d="M 528,81.5 L 537,81.5 L 537,49 L 544,49" fill="none" stroke="{ink}" stroke-width="1.2" marker-end="url(#arr-sm)"/>
    {tensor_slices(548, 36, 60, 26, P["blue_f"],
                   f'<text x="578" y="54" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.4" font-weight="700" font-style="italic" fill="{ink}">h<tspan dy="2.2" font-size="9.8" font-style="normal">T</tspan></text>')}

    <path d="M 537,81.5 L 537,88 L 544,88" fill="none" stroke="{P['amber_deep']}" stroke-width="1.15" stroke-dasharray="3.5,2" marker-end="url(#arr-amber)"/>
    {tensor_slices(548, 75, 60, 26, P["amber_f"],
                   f'<text x="578" y="93" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.0" font-weight="700" font-style="italic" fill="{P["amber_deep"]}">p<tspan dy="2" font-size="9.2" font-style="normal">T</tspan><tspan dy="-2" font-style="normal">(x̃)</tspan></text>',
                   dash="3,2")}

    {tensor_slices(548, 113, 60, 26, "#EDF4FC",
                   f'<text x="578" y="131" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.4" font-weight="700" font-style="italic" fill="{P["blue_deep"]}">h<tspan dy="2.2" font-size="9.8" font-style="normal">0</tspan></text>')}

    <!-- Bottom Track: Compact Student (8L + shared LoRA θ) -->
    {icon_cat(180, 141.5, fill=P["rose_f"], scale=1.18)}
    <text x="197" y="146.0" font-family="Helvetica, Arial, sans-serif" font-size="13.0" font-weight="700" fill="{ink}">Compact Student</text>
    {icon_flame(316, 141.5)}
    <text x="327" y="146.0" font-family="Times New Roman, serif" font-size="14.2" font-style="italic" font-weight="700" fill="{P['rose_deep']}">L = 8 (LoRA θ)</text>

    {cycle_slab(168, 155, 74, 51, P["blue_f"], "Block 1", w0, with_lora=True)}
    <path d="M 248,180.5 L 280,180.5" fill="none" stroke="{ink}" stroke-width="1.25" marker-end="url(#arr-sm)"/>
    <text x="263" y="174" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.5" font-weight="700" fill="{sub}">···</text>

    {cycle_slab(284, 155, 74, 51, P["blue_f"], "Block 8", w0, with_lora=True)}

    {cycle_slab(428, 155, 94, 51, "#F8FAFC", "−24L Pruned", "skipped", ghost=True)}

    <path d="M 364,180.5 L 394,180.5 L 394,216 L 534,216 L 534,180.5 L 544,180.5" fill="none" stroke="{P['rose_deep']}" stroke-width="1.45" marker-end="url(#arr-rose)"/>

    {tensor_slices(548, 167, 60, 27, P["rose_f"],
                   f'<text x="578" y="185.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.4" font-weight="700" font-style="italic" fill="{ink}">h<tspan dy="2.2" font-size="9.8" font-style="normal">S</tspan></text>')}
  </g>

  <!-- ZONE A3: DIRECT OPERATOR JUNCTIONS (NO MIDDLEMAN SUMMARY BOXES!) -->
  <g id="layer-operators">
    <path d="M 614,49 L 660,49" fill="none" stroke="{P['blue_deep']}" stroke-width="1.25" marker-end="url(#arr-navy)"/>
    <path d="M 614,126 L 638,126 L 638,71 L 674,71 L 674,63" fill="none" stroke="{P['blue_deep']}" stroke-width="1.15" marker-end="url(#arr-sm)"/>
    <circle cx="638" cy="126" r="2.5" fill="{P['blue_deep']}"/>
    <path d="M 638,126 L 638,158 L 660,158" fill="none" stroke="{P['blue_deep']}" stroke-width="1.15" marker-end="url(#arr-sm)"/>
    {op_circle(674, 49, "−", r=11.0, fill=P["blue_f"])}
    <text x="698" y="42" font-family="Times New Roman, serif" font-size="15.2" font-weight="700" fill="{P['blue_deep']}">Δ<tspan dy="2.2" font-size="10.0">T</tspan></text>

    <path d="M 614,180.5 L 674,180.5 L 674,171" fill="none" stroke="{P['rose_deep']}" stroke-width="1.25" marker-end="url(#arr-rose)"/>
    {op_circle(674, 158, "−", r=11.0, fill=P["rose_f"])}
    <text x="698" y="151" font-family="Times New Roman, serif" font-size="15.2" font-weight="700" fill="{P['rose_deep']}">Δ<tspan dy="2.2" font-size="10.0">S</tspan></text>

    <path d="M 685,49 L 716,49 L 716,158 L 685,158" fill="none" stroke="{P['blue_deep']}" stroke-width="1.2"/>
    <circle cx="716" cy="103.5" r="2.7" fill="{P['blue_deep']}"/>
    <path d="M 716,103.5 L 716,238 L 269,238 L 269,245" fill="none" stroke="{P['blue_deep']}" stroke-width="1.3" stroke-dasharray="4,2.5" marker-end="url(#arr-navy)"/>

    <path d="M 614,88 L 742,88 L 742,245" fill="none" stroke="{P['amber_deep']}" stroke-width="1.3" stroke-dasharray="4,2.5" marker-end="url(#arr-amber)"/>
    <path d="M 614,180.5 L 742,180.5" fill="none" stroke="{P['rose_deep']}" stroke-width="1.1" stroke-dasharray="3.5,2"/>
    <circle cx="742" cy="180.5" r="2.5" fill="{P['amber_deep']}"/>
    <text x="741" y="81" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.2" font-style="italic" font-weight="700" fill="{P['amber_deep']}">p<tspan dy="1.8" font-size="9.0" font-style="normal">T</tspan><tspan dy="-1.8">, p</tspan><tspan dy="1.8" font-size="9.0" font-style="normal">S</tspan></text>

    <text x="642" y="218" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.8" font-weight="700" fill="{P['rose_deep']}">∇<tspan dy="2" font-size="9.2" font-style="italic">θ</tspan><tspan dy="-2">(ℒ</tspan><tspan dy="2" font-size="9.2">feat</tspan><tspan dy="-2">+ℒ</tspan><tspan dy="2" font-size="9.2">kd</tspan><tspan dy="-2">) → </tspan><tspan font-style="italic">θ</tspan></text>
  </g>

  <!-- ZONE A4: ZERO-OVERHEAD DEPLOYMENT -->
  <g id="layer-deploy">
    <rect x="812" y="46" width="40" height="26" rx="2" fill="{P['blue_f']}" stroke="{ink}" stroke-width="0.95"/>
    <text x="832" y="64" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.0" font-weight="700" font-style="italic" fill="{ink}">W<tspan dy="2.2" font-size="9.8" font-style="normal">0</tspan></text>
    <text x="863" y="64.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="16.0" font-weight="700" fill="{ink}">+</text>
    <rect x="874" y="46" width="32" height="26" rx="2" fill="{P['rose_f']}" stroke="{P['rose_deep']}" stroke-width="0.95"/>
    <text x="890" y="64" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.4" font-weight="700" font-style="italic" fill="{P['rose_deep']}">θ</text>
    <path d="M 910,59 L 972,59" fill="none" stroke="{P['teal_deep']}" stroke-width="1.35" marker-end="url(#arr-sm)"/>
    <text x="940" y="52.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.2" font-style="italic" font-weight="700" fill="{P['teal_deep']}">merge</text>
    <rect x="976" y="46" width="44" height="26" rx="2" fill="{P['teal_f']}" stroke="{P['teal_deep']}" stroke-width="1.05"/>
    <text x="998" y="64" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.4" font-weight="700" font-style="italic" fill="{P['teal_deep']}">W′</text>

    <line x1="778" y1="84" x2="1054" y2="84" stroke="#BFE2D9" stroke-width="0.9" stroke-dasharray="3,2"/>

    <image href="{vqa_uri}" x="780" y="99" width="44" height="44" preserveAspectRatio="xMidYMid slice" clip-path="url(#clip-vqa-deploy)"/>
    <rect x="780" y="99" width="44" height="44" rx="2" fill="none" stroke="{ink}" stroke-width="1.0"/>
    <text x="802" y="158" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.6" font-style="italic" font-weight="700" fill="{ink}">x, q</text>

    <path d="M 824,121 L 842,121" fill="none" stroke="{ink}" stroke-width="1.25" marker-end="url(#arr-sm)"/>

    {cycle_slab(846, 97, 56, 49, P["teal_f"], "Block 1", wp, stroke=P["teal_deep"])}
    <path d="M 908,121 L 922,121" fill="none" stroke="{P['teal_deep']}" stroke-width="1.25" marker-end="url(#arr-sm)"/>
    {cycle_slab(925, 97, 56, 49, P["teal_f"], "Block 8", wp, stroke=P["teal_deep"])}

    <path d="M 987,121 L 1001,121" fill="none" stroke="{ink}" stroke-width="1.25" marker-end="url(#arr-sm)"/>

    <rect x="1005" y="104" width="54" height="35" rx="2.5" fill="{P['teal_f']}" stroke="{P['teal_deep']}" stroke-width="1.15"/>
    <text x="1032" y="127" text-anchor="middle" font-family="Times New Roman, serif" font-size="16.4" font-weight="700" fill="{ink}">“red”</text>

    <line x1="778" y1="172" x2="1054" y2="172" stroke="#BFE2D9" stroke-width="0.9" stroke-dasharray="3,2"/>
    <g transform="translate(838,194) scale(1.32) translate(-838,-194)">{icon_bolt(838, 194)}</g>
    <text x="928" y="198.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="16.8" font-weight="700" fill="{P['teal_deep']}">3.4× Faster Serving</text>
    <text x="916" y="218" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="12.0" font-weight="600" fill="{sub}">No mask pass  ·  No router  ·  Static 8L</text>
  </g>

  <!-- PANEL (b): MICRO ANATOMY — REPRESENTATION DELTA ALIGNMENT -->
  <g id="layer-panel-b">
    <rect x="12" y="248" width="514" height="224" rx="3" fill="#FAFCFF" stroke="{P['blue_deep']}" stroke-width="1.05"/>
    <text x="24" y="270" font-family="Times New Roman, serif" font-size="16.2" font-weight="700" fill="{P['blue_deep']}">(b) Representation Delta Alignment</text>
    <line x1="22" y1="278" x2="516" y2="278" stroke="#CBD5E1" stroke-width="0.75"/>

    <line x1="30" y1="{oy:.1f}" x2="264" y2="{oy:.1f}" stroke="#D8E3F0" stroke-width="0.95"/>
    <line x1="{ox:.1f}" y1="288" x2="{ox:.1f}" y2="458" stroke="#D8E3F0" stroke-width="0.95"/>

    <circle cx="{z0x:.1f}" cy="{z0y:.1f}" r="2.8" fill="{sub}"/>
    <text x="{z0x-12:.1f}" y="{z0y+13:.1f}" font-family="Times New Roman, serif" font-size="13.2" font-weight="700" fill="{sub}">0</text>
    <line x1="{z0x:.1f}" y1="{z0y:.1f}" x2="{ox-4:.1f}" y2="{oy+2:.1f}" stroke="{sub}" stroke-width="1.45" stroke-dasharray="3,2" marker-end="url(#arr-sm)"/>
    <text x="64" y="446" font-family="Times New Roman, serif" font-size="15.4" font-weight="700" font-style="italic" fill="{ink}">h<tspan dy="2.2" font-size="10.2" font-style="normal">0</tspan></text>

    <polygon points="{ox:.1f},{oy:.1f} {tx:.1f},{ty:.1f} {sx:.1f},{sy:.1f}" fill="{P['blue_f']}" fill-opacity="0.65"/>
    <line x1="{ox:.1f}" y1="{oy:.1f}" x2="{ix:.1f}" y2="{iy:.1f}" stroke="{P['gray_line']}" stroke-width="1.6" stroke-dasharray="3.5,2" marker-end="url(#arr-muted)"/>
    <line x1="{ox:.1f}" y1="{oy:.1f}" x2="{tx:.1f}" y2="{ty:.1f}" stroke="{P['blue_deep']}" stroke-width="2.9" marker-end="url(#arr-navy)"/>
    <line x1="{ox:.1f}" y1="{oy:.1f}" x2="{sx:.1f}" y2="{sy:.1f}" stroke="{P['rose_deep']}" stroke-width="2.9" marker-end="url(#arr-rose)"/>
    <path d="M {ax1:.1f},{ay1:.1f} A {r_arc},{r_arc} 0 0,0 {ax2:.1f},{ay2:.1f}" fill="none" stroke="{P['amber_deep']}" stroke-width="2.2" marker-end="url(#arr-amber)"/>
    <circle cx="{ox:.1f}" cy="{oy:.1f}" r="4.5" fill="{ink}"/>

    <text x="{tx+5:.1f}" y="{ty+5:.1f}" font-family="Times New Roman, serif" font-size="17.2" font-weight="700" fill="{P['blue_deep']}">Δ<tspan dy="2.4" font-size="11.2">T</tspan></text>
    <text x="{sx+5:.1f}" y="{sy+5:.1f}" font-family="Times New Roman, serif" font-size="17.2" font-weight="700" fill="{P['rose_deep']}">Δ<tspan dy="2.4" font-size="11.2">S</tspan></text>
    <text x="{ix+5:.1f}" y="{iy+5:.1f}" font-family="Times New Roman, serif" font-size="14.0" fill="{sub}">Δ<tspan dy="2.0" font-size="9.6">S</tspan><tspan dy="-6.2" font-size="9.4">init</tspan></text>
    <text x="204" y="388" font-family="Times New Roman, serif" font-size="16.4" font-weight="700" fill="{P['amber_deep']}">𝒟<tspan dy="2.2" font-size="10.8">feat</tspan></text>

    <line x1="276" y1="288" x2="276" y2="460" stroke="#D8E3F0" stroke-width="0.85" stroke-dasharray="3,2"/>

    <text x="292" y="303" font-family="Helvetica, Arial, sans-serif" font-size="12.8" font-weight="700" fill="{P['blue_deep']}">Token Patch Align</text>
    <rect x="294" y="313" width="17" height="17" fill="url(#hatch-blue)" stroke="{ink}" stroke-width="0.85"/>
    <rect x="319" y="313" width="17" height="17" fill="url(#hatch-blue)" stroke="{ink}" stroke-width="0.85"/>
    <rect x="344" y="313" width="17" height="17" fill="url(#hatch-blue)" stroke="{ink}" stroke-width="0.85"/>
    <rect x="369" y="313" width="17" height="17" fill="url(#hatch-blue)" stroke="{ink}" stroke-width="0.85"/>
    <line x1="302.5" y1="331" x2="302.5" y2="344" stroke="{ink}" stroke-width="0.95" stroke-dasharray="2,1.5"/>
    <line x1="327.5" y1="331" x2="327.5" y2="344" stroke="{ink}" stroke-width="0.95" stroke-dasharray="2,1.5"/>
    <line x1="352.5" y1="331" x2="352.5" y2="344" stroke="{ink}" stroke-width="0.95" stroke-dasharray="2,1.5"/>
    <line x1="377.5" y1="331" x2="377.5" y2="344" stroke="{ink}" stroke-width="0.95" stroke-dasharray="2,1.5"/>
    <rect x="294" y="346" width="17" height="17" fill="url(#hatch-rose)" stroke="{ink}" stroke-width="0.85"/>
    <rect x="319" y="346" width="17" height="17" fill="url(#hatch-rose)" stroke="{ink}" stroke-width="0.85"/>
    <rect x="344" y="346" width="17" height="17" fill="url(#hatch-rose)" stroke="{ink}" stroke-width="0.85"/>
    <rect x="369" y="346" width="17" height="17" fill="url(#hatch-rose)" stroke="{ink}" stroke-width="0.85"/>
    <text x="452" y="345" text-anchor="middle" font-family="Times New Roman, serif" font-size="18.2" font-weight="700" fill="{ink}">ℒ<tspan dy="2.4" font-size="11.8">tok</tspan></text>

    <line x1="290" y1="375" x2="514" y2="375" stroke="#CBD5E1" stroke-width="0.85" stroke-dasharray="3,2"/>

    <text x="402" y="403" text-anchor="middle" font-family="Times New Roman, serif" font-size="16.2" fill="{ink}">
      <tspan font-weight="700" fill="{P['blue_deep']}">Δ<tspan dy="2.2" font-size="10.6">T</tspan></tspan><tspan dy="-2.2"> = </tspan><tspan font-style="italic">h<tspan dy="2.2" font-size="10.4" font-style="normal">T</tspan></tspan><tspan dy="-2.2"> − </tspan><tspan font-style="italic">h<tspan dy="2.2" font-size="10.4" font-style="normal">0</tspan></tspan>
      <tspan dy="-2.2">,   </tspan>
      <tspan font-weight="700" fill="{P['rose_deep']}">Δ<tspan dy="2.2" font-size="10.6">S</tspan></tspan><tspan dy="-2.2"> = </tspan><tspan font-style="italic">h<tspan dy="2.2" font-size="10.4" font-style="normal">S</tspan></tspan><tspan dy="-2.2"> − </tspan><tspan font-style="italic">h<tspan dy="2.2" font-size="10.4" font-style="normal">0</tspan></tspan>
    </text>

    <rect x="288" y="424" width="228" height="37" rx="2.5" fill="{P['loss_f']}"/>
    <text x="402" y="448.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="16.8" font-weight="700" fill="{ink}">
      ℒ<tspan dy="2.4" font-size="11.2">feat</tspan><tspan dy="-2.4"> = </tspan><tspan font-style="italic" fill="{P['blue_deep']}">ρ<tspan dy="2.4" font-size="10.8" font-style="normal">i</tspan></tspan><tspan dy="-2.4" font-weight="400"> 𝒟</tspan><tspan dy="2.4" font-size="10.8" font-weight="400">feat</tspan><tspan dy="-2.4" font-weight="400">(Δ</tspan><tspan dy="2.4" font-size="10.4" font-weight="400">S</tspan><tspan dy="-2.4" font-weight="400">, Δ</tspan><tspan dy="2.4" font-size="10.4" font-weight="400">T</tspan><tspan dy="-2.4" font-weight="400">) + ℒ</tspan><tspan dy="2.4" font-size="10.8" font-weight="400">tok</tspan>
    </text>
  </g>

  <!-- HORIZONTAL RELIABILITY BRIDGE rho_i FROM (c) -> (b) -->
  <path d="M 548,442.5 L 516,442.5" fill="none" stroke="{P['blue_deep']}" stroke-width="1.4" stroke-dasharray="3.5,2" marker-end="url(#arr-navy)"/>
  <rect x="526" y="418" width="22" height="18" fill="#FFFFFF"/>
  <text x="537" y="433" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.8" font-weight="700" font-style="italic" fill="{P['blue_deep']}">ρ<tspan dy="2.2" font-size="10.4" font-style="normal">i</tspan></text>

  <!-- PANEL (c): MICRO ANATOMY — VERIFIED CONTRASTIVE DISTILLATION -->
  <g id="layer-panel-c">
    <rect x="548" y="248" width="520" height="224" rx="3" fill="#FFFDF9" stroke="{P['amber_deep']}" stroke-width="1.05"/>
    <text x="560" y="270" font-family="Times New Roman, serif" font-size="16.2" font-weight="700" fill="{P['amber_deep']}">(c) Verified Contrastive Distillation</text>
    <line x1="558" y1="278" x2="1058" y2="278" stroke="#E5D5BE" stroke-width="0.75"/>

    <text x="668" y="294" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.0" font-weight="700" fill="{ink}">Token JSD <tspan font-style="italic">w<tspan dy="2.0" font-size="10.0" font-style="normal">tok</tspan></tspan></text>
    {"".join(jsd_svg)}

    <line x1="564" y1="351" x2="774" y2="351" stroke="#E5D5BE" stroke-width="0.75" stroke-dasharray="3,2"/>

    <text x="668" y="366" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.0" font-weight="700" fill="{ink}">Contrastive <tspan font-style="italic">p̃</tspan><tspan dy="2.0" font-size="10.0">T</tspan></text>
    {pmi_real}
    {pmi_null}
    <path d="M 638,378 L 647,378 L 647,401 L 638,401" fill="none" stroke="{ink}" stroke-width="1.0"/>
    <path d="M 647,389.5 L 685,389.5" fill="none" stroke="{ink}" stroke-width="1.25" marker-end="url(#arr-sm)"/>
    {pmi_out}
    <text x="721" y="413.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.2" font-style="italic" font-weight="700" fill="{P['blue_deep']}">p̃<tspan dy="1.8" font-size="9.4" font-style="normal">T</tspan></text>

    <line x1="788" y1="286" x2="788" y2="416" stroke="#E5D5BE" stroke-width="0.85" stroke-dasharray="3,2"/>

    <text x="928" y="297" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.8" font-weight="700" fill="{ink}">
      <tspan font-style="italic">y<tspan dy="-4.0" font-size="10.0" font-style="normal">*</tspan></tspan><tspan dy="4.0"> = “red”</tspan>
      <tspan font-weight="600" font-style="italic" fill="{sub}">  (verify only)</tspan>
    </text>
    <path d="M 928,302 L 928,312" fill="none" stroke="{ink}" stroke-width="1.1" stroke-dasharray="2.5,2" marker-end="url(#arr-sm)"/>

    <g transform="translate(820,325.5) scale(1.25) translate(-820,-325.5)">{icon_shield_check(820, 325.5)}</g>
    <text x="838" y="330.5" font-family="Times New Roman, serif" font-size="15.2" font-weight="700" fill="{ink}">Verify Gate (<tspan font-style="italic">w<tspan dy="2.0" font-size="9.8" font-style="normal">gate</tspan></tspan><tspan dy="-2.0">, </tspan><tspan font-style="italic" fill="{P['blue_deep']}">ρ<tspan dy="2.0" font-size="9.8" font-style="normal">i</tspan></tspan><tspan dy="-2.0">)</tspan></text>

    <rect x="804" y="338" width="248" height="22" rx="2" fill="#E6F6EF" stroke="#4CA68A" stroke-width="0.85"/>
    <text x="832" y="354" font-family="Times New Roman, serif" font-size="14.2" font-style="italic" font-weight="700" fill="{ink}">S</text>
    {icon_cross(851, 349, r=4.8)}
    <text x="871" y="353.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.2" fill="{sub}">→</text>
    <text x="888" y="354" font-family="Times New Roman, serif" font-size="14.2" font-style="italic" font-weight="700" fill="{ink}">T</text>
    {icon_check(909, 349, r=4.8)}
    <text x="1002" y="354" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="13.2" font-weight="700" fill="{P['teal_deep']}">↑↑ Boost</text>

    <rect x="804" y="365" width="248" height="22" rx="2" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="0.8"/>
    <text x="832" y="381" font-family="Times New Roman, serif" font-size="14.2" font-style="italic" font-weight="700" fill="{ink}">S</text>
    {icon_check(851, 376, r=4.8)}
    <text x="871" y="380.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.2" fill="{sub}">→</text>
    <text x="888" y="381" font-family="Times New Roman, serif" font-size="14.2" font-style="italic" font-weight="700" fill="{ink}">T</text>
    {icon_check(909, 376, r=4.8)}
    <text x="1002" y="381" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="13.2" font-weight="700" fill="{ink}">1× Keep</text>

    <rect x="804" y="392" width="248" height="22" rx="2" fill="#FDF0F2" stroke="#E0A1AE" stroke-width="0.8"/>
    <text x="857" y="408" font-family="Times New Roman, serif" font-size="14.2" font-style="italic" font-weight="700" fill="{ink}">T</text>
    {icon_cross(879, 403, r=4.8)}
    <text x="1002" y="408" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="13.2" font-weight="700" fill="{P['rose_deep']}">0× Block</text>

    <rect x="558" y="424" width="498" height="37" rx="2.5" fill="{P['loss_f']}"/>
    <text x="807" y="448.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="16.4" font-weight="700" fill="{ink}">
      ℒ<tspan dy="2.2" font-size="10.8">kd</tspan><tspan dy="-2.2"> = </tspan><tspan font-weight="400">ℒ</tspan><tspan dy="2.2" font-size="10.4" font-weight="400">CE</tspan><tspan dy="-2.2" font-weight="400">(<tspan font-style="italic">p</tspan></tspan><tspan dy="2.2" font-size="10.2" font-style="italic" font-weight="400">S</tspan><tspan dy="-2.2" font-weight="400">, <tspan font-style="italic">y</tspan></tspan><tspan dy="-4.4" font-size="10.0" font-weight="400">*</tspan><tspan dy="4.4" font-weight="400">) + ∑</tspan><tspan dy="2.2" font-size="10.2" font-style="italic" font-weight="400">t</tspan><tspan dy="-2.2"> </tspan>
      <tspan font-style="italic">w<tspan dy="2.2" font-size="10.0" font-style="normal">gate</tspan></tspan><tspan dy="-2.2"> </tspan><tspan font-style="italic">w<tspan dy="2.2" font-size="10.0" font-style="normal">tok</tspan></tspan><tspan dy="-2.2" font-weight="400"> 𝒟</tspan><tspan dy="2.2" font-size="10.4" font-weight="400">KL</tspan><tspan dy="-2.2" font-weight="400">(<tspan font-style="italic">p̃</tspan></tspan><tspan dy="2.2" font-size="10.2" font-weight="400">T</tspan><tspan dy="-2.2" font-weight="400"> ‖ <tspan font-style="italic">p</tspan></tspan><tspan dy="2.2" font-size="10.2" font-style="italic" font-weight="400">S</tspan><tspan dy="-2.2" font-weight="400">)</tspan>
    </text>
  </g>

  <!-- CENTERED SINGLE-ROW SEMANTIC LEGEND -->
  <g id="layer-legend" transform="translate(31, 0)">
    {icon_snowflake(18, 490.5, r=4.6)}
    <rect x="28" y="484.5" width="12.5" height="11.5" rx="1" fill="{P['blue_f']}" stroke="{ink}" stroke-width="0.85"/>
    <text x="45.5" y="495" font-family="Times New Roman, serif" font-size="14.2" fill="{ink}">Frozen (<tspan font-style="italic">W<tspan dy="2" font-size="9.2" font-style="normal">0</tspan></tspan><tspan dy="-2">)</tspan></text>

    {icon_flame(142, 490.5)}
    <rect x="152" y="484.5" width="12.5" height="11.5" rx="1" fill="{P['rose_f']}" stroke="{P['rose_deep']}" stroke-width="0.85"/>
    <text x="169.5" y="495" font-family="Times New Roman, serif" font-size="14.2" fill="{ink}">LoRA (<tspan font-style="italic">θ</tspan>)</text>

    <rect x="252" y="484.5" width="12.5" height="11.5" rx="1" fill="{P['amber_f']}" stroke="{P['amber_deep']}" stroke-width="0.85" stroke-dasharray="2.5,1.5"/>
    <text x="269.5" y="495" font-family="Times New Roman, serif" font-size="14.2" fill="{ink}">Contrast (<tspan font-style="italic">x̃</tspan>)</text>

    <rect x="378" y="484.5" width="12.5" height="11.5" rx="1" fill="{P['loss_f']}" stroke="{P['loss_deep']}" stroke-width="0.85"/>
    <text x="395.5" y="495" font-family="Times New Roman, serif" font-size="14.2" fill="{ink}">Objectives (ℒ<tspan dy="2" font-size="9.2">feat</tspan><tspan dy="-2">, ℒ</tspan><tspan dy="2" font-size="9.2">kd</tspan><tspan dy="-2">)</tspan></text>

    <rect x="572" y="484.5" width="12.5" height="11.5" rx="1" fill="{P['teal_f']}" stroke="{P['teal_deep']}" stroke-width="0.85"/>
    <text x="589.5" y="495" font-family="Times New Roman, serif" font-size="14.2" fill="{ink}">Merged (<tspan font-style="italic">W′</tspan>)</text>

    <rect x="698" y="484.5" width="11.5" height="11.5" rx="1" fill="url(#hatch-blue)" stroke="{ink}" stroke-width="0.8"/>
    <rect x="713" y="484.5" width="11.5" height="11.5" rx="1" fill="url(#hatch-slate)" stroke="{ink}" stroke-width="0.8"/>
    <text x="730.5" y="495" font-family="Times New Roman, serif" font-size="14.2" fill="{ink}">Tokens</text>

    <line x1="798" y1="490.5" x2="826" y2="490.5" stroke="{ink}" stroke-width="1.15" stroke-dasharray="4,2.5" marker-end="url(#arr-sm)"/>
    <text x="833" y="495" font-family="Times New Roman, serif" font-size="14.2" fill="{ink}">Counterfactual / Verify / Zoom</text>
  </g>
</svg>
'''


def main() -> None:
    out_svg = Path(__file__).resolve().parent / "demo_pipeline.svg"
    out_svg.write_text(build_demo_svg(), encoding="utf-8")
    print(f"Wrote demo SVG -> {out_svg}")


if __name__ == "__main__":
    main()
