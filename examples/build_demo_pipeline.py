#!/usr/bin/env python3
"""Generate Example 1: Multimodal Teacher-Student Contrastive Distillation.

Follows every `topconf-paper-figure` rule:
  - Crisp v1.0 pure-vector technical style (#1A1A1A linework, 4-stage dashed frame, 1-to-1 semantic colors)
  - Large, effortlessly legible print-scale fonts (>= 11.0 px micro-labels, 13-16 px main labels on 1080x476 canvas)
  - Balanced spatial density with ZERO awkward empty voids
  - Pure-vector academic mascots & icons (owl, cat, snowflake, flame, shield, check/cross, lightning)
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
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{cw:.1f}" height="114" rx="3.2" '
        f'fill="#FAFBFC" stroke="{ink}" stroke-width="0.95" stroke-dasharray="5,2.5,1.5,2.5"/>'
    ]
    tx = x + 8
    if role == "teacher":
        out.append(icon_owl(x + 19.0, y + 15.0, scale=1.26))
        tx = x + 34.0
        out.append(icon_snowflake(x + cw - 55.0, y + 14.5, r=5.6))
    elif role == "student":
        out.append(icon_cat(x + 19.0, y + 15.0, fill=P["rose_f"], scale=1.26))
        tx = x + 34.0
    elif role == "merged":
        out.append(icon_cat(x + 19.0, y + 15.0, fill=P["teal_f"], scale=1.26))
        tx = x + 34.0

    out.append(
        f'<text x="{tx:.1f}" y="{y+18.5:.1f}" font-family="Helvetica, Arial, sans-serif" '
        f'font-size="12.2" font-weight="700" fill="{ink}">{title}</text>'
        f'<text x="{x+cw-8:.1f}" y="{y+18.5:.1f}" text-anchor="end" '
        f'font-family="Times New Roman, serif" font-size="13.8" font-weight="700" font-style="italic" fill="{ink}">{depth_txt}</text>'
    )

    bx, by, bw, bh = x + 12, y + 29, 92, 62
    bfill = P["teal_f"] if merged else P["blue_f"]
    bmid = P["teal_mid"] if merged else P["blue_mid"]
    w_sym = (
        'W<tspan font-style="normal">′</tspan>'
        if merged
        else ('W<tspan dy="2" font-size="10.2" font-style="normal">T</tspan>' if role == "teacher"
              else 'W<tspan dy="2" font-size="10.2" font-style="normal">0</tspan>')
    )
    out.append(
        f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bw}" height="{bh}" rx="2.2" fill="{bfill}" stroke="{ink}" stroke-width="1.05"/>'
        f'<rect x="{bx+5:.1f}" y="{by+5:.1f}" width="{bw-10}" height="17" rx="1.2" fill="#FFFFFF" stroke="{ink}" stroke-width="0.65"/>'
        f'<text x="{bx+bw/2:.1f}" y="{by+17.2:.1f}" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="11.0" font-weight="600" fill="{ink}">Attention</text>'
        f'<rect x="{bx+5:.1f}" y="{by+25:.1f}" width="{bw-10}" height="15.5" rx="1.2" fill="{bmid}" stroke="{ink}" stroke-width="0.65"/>'
        f'<text x="{bx+bw/2:.1f}" y="{by+36.3:.1f}" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="11.0" font-weight="600" fill="{ink}">FFN</text>'
        f'<text x="{bx+bw/2:.1f}" y="{by+56.5:.1f}" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.2" font-weight="700" font-style="italic" fill="{ink}">{w_sym}</text>'
    )

    if role == "teacher":
        ox = bx + bw + 14
        out.append(
            f'<rect x="{ox:.1f}" y="{by+7:.1f}" width="72" height="48" rx="2" '
            f'fill="#EAF2FC" stroke="{P["blue_deep"]}" stroke-width="0.95"/>'
            f'<text x="{ox+36:.1f}" y="{by+27:.1f}" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.2" font-weight="700" fill="{P["blue_deep"]}">32 Layers</text>'
            f'<text x="{ox+36:.1f}" y="{by+44:.1f}" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.8" font-weight="600" fill="{P["blue_deep"]}">frozen</text>'
        )
    elif with_lora:
        ax = bx + bw + 11
        out.append(
            f'<polygon points="{ax:.1f},{by+2:.1f} {ax+42:.1f},{by+2:.1f} {ax+30:.1f},{by+22:.1f} {ax+12:.1f},{by+22:.1f}" '
            f'fill="{P["rose_f"]}" stroke="{ink}" stroke-width="0.95"/>'
            f'<polygon points="{ax+12:.1f},{by+38:.1f} {ax+30:.1f},{by+38:.1f} {ax+42:.1f},{by+58:.1f} {ax:.1f},{by+58:.1f}" '
            f'fill="{P["rose_mid"]}" stroke="{ink}" stroke-width="0.95"/>'
            f'<text x="{ax+21:.1f}" y="{by+16.5:.1f}" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.5" font-weight="700" font-style="italic" fill="{ink}">B</text>'
            f'<text x="{ax+21:.1f}" y="{by+52.5:.1f}" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.5" font-weight="700" font-style="italic" fill="{ink}">A</text>'
            f'<text x="{ax+17:.1f}" y="{by+75.5:.1f}" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.8" font-weight="700" fill="{P["rose_deep"]}">LoRA <tspan font-style="italic">θ</tspan></text>'
            f'{icon_flame(ax+49.0, by+71.5)}'
        )
        px, py = ax + 59, by + 30
        out.append(
            f'<line x1="{bx+bw:.1f}" y1="{py:.1f}" x2="{px-9:.1f}" y2="{py:.1f}" stroke="{ink}" stroke-width="0.95"/>'
            f'<path d="M {ax+36:.1f},{by+12:.1f} L {px:.1f},{by+12:.1f} L {px:.1f},{py-9:.1f}" fill="none" stroke="{ink}" stroke-width="0.9"/>'
            f'<path d="M {ax+36:.1f},{by+48:.1f} L {px:.1f},{by+48:.1f} L {px:.1f},{py+9:.1f}" fill="none" stroke="{ink}" stroke-width="0.9"/>'
            f'{op_circle(px, py, "+", r=9.0, fill=P["rose_f"])}'
        )
    elif merged:
        ox = bx + bw + 10
        out.append(
            f'<rect x="{ox:.1f}" y="{by+7:.1f}" width="46" height="48" rx="2" '
            f'fill="#F4F5F7" stroke="{P["gray_line"]}" stroke-width="0.9" stroke-dasharray="3.5,2"/>'
            f'<text x="{ox+23:.1f}" y="{by+27:.1f}" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.4" font-style="italic" font-weight="700" fill="{P["muted"]}">−24L</text>'
            f'<text x="{ox+23:.1f}" y="{by+44:.1f}" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.4" fill="{P["muted"]}">skip</text>'
        )

    return "\n    ".join(out)


def build_demo_svg() -> str:
    ink, muted = P["ink"], P["muted"]

    # Stage I hatched tokens (centered at x=77.0)
    tok_vis = "".join(
        f'<rect x="{23.2+i*14.2:.1f}" y="274" width="11.8" height="11.8" rx="1" fill="url(#hatch-blue)" stroke="{ink}" stroke-width="0.8"/>'
        for i in range(4)
    )
    tok_txt = "".join(
        f'<rect x="{90.4+i*14.2:.1f}" y="274" width="11.8" height="11.8" rx="1" fill="url(#hatch-slate)" stroke="{ink}" stroke-width="0.8"/>'
        for i in range(3)
    )

    # Stage III Upper: Enlarged Vector Alignment Manifold (x=526..724, y=44..194 — zero left void!)
    ox, oy = 570.0, 152.0
    tx, ty = ox + 96.0, oy - 80.0
    sx, sy = ox + 98.0, oy - 34.0
    ix, iy = ox + 82.0, oy + 16.0
    r_arc = 68.0
    ax1, ay1 = ox + r_arc * math.cos(math.radians(-10)), oy - r_arc * math.sin(math.radians(-10))
    ax2, ay2 = ox + r_arc * math.cos(math.radians(39)), oy - r_arc * math.sin(math.radians(39))

    # Stage III Lower: Token Weighting Bars (bigger fonts >= 11.0 px!)
    bar_vals = [("The", 0.14, P["slate_f"]), ("cube", 0.72, P["amber_mid"]), ("is", 0.16, P["slate_f"]),
                ("...", 0.12, P["slate_f"]), ("red", 0.94, P["amber_deep"])]
    bars_svg = [f'<line x1="532" y1="292" x2="652" y2="292" stroke="{ink}" stroke-width="0.9"/>']
    for i, (lbl, v, col) in enumerate(bar_vals):
        bx = 537 + i * 23.0
        bh = v * 30.0
        bars_svg.append(
            f'<rect x="{bx:.1f}" y="{292-bh:.1f}" width="15.5" height="{bh:.1f}" fill="{col}" stroke="{ink}" stroke-width="0.75"/>'
            f'<text x="{bx+7.75:.1f}" y="306" text-anchor="middle" font-family="Times New Roman, serif" font-size="11.2" fill="{ink}">{lbl}</text>'
        )

    def mini_dist(x0: float, y0: float, vals: list[float], fills: list[str]) -> str:
        s = [f'<line x1="{x0-2:.1f}" y1="{y0:.1f}" x2="{x0+38:.1f}" y2="{y0:.1f}" stroke="{ink}" stroke-width="0.85"/>']
        for i, (v, fl) in enumerate(zip(vals, fills)):
            bh = v * 20.0
            s.append(f'<rect x="{x0+i*9.2:.1f}" y="{y0-bh:.1f}" width="7.0" height="{bh:.1f}" fill="{fl}" stroke="{ink}" stroke-width="0.7"/>')
        return "".join(s)

    d_in1 = mini_dist(536, 358, [0.44, 0.58, 0.22, 0.10], [P["slate_f"], P["blue_mid"], P["slate_f"], P["slate_f"]])
    d_in2 = mini_dist(536, 386, [0.82, 0.16, 0.20, 0.10], [P["amber_mid"], P["amber_f"], P["amber_f"], P["amber_f"]])
    d_out = mini_dist(608, 372, [0.16, 0.94, 0.12, 0.06], [P["slate_f"], P["blue_deep"], P["slate_f"], P["slate_f"]])

    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="476" viewBox="0 0 1080 476">
  <defs>{standard_defs()}</defs>
  <rect width="1080" height="476" fill="#FFFFFF"/>

  <!-- LAYER 0: 4-STAGE DASHED FRAME (tightened height = 476px -> ZERO wasted vertical voids!) -->
  <g id="layer-frame">
    <rect x="886" y="8" width="184" height="418" fill="#F5FBF9"/>
    <rect x="10" y="8" width="1060" height="418" fill="none" stroke="{ink}" stroke-width="1.05" stroke-dasharray="5,3"/>
    <line x1="146" y1="8" x2="146" y2="426" stroke="{ink}" stroke-width="0.95" stroke-dasharray="4,3"/>
    <line x1="478" y1="8" x2="478" y2="426" stroke="{ink}" stroke-width="0.95" stroke-dasharray="4,3"/>
    <line x1="886" y1="8" x2="886" y2="426" stroke="{ink}" stroke-width="1.25" stroke-dasharray="6,3.5"/>

    <text x="78" y="445" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.5" font-weight="700" fill="{ink}">(I) Inputs &amp; Label</text>
    <text x="312" y="445" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.5" font-weight="700" fill="{ink}">(II) Teacher–Student Backbones</text>
    <text x="682" y="445" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.5" font-weight="700" fill="{ink}">(III) Verified Contrastive Objectives</text>
    <text x="978" y="445" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.5" font-weight="700" fill="{ink}">(IV) Deploy</text>
  </g>

  <!-- STAGE I: INPUTS & LABEL (evenly distributed vertically, zero gaps!) -->
  <g id="layer-stage1">
    <rect x="38" y="28" width="78" height="78" rx="2" fill="#E3E7EE" stroke="{ink}" stroke-width="1.05"/>
    <text x="77" y="72" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="12.4" font-weight="600" fill="{muted}">Masked</text>
    <text x="77" y="124" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.8" font-style="italic" font-weight="700" fill="{ink}">x̃, q</text>

    <rect x="38" y="152" width="78" height="78" rx="2" fill="#F8FAFC" stroke="{ink}" stroke-width="1.05"/>
    <rect x="48" y="190" width="22" height="22" rx="1.5" fill="{P['rose_mid']}" stroke="{ink}" stroke-width="0.9"/>
    <polygon points="88,166 105,198 71,198" fill="{P['blue_mid']}" stroke="{ink}" stroke-width="0.9"/>
    <circle cx="62" cy="174" r="10.5" fill="{P['teal_mid']}" stroke="{ink}" stroke-width="0.9"/>
    <text x="77" y="248" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.8" font-style="italic" font-weight="700" fill="{ink}">x, q</text>
    <text x="77" y="264" text-anchor="middle" font-family="Times New Roman, serif" font-size="11.8" font-style="italic" fill="{muted}">“Color of cube?”</text>
    {tok_vis}
    <line x1="84.2" y1="272" x2="84.2" y2="287" stroke="{P['gray_line']}" stroke-width="0.9" stroke-dasharray="2,1.5"/>
    {tok_txt}

    <rect x="22" y="330" width="110" height="42" rx="2.5" fill="{P['slate_f']}" stroke="{ink}" stroke-width="1.05"/>
    <text x="77" y="356" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.8" font-weight="700" fill="{ink}">
      Label <tspan font-style="italic">y<tspan dy="-5" font-size="10.2" font-style="normal">*</tspan></tspan><tspan dy="5"> = “red”</tspan>
    </text>

    <!-- Orthogonal input routing -->
    <path d="M 116,67 L 166,67" fill="none" stroke="{ink}" stroke-width="1.1" stroke-dasharray="4,2.5" marker-end="url(#arr)"/>
    <path d="M 116,191 L 155,191" fill="none" stroke="{ink}" stroke-width="1.15"/>
    <circle cx="155" cy="191" r="2.6" fill="{ink}"/>
    <path d="M 155,191 L 155,97 L 166,97" fill="none" stroke="{ink}" stroke-width="1.1" marker-end="url(#arr)"/>
    <path d="M 155,191 L 155,286 L 166,286" fill="none" stroke="{ink}" stroke-width="1.1" marker-end="url(#arr)"/>

    <!-- Gold label bypass rail along bottom -->
    <path d="M 77,372 L 77,414 L 823,414 L 823,396" fill="none" stroke="{ink}" stroke-width="1.1" stroke-dasharray="5,3" marker-end="url(#arr)"/>
    <rect x="178" y="405" width="174" height="17" fill="#FFFFFF"/>
    <text x="265" y="417.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.8" font-style="italic" fill="{ink}">Label y* (verify only)</text>
  </g>

  <!-- STAGE II: TEACHER & STUDENT BACKBONES (balanced spacing, zero dead voids!) -->
  <g id="layer-stage2">
    {backbone_block(168, 30, 204, "Deep Teacher", "L = 32", role="teacher")}
    <path d="M 372,87 L 383,87 L 383,63 L 392,63" fill="none" stroke="{ink}" stroke-width="1.05" marker-end="url(#arr-sm)"/>
    <path d="M 383,87 L 383,111 L 392,111" fill="none" stroke="{ink}" stroke-width="1.0" stroke-dasharray="3.5,2" marker-end="url(#arr-sm)"/>
    {tensor_slices(396, 48, 58, 30, P["blue_f"],
                   f'<text x="425" y="68" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.8" font-weight="700" font-style="italic" fill="{ink}">h<tspan dy="2" font-size="10.0" font-style="normal">T</tspan></text>')}
    {tensor_slices(396, 97, 58, 28, P["amber_f"],
                   f'<text x="425" y="115" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.4" font-weight="700" font-style="italic" fill="{ink}">p<tspan dy="2" font-size="9.2" font-style="normal">T</tspan><tspan dy="-2" font-style="normal">(x̃)</tspan></text>',
                   dash="3,2")}

    {backbone_block(168, 224, 204, "Compact Student", "L = 8", role="student", with_lora=True)}
    <path d="M 372,281 L 392,281" fill="none" stroke="{ink}" stroke-width="1.05" marker-end="url(#arr-sm)"/>
    {tensor_slices(396, 266, 58, 30, P["rose_f"],
                   f'<text x="425" y="286" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.8" font-weight="700" font-style="italic" fill="{ink}">h<tspan dy="2" font-size="10.0" font-style="normal">S</tspan></text>')}

    <!-- Clean balanced bridge between Teacher & Student -->
    <line x1="226" y1="144" x2="226" y2="224" stroke="{P['gray_line']}" stroke-width="1.05" stroke-dasharray="3,2.5"/>
    <rect x="184" y="172" width="84" height="24" rx="2.5" fill="#FFFFFF" stroke="{P['gray_line']}" stroke-width="0.8"/>
    <text x="226" y="188" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="11.2" font-weight="600" fill="{muted}">4× depth</text>
  </g>

  <!-- STAGE III: VERIFIED CONTRASTIVE OBJECTIVES (spacious & zero empty gaps!) -->
  <g id="layer-stage3">
    <line x1="526" y1="210" x2="874" y2="210" stroke="#CBD5E1" stroke-width="0.95" stroke-dasharray="4,3"/>

    <!-- Section A: Representation Alignment -->
    <text x="526" y="31" font-family="Times New Roman, serif" font-size="15.6" font-weight="700" fill="{P['blue_deep']}">A. Representation Alignment</text>

    <!-- Separated parallel rails x=492 (p_T(x̃)) and x=506 (h_S) -->
    <path d="M 460,63 L 522,63" fill="none" stroke="{ink}" stroke-width="1.05" marker-end="url(#arr)"/>
    <path d="M 460,281 L 506,281 L 506,154 L 522,154" fill="none" stroke="{ink}" stroke-width="1.05" marker-end="url(#arr)"/>

    <!-- Enlarged Geometric Vector Manifold (x=526..724, y=44..194) -->
    <rect x="526" y="44" width="198" height="150" rx="2.5" fill="#FAFCFF" stroke="#C6D5E8" stroke-width="0.95"/>
    <line x1="538" y1="{oy:.1f}" x2="710" y2="{oy:.1f}" stroke="#CBD5E1" stroke-width="0.9"/>
    <line x1="{ox:.1f}" y1="54" x2="{ox:.1f}" y2="184" stroke="#CBD5E1" stroke-width="0.9"/>
    <polygon points="{ox:.1f},{oy:.1f} {tx:.1f},{ty:.1f} {sx:.1f},{sy:.1f}" fill="{P['blue_f']}" fill-opacity="0.48"/>
    <line x1="{ox:.1f}" y1="{oy:.1f}" x2="{ix:.1f}" y2="{iy:.1f}" stroke="{P['gray_line']}" stroke-width="1.4" stroke-dasharray="3.5,2" marker-end="url(#arr-muted)"/>
    <line x1="{ox:.1f}" y1="{oy:.1f}" x2="{tx:.1f}" y2="{ty:.1f}" stroke="{P['blue_deep']}" stroke-width="2.3" marker-end="url(#arr-navy)"/>
    <line x1="{ox:.1f}" y1="{oy:.1f}" x2="{sx:.1f}" y2="{sy:.1f}" stroke="{P['rose_deep']}" stroke-width="2.3" marker-end="url(#arr-rose)"/>
    <path d="M {ax1:.1f},{ay1:.1f} A {r_arc},{r_arc} 0 0,0 {ax2:.1f},{ay2:.1f}" fill="none" stroke="{P['amber_deep']}" stroke-width="1.7" marker-end="url(#arr-amber)"/>
    <circle cx="{ox:.1f}" cy="{oy:.1f}" r="3.8" fill="{ink}"/>
    <text x="{tx-14:.1f}" y="{ty-6:.1f}" font-family="Times New Roman, serif" font-size="15.0" font-weight="700" font-style="italic" fill="{P['blue_deep']}">h<tspan dy="2" font-size="10.0" font-style="normal">T</tspan></text>
    <text x="{sx+5:.1f}" y="{sy+4:.1f}" font-family="Times New Roman, serif" font-size="15.0" font-weight="700" font-style="italic" fill="{P['rose_deep']}">h<tspan dy="2" font-size="10.0" font-style="normal">S</tspan></text>
    <text x="{ix+5:.1f}" y="{iy+4:.1f}" font-family="Times New Roman, serif" font-size="12.0" font-style="italic" fill="{muted}">h<tspan dy="2" font-size="8.4" font-style="normal">S</tspan><tspan dy="-5.5" font-size="8.4" font-style="normal">init</tspan></text>
    <text x="649" y="142" font-family="Times New Roman, serif" font-size="13.6" font-weight="700" fill="{P['amber_deep']}">𝒟<tspan dy="2" font-size="9.4">feat</tspan></text>

    <path d="M 724,119 L 742,119" fill="none" stroke="{ink}" stroke-width="1.1" marker-end="url(#arr)"/>

    <!-- L_feat Objective Block (y=44..194, right edge x=874) -->
    <rect x="746" y="44" width="128" height="150" rx="3" fill="{P['loss_f']}" stroke="{ink}" stroke-width="1.1"/>
    <text x="810" y="66" text-anchor="middle" font-family="Times New Roman, serif" font-size="16.2" font-weight="700" fill="{ink}">ℒ<tspan dy="2.2" font-size="11.2">feat</tspan></text>
    <line x1="754" y1="74" x2="866" y2="74" stroke="{ink}" stroke-width="0.65" stroke-opacity="0.35"/>
    <rect x="760" y="84" width="12" height="12" fill="url(#hatch-blue)" stroke="{ink}" stroke-width="0.75"/>
    <rect x="776" y="84" width="12" height="12" fill="url(#hatch-blue)" stroke="{ink}" stroke-width="0.75"/>
    <rect x="792" y="84" width="12" height="12" fill="url(#hatch-blue)" stroke="{ink}" stroke-width="0.75"/>
    <line x1="766" y1="97" x2="766" y2="107" stroke="{ink}" stroke-width="0.8" stroke-dasharray="2,1.5"/>
    <line x1="782" y1="97" x2="782" y2="107" stroke="{ink}" stroke-width="0.8" stroke-dasharray="2,1.5"/>
    <line x1="798" y1="97" x2="798" y2="107" stroke="{ink}" stroke-width="0.8" stroke-dasharray="2,1.5"/>
    <rect x="760" y="109" width="12" height="12" fill="url(#hatch-rose)" stroke="{ink}" stroke-width="0.75"/>
    <rect x="776" y="109" width="12" height="12" fill="url(#hatch-rose)" stroke="{ink}" stroke-width="0.75"/>
    <rect x="792" y="109" width="12" height="12" fill="url(#hatch-rose)" stroke="{ink}" stroke-width="0.75"/>
    <text x="838" y="107" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.0" font-weight="700" fill="{ink}">ℒ<tspan dy="2" font-size="9.6">tok</tspan></text>
    <rect x="753" y="130" width="114" height="56" rx="2" fill="#FFFFFF" stroke="{ink}" stroke-width="0.75"/>
    <text x="810" y="153" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.8" fill="{ink}">
      <tspan font-weight="700" font-style="italic">ρ<tspan dy="2" font-size="9.4" font-style="normal">i</tspan></tspan><tspan dy="-2"> 𝒟</tspan><tspan dy="2" font-size="9.4">feat</tspan><tspan dy="-2">(h</tspan><tspan dy="2" font-size="9.4">S</tspan><tspan dy="-2">, h</tspan><tspan dy="2" font-size="9.4">T</tspan><tspan dy="-2">)</tspan>
    </text>
    <text x="810" y="177" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.8" fill="{ink}">+ ℒ<tspan dy="2" font-size="9.4">tok</tspan></text>

    <!-- Section B: Verified Contrastive Distillation -->
    <text x="526" y="232" font-family="Times New Roman, serif" font-size="15.0" font-weight="700" fill="{P['amber_deep']}">B. Verified Contrastive Distillation</text>

    <!-- Dashed contrast wire at x=492 -->
    <path d="M 460,111 L 492,111 L 492,279 L 522,279" fill="none" stroke="{ink}" stroke-width="1.0" stroke-dasharray="4,2.5" marker-end="url(#arr-sm)"/>
    <circle cx="492" cy="279" r="2.3" fill="{ink}"/>
    <path d="M 492,279 L 492,357 L 522,357" fill="none" stroke="{ink}" stroke-width="1.0" stroke-dasharray="4,2.5" marker-end="url(#arr-sm)"/>

    <!-- Left column: Token JSD & Contrastive Target (x=526..658, y=244..394) -->
    <rect x="526" y="244" width="132" height="70" rx="2" fill="#FFFDF8" stroke="{ink}" stroke-width="0.95"/>
    <text x="592" y="260" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.2" font-weight="700" fill="{ink}">Token JSD <tspan font-style="italic">w<tspan dy="2" font-size="9.0" font-style="normal">tok</tspan></tspan></text>
    {"".join(bars_svg)}

    <rect x="526" y="322" width="132" height="72" rx="2" fill="#FFFDF8" stroke="{ink}" stroke-width="0.95"/>
    <text x="592" y="337" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.2" font-weight="700" fill="{ink}">Contrastive <tspan font-style="italic">p̃</tspan><tspan dy="2" font-size="9.0">T</tspan></text>
    {d_in1}
    {d_in2}
    <path d="M 578,348 L 584,348 L 584,378 L 578,378" fill="none" stroke="{ink}" stroke-width="0.9"/>
    <path d="M 584,363 L 601,363" fill="none" stroke="{ink}" stroke-width="1.05" marker-end="url(#arr-sm)"/>
    {d_out}
    <text x="627" y="388" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.8" font-style="italic" font-weight="700" fill="{P['blue_deep']}">p̃<tspan dy="2" font-size="8.8" font-style="normal">T</tspan></text>

    <path d="M 658,279 L 670,279" fill="none" stroke="{ink}" stroke-width="1.05" marker-end="url(#arr-sm)"/>
    <path d="M 658,357 L 670,357" fill="none" stroke="{ink}" stroke-width="1.05" marker-end="url(#arr-sm)"/>

    <!-- Middle: L_kd Objective Block (x=674..756, y=244..394) -->
    <rect x="674" y="244" width="82" height="150" rx="3" fill="{P['loss_f']}" stroke="{ink}" stroke-width="1.1"/>
    <text x="715" y="268" text-anchor="middle" font-family="Times New Roman, serif" font-size="16.2" font-weight="700" fill="{ink}">ℒ<tspan dy="2.2" font-size="11.2">kd</tspan></text>
    <line x1="681" y1="277" x2="749" y2="277" stroke="{ink}" stroke-width="0.65" stroke-opacity="0.35"/>
    <text x="715" y="305" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.8" fill="{ink}">ℒ<tspan dy="2" font-size="8.8">CE</tspan><tspan dy="-2">(<tspan font-style="italic">p</tspan></tspan><tspan dy="2" font-size="8.8" font-style="italic">S</tspan><tspan dy="-2">, <tspan font-style="italic">y</tspan></tspan><tspan dy="-5" font-size="8.8">*</tspan><tspan dy="5">)</tspan></text>
    <text x="715" y="336" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.8" fill="{ink}">+ <tspan font-style="italic" font-weight="700">w<tspan dy="2" font-size="8.6" font-style="normal">gate</tspan></tspan><tspan dy="-2"> </tspan><tspan font-style="italic" font-weight="700">w<tspan dy="2" font-size="8.6" font-style="normal">tok</tspan></tspan></text>
    <text x="715" y="367" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.8" fill="{ink}">𝒟<tspan dy="2" font-size="8.8">KL</tspan><tspan dy="-2">(<tspan font-style="italic">p̃</tspan></tspan><tspan dy="2" font-size="8.8">T</tspan><tspan dy="-2"> ‖ <tspan font-style="italic">p</tspan></tspan><tspan dy="2" font-size="8.8" font-style="italic">S</tspan><tspan dy="-2">)</tspan></text>

    <!-- Right: 3-Case Verify Gate (x=772..874, y=244..394) -->
    <rect x="772" y="244" width="102" height="150" rx="2.5" fill="{P['slate_f']}" stroke="{ink}" stroke-width="1.0"/>
    <g transform="translate(787,259.5) scale(1.20) translate(-787,-259.5)">{icon_shield_check(787, 259.5)}</g>
    <text x="831" y="264.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.6" font-weight="700" fill="{ink}">Verify Gate</text>
    <line x1="778" y1="272" x2="868" y2="272" stroke="{ink}" stroke-width="0.6" stroke-opacity="0.35"/>

    <rect x="777" y="279" width="92" height="27" rx="2" fill="#E6F6EF" stroke="#4CA68A" stroke-width="0.85"/>
    <text x="785" y="297" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.2" font-style="italic" font-weight="700" fill="{ink}">S</text>
    {icon_cross(797, 292.5, r=5.0)}
    <text x="807.5" y="296.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="11.0" fill="{muted}">→</text>
    <text x="818" y="297" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.2" font-style="italic" font-weight="700" fill="{ink}">T</text>
    {icon_check(831, 292.5, r=5.0)}
    <text x="854" y="297.5" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="11.4" font-weight="700" fill="{P['teal_deep']}">↑↑</text>

    <rect x="777" y="310" width="92" height="27" rx="2" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="0.8"/>
    <text x="785" y="328" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.2" font-style="italic" font-weight="700" fill="{ink}">S</text>
    {icon_check(797, 323.5, r=5.0)}
    <text x="807.5" y="327.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="11.0" fill="{muted}">→</text>
    <text x="818" y="328" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.2" font-style="italic" font-weight="700" fill="{ink}">T</text>
    {icon_check(831, 323.5, r=5.0)}
    <text x="854" y="328" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="11.2" font-weight="700" fill="{ink}">1×</text>

    <rect x="777" y="341" width="92" height="27" rx="2" fill="#FDF0F2" stroke="#E0A1AE" stroke-width="0.8"/>
    <text x="797" y="359" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.2" font-style="italic" font-weight="700" fill="{ink}">T</text>
    {icon_cross(813, 354.5, r=5.0)}
    <text x="854" y="359" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="11.2" font-weight="700" fill="{P['rose_deep']}">0×</text>

    <text x="823" y="386" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.2" font-weight="700" fill="{ink}">
      <tspan font-style="italic">w<tspan dy="1.8" font-size="8.4" font-style="normal">gate</tspan></tspan><tspan dy="-1.8" font-weight="400">, </tspan>
      <tspan font-style="italic" fill="{P['blue_deep']}">ρ<tspan dy="1.8" font-size="8.4" font-style="normal">i</tspan></tspan>
    </text>

    <path d="M 772,319 L 760,319" fill="none" stroke="{ink}" stroke-width="1.05" marker-end="url(#arr-sm)"/>
    <path d="M 823,244 L 823,198" fill="none" stroke="{ink}" stroke-width="1.05" stroke-dasharray="3.5,2" marker-end="url(#arr-sm)"/>
    <text x="833" y="226" font-family="Times New Roman, serif" font-size="13.8" font-weight="700" font-style="italic" fill="{ink}">ρ<tspan dy="2" font-size="9.4" font-style="normal">i</tspan></text>

    <!-- Joint Gradient Backprop Rail -> LoRA theta -->
    <path d="M 874,119 L 880,119 L 880,404 L 304,404 L 304,342" fill="none" stroke="{P['rose_deep']}" stroke-width="1.45" marker-end="url(#arr-rose)"/>
    <path d="M 715,394 L 715,404" fill="none" stroke="{P['rose_deep']}" stroke-width="1.45"/>
    <circle cx="715" cy="404" r="2.5" fill="{P['rose_deep']}"/>
    <rect x="518" y="395" width="152" height="17" fill="#FFFFFF"/>
    <text x="594" y="408" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.0" font-weight="700" fill="{P['rose_deep']}">
      ∇<tspan dy="2" font-size="9.0" font-style="italic">θ</tspan><tspan dy="-2">(ℒ</tspan><tspan dy="2" font-size="9.0">feat</tspan><tspan dy="-2"> + ℒ</tspan><tspan dy="2" font-size="9.0">kd</tspan><tspan dy="-2">) → </tspan><tspan font-style="italic">θ</tspan>
    </text>
  </g>

  <!-- STAGE IV: DEPLOYMENT (compact, balanced, big legible fonts!) -->
  <g id="layer-stage4">
    <text x="978" y="31" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.0" font-weight="700" fill="{P['teal_deep']}">Offline Merge</text>
    <rect x="899" y="44" width="32" height="28" rx="2" fill="{P['blue_f']}" stroke="{ink}" stroke-width="0.95"/>
    <text x="915" y="62.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.8" font-weight="700" font-style="italic" fill="{ink}">W<tspan dy="2" font-size="9.0" font-style="normal">0</tspan></text>
    <text x="939.5" y="63" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.5" font-weight="700" fill="{ink}">+</text>
    <rect x="948" y="44" width="26" height="28" rx="2" fill="{P['rose_f']}" stroke="{ink}" stroke-width="0.95"/>
    <text x="961" y="62.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.2" font-weight="700" font-style="italic" fill="{P['rose_deep']}">θ</text>
    <path d="M 978,58 L 1018,58" fill="none" stroke="{ink}" stroke-width="1.15" marker-end="url(#arr-sm)"/>
    <text x="997" y="52" text-anchor="middle" font-family="Times New Roman, serif" font-size="11.6" font-style="italic" fill="{ink}">merge</text>
    <rect x="1022" y="44" width="34" height="28" rx="2" fill="{P['teal_f']}" stroke="{ink}" stroke-width="1.05"/>
    <text x="1039" y="62.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.2" font-weight="700" font-style="italic" fill="{ink}">W′</text>

    <line x1="898" y1="86" x2="1058" y2="86" stroke="#BFE2D9" stroke-width="0.9" stroke-dasharray="3,2"/>

    <rect x="910" y="99" width="136" height="32" rx="2.5" fill="#FFFFFF" stroke="{ink}" stroke-width="1.0"/>
    <text x="978" y="120" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.4" font-weight="700" fill="{ink}">Test (<tspan font-style="italic">x, q</tspan>)</text>
    <path d="M 978,131 L 978,149" fill="none" stroke="{ink}" stroke-width="1.15" marker-end="url(#arr)"/>

    {backbone_block(894, 152, 168, "Merged", "L = 8", role="merged", merged=True)}

    <path d="M 978,266 L 978,284" fill="none" stroke="{ink}" stroke-width="1.15" marker-end="url(#arr)"/>
    <rect x="912" y="288" width="132" height="34" rx="2.5" fill="{P['teal_f']}" stroke="{ink}" stroke-width="1.05"/>
    <text x="978" y="310" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.6" font-weight="700" fill="{ink}">Answer “red”</text>

    <line x1="898" y1="337" x2="1058" y2="337" stroke="#BFE2D9" stroke-width="0.9" stroke-dasharray="3,2"/>

    <rect x="902" y="350" width="152" height="60" rx="2.5" fill="#FFFFFF" stroke="#8CB8AD" stroke-width="0.95"/>
    <g transform="translate(929,372) scale(1.28) translate(-929,-372)">{icon_bolt(929, 372)}</g>
    <text x="989" y="377" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.6" font-weight="700" fill="{P['teal_deep']}">3.4× Faster</text>
    <text x="978" y="399" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.2" fill="{ink}">Zero-Overhead Serving</text>
  </g>

  <!-- CENTERED SINGLE-ROW SEMANTIC LEGEND (13.4 px -> 6.0 pt printed!) -->
  <g id="layer-legend" transform="translate(10, 0)">
    {icon_snowflake(20, 463.5, r=4.5)}
    <rect x="30" y="458" width="12" height="11" rx="1" fill="{P['blue_f']}" stroke="{ink}" stroke-width="0.85"/>
    <text x="47" y="468" font-family="Times New Roman, serif" font-size="13.4" fill="{ink}">Frozen (<tspan font-style="italic">W</tspan>)</text>

    {icon_flame(132, 463.5)}
    <rect x="142" y="458" width="12" height="11" rx="1" fill="{P['rose_f']}" stroke="{ink}" stroke-width="0.85"/>
    <text x="159" y="468" font-family="Times New Roman, serif" font-size="13.4" fill="{ink}">LoRA (<tspan font-style="italic">θ</tspan>)</text>

    <rect x="238" y="458" width="12" height="11" rx="1" fill="{P['amber_f']}" stroke="{ink}" stroke-width="0.85" stroke-dasharray="2.5,1.5"/>
    <text x="255" y="468" font-family="Times New Roman, serif" font-size="13.4" fill="{ink}">Contrast (<tspan font-style="italic">x̃</tspan>)</text>

    <rect x="356" y="458" width="12" height="11" rx="1" fill="{P['loss_f']}" stroke="{ink}" stroke-width="0.85"/>
    <text x="373" y="468" font-family="Times New Roman, serif" font-size="13.4" fill="{ink}">Objectives (ℒ<tspan dy="2" font-size="9.0">feat</tspan><tspan dy="-2">, ℒ</tspan><tspan dy="2" font-size="9.0">kd</tspan><tspan dy="-2">)</tspan></text>

    <rect x="526" y="458" width="12" height="11" rx="1" fill="{P['teal_f']}" stroke="{ink}" stroke-width="0.85"/>
    <text x="543" y="468" font-family="Times New Roman, serif" font-size="13.4" fill="{ink}">Merged (<tspan font-style="italic">W′</tspan>)</text>

    <rect x="646" y="458" width="11" height="11" rx="1" fill="url(#hatch-blue)" stroke="{ink}" stroke-width="0.8"/>
    <rect x="660" y="458" width="11" height="11" rx="1" fill="url(#hatch-slate)" stroke="{ink}" stroke-width="0.8"/>
    <text x="677" y="468" font-family="Times New Roman, serif" font-size="13.4" fill="{ink}">Visual / Text Tokens</text>

    <line x1="822" y1="463.5" x2="848" y2="463.5" stroke="{ink}" stroke-width="1.1" stroke-dasharray="4,2.5" marker-end="url(#arr-sm)"/>
    <text x="855" y="468" font-family="Times New Roman, serif" font-size="13.4" fill="{ink}">Counterfactual / Verify</text>
  </g>
</svg>
'''


def main() -> None:
    out_svg = Path(__file__).resolve().parent / "demo_pipeline.svg"
    out_svg.write_text(build_demo_svg(), encoding="utf-8")
    print(f"Wrote demo SVG -> {out_svg}")


if __name__ == "__main__":
    main()
