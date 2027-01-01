#!/usr/bin/env python3
"""Generate Example 3: Autonomous Tool-Augmented LLM Agent (Layout C: Clean Horizontal Flow, Morphology-First).

Demonstrates Layout C in `topconf-paper-figure` upgraded with morphology-first & generous typography:
  - Concrete User Goal + crisp sales.csv table -> Hero 3D AI Researcher Robot Policy Agent
    -> Fox Tool Router dispatching to live dark Python Sandbox & Web Search (vs. crossed-out idle SQL DB)
    -> Unboxed Step Credit chart + Symbolic Exec Gate + Large borderless `ℒ_agent` (`16.0 px`)
    -> Unboxed Teal Deliverable Zone with live rising YoY Growth Plot (`+24.8% Q4`).
  - Zero box-spam, pruned edge micro-notes, generous readable formulas & labels (1080 x 504 px).
"""
from __future__ import annotations

import base64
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
    icon_fox,
    icon_shield_check,
    icon_snowflake,
    icon_student,
    standard_defs,
    tensor_slices,
)


def _img_data_uri(path: Path) -> str:
    b64 = base64.b64encode(path.read_bytes()).decode("ascii")
    mime = "image/png" if path.suffix.lower() == ".png" else "image/jpeg"
    return f"data:{mime};base64,{b64}"


