#!/usr/bin/env python3
"""Generate a generic, pure-vector showcase architecture diagram for topconf-paper-figure.

Demonstrates every visual convention in `references/style_guide.md` and imports
reusable vector primitives from `references/svg_primitives.py`.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "references"))

from svg_primitives import (  # noqa: E402
    PALETTE as P,
    icon_bolt,
    icon_check,
    icon_cross,
    icon_flame,
    icon_shield_check,
    icon_snowflake,
    icon_student,
    icon_teacher,
    op_circle,
    standard_defs,
    tensor_slices,
)


def backbone_block(
    x: float,
    y: float,
    cw: float,
    title: str,
    depth_txt: str,
    role: str,
    with_lora: bool = False,
    merged: bool = False,
) -> str:
    ink = P["ink"]
    out = [
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{cw:.1f}" height="104" rx="3.5" '
        f'fill="#FAFBFC" stroke="{ink}" stroke-width="0.95" stroke-dasharray="5,2.5,1.5,2.5"/>'
    ]
    tx = x + 8
    if role == "teacher":
        out.append(icon_teacher(x + 14.5, y + 13.0))
        tx = x + 25.0
        out.append(icon_snowflake(x + cw - 54.0, y + 13.2, r=4.6))
    elif role == "student":
        out.append(icon_student(x + 14.5, y + 13.0))
        tx = x + 25.0

    out.append(
        f'<text x="{tx:.1f}" y="{y+17.0:.1f}" font-family="Helvetica, Arial, sans-serif" '
        f'font-size="11.8" font-weight="700" fill="{ink}">{title}</text>'
        f'<text x="{x+cw-8:.1f}" y="{y+17.0:.1f}" text-anchor="end" '
        f'font-family="Times New Roman, serif" font-size="13.2" font-weight="700" font-style="italic" fill="{ink}">{depth_txt}</text>'
    )

    bx, by, bw, bh = x + 13, y + 27, 86, 54
    bfill = P["teal_f"] if merged else P["blue_f"]
    bmid = P["teal_mid"] if merged else P["blue_mid"]
    w_sym = (
        'W<tspan font-style="normal">′</tspan>'
        if merged
        else ('W<tspan dy="2" font-size="9.5" font-style="normal">T</tspan>' if role == "teacher"
              else 'W<tspan dy="2" font-size="9.5" font-style="normal">0</tspan>')
    )
    out.append(
        f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bw}" height="{bh}" rx="2.2" fill="{bfill}" stroke="{ink}" stroke-width="1.05"/>'
        f'<rect x="{bx+5:.1f}" y="{by+5:.1f}" width="{bw-10}" height="14.5" rx="1" fill="#FFFFFF" stroke="{ink}" stroke-width="0.65"/>'
        f'<text x="{bx+bw/2:.1f}" y="{by+15.3:.1f}" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="9.8" font-weight="600" fill="{ink}">Attention</text>'
        f'<rect x="{bx+5:.1f}" y="{by+22.5:.1f}" width="{bw-10}" height="13.5" rx="1" fill="{bmid}" stroke="{ink}" stroke-width="0.65"/>'
        f'<text x="{bx+bw/2:.1f}" y="{by+32.3:.1f}" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="9.8" font-weight="600" fill="{ink}">FFN</text>'
        f'<text x="{bx+bw/2:.1f}" y="{by+49.5:.1f}" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.2" font-weight="700" font-style="italic" fill="{ink}">{w_sym}</text>'
    )

    if role == "teacher":
        ox = bx + bw + 14
        out.append(
            f'<rect x="{ox:.1f}" y="{by+7:.1f}" width="64" height="40" rx="2" '
            f'fill="#EAF2FC" stroke="{P["blue_deep"]}" stroke-width="0.9"/>'
            f'<text x="{ox+32:.1f}" y="{by+24:.1f}" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.0" font-weight="700" fill="{P["blue_deep"]}">32 Layers</text>'
            f'<text x="{ox+32:.1f}" y="{by+38:.1f}" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="9.2" fill="{P["blue_deep"]}">frozen</text>'
        )
    elif with_lora:
        ax = bx + bw + 10
        out.append(
            f'<polygon points="{ax:.1f},{by+2:.1f} {ax+40:.1f},{by+2:.1f} {ax+29:.1f},{by+20:.1f} {ax+11:.1f},{by+20:.1f}" '
            f'fill="{P["rose_f"]}" stroke="{ink}" stroke-width="0.95"/>'
            f'<polygon points="{ax+11:.1f},{by+32:.1f} {ax+29:.1f},{by+32:.1f} {ax+40:.1f},{by+50:.1f} {ax:.1f},{by+50:.1f}" '
            f'fill="{P["rose_mid"]}" stroke="{ink}" stroke-width="0.95"/>'
            f'<text x="{ax+20:.1f}" y="{by+14.5:.1f}" text-anchor="middle" font-family="Times New Roman, serif" font-size="11.5" font-weight="700" font-style="italic" fill="{ink}">B</text>'
            f'<text x="{ax+20:.1f}" y="{by+45.5:.1f}" text-anchor="middle" font-family="Times New Roman, serif" font-size="11.5" font-weight="700" font-style="italic" fill="{ink}">A</text>'
            f'<text x="{ax+16:.1f}" y="{by+66.5:.1f}" text-anchor="middle" font-family="Times New Roman, serif" font-size="11.8" font-weight="700" fill="{P["rose_deep"]}">LoRA <tspan font-style="italic">θ</tspan></text>'
            f'{icon_flame(ax+44.0, by+62.5)}'
        )
        px, py = ax + 55, by + 26
        out.append(
            f'<line x1="{bx+bw:.1f}" y1="{py:.1f}" x2="{px-9:.1f}" y2="{py:.1f}" stroke="{ink}" stroke-width="0.95"/>'
            f'<path d="M {ax+35:.1f},{by+11:.1f} L {px:.1f},{by+11:.1f} L {px:.1f},{py-9:.1f}" fill="none" stroke="{ink}" stroke-width="0.9"/>'
            f'<path d="M {ax+35:.1f},{by+41:.1f} L {px:.1f},{by+41:.1f} L {px:.1f},{py+9:.1f}" fill="none" stroke="{ink}" stroke-width="0.9"/>'
            f'{op_circle(px, py, "+", r=8.5, fill=P["rose_f"])}'
        )
    elif merged:
        ox = bx + bw + 12
        out.append(
            f'<rect x="{ox:.1f}" y="{by+7:.1f}" width="44" height="40" rx="2" '
            f'fill="#F4F5F7" stroke="{P["gray_line"]}" stroke-width="0.9" stroke-dasharray="3.5,2"/>'
            f'<text x="{ox+22:.1f}" y="{by+24:.1f}" text-anchor="middle" font-family="Times New Roman, serif" font-size="11.5" font-style="italic" fill="{P["muted"]}">−24L</text>'
            f'<text x="{ox+22:.1f}" y="{by+38:.1f}" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="9.0" fill="{P["muted"]}">pruned</text>'
        )

    return "\n    ".join(out)


def build_demo_svg() -> str:
    ink, muted = P["ink"], P["muted"]

    # Stage I hatched tokens (centered at x=77.0)
    tok_vis = "".join(
        f'<rect x="{24.2+i*14:.1f}" y="294" width="11.5" height="11.5" rx="1" fill="url(#hatch-blue)" stroke="{ink}" stroke-width="0.8"/>'
        for i in range(4)
    )
    tok_txt = "".join(
        f'<rect x="{90.2+i*14:.1f}" y="294" width="11.5" height="11.5" rx="1" fill="url(#hatch-slate)" stroke="{ink}" stroke-width="0.8"/>'
        for i in range(3)
    )

    # Stage III Upper: Vector Alignment Geometry
    ox, oy = 610.0, 160.0
    tx, ty = ox + 68.0, oy - 74.0
    sx, sy = ox + 68.0, oy - 30.0
    ix, iy = ox + 56.0, oy + 14.0
    r_arc = 52.0
    ax1, ay1 = ox + r_arc * math.cos(math.radians(-11)), oy - r_arc * math.sin(math.radians(-11))
    ax2, ay2 = ox + r_arc * math.cos(math.radians(44)), oy - r_arc * math.sin(math.radians(44))

    # Stage III Lower: Token Weighting Bars
    bar_vals = [("The", 0.14, P["slate_f"]), ("cube", 0.72, P["amber_mid"]), ("is", 0.16, P["slate_f"]),
                ("...", 0.12, P["slate_f"]), ("red", 0.94, P["amber_deep"])]
    bars_svg = [f'<line x1="538" y1="316" x2="646" y2="316" stroke="{ink}" stroke-width="0.9"/>']
    for i, (lbl, v, col) in enumerate(bar_vals):
        bx = 542 + i * 21.0
        bh = v * 30.0
        bars_svg.append(
            f'<rect x="{bx:.1f}" y="{316-bh:.1f}" width="14.0" height="{bh:.1f}" fill="{col}" stroke="{ink}" stroke-width="0.75"/>'
            f'<text x="{bx+7.0:.1f}" y="328" text-anchor="middle" font-family="Times New Roman, serif" font-size="10.0" fill="{ink}">{lbl}</text>'
        )

    def mini_dist(x0: float, y0: float, vals: list[float], fills: list[str]) -> str:
        s = [f'<line x1="{x0-2:.1f}" y1="{y0:.1f}" x2="{x0+35:.1f}" y2="{y0:.1f}" stroke="{ink}" stroke-width="0.85"/>']
        for i, (v, fl) in enumerate(zip(vals, fills)):
            bh = v * 20.0
            s.append(f'<rect x="{x0+i*8.5:.1f}" y="{y0-bh:.1f}" width="6.5" height="{bh:.1f}" fill="{fl}" stroke="{ink}" stroke-width="0.7"/>')
        return "".join(s)

    d_in1 = mini_dist(542, 381, [0.44, 0.58, 0.22, 0.10], [P["slate_f"], P["blue_mid"], P["slate_f"], P["slate_f"]])
    d_in2 = mini_dist(542, 409, [0.82, 0.16, 0.20, 0.10], [P["amber_mid"], P["amber_f"], P["amber_f"], P["amber_f"]])
    d_out = mini_dist(606, 395, [0.16, 0.94, 0.12, 0.06], [P["slate_f"], P["blue_deep"], P["slate_f"], P["slate_f"]])

    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="516" viewBox="0 0 1080 516">
  <defs>{standard_defs()}</defs>
  <rect width="1080" height="516" fill="#FFFFFF"/>

  <!-- LAYER 0: 4-STAGE DASHED FRAME -->
  <g id="layer-frame">
    <rect x="886" y="10" width="184" height="454" fill="#F5FBF9"/>
    <rect x="10" y="10" width="1060" height="454" fill="none" stroke="{ink}" stroke-width="1.05" stroke-dasharray="5,3"/>
    <line x1="146" y1="10" x2="146" y2="464" stroke="{ink}" stroke-width="0.95" stroke-dasharray="4,3"/>
    <line x1="480" y1="10" x2="480" y2="464" stroke="{ink}" stroke-width="0.95" stroke-dasharray="4,3"/>
    <line x1="886" y1="10" x2="886" y2="464" stroke="{ink}" stroke-width="1.25" stroke-dasharray="6,3.5"/>

    <text x="78" y="483" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.0" font-weight="700" fill="{ink}">(I) Inputs &amp; Label</text>
    <text x="313" y="483" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.0" font-weight="700" fill="{ink}">(II) Teacher–Student Backbones</text>
    <text x="683" y="483" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.0" font-weight="700" fill="{ink}">(III) Verified Contrastive Objectives</text>
    <text x="978" y="483" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.0" font-weight="700" fill="{ink}">(IV) Deploy</text>
  </g>

  <!-- STAGE I: INPUTS & LABEL -->
  <g id="layer-stage1">
    <!-- Pure clean counterfactual blank square (exact 78x78, center y=78) -->
    <rect x="38" y="39" width="78" height="78" rx="2" fill="#E3E7EE" stroke="{ink}" stroke-width="1.05"/>
    <text x="77" y="82" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="11.5" font-weight="600" fill="{muted}">Masked</text>
    <text x="77" y="135" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.2" font-style="italic" font-weight="700" fill="{ink}">x̃, q</text>

    <!-- Pure-vector geometric input scene (exact 78x78, center y=211) -->
    <rect x="38" y="172" width="78" height="78" rx="2" fill="#F8FAFC" stroke="{ink}" stroke-width="1.05"/>
    <rect x="48" y="210" width="22" height="22" rx="1.5" fill="{P['rose_mid']}" stroke="{ink}" stroke-width="0.9"/>
    <polygon points="88,186 105,218 71,218" fill="{P['blue_mid']}" stroke="{ink}" stroke-width="0.9"/>
    <circle cx="62" cy="194" r="10.5" fill="{P['teal_mid']}" stroke="{ink}" stroke-width="0.9"/>
    <text x="77" y="268" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.5" font-style="italic" font-weight="700" fill="{ink}">x, q</text>
    <text x="77" y="284" text-anchor="middle" font-family="Times New Roman, serif" font-size="11.2" font-style="italic" fill="{muted}">“Color of cube?”</text>
    {tok_vis}
    <line x1="84.2" y1="292" x2="84.2" y2="307" stroke="{P['gray_line']}" stroke-width="0.9" stroke-dasharray="2,1.5"/>
    {tok_txt}

    <!-- Gold label box (verify only) -->
    <rect x="24" y="368" width="106" height="38" rx="2.5" fill="{P['slate_f']}" stroke="{ink}" stroke-width="1.05"/>
    <text x="77" y="392" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.2" font-weight="700" fill="{ink}">
      Label <tspan font-style="italic">y<tspan dy="-5" font-size="10.0" font-style="normal">*</tspan></tspan><tspan dy="5"> = “red”</tspan>
    </text>

    <!-- Orthogonal input routing -->
    <path d="M 116,78 L 172,78" fill="none" stroke="{ink}" stroke-width="1.1" stroke-dasharray="4,2.5" marker-end="url(#arr)"/>
    <path d="M 116,211 L 158,211" fill="none" stroke="{ink}" stroke-width="1.15"/>
    <circle cx="158" cy="211" r="2.6" fill="{ink}"/>
    <path d="M 158,211 L 158,108 L 172,108" fill="none" stroke="{ink}" stroke-width="1.1" marker-end="url(#arr)"/>
    <path d="M 158,211 L 158,308 L 172,308" fill="none" stroke="{ink}" stroke-width="1.1" marker-end="url(#arr)"/>

    <!-- Gold label bypass rail along bottom -->
    <path d="M 77,406 L 77,453 L 821,453 L 821,420" fill="none" stroke="{ink}" stroke-width="1.1" stroke-dasharray="5,3" marker-end="url(#arr)"/>
    <rect x="190" y="444" width="160" height="16" fill="#FFFFFF"/>
    <text x="270" y="456" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.2" font-style="italic" fill="{ink}">Label y* (verify only)</text>
  </g>

  <!-- STAGE II: TEACHER & STUDENT BACKBONES -->
  <g id="layer-stage2">
    {backbone_block(174, 48, 192, "Deep Teacher", "L = 32", role="teacher")}
    <path d="M 366,100 L 378,100 L 378,76 L 388,76" fill="none" stroke="{ink}" stroke-width="1.05" marker-end="url(#arr-sm)"/>
    <path d="M 378,100 L 378,124 L 388,124" fill="none" stroke="{ink}" stroke-width="1.0" stroke-dasharray="3.5,2" marker-end="url(#arr-sm)"/>
    {tensor_slices(392, 61, 56, 30, P["blue_f"],
                   f'<text x="420" y="81" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.0" font-weight="700" font-style="italic" fill="{ink}">h<tspan dy="2" font-size="9.5" font-style="normal">T</tspan></text>')}
    {tensor_slices(392, 110, 56, 28, P["amber_f"],
                   f'<text x="420" y="128" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.8" font-weight="700" font-style="italic" fill="{ink}">p<tspan dy="2" font-size="8.8" font-style="normal">T</tspan><tspan dy="-2" font-style="normal">(x̃)</tspan></text>',
                   dash="3,2")}

    {backbone_block(174, 256, 192, "Compact Student", "L = 8", role="student", with_lora=True)}
    <path d="M 366,308 L 388,308" fill="none" stroke="{ink}" stroke-width="1.05" marker-end="url(#arr-sm)"/>
    {tensor_slices(392, 293, 56, 30, P["rose_f"],
                   f'<text x="420" y="313" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.0" font-weight="700" font-style="italic" fill="{ink}">h<tspan dy="2" font-size="9.5" font-style="normal">S</tspan></text>')}

    <!-- Clean vertical comparison cue between Teacher & Student -->
    <line x1="230" y1="152" x2="230" y2="256" stroke="{P['gray_line']}" stroke-width="1.0" stroke-dasharray="3,2.5"/>
    <rect x="196" y="194" width="68" height="20" rx="2" fill="#FFFFFF" stroke="{P['gray_line']}" stroke-width="0.75"/>
    <text x="230" y="207.5" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="9.8" font-weight="600" fill="{muted}">4× depth</text>
  </g>

  <!-- STAGE III: VERIFIED CONTRASTIVE OBJECTIVES -->
  <g id="layer-stage3">
    <line x1="532" y1="231" x2="872" y2="231" stroke="#CBD5E1" stroke-width="0.95" stroke-dasharray="4,3"/>

    <!-- Section A: Feature Alignment -->
    <text x="494" y="33" font-family="Times New Roman, serif" font-size="15.2" font-weight="700" fill="{P['blue_deep']}">A. Representation Alignment</text>

    <!-- Parallel separated rails at x=494 (p_T(x̃)) and x=508 (h_S) -->
    <path d="M 454,76 L 568,76" fill="none" stroke="{ink}" stroke-width="1.05" marker-end="url(#arr)"/>
    <text x="536" y="69" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.5" font-weight="700" font-style="italic" fill="{P['blue_deep']}">h<tspan dy="2" font-size="9.2" font-style="normal">T</tspan></text>
    <path d="M 454,308 L 508,308 L 508,164 L 568,164" fill="none" stroke="{ink}" stroke-width="1.05" marker-end="url(#arr)"/>
    <text x="536" y="157" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.5" font-weight="700" font-style="italic" fill="{P['rose_deep']}">h<tspan dy="2" font-size="9.2" font-style="normal">S</tspan></text>

    <!-- Geometric Vector Manifold (y=48..208) -->
    <rect x="572" y="48" width="144" height="160" rx="2" fill="#FAFCFF" stroke="#C6D5E8" stroke-width="0.9"/>
    <line x1="580" y1="{oy:.1f}" x2="706" y2="{oy:.1f}" stroke="#CBD5E1" stroke-width="0.85"/>
    <line x1="{ox:.1f}" y1="56" x2="{ox:.1f}" y2="192" stroke="#CBD5E1" stroke-width="0.85"/>
    <polygon points="{ox:.1f},{oy:.1f} {tx:.1f},{ty:.1f} {sx:.1f},{sy:.1f}" fill="{P['blue_f']}" fill-opacity="0.48"/>
    <line x1="{ox:.1f}" y1="{oy:.1f}" x2="{ix:.1f}" y2="{iy:.1f}" stroke="{P['gray_line']}" stroke-width="1.35" stroke-dasharray="3.5,2" marker-end="url(#arr-muted)"/>
    <line x1="{ox:.1f}" y1="{oy:.1f}" x2="{tx:.1f}" y2="{ty:.1f}" stroke="{P['blue_deep']}" stroke-width="2.2" marker-end="url(#arr-navy)"/>
    <line x1="{ox:.1f}" y1="{oy:.1f}" x2="{sx:.1f}" y2="{sy:.1f}" stroke="{P['rose_deep']}" stroke-width="2.2" marker-end="url(#arr-rose)"/>
    <path d="M {ax1:.1f},{ay1:.1f} A {r_arc},{r_arc} 0 0,0 {ax2:.1f},{ay2:.1f}" fill="none" stroke="{P['amber_deep']}" stroke-width="1.6" marker-end="url(#arr-amber)"/>
    <circle cx="{ox:.1f}" cy="{oy:.1f}" r="3.6" fill="{ink}"/>
    <text x="{tx-16:.1f}" y="{ty-6:.1f}" font-family="Times New Roman, serif" font-size="14.2" font-weight="700" font-style="italic" fill="{P['blue_deep']}">h<tspan dy="2" font-size="9.5" font-style="normal">T</tspan></text>
    <text x="{sx+4:.1f}" y="{sy+4:.1f}" font-family="Times New Roman, serif" font-size="14.2" font-weight="700" font-style="italic" fill="{P['rose_deep']}">h<tspan dy="2" font-size="9.5" font-style="normal">S</tspan></text>
    <text x="{ix+5:.1f}" y="{iy+4:.1f}" font-family="Times New Roman, serif" font-size="11.0" font-style="italic" fill="{muted}">h<tspan dy="2" font-size="7.8" font-style="normal">S</tspan><tspan dy="-5.5" font-size="7.8" font-style="normal">init</tspan></text>
    <text x="669" y="150" font-family="Times New Roman, serif" font-size="12.5" font-weight="700" fill="{P['amber_deep']}">𝒟<tspan dy="2" font-size="8.8">feat</tspan></text>

    <path d="M 716,128 L 740,128" fill="none" stroke="{ink}" stroke-width="1.1" marker-end="url(#arr)"/>

    <!-- L_feat Objective Block (y=48..208, right edge x=872) -->
    <rect x="744" y="48" width="128" height="160" rx="3" fill="{P['loss_f']}" stroke="{ink}" stroke-width="1.1"/>
    <text x="808" y="70" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.8" font-weight="700" fill="{ink}">ℒ<tspan dy="2.2" font-size="10.8">feat</tspan></text>
    <line x1="752" y1="78" x2="864" y2="78" stroke="{ink}" stroke-width="0.65" stroke-opacity="0.35"/>
    <rect x="758" y="90" width="12" height="12" fill="url(#hatch-blue)" stroke="{ink}" stroke-width="0.75"/>
    <rect x="774" y="90" width="12" height="12" fill="url(#hatch-blue)" stroke="{ink}" stroke-width="0.75"/>
    <rect x="790" y="90" width="12" height="12" fill="url(#hatch-blue)" stroke="{ink}" stroke-width="0.75"/>
    <line x1="764" y1="103" x2="764" y2="113" stroke="{ink}" stroke-width="0.8" stroke-dasharray="2,1.5"/>
    <line x1="780" y1="103" x2="780" y2="113" stroke="{ink}" stroke-width="0.8" stroke-dasharray="2,1.5"/>
    <line x1="796" y1="103" x2="796" y2="113" stroke="{ink}" stroke-width="0.8" stroke-dasharray="2,1.5"/>
    <rect x="758" y="115" width="12" height="12" fill="url(#hatch-rose)" stroke="{ink}" stroke-width="0.75"/>
    <rect x="774" y="115" width="12" height="12" fill="url(#hatch-rose)" stroke="{ink}" stroke-width="0.75"/>
    <rect x="790" y="115" width="12" height="12" fill="url(#hatch-rose)" stroke="{ink}" stroke-width="0.75"/>
    <text x="836" y="113" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.2" font-weight="700" fill="{ink}">ℒ<tspan dy="2" font-size="9.0">tok</tspan></text>
    <rect x="752" y="138" width="112" height="58" rx="2" fill="#FFFFFF" stroke="{ink}" stroke-width="0.75"/>
    <text x="808" y="162" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.2" fill="{ink}">
      <tspan font-weight="700" font-style="italic">ρ<tspan dy="2" font-size="9.0" font-style="normal">i</tspan></tspan><tspan dy="-2"> 𝒟</tspan><tspan dy="2" font-size="9.0">feat</tspan><tspan dy="-2">(h</tspan><tspan dy="2" font-size="9.0">S</tspan><tspan dy="-2">, h</tspan><tspan dy="2" font-size="9.0">T</tspan><tspan dy="-2">)</tspan>
    </text>
    <text x="808" y="185" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.2" fill="{ink}">+ ℒ<tspan dy="2" font-size="9.0">tok</tspan></text>

    <!-- Section B: Verified Contrastive Distillation -->
    <text x="532" y="252" font-family="Times New Roman, serif" font-size="14.4" font-weight="700" fill="{P['amber_deep']}">B. Verified Contrastive Distillation</text>

    <!-- Dashed contrast wire at x=494 -->
    <path d="M 454,124 L 494,124 L 494,302 L 528,302" fill="none" stroke="{ink}" stroke-width="1.0" stroke-dasharray="4,2.5" marker-end="url(#arr-sm)"/>
    <circle cx="494" cy="302" r="2.3" fill="{ink}"/>
    <path d="M 494,302 L 494,380 L 528,380" fill="none" stroke="{ink}" stroke-width="1.0" stroke-dasharray="4,2.5" marker-end="url(#arr-sm)"/>

    <!-- Left column: Token Weight & Contrastive Target (y=268..416) -->
    <rect x="532" y="268" width="120" height="68" rx="2" fill="#FFFDF8" stroke="{ink}" stroke-width="0.9"/>
    <text x="592" y="283" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.5" font-weight="700" fill="{ink}">Token JSD <tspan font-style="italic">w<tspan dy="2" font-size="8.6" font-style="normal">tok</tspan></tspan></text>
    {"".join(bars_svg)}

    <rect x="532" y="344" width="120" height="72" rx="2" fill="#FFFDF8" stroke="{ink}" stroke-width="0.9"/>
    <text x="592" y="358" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.5" font-weight="700" fill="{ink}">Contrastive <tspan font-style="italic">p̃</tspan><tspan dy="2" font-size="8.6">T</tspan></text>
    {d_in1}
    {d_in2}
    <path d="M 580,371 L 585,371 L 585,401 L 580,401" fill="none" stroke="{ink}" stroke-width="0.9"/>
    <path d="M 585,386 L 601,386" fill="none" stroke="{ink}" stroke-width="1.05" marker-end="url(#arr-sm)"/>
    {d_out}
    <text x="624" y="409" text-anchor="middle" font-family="Times New Roman, serif" font-size="11.8" font-style="italic" font-weight="700" fill="{P['blue_deep']}">p̃<tspan dy="2" font-size="8.2" font-style="normal">T</tspan></text>

    <path d="M 652,302 L 668,302" fill="none" stroke="{ink}" stroke-width="1.05" marker-end="url(#arr-sm)"/>
    <path d="M 652,380 L 668,380" fill="none" stroke="{ink}" stroke-width="1.05" marker-end="url(#arr-sm)"/>

    <!-- Middle: L_kd Objective Block (unified lavender fill, exact y=268..416) -->
    <rect x="672" y="268" width="80" height="148" rx="3" fill="{P['loss_f']}" stroke="{ink}" stroke-width="1.1"/>
    <text x="712" y="291" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.8" font-weight="700" fill="{ink}">ℒ<tspan dy="2.2" font-size="10.8">kd</tspan></text>
    <line x1="679" y1="300" x2="745" y2="300" stroke="{ink}" stroke-width="0.65" stroke-opacity="0.35"/>
    <text x="712" y="328" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.0" fill="{ink}">ℒ<tspan dy="2" font-size="8.2">CE</tspan><tspan dy="-2">(<tspan font-style="italic">p</tspan></tspan><tspan dy="2" font-size="8.2" font-style="italic">S</tspan><tspan dy="-2">, <tspan font-style="italic">y</tspan></tspan><tspan dy="-4.8" font-size="8.2">*</tspan><tspan dy="4.8">)</tspan></text>
    <text x="712" y="357" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.0" fill="{ink}">+ <tspan font-style="italic" font-weight="700">w<tspan dy="2" font-size="8.0" font-style="normal">gate</tspan></tspan><tspan dy="-2"> </tspan><tspan font-style="italic" font-weight="700">w<tspan dy="2" font-size="8.0" font-style="normal">tok</tspan></tspan></text>
    <text x="712" y="387" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.0" fill="{ink}">𝒟<tspan dy="2" font-size="8.2">KL</tspan><tspan dy="-2">(<tspan font-style="italic">p̃</tspan></tspan><tspan dy="2" font-size="8.2">T</tspan><tspan dy="-2"> ‖ <tspan font-style="italic">p</tspan></tspan><tspan dy="2" font-size="8.2" font-style="italic">S</tspan><tspan dy="-2">)</tspan></text>

    <!-- Right: 3-Case Verify Gate (exact y=268..416, right edge x=872) -->
    <rect x="770" y="268" width="102" height="148" rx="2.5" fill="{P['slate_f']}" stroke="{ink}" stroke-width="1.0"/>
    {icon_shield_check(784, 283)}
    <text x="827" y="287.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.0" font-weight="700" fill="{ink}">Verify Gate</text>
    <line x1="776" y1="295" x2="866" y2="295" stroke="{ink}" stroke-width="0.6" stroke-opacity="0.35"/>

    <rect x="775" y="302" width="92" height="27" rx="2" fill="#E6F6EF" stroke="#4CA68A" stroke-width="0.85"/>
    <text x="783" y="319.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="11.5" font-style="italic" font-weight="700" fill="{ink}">S</text>
    {icon_cross(795, 315.5, r=4.8)}
    <text x="805.5" y="319" text-anchor="middle" font-family="Times New Roman, serif" font-size="10.0" fill="{muted}">→</text>
    <text x="816" y="319.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="11.5" font-style="italic" font-weight="700" fill="{ink}">T</text>
    {icon_check(829, 315.5, r=4.8)}
    <text x="852" y="320" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.5" font-weight="700" fill="{P['teal_deep']}">↑↑</text>

    <rect x="775" y="333" width="92" height="26" rx="2" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="0.8"/>
    <text x="783" y="350" text-anchor="middle" font-family="Times New Roman, serif" font-size="11.5" font-style="italic" font-weight="700" fill="{ink}">S</text>
    {icon_check(795, 346, r=4.8)}
    <text x="805.5" y="349.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="10.0" fill="{muted}">→</text>
    <text x="816" y="350" text-anchor="middle" font-family="Times New Roman, serif" font-size="11.5" font-style="italic" font-weight="700" fill="{ink}">T</text>
    {icon_check(829, 346, r=4.8)}
    <text x="852" y="350" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.2" font-weight="700" fill="{ink}">1×</text>

    <rect x="775" y="363" width="92" height="26" rx="2" fill="#FDF0F2" stroke="#E0A1AE" stroke-width="0.8"/>
    <text x="795" y="380" text-anchor="middle" font-family="Times New Roman, serif" font-size="11.5" font-style="italic" font-weight="700" fill="{ink}">T</text>
    {icon_cross(811, 376, r=4.8)}
    <text x="852" y="380" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.2" font-weight="700" fill="{P['rose_deep']}">0×</text>

    <text x="821" y="407" text-anchor="middle" font-family="Times New Roman, serif" font-size="11.2" font-weight="700" fill="{ink}">
      <tspan font-style="italic">w<tspan dy="1.8" font-size="8.0" font-style="normal">gate</tspan></tspan><tspan dy="-1.8" font-weight="400">, </tspan>
      <tspan font-style="italic" fill="{P['blue_deep']}">ρ<tspan dy="1.8" font-size="8.0" font-style="normal">i</tspan></tspan>
    </text>

    <path d="M 770,342 L 756,342" fill="none" stroke="{ink}" stroke-width="1.05" marker-end="url(#arr-sm)"/>
    <path d="M 821,268 L 821,212" fill="none" stroke="{ink}" stroke-width="1.05" stroke-dasharray="3.5,2" marker-end="url(#arr-sm)"/>
    <text x="831" y="244" font-family="Times New Roman, serif" font-size="13.2" font-weight="700" font-style="italic" fill="{ink}">ρ<tspan dy="2" font-size="9.0" font-style="normal">i</tspan></text>

    <!-- Joint Gradient Backprop Rail -->
    <path d="M 872,128 L 879,128 L 879,434 L 303,434 L 303,364" fill="none" stroke="{P['rose_deep']}" stroke-width="1.45" marker-end="url(#arr-rose)"/>
    <path d="M 712,416 L 712,434" fill="none" stroke="{P['rose_deep']}" stroke-width="1.45"/>
    <circle cx="712" cy="434" r="2.6" fill="{P['rose_deep']}"/>
    <rect x="520" y="425" width="146" height="16" fill="#FFFFFF"/>
    <text x="593" y="437" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.6" font-weight="700" fill="{P['rose_deep']}">
      ∇<tspan dy="2" font-size="8.8" font-style="italic">θ</tspan><tspan dy="-2">(ℒ</tspan><tspan dy="2" font-size="8.8">feat</tspan><tspan dy="-2"> + ℒ</tspan><tspan dy="2" font-size="8.8">kd</tspan><tspan dy="-2">) → </tspan><tspan font-style="italic">θ</tspan>
    </text>
  </g>

  <!-- STAGE IV: DEPLOYMENT -->
  <g id="layer-stage4">
    <text x="978" y="34" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.5" font-weight="700" fill="{P['teal_deep']}">Offline Merge</text>
    <rect x="899" y="48" width="32" height="28" rx="2" fill="{P['blue_f']}" stroke="{ink}" stroke-width="0.95"/>
    <text x="915" y="66.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.2" font-weight="700" font-style="italic" fill="{ink}">W<tspan dy="2" font-size="8.8" font-style="normal">0</tspan></text>
    <text x="939.5" y="67" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.2" font-weight="700" fill="{ink}">+</text>
    <rect x="948" y="48" width="26" height="28" rx="2" fill="{P['rose_f']}" stroke="{ink}" stroke-width="0.95"/>
    <text x="961" y="66.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.8" font-weight="700" font-style="italic" fill="{P['rose_deep']}">θ</text>
    <path d="M 978,62 L 1018,62" fill="none" stroke="{ink}" stroke-width="1.15" marker-end="url(#arr-sm)"/>
    <text x="997" y="56" text-anchor="middle" font-family="Times New Roman, serif" font-size="10.8" font-style="italic" fill="{ink}">merge</text>
    <rect x="1022" y="48" width="34" height="28" rx="2" fill="{P['teal_f']}" stroke="{ink}" stroke-width="1.05"/>
    <text x="1039" y="66.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.5" font-weight="700" font-style="italic" fill="{ink}">W′</text>

    <line x1="898" y1="98" x2="1058" y2="98" stroke="#BFE2D9" stroke-width="0.9" stroke-dasharray="3,2"/>

    <rect x="910" y="114" width="136" height="32" rx="2.5" fill="#FFFFFF" stroke="{ink}" stroke-width="1.0"/>
    <text x="978" y="134.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.8" font-weight="700" fill="{ink}">Test (<tspan font-style="italic">x, q</tspan>)</text>
    <path d="M 978,146 L 978,168" fill="none" stroke="{ink}" stroke-width="1.15" marker-end="url(#arr)"/>

    {backbone_block(896, 172, 164, "Merged Model", "L = 8", role="merged", merged=True)}

    <path d="M 978,276 L 978,298" fill="none" stroke="{ink}" stroke-width="1.15" marker-end="url(#arr)"/>
    <rect x="914" y="302" width="128" height="34" rx="2.5" fill="{P['teal_f']}" stroke="{ink}" stroke-width="1.05"/>
    <text x="978" y="324" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.0" font-weight="700" fill="{ink}">Answer “red”</text>

    <line x1="898" y1="356" x2="1058" y2="356" stroke="#BFE2D9" stroke-width="0.9" stroke-dasharray="3,2"/>

    <rect x="904" y="374" width="148" height="58" rx="2.5" fill="#FFFFFF" stroke="#8CB8AD" stroke-width="0.95"/>
    {icon_bolt(938, 394)}
    <text x="988" y="399" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.2" font-weight="700" fill="{P['teal_deep']}">3.4× Faster</text>
    <text x="978" y="420" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.6" fill="{ink}">Zero-Overhead Serving</text>
  </g>

  <!-- CENTERED SINGLE-ROW SEMANTIC LEGEND -->
  <g id="layer-legend" transform="translate(22, 0)">
    {icon_snowflake(26, 502.5, r=4.4)}
    <rect x="35" y="497" width="12" height="11" rx="1" fill="{P['blue_f']}" stroke="{ink}" stroke-width="0.85"/>
    <text x="52" y="507" font-family="Times New Roman, serif" font-size="12.8" fill="{ink}">Frozen (<tspan font-style="italic">W</tspan>)</text>

    {icon_flame(132, 502.5)}
    <rect x="141" y="497" width="12" height="11" rx="1" fill="{P['rose_f']}" stroke="{ink}" stroke-width="0.85"/>
    <text x="158" y="507" font-family="Times New Roman, serif" font-size="12.8" fill="{ink}">LoRA (<tspan font-style="italic">θ</tspan>)</text>

    <rect x="234" y="497" width="12" height="11" rx="1" fill="{P['amber_f']}" stroke="{ink}" stroke-width="0.85" stroke-dasharray="2.5,1.5"/>
    <text x="251" y="507" font-family="Times New Roman, serif" font-size="12.8" fill="{ink}">Contrast (<tspan font-style="italic">x̃</tspan>)</text>

    <rect x="348" y="497" width="12" height="11" rx="1" fill="{P['loss_f']}" stroke="{ink}" stroke-width="0.85"/>
    <text x="365" y="507" font-family="Times New Roman, serif" font-size="12.8" fill="{ink}">Objectives (ℒ<tspan dy="2" font-size="8.6">feat</tspan><tspan dy="-2">, ℒ</tspan><tspan dy="2" font-size="8.6">kd</tspan><tspan dy="-2">)</tspan></text>

    <rect x="512" y="497" width="12" height="11" rx="1" fill="{P['teal_f']}" stroke="{ink}" stroke-width="0.85"/>
    <text x="529" y="507" font-family="Times New Roman, serif" font-size="12.8" fill="{ink}">Merged (<tspan font-style="italic">W′</tspan>)</text>

    <rect x="628" y="497" width="11" height="11" rx="1" fill="url(#hatch-blue)" stroke="{ink}" stroke-width="0.8"/>
    <rect x="642" y="497" width="11" height="11" rx="1" fill="url(#hatch-slate)" stroke="{ink}" stroke-width="0.8"/>
    <text x="659" y="507" font-family="Times New Roman, serif" font-size="12.8" fill="{ink}">Visual / Text Tokens</text>

    <line x1="798" y1="502.5" x2="824" y2="502.5" stroke="{ink}" stroke-width="1.1" stroke-dasharray="4,2.5" marker-end="url(#arr-sm)"/>
    <text x="831" y="507" font-family="Times New Roman, serif" font-size="12.8" fill="{ink}">Counterfactual / Verify</text>
  </g>
</svg>
'''


def main() -> None:
    out_svg = Path(__file__).resolve().parent / "demo_pipeline.svg"
    out_svg.write_text(build_demo_svg(), encoding="utf-8")
    print(f"Wrote demo SVG -> {out_svg}")


if __name__ == "__main__":
    main()
