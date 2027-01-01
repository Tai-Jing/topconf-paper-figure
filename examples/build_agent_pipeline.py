#!/usr/bin/env python3
"""Generate Example 3: Autonomous Tool-Augmented LLM Agent with Verifiable Reasoning.

High-impact conference diagram showcasing:
  - Hero 3D AI researcher robot mascot embedded cleanly as the Agent Planner visual anchor
  - Concrete user task + real tabular file artifact (sales.csv) + executable Code/Web tool sandboxes
  - Crisp v1.0 pure-vector technical grammar (#1A1A1A linework, 1-to-1 semantic palette, zero <filter>)
  - Large readable print-scale fonts (>= 11.0 px micro-labels, 13.5-16 px main labels on 1080x480 canvas)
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
    ink, muted = P["ink"], P["muted"]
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
        ry = 186 + i * 16.5
        csv_svg.append(
            f'<text x="34" y="{ry+10}" font-family="Helvetica, Arial, sans-serif" font-size="10.4" font-weight="700" fill="{ink}">{qtr}</text>'
            f'<rect x="57" y="{ry+2}" width="{bar*42:.1f}" height="8.5" rx="1" fill="{P["blue_mid"]}" stroke="{P["blue_deep"]}" stroke-width="0.6"/>'
            f'<text x="128" y="{ry+10}" text-anchor="end" font-family="Times New Roman, serif" font-size="10.4" fill="{muted}">{val}</text>'
        )

    # Stage III-B: Step-Level Reward bars (Plan / Code / Run / Fix / Ans)
    step_bars = [
        ("Plan", 0.48, P["blue_mid"]),
        ("Code", 0.86, P["amber_mid"]),
        ("Run", 0.62, P["blue_mid"]),
        ("Fix", 0.95, P["amber_deep"]),
        ("Ans", 0.78, P["teal_mid"]),
    ]
    step_svg = [f'<line x1="486" y1="322" x2="626" y2="322" stroke="{ink}" stroke-width="0.9"/>']
    for i, (lbl, v, col) in enumerate(step_bars):
        bx = 492 + i * 26.5
        bh = v * 40.0
        step_svg.append(
            f'<rect x="{bx:.1f}" y="{322-bh:.1f}" width="17.5" height="{bh:.1f}" fill="{col}" stroke="{ink}" stroke-width="0.75"/>'
            f'<text x="{bx+8.75:.1f}" y="337" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.6" font-weight="600" fill="{ink}">{lbl}</text>'
        )

    # Stage IV: Miniature vivid YoY growth chart deliverable
    chart_bars = [0.34, 0.48, 0.66, 0.94]
    chart_svg = [
        f'<line x1="908" y1="184" x2="1038" y2="184" stroke="{ink}" stroke-width="0.9"/>',
        f'<line x1="908" y1="126" x2="908" y2="184" stroke="{ink}" stroke-width="0.9"/>',
    ]
    pts = []
    for i, v in enumerate(chart_bars):
        bx = 918 + i * 29.0
        bh = v * 48.0
        col = P["teal_deep"] if i == 3 else P["teal_mid"]
        chart_svg.append(
            f'<rect x="{bx:.1f}" y="{184-bh:.1f}" width="18" height="{bh:.1f}" rx="1" fill="{col}" stroke="{ink}" stroke-width="0.75"/>'
            f'<text x="{bx+9:.1f}" y="197" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.2" fill="{muted}">Q{i+1}</text>'
        )
        pts.append((bx + 9.0, 184 - bh - 5.0))
    trend_d = " ".join(f"{'M' if i == 0 else 'L'} {px:.1f},{py:.1f}" for i, (px, py) in enumerate(pts))
    chart_svg.append(f'<path d="{trend_d}" fill="none" stroke="{P["rose_deep"]}" stroke-width="1.6"/>')
    for px, py in pts:
        chart_svg.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="2.6" fill="#FFFFFF" stroke="{P["rose_deep"]}" stroke-width="1.2"/>')

    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="480" viewBox="0 0 1080 480">
  <defs>
    {standard_defs()}
    <clipPath id="clip-hero-robot"><rect x="203" y="46" width="120" height="120" rx="4"/></clipPath>
  </defs>
  <rect width="1080" height="480" fill="#FFFFFF"/>

  <!-- LAYER 0: 4-STAGE DASHED MACRO FRAME -->
  <g id="layer-frame">
    <rect x="878" y="8" width="192" height="422" fill="#F5FBF9"/>
    <rect x="10" y="8" width="1060" height="422" fill="none" stroke="{ink}" stroke-width="1.05" stroke-dasharray="5,3"/>
    <line x1="154" y1="8" x2="154" y2="430" stroke="{ink}" stroke-width="0.95" stroke-dasharray="4,3"/>
    <line x1="448" y1="8" x2="448" y2="430" stroke="{ink}" stroke-width="0.95" stroke-dasharray="4,3"/>
    <line x1="878" y1="8" x2="878" y2="430" stroke="{ink}" stroke-width="1.25" stroke-dasharray="6,3.5"/>

    <text x="82" y="449" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.4" font-weight="700" fill="{ink}">(I) User Task &amp; Data</text>
    <text x="301" y="449" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.4" font-weight="700" fill="{ink}">(II) Autonomous LLM Agent</text>
    <text x="663" y="449" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.4" font-weight="700" fill="{ink}">(III) Tool Sandbox &amp; Policy Verification</text>
    <text x="974" y="449" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.4" font-weight="700" fill="{ink}">(IV) Deliverable</text>
  </g>

  <!-- STAGE I: CONCRETE USER TASK + CSV DATA + TASK RUBRIC -->
  <g id="layer-stage1">
    <!-- User Prompt Card -->
    <rect x="22" y="34" width="120" height="92" rx="2.5" fill="#FAFBFC" stroke="{ink}" stroke-width="1.0"/>
    <g transform="translate(41,53) scale(1.42) translate(-41,-53)">{icon_student(41, 53)}</g>
    <text x="94" y="57" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="12.2" font-weight="700" fill="{ink}">User Goal</text>
    <line x1="30" y1="68" x2="134" y2="68" stroke="#CBD5E1" stroke-width="0.7"/>
    <text x="82" y="88" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.4" font-style="italic" fill="{ink}">“Analyze Q4 sales</text>
    <text x="82" y="106" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.4" font-style="italic" fill="{ink}">&amp; plot YoY growth”</text>

    <!-- Concrete File Artifact (sales.csv miniature table) -->
    <rect x="22" y="156" width="120" height="106" rx="2.5" fill="#FFFFFF" stroke="{ink}" stroke-width="1.0"/>
    <rect x="22" y="156" width="120" height="22" rx="2" fill="{P['blue_f']}" stroke="{ink}" stroke-width="0.9"/>
    <text x="82" y="171" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="11.2" font-weight="700" fill="{P['blue_deep']}">sales.csv (env s₀)</text>
    {"".join(csv_svg)}

    <!-- Offline Verifier Rubric -->
    <rect x="22" y="324" width="120" height="48" rx="2.5" fill="{P['slate_f']}" stroke="{ink}" stroke-width="1.0"/>
    <text x="82" y="346" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.8" font-weight="700" fill="{ink}">Unit Tests <tspan font-style="italic">r<tspan dy="-4" font-size="9.4" font-style="normal">*</tspan></tspan></text>
    <text x="82" y="364" text-anchor="middle" font-family="Times New Roman, serif" font-size="11.4" font-style="italic" fill="{muted}">Execution check</text>

    <!-- Orthogonal routing into Agent -->
    <path d="M 142,80 L 160,80 L 160,148 L 172,148" fill="none" stroke="{ink}" stroke-width="1.1" marker-end="url(#arr)"/>
    <path d="M 142,209 L 160,209 L 160,174 L 172,174" fill="none" stroke="{ink}" stroke-width="1.1" marker-end="url(#arr)"/>

    <!-- Rubric bypass rail -> Execution Gate -->
    <path d="M 82,372 L 82,418 L 810,418 L 810,398" fill="none" stroke="{ink}" stroke-width="1.1" stroke-dasharray="5,3" marker-end="url(#arr)"/>
    <rect x="178" y="409" width="186" height="17" fill="#FFFFFF"/>
    <text x="271" y="421.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.6" font-style="italic" fill="{ink}">Test rubric r* (verify only)</text>
  </g>

  <!-- STAGE II: HERO ROBOT AGENT PLANNER (HIGH VISUAL IMPACT CENTERPIECE!) -->
  <g id="layer-stage2">
    <!-- Outer Agent Policy Container -->
    <rect x="176" y="24" width="174" height="330" rx="3.5" fill="#FFFFFF" stroke="{ink}" stroke-width="1.1" stroke-dasharray="5,2.5,1.5,2.5"/>
    <text x="255" y="43" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="13.2" font-weight="700" fill="{P['blue_deep']}">ReAct Policy Agent</text>
    {icon_snowflake(335, 38, r=5.4)}

    <!-- BIG CRISP 3D ROBOT MASCOT VISUAL ANCHOR -->
    <image href="{robot_uri}" x="203" y="46" width="120" height="120" preserveAspectRatio="xMidYMid meet" clip-path="url(#clip-hero-robot)"/>

    <!-- Thought -> Action Core Block (tight symmetric padding!) -->
    <rect x="188" y="170" width="150" height="58" rx="2.5" fill="{P['blue_f']}" stroke="{ink}" stroke-width="1.0"/>
    <rect x="195" y="176" width="136" height="21" rx="1.5" fill="#FFFFFF" stroke="{ink}" stroke-width="0.7"/>
    <text x="263" y="190.5" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="11.4" font-weight="700" fill="{ink}">Plan &amp; Reason</text>
    <rect x="195" y="201" width="136" height="21" rx="1.5" fill="{P['blue_mid']}" stroke="{ink}" stroke-width="0.7"/>
    <text x="263" y="215.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.0" font-weight="700" font-style="italic" fill="{ink}">π<tspan dy="2" font-size="9.0">θ</tspan><tspan dy="-2">(a</tspan><tspan dy="2" font-size="9.0" font-style="normal">t</tspan><tspan dy="-2"> | s</tspan><tspan dy="2" font-size="9.0" font-style="normal">t</tspan><tspan dy="-2">, M)</tspan></text>

    <!-- Episodic Memory & Reflection Strip (receives o_t directly!) -->
    <rect x="188" y="240" width="150" height="52" rx="2.2" fill="{P['amber_f']}" stroke="{ink}" stroke-width="0.95"/>
    <text x="263" y="260" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="11.6" font-weight="700" fill="{P['amber_deep']}">Episodic Memory M</text>
    <text x="263" y="280" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.6" font-style="italic" fill="{ink}">(a<tspan dy="2" font-size="8.6" font-style="normal">1</tspan><tspan dy="-2">, o</tspan><tspan dy="2" font-size="8.6" font-style="normal">1</tspan><tspan dy="-2">) → … → (a</tspan><tspan dy="2" font-size="8.6" font-style="normal">t</tspan><tspan dy="-2">, o</tspan><tspan dy="2" font-size="8.6" font-style="normal">t</tspan><tspan dy="-2">)</tspan></text>

    <!-- Trainable LoRA Policy Adapter Pill (bottom of Agent, directly receives gradient rail!) -->
    <rect x="192" y="306" width="142" height="32" rx="2.2" fill="{P['rose_f']}" stroke="{P['rose_deep']}" stroke-width="0.95"/>
    <text x="254" y="326.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.4" font-weight="700" fill="{P['rose_deep']}">Policy Adapter <tspan font-style="italic">θ</tspan></text>
    {icon_flame(319, 322)}

    <!-- Action output slices a_t -->
    <path d="M 350,114 L 368,114" fill="none" stroke="{ink}" stroke-width="1.15" marker-end="url(#arr-sm)"/>
    {tensor_slices(372, 98, 58, 32, P["rose_f"],
                   f'<text x="401" y="119" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.8" font-weight="700" font-style="italic" fill="{ink}">a<tspan dy="2" font-size="10.0" font-style="normal">t</tspan></text>')}

    <!-- Observation feedback slices o_t returning directly into Episodic Memory M -->
    {tensor_slices(372, 250, 58, 32, P["amber_f"],
                   f'<text x="401" y="271" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.8" font-weight="700" font-style="italic" fill="{ink}">o<tspan dy="2" font-size="10.0" font-style="normal">t</tspan></text>',
                   dash="3,2")}
    <path d="M 372,266 L 342,266" fill="none" stroke="{ink}" stroke-width="1.1" stroke-dasharray="4,2.5" marker-end="url(#arr-sm)"/>
  </g>

  <!-- STAGE III: TOOL SANDBOX (TOP) & POLICY VERIFICATION (BOTTOM) -->
  <g id="layer-stage3">
    <line x1="478" y1="210" x2="866" y2="210" stroke="#CBD5E1" stroke-width="0.95" stroke-dasharray="4,3"/>

    <!-- ==================== A. MULTI-TOOL EXECUTION SANDBOX ==================== -->
    <text x="478" y="30" font-family="Times New Roman, serif" font-size="15.4" font-weight="700" fill="{P['blue_deep']}">A. Adaptive Tool Dispatch &amp; Execution Sandbox</text>

    <!-- Forward wire a_t -> Tool Router -->
    <path d="M 436,114 L 486,114" fill="none" stroke="{ink}" stroke-width="1.15" marker-end="url(#arr)"/>

    <!-- Tool Router with prominent Clever Fox Mascot -->
    <rect x="490" y="60" width="106" height="108" rx="3" fill="#FFFDF8" stroke="{ink}" stroke-width="1.0"/>
    {icon_fox(543, 88, scale=1.55)}
    <text x="543" y="123" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.2" font-weight="700" fill="{ink}">Tool Router</text>
    <text x="543" y="142" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.2" font-style="italic" fill="{P['amber_deep']}">select(a<tspan dy="2" font-size="8.6" font-style="normal">t</tspan><tspan dy="-2">)</tspan></text>
    <text x="543" y="159" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.8" font-weight="600" fill="{muted}">active tools</text>

    <!-- Tool 1: Python Code Sandbox (Active — dark terminal mini-preview!) -->
    <rect x="634" y="42" width="166" height="50" rx="2.5" fill="{P['rose_f']}" stroke="{P['rose_deep']}" stroke-width="1.05"/>
    <rect x="641" y="49" width="44" height="36" rx="1.5" fill="#1E293B" stroke="{ink}" stroke-width="0.75"/>
    <text x="645" y="62" font-family="Courier New, monospace" font-size="8.6" font-weight="700" fill="#38BDF8">&gt;&gt; df</text>
    <text x="645" y="75" font-family="Courier New, monospace" font-size="8.6" font-weight="700" fill="#4ADE80">.plot()</text>
    <text x="740" y="64" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="12.0" font-weight="700" fill="{P['rose_deep']}">Python Sandbox</text>
    <text x="740" y="81" text-anchor="middle" font-family="Times New Roman, serif" font-size="11.6" font-style="italic" fill="{ink}">Execute &amp; trace</text>

    <!-- Tool 2: Web Search / Docs (Active — mini browser icon!) -->
    <rect x="634" y="100" width="166" height="44" rx="2.5" fill="{P['rose_f']}" stroke="{P['rose_deep']}" stroke-width="1.05"/>
    <rect x="641" y="107" width="44" height="30" rx="1.5" fill="#FFFFFF" stroke="{ink}" stroke-width="0.75"/>
    <rect x="641" y="107" width="44" height="8" rx="1" fill="{P['blue_mid']}" stroke="{ink}" stroke-width="0.6"/>
    <line x1="646" y1="121" x2="679" y2="121" stroke="{P['blue_deep']}" stroke-width="1.4"/>
    <line x1="646" y1="128" x2="672" y2="128" stroke="{P['gray_line']}" stroke-width="1.2"/>
    <text x="740" y="120" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="11.8" font-weight="700" fill="{P['rose_deep']}">Web / API Search</text>
    <text x="740" y="136" text-anchor="middle" font-family="Times New Roman, serif" font-size="11.4" font-style="italic" fill="{ink}">Retrieve schema</text>

    <!-- Tool 3: SQL / External DB (Inactive dashed) -->
    <rect x="634" y="152" width="166" height="34" rx="2.5" fill="{P['slate_f']}" stroke="{P['gray_line']}" stroke-width="0.9" stroke-dasharray="3.5,2"/>
    <text x="717" y="173" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="11.4" font-weight="600" fill="{muted}">SQL / Vector DB (idle)</text>

    <!-- Dispatch wires from Router to Tools -->
    <path d="M 596,114 L 615,114 L 615,67 L 630,67" fill="none" stroke="{P['rose_deep']}" stroke-width="1.3" marker-end="url(#arr-rose)"/>
    <path d="M 615,114 L 615,122 L 630,122" fill="none" stroke="{P['rose_deep']}" stroke-width="1.3" marker-end="url(#arr-rose)"/>
    <path d="M 615,114 L 615,169 L 630,169" fill="none" stroke="{P['gray_line']}" stroke-width="0.85" stroke-dasharray="2.5,2"/>

    <!-- Tool Outputs join -> Forward to Deliverable + Loop back o_t to Memory -->
    <path d="M 800,67 L 824,67 L 824,122 L 800,122" fill="none" stroke="{ink}" stroke-width="1.1"/>
    <circle cx="824" cy="94" r="2.6" fill="{ink}"/>
    <path d="M 824,94 L 892,94" fill="none" stroke="{ink}" stroke-width="1.2" marker-end="url(#arr)"/>
    <text x="854" y="86" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.4" font-style="italic" font-weight="700" fill="{P['teal_deep']}">done</text>

    <!-- Feedback rail returning o_t to Stage II Memory (y=266) + tapping into Step Credit (y=316) -->
    <path d="M 824,122 L 824,199 L 463,199 L 463,266 L 436,266" fill="none" stroke="{ink}" stroke-width="1.05" stroke-dasharray="4,2.5" marker-end="url(#arr-sm)"/>
    <circle cx="463" cy="266" r="2.3" fill="{ink}"/>
    <path d="M 463,266 L 463,316 L 474,316" fill="none" stroke="{ink}" stroke-width="1.0" stroke-dasharray="3.5,2" marker-end="url(#arr-sm)"/>

    <!-- ==================== B. PROCESS REWARD & POLICY VERIFICATION ==================== -->
    <text x="478" y="232" font-family="Times New Roman, serif" font-size="15.0" font-weight="700" fill="{P['amber_deep']}">B. Step-Level Credit Assignment &amp; Verifier</text>

    <!-- Left: Step-Level Reward Bar Chart -->
    <rect x="478" y="246" width="154" height="150" rx="2.5" fill="#FFFDF8" stroke="{ink}" stroke-width="0.95"/>
    <text x="555" y="266" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.8" font-weight="700" fill="{ink}">Step Credit <tspan font-style="italic">w<tspan dy="2" font-size="9.2" font-style="normal">step</tspan></tspan></text>
    {"".join(step_svg)}
    <text x="555" y="364" text-anchor="middle" font-family="Times New Roman, serif" font-size="11.8" font-style="italic" fill="{muted}">Up-weight self-correction</text>
    <text x="555" y="383" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.2" font-weight="700" fill="{P['amber_deep']}">R(τ) = ∑ w<tspan dy="2" font-size="8.6">t</tspan><tspan dy="-2"> · r</tspan><tspan dy="2" font-size="8.6">t</tspan></text>

    <path d="M 632,321 L 644,321" fill="none" stroke="{ink}" stroke-width="1.05" marker-end="url(#arr-sm)"/>

    <!-- Middle: Policy Objective Block (lavender) -->
    <rect x="648" y="246" width="92" height="150" rx="3" fill="{P['loss_f']}" stroke="{ink}" stroke-width="1.1"/>
    <text x="694" y="270" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.8" font-weight="700" fill="{ink}">ℒ<tspan dy="2" font-size="10.8">agent</tspan></text>
    <line x1="656" y1="279" x2="732" y2="279" stroke="{ink}" stroke-width="0.65" stroke-opacity="0.35"/>
    <text x="694" y="308" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.2" fill="{ink}">ℒ<tspan dy="2" font-size="9.0">SFT</tspan><tspan dy="-2">(τ</tspan><tspan dy="-4" font-size="9.0">+</tspan><tspan dy="4">)</tspan></text>
    <text x="694" y="338" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.2" fill="{ink}">+ <tspan font-style="italic" font-weight="700">w<tspan dy="2" font-size="8.6" font-style="normal">step</tspan></tspan><tspan dy="-2"> ℒ</tspan><tspan dy="2" font-size="9.0">RL</tspan></text>
    <text x="694" y="369" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.8" fill="{ink}">+ 𝒟<tspan dy="2" font-size="8.8">KL</tspan><tspan dy="-2">(<tspan font-style="italic">π</tspan></tspan><tspan dy="2" font-size="8.8" font-style="italic">θ</tspan><tspan dy="-2">‖<tspan font-style="italic">π</tspan></tspan><tspan dy="2" font-size="8.6">ref</tspan><tspan dy="-2">)</tspan></text>

    <!-- Right: 3-Case Execution Gate -->
    <rect x="756" y="246" width="110" height="150" rx="2.5" fill="{P['slate_f']}" stroke="{ink}" stroke-width="1.0"/>
    <g transform="translate(771,261.5) scale(1.22) translate(-771,-261.5)">{icon_shield_check(771, 261.5)}</g>
    <text x="820" y="266.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.4" font-weight="700" fill="{ink}">Exec Gate</text>
    <line x1="762" y1="274" x2="860" y2="274" stroke="{ink}" stroke-width="0.6" stroke-opacity="0.35"/>

    <rect x="762" y="281" width="98" height="27" rx="2" fill="#E6F6EF" stroke="#4CA68A" stroke-width="0.85"/>
    {icon_check(774, 294.5, r=5.0)}
    <text x="820" y="299" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.8" font-weight="700" fill="{P['teal_deep']}">Pass · ↑↑</text>

    <rect x="762" y="313" width="98" height="27" rx="2" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="0.8"/>
    {icon_check(774, 326.5, r=5.0)}
    <text x="820" y="331" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.8" font-weight="600" fill="{ink}">Retry · 1×</text>

    <rect x="762" y="345" width="98" height="27" rx="2" fill="#FDF0F2" stroke="#E0A1AE" stroke-width="0.8"/>
    {icon_cross(774, 358.5, r=5.0)}
    <text x="820" y="363" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.8" font-weight="700" fill="{P['rose_deep']}">Fail · 0×</text>

    <text x="811" y="388" text-anchor="middle" font-family="Times New Roman, serif" font-size="11.8" font-style="italic" fill="{muted}">Trajectory filter</text>

    <path d="M 756,321 L 744,321" fill="none" stroke="{ink}" stroke-width="1.05" marker-end="url(#arr-sm)"/>

    <!-- Gradient backprop rail -> directly into Policy Adapter theta (label safely right of x=448 divider!) -->
    <path d="M 694,396 L 694,407 L 263,407 L 263,342" fill="none" stroke="{P['rose_deep']}" stroke-width="1.45" marker-end="url(#arr-rose)"/>
    <rect x="488" y="398" width="144" height="17" fill="#FFFFFF"/>
    <text x="560" y="411" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.8" font-weight="700" fill="{P['rose_deep']}">∇<tspan dy="2" font-size="8.8" font-style="italic">θ</tspan><tspan dy="-2">ℒ</tspan><tspan dy="2" font-size="8.8">agent</tspan><tspan dy="-2"> → Policy </tspan><tspan font-style="italic">θ</tspan></text>
  </g>

  <!-- STAGE IV: VERIFIED VISUAL DELIVERABLE -->
  <g id="layer-stage4">
    <text x="974" y="32" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.0" font-weight="700" fill="{P['teal_deep']}">Verified Output</text>

    <!-- Crisp Live Generated Growth Chart Artifact -->
    <rect x="896" y="54" width="156" height="158" rx="3" fill="#FFFFFF" stroke="{P['teal_deep']}" stroke-width="1.05"/>
    <rect x="896" y="54" width="156" height="24" rx="2.5" fill="{P['teal_f']}" stroke="{P['teal_deep']}" stroke-width="0.9"/>
    <text x="974" y="70.5" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="11.4" font-weight="700" fill="{P['teal_deep']}">YoY Growth Plot</text>
    <text x="974" y="102" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.8" font-weight="700" fill="{P['teal_deep']}">+24.8% Q4</text>
    {"".join(chart_svg)}

    <path d="M 974,212 L 974,234" fill="none" stroke="{ink}" stroke-width="1.15" marker-end="url(#arr)"/>

    <!-- Final Grounded Answer Summary -->
    <rect x="896" y="238" width="156" height="68" rx="2.5" fill="{P['teal_f']}" stroke="{ink}" stroke-width="1.0"/>
    <text x="974" y="261" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.8" font-weight="700" fill="{ink}">Grounded Summary</text>
    <text x="974" y="281" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.2" font-style="italic" fill="{ink}">“Q4 rose +24.8% YoY</text>
    <text x="974" y="297" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.2" font-style="italic" fill="{ink}">verified via code trace”</text>

    <line x1="896" y1="326" x2="1052" y2="326" stroke="#BFE2D9" stroke-width="0.9" stroke-dasharray="3,2"/>

    <!-- Autonomous Serving Callout -->
    <rect x="896" y="344" width="156" height="66" rx="2.5" fill="#FFFFFF" stroke="#8CB8AD" stroke-width="0.95"/>
    <g transform="translate(920,367) scale(1.30) translate(-920,-367)">{icon_bolt(920, 367)}</g>
    <text x="985" y="372" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.8" font-weight="700" fill="{P['teal_deep']}">Tool-Grounded</text>
    <text x="974" y="395" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.6" fill="{ink}">3-Step Autonomous Loop</text>
  </g>

  <!-- CENTERED SINGLE-ROW SEMANTIC LEGEND -->
  <g id="layer-legend" transform="translate(46, 0)">
    {icon_snowflake(20, 467.5, r=4.5)}
    <rect x="30" y="462" width="12" height="11" rx="1" fill="{P['blue_f']}" stroke="{ink}" stroke-width="0.8"/>
    <text x="47" y="472" font-family="Times New Roman, serif" font-size="13.4" fill="{ink}">Frozen LLM / Data</text>

    {icon_flame(168, 467.5)}
    <rect x="178" y="462" width="12" height="11" rx="1" fill="{P['rose_f']}" stroke="{ink}" stroke-width="0.8"/>
    <text x="195" y="472" font-family="Times New Roman, serif" font-size="13.4" fill="{ink}">Policy θ / Active Tools</text>

    <rect x="342" y="462" width="12" height="11" rx="1" fill="{P['amber_f']}" stroke="{ink}" stroke-width="0.8"/>
    <text x="359" y="472" font-family="Times New Roman, serif" font-size="13.4" fill="{ink}">Memory / Step Credit</text>

    <rect x="504" y="462" width="12" height="11" rx="1" fill="{P['loss_f']}" stroke="{ink}" stroke-width="0.8"/>
    <text x="521" y="472" font-family="Times New Roman, serif" font-size="13.4" fill="{ink}">Policy Objective (ℒ)</text>

    <rect x="656" y="462" width="12" height="11" rx="1" fill="{P['teal_f']}" stroke="{ink}" stroke-width="0.8"/>
    <text x="673" y="472" font-family="Times New Roman, serif" font-size="13.4" fill="{ink}">Verified Deliverable</text>

    <line x1="812" y1="467.5" x2="838" y2="467.5" stroke="{ink}" stroke-width="1.05" stroke-dasharray="4,2.5" marker-end="url(#arr-sm)"/>
    <text x="845" y="472" font-family="Times New Roman, serif" font-size="13.4" fill="{ink}">Feedback / Rubric</text>
  </g>
</svg>
'''


def main() -> None:
    out_svg = Path(__file__).resolve().parent / "agent_pipeline.svg"
    out_svg.write_text(build_agent_svg(), encoding="utf-8")
    print(f"Wrote agent SVG -> {out_svg}")


if __name__ == "__main__":
    main()