def build_agent_svg() -> str:
    ink = P["ink"]
    sub = "#2C3540"
    robot_uri = _img_data_uri(Path(__file__).resolve().parent / "assets" / "agent_robot.jpg")

    # Stage I: Concrete CSV miniature table rows
    csv_rows = [
        ("Q1", "12.4M", 0.42),
        ("Q2", "14.1M", 0.56),
        ("Q3", "16.8M", 0.72),
        ("Q4", "21.0M", 0.94),
    ]
    csv_svg = []
    for i, (qtr, val, bar) in enumerate(csv_rows):
        ry = 204 + i * 19.0
        csv_svg.append(
            f'<text x="29" y="{ry+11.5}" font-family="Helvetica, Arial, sans-serif" font-size="11.4" font-weight="700" fill="{ink}">{qtr}</text>'
            f'<rect x="54" y="{ry+2.5}" width="{bar*42:.1f}" height="10" rx="1" fill="{P["blue_mid"]}" stroke="{P["blue_deep"]}" stroke-width="0.65"/>'
            f'<text x="134" y="{ry+11.5}" text-anchor="end" font-family="Times New Roman, serif" font-size="11.4" font-weight="600" fill="{sub}">{val}</text>'
        )

    # Stage III-B: Unboxed Step-Level Reward bars (Plan / Code / Run / Fix / Ans)
    step_bars = [
        ("Plan", 0.48, P["blue_mid"]),
        ("Code", 0.86, P["amber_mid"]),
        ("Run", 0.62, P["blue_mid"]),
        ("Fix", 0.95, P["amber_deep"]),
        ("Ans", 0.78, P["teal_mid"]),
    ]
    step_svg = [f'<line x1="478" y1="354" x2="646" y2="354" stroke="{ink}" stroke-width="0.95"/>']
    for i, (lbl, v, col) in enumerate(step_bars):
        bx = 486 + i * 32.0
        bh = v * 46.0
        step_svg.append(
            f'<rect x="{bx:.1f}" y="{354-bh:.1f}" width="21.0" height="{bh:.1f}" fill="{col}" stroke="{ink}" stroke-width="0.75"/>'
            f'<text x="{bx+10.5:.1f}" y="370.5" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="11.6" font-weight="700" fill="{ink}">{lbl}</text>'
        )

    # Stage IV: Live rising YoY Growth Chart Deliverable (unboxed directly on pale teal zone!)
    chart_bars = [0.34, 0.48, 0.66, 0.94]
    chart_svg = [
        f'<line x1="896" y1="196" x2="1044" y2="196" stroke="{ink}" stroke-width="1.0"/>',
        f'<line x1="896" y1="126" x2="896" y2="196" stroke="{ink}" stroke-width="1.0"/>',
    ]
    pts = []
    for i, v in enumerate(chart_bars):
        bx = 908 + i * 33.5
        bh = v * 58.0
        col = P["teal_deep"] if i == 3 else P["teal_mid"]
        chart_svg.append(
            f'<rect x="{bx:.1f}" y="{196-bh:.1f}" width="21" height="{bh:.1f}" rx="1.2" fill="{col}" stroke="{ink}" stroke-width="0.8"/>'
            f'<text x="{bx+10.5:.1f}" y="212" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="11.6" font-weight="700" fill="{sub}">Q{i+1}</text>'
        )
        pts.append((bx + 10.5, 196 - bh - 6.0))
    trend_d = " ".join(f"{'M' if i == 0 else 'L'} {px:.1f},{py:.1f}" for i, (px, py) in enumerate(pts))
    chart_svg.append(f'<path d="{trend_d}" fill="none" stroke="{P["rose_deep"]}" stroke-width="1.9"/>')
    for px, py in pts:
        chart_svg.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="3.0" fill="#FFFFFF" stroke="{P["rose_deep"]}" stroke-width="1.35"/>')

    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="504" viewBox="0 0 1080 504">
  <defs>
    {standard_defs()}
    <clipPath id="clip-hero-robot"><rect x="197" y="48" width="124" height="124" rx="4"/></clipPath>
  </defs>
  <rect width="1080" height="504" fill="#FFFFFF"/>

  <!-- LAYER 0: CLEAN 4-ZONE HORIZONTAL FRAME (Layout C — Morphology-First!) -->
  <g id="layer-frame">
    <rect x="872" y="10" width="196" height="432" fill="#F4FBF8"/>
    <rect x="12" y="10" width="1056" height="432" rx="3" fill="none" stroke="{ink}" stroke-width="1.05" stroke-dasharray="5,3"/>
    <line x1="152" y1="10" x2="152" y2="442" stroke="{ink}" stroke-width="0.95" stroke-dasharray="4,3"/>
    <line x1="444" y1="10" x2="444" y2="442" stroke="{ink}" stroke-width="0.95" stroke-dasharray="4,3"/>
    <line x1="872" y1="10" x2="872" y2="442" stroke="{ink}" stroke-width="1.25" stroke-dasharray="6,3.5"/>

    <text x="82" y="464" text-anchor="middle" font-family="Times New Roman, serif" font-size="16.0" font-weight="700" fill="{ink}">(I) Task &amp; Data</text>
    <text x="298" y="464" text-anchor="middle" font-family="Times New Roman, serif" font-size="16.0" font-weight="700" fill="{ink}">(II) ReAct Policy Agent</text>
    <text x="658" y="464" text-anchor="middle" font-family="Times New Roman, serif" font-size="16.0" font-weight="700" fill="{ink}">(III) Tool Sandbox &amp; Credit Verifier</text>
    <text x="970" y="464" text-anchor="middle" font-family="Times New Roman, serif" font-size="16.0" font-weight="700" fill="{ink}">(IV) Deliverable</text>
  </g>

  <!-- STAGE I: CONCRETE USER TASK + SALES.CSV TABLE (UNBOXED RUBRIC TAG!) -->
  <g id="layer-stage1">
    <rect x="22" y="34" width="120" height="100" rx="2.5" fill="#FAFBFC" stroke="{ink}" stroke-width="1.0"/>
    <g transform="translate(42,56) scale(1.48) translate(-42,-56)">{icon_student(42, 56)}</g>
    <text x="96" y="61" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="13.0" font-weight="700" fill="{ink}">Goal</text>
    <line x1="30" y1="73" x2="134" y2="73" stroke="#CBD5E1" stroke-width="0.75"/>
    <text x="82" y="96" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.6" font-style="italic" font-weight="600" fill="{ink}">“Analyze Q4</text>
    <text x="82" y="116" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.6" font-style="italic" font-weight="600" fill="{ink}">YoY growth”</text>

    <!-- Concrete File Artifact (sales.csv) -->
    <rect x="22" y="170" width="120" height="118" rx="2.5" fill="#FFFFFF" stroke="{ink}" stroke-width="1.0"/>
    <rect x="22" y="170" width="120" height="24" rx="2" fill="{P['blue_f']}" stroke="{ink}" stroke-width="0.9"/>
    <text x="82" y="186.5" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="12.2" font-weight="700" fill="{P['blue_deep']}">sales.csv (s₀)</text>
    {"".join(csv_svg)}

    <!-- Clean Minimal Unit-Test Rubric Tag -->
    <line x1="28" y1="336" x2="136" y2="336" stroke="#CBD5E1" stroke-width="0.85" stroke-dasharray="3,2"/>
    <text x="82" y="364" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.0" font-weight="700" fill="{ink}">Unit Tests <tspan font-style="italic">r<tspan dy="-4.5" font-size="10.0" font-style="normal">*</tspan></tspan></text>
    <text x="82" y="384" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.6" font-style="italic" fill="{sub}">(verify only)</text>

    <!-- Orthogonal routing into Agent -->
    <path d="M 142,84 L 158,84 L 158,150 L 170,150" fill="none" stroke="{ink}" stroke-width="1.2" marker-end="url(#arr)"/>
    <path d="M 142,229 L 158,229 L 158,180 L 170,180" fill="none" stroke="{ink}" stroke-width="1.2" marker-end="url(#arr)"/>

    <!-- Rubric bypass rail -> cleanly into Exec Gate right edge (zero crossings!) -->
    <path d="M 82,394 L 82,432 L 864,432 L 864,323 L 860,323" fill="none" stroke="{ink}" stroke-width="1.15" stroke-dasharray="4.5,3" marker-end="url(#arr-sm)"/>
  </g>

  <!-- STAGE II: HERO 3D ROBOT POLICY AGENT (CLEAN, BIG FONTS, ZERO BOX CLUTTER!) -->
  <g id="layer-stage2">
    <rect x="174" y="24" width="170" height="346" rx="3.5" fill="#FFFFFF" stroke="{ink}" stroke-width="1.1" stroke-dasharray="5,2.5,1.5,2.5"/>
    <text x="252" y="44" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="13.8" font-weight="700" fill="{P['blue_deep']}">LLM Policy Core</text>
    {icon_snowflake(329, 39, r=5.4)}

    <!-- HUGE CRISP 3D ROBOT VISUAL HERO -->
    <image href="{robot_uri}" x="197" y="48" width="124" height="124" preserveAspectRatio="xMidYMid meet" clip-path="url(#clip-hero-robot)"/>

    <!-- Plan & Reason Policy Strip -->
    <rect x="186" y="178" width="146" height="56" rx="2.5" fill="{P['blue_f']}" stroke="{ink}" stroke-width="1.0"/>
    <text x="259" y="199" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="12.2" font-weight="700" fill="{ink}">Plan &amp; Reason</text>
    <line x1="196" y1="206" x2="322" y2="206" stroke="{ink}" stroke-width="0.55" stroke-opacity="0.3"/>
    <text x="259" y="225" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.6" font-weight="700" font-style="italic" fill="{ink}">π<tspan dy="2.2" font-size="9.8">θ</tspan><tspan dy="-2.2">(a</tspan><tspan dy="2.2" font-size="9.8" font-style="normal">t</tspan><tspan dy="-2.2"> | s</tspan><tspan dy="2.2" font-size="9.8" font-style="normal">t</tspan><tspan dy="-2.2">, M)</tspan></text>

    <!-- Episodic Memory M -->
    <rect x="186" y="248" width="146" height="54" rx="2.5" fill="{P['amber_f']}" stroke="{P['amber_deep']}" stroke-width="0.95"/>
    <text x="259" y="269" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="12.2" font-weight="700" fill="{P['amber_deep']}">Memory M</text>
    <text x="259" y="291" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.8" font-style="italic" fill="{ink}">(a<tspan dy="2" font-size="9.2" font-style="normal">1</tspan><tspan dy="-2">, o</tspan><tspan dy="2" font-size="9.2" font-style="normal">1</tspan><tspan dy="-2">) … (a</tspan><tspan dy="2" font-size="9.2" font-style="normal">t</tspan><tspan dy="-2">, o</tspan><tspan dy="2" font-size="9.2" font-style="normal">t</tspan><tspan dy="-2">)</tspan></text>

    <!-- Trainable Policy Adapter θ -->
    <rect x="186" y="318" width="146" height="36" rx="2.5" fill="{P['rose_f']}" stroke="{P['rose_deep']}" stroke-width="1.0"/>
    <text x="250" y="341" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.6" font-weight="700" fill="{P['rose_deep']}">Policy LoRA <tspan font-style="italic">θ</tspan></text>
    {icon_flame(317, 336)}

    <!-- Action slices a_t -->
    <path d="M 344,116 L 364,116" fill="none" stroke="{ink}" stroke-width="1.2" marker-end="url(#arr-sm)"/>
    {tensor_slices(368, 100, 58, 32, P["rose_f"],
                   f'<text x="397" y="121.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.8" font-weight="700" font-style="italic" fill="{ink}">a<tspan dy="2.2" font-size="10.4" font-style="normal">t</tspan></text>')}

    <!-- Observation slices o_t returning directly to Memory M -->
    {tensor_slices(368, 259, 58, 32, P["amber_f"],
                   f'<text x="397" y="280.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.8" font-weight="700" font-style="italic" fill="{ink}">o<tspan dy="2.2" font-size="10.4" font-style="normal">t</tspan></text>',
                   dash="3,2")}
    <path d="M 368,275 L 336,275" fill="none" stroke="{ink}" stroke-width="1.15" stroke-dasharray="4,2.5" marker-end="url(#arr-sm)"/>
  </g>

  <!-- STAGE III: TOOL SANDBOX (TOP) & UNBOXED CREDIT + GATE + LARGE FORMULA (BOTTOM) -->
  <g id="layer-stage3">
    <line x1="464" y1="214" x2="858" y2="214" stroke="#CBD5E1" stroke-width="0.95" stroke-dasharray="4,3"/>

    <!-- A. ADAPTIVE TOOL SANDBOX -->
    <text x="466" y="32" font-family="Times New Roman, serif" font-size="16.0" font-weight="700" fill="{P['blue_deep']}">A. Adaptive Tool Sandbox</text>
    <path d="M 432,116 L 474,116" fill="none" stroke="{ink}" stroke-width="1.2" marker-end="url(#arr)"/>

    <!-- Prominent Clever Fox Tool Router -->
    <rect x="478" y="62" width="104" height="108" rx="3" fill="#FFFDF8" stroke="{ink}" stroke-width="1.0"/>
    {icon_fox(530, 92, scale=1.60)}
    <text x="530" y="130" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.0" font-weight="700" fill="{ink}">Tool Router</text>
    <text x="530" y="152" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.6" font-style="italic" font-weight="700" fill="{P['amber_deep']}">select(a<tspan dy="2" font-size="9.0" font-style="normal">t</tspan><tspan dy="-2">)</tspan></text>

    <!-- Tool 1: Python Code Sandbox (Active — dark terminal!) -->
    <rect x="618" y="44" width="184" height="50" rx="2.5" fill="{P['rose_f']}" stroke="{P['rose_deep']}" stroke-width="1.05"/>
    <rect x="626" y="51" width="48" height="36" rx="1.5" fill="#1E293B" stroke="{ink}" stroke-width="0.8"/>
    <text x="630" y="64" font-family="Courier New, monospace" font-size="9.2" font-weight="700" fill="#38BDF8">&gt;&gt; df</text>
    <text x="630" y="78" font-family="Courier New, monospace" font-size="9.2" font-weight="700" fill="#4ADE80">.plot()</text>
    <text x="738" y="66" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="13.0" font-weight="700" fill="{P['rose_deep']}">Python Sandbox</text>
    <text x="738" y="84" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.6" font-style="italic" fill="{ink}">Execute &amp; trace</text>

    <!-- Tool 2: Web Search (Active — mini browser!) -->
    <rect x="618" y="102" width="184" height="46" rx="2.5" fill="{P['rose_f']}" stroke="{P['rose_deep']}" stroke-width="1.05"/>
    <rect x="626" y="109" width="48" height="32" rx="1.5" fill="#FFFFFF" stroke="{ink}" stroke-width="0.8"/>
    <rect x="626" y="109" width="48" height="8" rx="1" fill="{P['blue_mid']}" stroke="{ink}" stroke-width="0.6"/>
    <line x1="632" y1="124" x2="668" y2="124" stroke="{P['blue_deep']}" stroke-width="1.5"/>
    <line x1="632" y1="132" x2="660" y2="132" stroke="{P['gray_line']}" stroke-width="1.3"/>
    <text x="738" y="123" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="13.0" font-weight="700" fill="{P['rose_deep']}">Web / API Search</text>
    <text x="738" y="140" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.4" font-style="italic" fill="{ink}">Retrieve schema</text>

    <!-- Tool 3: Crossed-out Idle SQL DB -->
    <rect x="618" y="156" width="184" height="34" rx="2.5" fill="#F8FAFC" stroke="{P['gray_line']}" stroke-width="0.9" stroke-dasharray="3.5,2"/>
    <line x1="626" y1="162" x2="794" y2="184" stroke="#CBD5E1" stroke-width="0.95"/>
    <line x1="794" y1="162" x2="626" y2="184" stroke="#CBD5E1" stroke-width="0.95"/>
    <text x="710" y="178" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="12.2" font-weight="600" fill="#64748B">SQL / Vector DB (idle)</text>

    <!-- Dispatch wires -->
    <path d="M 582,116 L 600,116 L 600,69 L 614,69" fill="none" stroke="{P['rose_deep']}" stroke-width="1.35" marker-end="url(#arr-rose)"/>
    <path d="M 600,116 L 600,125 L 614,125" fill="none" stroke="{P['rose_deep']}" stroke-width="1.35" marker-end="url(#arr-rose)"/>
    <path d="M 600,116 L 600,173 L 614,173" fill="none" stroke="{P['gray_line']}" stroke-width="0.9" stroke-dasharray="2.5,2"/>

    <!-- Output join -> Deliverable + Observation loop back to Memory -->
    <path d="M 802,69 L 826,69 L 826,125 L 802,125" fill="none" stroke="{ink}" stroke-width="1.15"/>
    <circle cx="826" cy="97" r="2.8" fill="{ink}"/>
    <path d="M 826,97 L 890,97" fill="none" stroke="{ink}" stroke-width="1.3" marker-end="url(#arr)"/>
    <text x="853" y="89" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.2" font-style="italic" font-weight="700" fill="{P['teal_deep']}">done</text>

    <!-- Feedback rail returning o_t to Memory M (y=275) + tapping Step Credit (y=325) -->
    <path d="M 826,125 L 826,202 L 458,202 L 458,275 L 432,275" fill="none" stroke="{ink}" stroke-width="1.15" stroke-dasharray="4,2.5" marker-end="url(#arr-sm)"/>
    <circle cx="458" cy="275" r="2.5" fill="{ink}"/>
    <path d="M 458,275 L 458,325 L 470,325" fill="none" stroke="{ink}" stroke-width="1.1" stroke-dasharray="3.5,2" marker-end="url(#arr-sm)"/>

    <!-- B. STEP-LEVEL CREDIT & VERIFIER (UNBOXED, LARGE FONTS!) -->
    <text x="466" y="238" font-family="Times New Roman, serif" font-size="16.0" font-weight="700" fill="{P['amber_deep']}">B. Step Credit &amp; Execution Verifier</text>

    <!-- Left Pillar: Unboxed Step Credit Bars -->
    <text x="562" y="264" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.8" font-weight="700" fill="{ink}">Step Credit <tspan font-style="italic">w<tspan dy="2" font-size="9.6" font-style="normal">step</tspan></tspan></text>
    {"".join(step_svg)}

    <line x1="664" y1="252" x2="664" y2="374" stroke="#E5D5BE" stroke-width="0.9" stroke-dasharray="3,2"/>

    <!-- Right Pillar: Compact Symbolic 3-Row Exec Gate -->
    <g transform="translate(696,264) scale(1.26) translate(-696,-264)">{icon_shield_check(696, 264)}</g>
    <text x="716" y="269.5" font-family="Times New Roman, serif" font-size="15.0" font-weight="700" fill="{ink}">Exec Gate (<tspan font-style="italic">r<tspan dy="-4" font-size="9.8" font-style="normal">*</tspan></tspan><tspan dy="4">)</tspan></text>

    <rect x="682" y="280" width="174" height="25" rx="2" fill="#E6F6EF" stroke="#4CA68A" stroke-width="0.9"/>
    {icon_check(700, 292.5, r=5.2)}
    <text x="778" y="297.5" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="13.2" font-weight="700" fill="{P['teal_deep']}">Pass · ↑↑ Boost</text>

    <rect x="682" y="311" width="174" height="25" rx="2" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="0.85"/>
    {icon_check(700, 323.5, r=5.2)}
    <text x="778" y="328.5" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="13.2" font-weight="700" fill="{ink}">Retry · 1× Keep</text>

    <rect x="682" y="342" width="174" height="25" rx="2" fill="#FDF0F2" stroke="#E0A1AE" stroke-width="0.85"/>
    {icon_cross(700, 354.5, r=5.2)}
    <text x="778" y="359.5" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="13.2" font-weight="700" fill="{P['rose_deep']}">Fail · 0× Block</text>

    <!-- Generous Borderless Lavender Policy Objective Strip (16.0 px!) -->
    <rect x="464" y="384" width="394" height="38" rx="2.5" fill="{P['loss_f']}"/>
    <text x="661" y="409" text-anchor="middle" font-family="Times New Roman, serif" font-size="16.0" font-weight="700" fill="{ink}">
      ℒ<tspan dy="2.2" font-size="10.4">agent</tspan><tspan dy="-2.2"> = </tspan><tspan font-weight="400">ℒ</tspan><tspan dy="2.2" font-size="10.2" font-weight="400">SFT</tspan><tspan dy="-2.2" font-weight="400">(τ</tspan><tspan dy="-4.4" font-size="10.0" font-weight="400">+</tspan><tspan dy="4.4" font-weight="400">) + </tspan><tspan font-style="italic">w<tspan dy="2.2" font-size="9.8" font-style="normal">step</tspan></tspan><tspan dy="-2.2" font-weight="400"> ℒ</tspan><tspan dy="2.2" font-size="10.2" font-weight="400">RL</tspan><tspan dy="-2.2" font-weight="400"> + 𝒟</tspan><tspan dy="2.2" font-size="10.2" font-weight="400">KL</tspan><tspan dy="-2.2" font-weight="400">(<tspan font-style="italic">π</tspan></tspan><tspan dy="2.2" font-size="10.0" font-style="italic" font-weight="400">θ</tspan><tspan dy="-2.2" font-weight="400">‖<tspan font-style="italic">π</tspan></tspan><tspan dy="2.2" font-size="9.8" font-weight="400">ref</tspan><tspan dy="-2.2" font-weight="400">)</tspan>
    </text>

    <!-- Rose Gradient Rail updating Policy LoRA θ directly (label safely inside Stage II/III without crossing divider!) -->
    <path d="M 464,403 L 259,403 L 259,358" fill="none" stroke="{P['rose_deep']}" stroke-width="1.5" marker-end="url(#arr-rose)"/>
    <rect x="296" y="393" width="136" height="19" fill="#FFFFFF"/>
    <text x="364" y="407.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.8" font-weight="700" fill="{P['rose_deep']}">∇<tspan dy="2" font-size="9.2" font-style="italic">θ</tspan><tspan dy="-2">ℒ</tspan><tspan dy="2" font-size="9.2">agent</tspan><tspan dy="-2"> → </tspan><tspan font-style="italic">θ</tspan></text>
  </g>

  <!-- STAGE IV: UNBOXED VERIFIED DELIVERABLE -->
  <g id="layer-stage4">
    <text x="970" y="34" text-anchor="middle" font-family="Times New Roman, serif" font-size="16.2" font-weight="700" fill="{P['teal_deep']}">Verified Output</text>

    <!-- Live Unboxed Growth Chart Deliverable -->
    <text x="970" y="70" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="13.0" font-weight="700" fill="{sub}">YoY Growth Plot</text>
    <text x="970" y="102" text-anchor="middle" font-family="Times New Roman, serif" font-size="19.0" font-weight="700" fill="{P['teal_deep']}">+24.8% Q4</text>
    {"".join(chart_svg)}

    <path d="M 970,224 L 970,248" fill="none" stroke="{ink}" stroke-width="1.25" marker-end="url(#arr)"/>

    <!-- Clean Grounded Answer Card -->
    <rect x="890" y="252" width="160" height="72" rx="2.5" fill="{P['teal_f']}" stroke="{P['teal_deep']}" stroke-width="1.05"/>
    <text x="970" y="277" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.6" font-weight="700" fill="{ink}">Grounded Answer</text>
    <text x="970" y="298" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.0" font-style="italic" fill="{ink}">“Q4 rose +24.8%</text>
    <text x="970" y="315" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.0" font-style="italic" fill="{ink}">via code trace”</text>

    <line x1="890" y1="348" x2="1050" y2="348" stroke="#BFE2D9" stroke-width="1.0" stroke-dasharray="3,2"/>

    <!-- Unboxed Tool-Grounded Footer -->
    <g transform="translate(904,379) scale(1.36) translate(-904,-379)">{icon_bolt(904, 379)}</g>
    <text x="980" y="384" text-anchor="middle" font-family="Times New Roman, serif" font-size="16.4" font-weight="700" fill="{P['teal_deep']}">Tool-Grounded</text>
    <text x="970" y="408" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="12.2" font-weight="600" fill="{sub}">3-Step Autonomous Loop</text>
  </g>

  <!-- CENTERED SINGLE-ROW SEMANTIC LEGEND (14.2 px!) -->
  <g id="layer-legend" transform="translate(36, 0)">
    {icon_snowflake(18, 488.5, r=4.6)}
    <rect x="28" y="482.5" width="12.5" height="11.5" rx="1" fill="{P['blue_f']}" stroke="{ink}" stroke-width="0.85"/>
    <text x="45.5" y="493" font-family="Times New Roman, serif" font-size="14.2" fill="{ink}">Frozen LLM / Data</text>

    {icon_flame(174, 488.5)}
    <rect x="184" y="482.5" width="12.5" height="11.5" rx="1" fill="{P['rose_f']}" stroke="{P['rose_deep']}" stroke-width="0.85"/>
    <text x="201.5" y="493" font-family="Times New Roman, serif" font-size="14.2" fill="{ink}">Policy θ / Active Tools</text>

    <rect x="358" y="482.5" width="12.5" height="11.5" rx="1" fill="{P['amber_f']}" stroke="{P['amber_deep']}" stroke-width="0.85"/>
    <text x="375.5" y="493" font-family="Times New Roman, serif" font-size="14.2" fill="{ink}">Memory / Credit</text>

    <rect x="498" y="482.5" width="12.5" height="11.5" rx="1" fill="{P['loss_f']}" stroke="{P['loss_deep']}" stroke-width="0.85"/>
    <text x="515.5" y="493" font-family="Times New Roman, serif" font-size="14.2" fill="{ink}">Objective (ℒ)</text>

    <rect x="624" y="482.5" width="12.5" height="11.5" rx="1" fill="{P['teal_f']}" stroke="{P['teal_deep']}" stroke-width="0.85"/>
    <text x="641.5" y="493" font-family="Times New Roman, serif" font-size="14.2" fill="{ink}">Verified Output</text>

    <line x1="762" y1="488.5" x2="790" y2="488.5" stroke="{ink}" stroke-width="1.15" stroke-dasharray="4,2.5" marker-end="url(#arr-sm)"/>
    <text x="797" y="493" font-family="Times New Roman, serif" font-size="14.2" fill="{ink}">Feedback / Verify</text>
  </g>
</svg>
'''


def main() -> None:
    out_svg = Path(__file__).resolve().parent / "agent_pipeline.svg"
    out_svg.write_text(build_agent_svg(), encoding="utf-8")
    print(f"Wrote agent SVG (Layout C) -> {out_svg}")


if __name__ == "__main__":
    main()
