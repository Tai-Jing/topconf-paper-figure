#!/usr/bin/env python3
"""Generate Example 3: FiLM-Conditioned 3D Visuomotor Diffusion Policy with CFG (Layout C — Compact 3-Tier Oral Grade).

Compact 1080 x 468 px architecture showcasing 3-Tier Visual Weight Hierarchy:
  - Tier 1 (Core Innovations, bold 1.9px double-halo highlight + enlarged geometry + bold 1.9px denoising spine):
    `N × Diffusion DiT (Attn + FiLM)` & `Classifier-Free Guidance (CFG)` vector steering panel.
  - Tier 2 (Conditioner & Horizon modules, refined 0.85–1.0px strokes) + Tier 3 compact multi-view inputs.
  - 100% pure-vector SVG (zero <filter> tags) + 2 royalty-free visual assets.
"""
from __future__ import annotations

import base64
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "references"))

from svg_primitives import (  # noqa: E402
    PALETTE as P,
    cycle_slab,
    highlight_frame,
    icon_bolt,
    icon_flame,
    icon_snowflake,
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
    scene_uri = _img_data_uri(Path(__file__).resolve().parent / "assets" / "vqa_scene.jpg")

    # Stage I: Compact 6-DoF Joint State Bars
    joints = [("J1", 0.72), ("J2", 0.44), ("J3", 0.86), ("J4", 0.35), ("J5", 0.62), ("G", 0.90)]
    j_svg = [f'<line x1="20" y1="382" x2="132" y2="382" stroke="#334155" stroke-width="0.9"/>']
    for i, (jl, v) in enumerate(joints):
        bx = 24 + i * 17.5
        bh = v * 28.0
        col = P["teal_mid"] if jl == "G" else P["blue_mid"]
        j_svg.append(
            f'<rect x="{bx:.1f}" y="{382-bh:.1f}" width="11.8" height="{bh:.1f}" fill="{col}" stroke="#334155" stroke-width="0.65"/>'
            f'<text x="{bx+5.9:.1f}" y="396" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="9.8" font-weight="700" fill="{sub}">{jl}</text>'
        )

    # Stage I: 3D Point-Cloud Mini Grid
    pc_dots = []
    pts_3d = [(32, 248), (44, 240), (58, 244), (72, 238), (88, 246), (104, 242),
              (38, 260), (54, 256), (68, 262), (84, 256), (100, 260), (114, 252),
              (48, 272), (64, 274), (80, 270), (94, 274)]
    for i, (px, py) in enumerate(pts_3d):
        col = P["rose_deep"] if i in (1, 2, 7, 8) else P["blue_deep"]
        pc_dots.append(f'<circle cx="{px}" cy="{py}" r="2.2" fill="{col}"/>')

    # Stage III-B Right: Enlarged DDIM Noise Decay Bars
    noise_bars = [("T", 0.96, P["amber_deep"]), ("3T/4", 0.72, P["amber_mid"]), ("T/2", 0.46, P["amber_f"]),
                  ("T/4", 0.24, P["rose_f"]), ("0", 0.08, P["teal_mid"])]
    sched_svg = [f'<line x1="670" y1="332" x2="852" y2="332" stroke="#334155" stroke-width="0.95"/>']
    for i, (lbl, v, col) in enumerate(noise_bars):
        bx = 678 + i * 34.5
        bh = v * 58.0
        sched_svg.append(
            f'<rect x="{bx:.1f}" y="{332-bh:.1f}" width="22.0" height="{bh:.1f}" rx="1.4" fill="{col}" stroke="#334155" stroke-width="0.7"/>'
            f'<text x="{bx+11.0:.1f}" y="348" text-anchor="middle" font-family="Times New Roman, serif" font-size="11.8" font-style="italic" font-weight="700" fill="{ink}">{lbl}</text>'
        )

    # Stage III-B Left: Enlarged CFG Score Steering Geometry inside Highlight Frame (x=448..650, y=236..354)
    ox, oy = 474.0, 326.0
    ux, uy = ox + 84.0, oy - 14.0
    cx, cy = ox + 104.0, oy - 48.0
    gx, gy = ox + 132.0, oy - 68.0

    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="468" viewBox="0 0 1080 468">
  <defs>
    {standard_defs()}
    <clipPath id="clip-hero-robot"><rect x="190" y="38" width="118" height="118" rx="4"/></clipPath>
    <clipPath id="clip-cam-view"><rect x="30" y="96" width="90" height="90" rx="2.5"/></clipPath>
  </defs>
  <rect width="1080" height="468" fill="#FFFFFF"/>

  <!-- LAYER 0: COMPACT 4-ZONE HORIZONTAL FRAME (y=8..414) -->
  <g id="layer-frame">
    <rect x="866" y="8" width="204" height="406" fill="#F4FBF8"/>
    <rect x="10" y="8" width="1060" height="406" rx="3" fill="none" stroke="#334155" stroke-width="1.0" stroke-dasharray="5,3"/>
    <line x1="146" y1="8" x2="146" y2="414" stroke="#334155" stroke-width="0.9" stroke-dasharray="4,3"/>
    <line x1="428" y1="8" x2="428" y2="414" stroke="#334155" stroke-width="0.9" stroke-dasharray="4,3"/>
    <line x1="866" y1="8" x2="866" y2="414" stroke="#334155" stroke-width="1.2" stroke-dasharray="6,3.5"/>

    <text x="78" y="434" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.4" font-weight="700" fill="{ink}">(I) Multi-View Obs.</text>
    <text x="287" y="434" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.4" font-weight="700" fill="{ink}">(II) Embodied VLA Core</text>
    <text x="647" y="434" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.4" font-weight="700" fill="{ink}">(III) FiLM-Conditioned Diffusion &amp; CFG</text>
    <text x="968" y="434" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.4" font-weight="700" fill="{ink}">(IV) Control</text>
  </g>

  <!-- STAGE I: COMPACT MULTI-VIEW OBSERVATIONS (Tier 3) -->
  <g id="layer-stage1">
    <rect x="20" y="20" width="114" height="62" rx="2.5" fill="{P['slate_f']}" stroke="#475569" stroke-width="0.9"/>
    <text x="77" y="38" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="11.6" font-weight="700" fill="{ink}">Command <tspan font-family="Times New Roman, serif" font-style="italic">l</tspan></text>
    <text x="77" y="56" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.6" font-style="italic" font-weight="600" fill="{ink}">“Pick up the</text>
    <text x="77" y="72" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.6" font-style="italic" font-weight="600" fill="{ink}">red mug”</text>

    <image href="{scene_uri}" x="30" y="96" width="90" height="90" preserveAspectRatio="xMidYMid slice" clip-path="url(#clip-cam-view)"/>
    <rect x="30" y="96" width="90" height="90" rx="2.5" fill="none" stroke="#334155" stroke-width="1.0"/>
    <text x="76" y="204" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.0" font-weight="700" fill="{ink}">RGB View <tspan font-style="italic">O<tspan dy="1.8" font-size="8.8" font-style="normal">t</tspan></tspan></text>

    <rect x="20" y="226" width="112" height="58" rx="2" fill="#FAFCFF" stroke="{P['blue_deep']}" stroke-width="0.85"/>
    {"".join(pc_dots)}
    <text x="76" y="301" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.0" font-weight="700" fill="{P['blue_deep']}">3D Cloud <tspan font-style="italic">P<tspan dy="1.8" font-size="8.8" font-style="normal">t</tspan></tspan></text>

    <text x="76" y="338" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.0" font-weight="700" fill="{ink}">Joints <tspan font-style="italic">q<tspan dy="1.8" font-size="8.8" font-style="normal">t</tspan></tspan></text>
    {"".join(j_svg)}

    <path d="M 134,51 L 152,51 L 152,130 L 164,130" fill="none" stroke="#334155" stroke-width="1.1" marker-end="url(#arr-sm)"/>
    <path d="M 120,141 L 164,141" fill="none" stroke="#334155" stroke-width="1.15" marker-end="url(#arr-sm)"/>
    <path d="M 132,255 L 164,255" fill="none" stroke="{P['blue_deep']}" stroke-width="1.1" marker-end="url(#arr-navy)"/>
    <path d="M 132,364 L 152,364 L 152,324 L 164,324" fill="none" stroke="#334155" stroke-width="1.1" marker-end="url(#arr-sm)"/>
  </g>

  <!-- STAGE II: HERO 3D ROBOT VLA CONDITIONER (Tier 2 Compact) -->
  <g id="layer-stage2">
    <rect x="166" y="18" width="166" height="346" rx="3.5" fill="#FFFFFF" stroke="#475569" stroke-width="1.0" stroke-dasharray="5,2.5,1.5,2.5"/>
    <text x="242" y="36" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="13.2" font-weight="700" fill="{P['blue_deep']}">VLA Conditioner</text>
    {icon_snowflake(318, 31, r=5.0)}

    <image href="{robot_uri}" x="190" y="38" width="118" height="118" preserveAspectRatio="xMidYMid meet" clip-path="url(#clip-hero-robot)"/>

    <rect x="178" y="162" width="142" height="54" rx="2.5" fill="{P['blue_f']}" stroke="#475569" stroke-width="0.9"/>
    <text x="249" y="182" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="11.8" font-weight="700" fill="{ink}">2D + 3D Fusion</text>
    <line x1="188" y1="190" x2="310" y2="190" stroke="{ink}" stroke-width="0.5" stroke-opacity="0.3"/>
    <text x="249" y="208" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.6" font-weight="700" font-style="italic" fill="{ink}">E(O<tspan dy="2" font-size="8.8" font-style="normal">t</tspan><tspan dy="-2">, P</tspan><tspan dy="2" font-size="8.8" font-style="normal">t</tspan><tspan dy="-2">, l, q</tspan><tspan dy="2" font-size="8.8" font-style="normal">t</tspan><tspan dy="-2">)</tspan></text>

    <rect x="178" y="228" width="142" height="52" rx="2.5" fill="{P['amber_f']}" stroke="{P['amber_deep']}" stroke-width="0.88"/>
    <text x="249" y="248" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="11.8" font-weight="700" fill="{P['amber_deep']}">Horizon Window</text>
    <text x="249" y="268" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.4" font-style="italic" fill="{ink}">[O<tspan dy="2" font-size="8.8" font-style="normal">t−2</tspan><tspan dy="-2">, O</tspan><tspan dy="2" font-size="8.8" font-style="normal">t−1</tspan><tspan dy="-2">, O</tspan><tspan dy="2" font-size="8.8" font-style="normal">t</tspan><tspan dy="-2">]</tspan></text>

    <rect x="178" y="294" width="142" height="54" rx="2.5" fill="{P['rose_f']}" stroke="{P['rose_deep']}" stroke-width="1.45"/>
    <text x="240" y="315" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="12.2" font-weight="700" fill="{P['rose_deep']}">FiLM Proj <tspan font-family="Times New Roman, serif" font-style="italic">φ</tspan></text>
    <text x="249" y="336" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.2" font-style="italic" fill="{ink}">(c<tspan dy="1.8" font-size="8.8" font-style="normal">t</tspan><tspan dy="-1.8">, t</tspan><tspan dy="1.8" font-size="8.8" font-style="normal">emb</tspan><tspan dy="-1.8">) → (γ, β)</tspan></text>
    {icon_flame(306, 311)}

    <path d="M 332,108 L 350,108" fill="none" stroke="{ink}" stroke-width="1.3" marker-end="url(#arr-sm)"/>
    {tensor_slices(354, 93, 54, 30, P["blue_f"],
                   f'<text x="381" y="113" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.0" font-weight="700" font-style="italic" fill="{ink}">c<tspan dy="2.2" font-size="9.6" font-style="normal">t</tspan></text>')}

    <rect x="352" y="145" width="58" height="27" rx="2" fill="{P['amber_f']}" stroke="{P['amber_deep']}" stroke-width="0.9"/>
    <text x="381" y="163.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.6" font-weight="700" font-style="italic" fill="{P['amber_deep']}">t<tspan dy="2" font-size="9.0" font-style="normal">emb</tspan></text>
    <path d="M 381,145 L 381,127" fill="none" stroke="{P['amber_deep']}" stroke-width="1.15" marker-end="url(#arr-amber)"/>
  </g>

  <!-- STAGE III: TIER-1 HIGHLIGHTED FiLM-DIFFUSION DiT & CFG STEERING -->
  <g id="layer-stage3">
    <line x1="442" y1="202" x2="854" y2="202" stroke="#CBD5E1" stroke-width="0.9" stroke-dasharray="4,3"/>

    <!-- A. PHYSICAL NOISE-TO-TRAJECTORY FiLM-DiT DENOISING CHAIN -->
    <text x="444" y="28" font-family="Times New Roman, serif" font-size="15.8" font-weight="700" fill="{P['blue_deep']}">A. FiLM-Conditioned Action Denoising</text>

    <path d="M 414,108 L 438,108 L 438,48 L 642,48 L 642,60" fill="none" stroke="{P['blue_deep']}" stroke-width="1.5" marker-end="url(#arr-navy)"/>
    <text x="540" y="43" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.8" font-style="italic" font-weight="700" fill="{P['blue_deep']}">FiLM(γ, β) from (c<tspan dy="1.8" font-size="8.8" font-style="normal">t</tspan><tspan dy="-1.8">, t</tspan><tspan dy="1.8" font-size="8.8" font-style="normal">emb</tspan><tspan dy="-1.8">)</tspan></text>

    <!-- Noisy Gaussian Action Prior -->
    <rect x="448" y="72" width="88" height="76" rx="2.5" fill="{P['amber_f']}" stroke="{P['amber_deep']}" stroke-width="0.95" stroke-dasharray="3.5,2"/>
    <path d="M 456,114 L 464,92 L 471,128 L 479,90 L 486,124 L 494,96 L 501,130 L 509,92 L 517,122 L 525,100 L 530,112"
          fill="none" stroke="{P['amber_deep']}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>
    <text x="492" y="166" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.4" font-weight="700" font-style="italic" fill="{P['amber_deep']}">a<tspan dy="-4.0" font-size="9.2" font-style="normal">(T)</tspan><tspan dy="4.0" font-style="normal"> ~ 𝒩(0,I)</tspan></text>

    <!-- Bold Tier-1 Main-Spine Denoising Flow -->
    <path d="M 536,110 L 568,110" fill="none" stroke="{ink}" stroke-width="1.9" marker-end="url(#arr)"/>

    <!-- TIER 1 CORE INNOVATION #1: ENLARGED DOUBLE-HALO N × Diffusion DiT -->
    {cycle_slab(574, 66, 136, 92, P["rose_f"], "N × Diffusion DiT", 'ε<tspan dy="2.2" font-size="10.2" font-style="italic">θ</tspan><tspan dy="-2.2">(a</tspan><tspan dy="2.2" font-size="9.8" font-style="normal">t</tspan><tspan dy="-2.2">, c</tspan><tspan dy="2.2" font-size="9.8" font-style="normal">t</tspan><tspan dy="-2.2">, t)</tspan>', stroke=P["rose_deep"], highlight=True)}
    <rect x="668" y="52" width="44" height="15" rx="3" fill="{P['rose_deep']}"/>
    <text x="690" y="62.5" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="8.8" font-weight="700" fill="#FFFFFF">Core</text>
    <rect x="584" y="126" width="116" height="23" rx="2.0" fill="#FFFFFF" stroke="{P['rose_deep']}" stroke-width="0.95"/>
    <text x="642" y="141.5" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.6" font-weight="700" fill="{P['rose_deep']}">Attn + FiLM(γ,β)</text>

    <!-- Iterative DDIM Denoising Loop Arrow -->
    <path d="M 692,158 L 692,179 L 592,179 L 592,162" fill="none" stroke="{P['rose_deep']}" stroke-width="1.5" stroke-dasharray="3.5,2" marker-end="url(#arr-rose)"/>
    <text x="642" y="194" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.8" font-style="italic" font-weight="700" fill="{P['rose_deep']}">DDIM 10-step (T → 0)</text>

    <path d="M 718,110 L 746,110" fill="none" stroke="{ink}" stroke-width="1.9" marker-end="url(#arr)"/>

    <!-- Clean Smooth Denoised Action Chunk -->
    <rect x="750" y="72" width="98" height="76" rx="2.5" fill="{P['teal_f']}" stroke="{P['teal_deep']}" stroke-width="1.2"/>
    <path d="M 760,132 C 780,130 794,90 838,90" fill="none" stroke="{P['teal_deep']}" stroke-width="2.6" stroke-linecap="round"/>
    <circle cx="760" cy="132" r="3.2" fill="{P['teal_deep']}"/>
    <circle cx="799" cy="104" r="3.2" fill="#FFFFFF" stroke="{P['teal_deep']}" stroke-width="1.5"/>
    <circle cx="838" cy="90" r="3.6" fill="{P['rose_deep']}"/>
    <text x="799" y="166" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.4" font-weight="700" font-style="italic" fill="{P['teal_deep']}">a<tspan dy="-4.0" font-size="9.2" font-style="normal">(0)</tspan><tspan dy="4.0" font-style="normal"> (H=16)</tspan></text>

    <path d="M 848,110 L 882,110" fill="none" stroke="{ink}" stroke-width="1.9" marker-end="url(#arr)"/>

    <!-- B. CLASSIFIER-FREE GUIDANCE (TIER-1 HIGHLIGHTED) & DDIM SCHEDULE -->
    <text x="444" y="224" font-family="Times New Roman, serif" font-size="15.8" font-weight="700" fill="{P['amber_deep']}">B. Classifier-Free Guidance &amp; Score Objective</text>

    <!-- TIER 1 CORE INNOVATION #2: HIGHLIGHTED CFG STEERING PANEL -->
    {highlight_frame(446, 236, 206, 118, accent=P["rose_deep"], fill="#FFFDFB", rx=4.5, tag="CFG")}
    <text x="530" y="253" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.0" font-weight="700" fill="{P['rose_deep']}">CFG Steering (<tspan font-style="italic">w</tspan>)</text>
    <line x1="458" y1="{oy:.1f}" x2="640" y2="{oy:.1f}" stroke="#E2E8F0" stroke-width="0.9"/>
    <line x1="{ox:.1f}" y1="258" x2="{ox:.1f}" y2="338" stroke="#E2E8F0" stroke-width="0.9"/>
    <line x1="{ox:.1f}" y1="{oy:.1f}" x2="{ux:.1f}" y2="{uy:.1f}" stroke="{P['gray_line']}" stroke-width="1.7" stroke-dasharray="3.5,2" marker-end="url(#arr-muted)"/>
    <line x1="{ox:.1f}" y1="{oy:.1f}" x2="{cx:.1f}" y2="{cy:.1f}" stroke="{P['blue_deep']}" stroke-width="2.4" marker-end="url(#arr-navy)"/>
    <line x1="{ux:.1f}" y1="{uy:.1f}" x2="{gx:.1f}" y2="{gy:.1f}" stroke="{P['amber_deep']}" stroke-width="1.7" stroke-dasharray="3,2"/>
    <line x1="{ox:.1f}" y1="{oy:.1f}" x2="{gx:.1f}" y2="{gy:.1f}" stroke="{P['rose_deep']}" stroke-width="2.8" marker-end="url(#arr-rose)"/>
    <circle cx="{ox:.1f}" cy="{oy:.1f}" r="3.8" fill="{ink}"/>
    <text x="{ux+6:.1f}" y="{uy+6:.1f}" font-family="Times New Roman, serif" font-size="13.6" font-style="italic" font-weight="700" fill="{sub}">ε<tspan dy="1.8" font-size="9.0" font-style="normal">∅</tspan></text>
    <text x="{cx-30:.1f}" y="{cy+20:.1f}" font-family="Times New Roman, serif" font-size="13.8" font-style="italic" font-weight="700" fill="{P['blue_deep']}">ε<tspan dy="1.8" font-size="9.0" font-style="normal">c</tspan></text>
    <text x="{gx+7:.1f}" y="{gy+4:.1f}" font-family="Times New Roman, serif" font-size="14.6" font-style="italic" font-weight="700" fill="{P['rose_deep']}">ε̃</text>
    <text x="549" y="347" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.6" font-style="italic" font-weight="700" fill="{P['rose_deep']}">ε̃ = ε<tspan dy="1.6" font-size="8.4" font-style="normal">∅</tspan><tspan dy="-1.6"> + w(ε</tspan><tspan dy="1.6" font-size="8.4" font-style="normal">c</tspan><tspan dy="-1.6">−ε</tspan><tspan dy="1.6" font-size="8.4" font-style="normal">∅</tspan><tspan dy="-1.6">)</tspan></text>

    <!-- Right Pillar: Enlarged DDIM Noise Variance Decay Schedule -->
    <text x="760" y="253" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.2" font-weight="700" fill="{ink}">Noise Schedule (<tspan font-style="italic">β<tspan dy="1.8" font-size="9.2" font-style="normal">t</tspan></tspan><tspan dy="-1.8">)</tspan></text>
    {"".join(sched_svg)}

    <!-- Generous Borderless Lavender Diffusion Objective Strip -->
    <rect x="444" y="366" width="408" height="38" rx="2.5" fill="{P['loss_f']}"/>
    <text x="648" y="391" text-anchor="middle" font-family="Times New Roman, serif" font-size="16.2" font-weight="700" fill="{ink}">
      ℒ<tspan dy="2.2" font-size="10.6">diff</tspan><tspan dy="-2.2"> = 𝔼</tspan><tspan dy="2.2" font-size="10.0" font-style="italic">t,ε</tspan><tspan dy="-2.2" font-weight="400"> ‖ <tspan font-style="italic">ε</tspan> − <tspan font-style="italic">ε</tspan></tspan><tspan dy="2.2" font-size="10.2" font-style="italic" font-weight="400">θ</tspan><tspan dy="-2.2" font-weight="400">(<tspan font-style="italic">a</tspan></tspan><tspan dy="2.2" font-size="10.0" font-style="normal" font-weight="400">t</tspan><tspan dy="-2.2" font-weight="400">, <tspan font-style="italic">c</tspan></tspan><tspan dy="2.2" font-size="10.0" font-style="normal" font-weight="400">t</tspan><tspan dy="-2.2" font-weight="400">, <tspan font-style="italic">t</tspan>) ‖</tspan><tspan dy="-5.0" font-size="10.0" font-weight="400">2</tspan>
    </text>

    <!-- Rose Gradient Return updating φ & ε_θ -->
    <path d="M 444,385 L 249,385 L 249,352" fill="none" stroke="{P['rose_deep']}" stroke-width="1.6" marker-end="url(#arr-rose)"/>
    <rect x="282" y="375" width="134" height="19" fill="#FFFFFF"/>
    <text x="349" y="389.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.8" font-weight="700" fill="{P['rose_deep']}">∇ℒ<tspan dy="2" font-size="9.2">diff</tspan><tspan dy="-2"> → </tspan><tspan font-style="italic">θ, φ</tspan></text>
  </g>

  <!-- STAGE IV: ENLARGED CLOSED-LOOP CONTROL & GRIPPER TIMELINE -->
  <g id="layer-stage4">
    <text x="968" y="29" text-anchor="middle" font-family="Times New Roman, serif" font-size="16.0" font-weight="700" fill="{P['teal_deep']}">Closed-Loop Control</text>

    <text x="968" y="54" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="12.2" font-weight="700" fill="{sub}">6-DoF End-Effector Path</text>
    <line x1="888" y1="168" x2="1048" y2="168" stroke="#334155" stroke-width="1.0"/>
    <line x1="888" y1="68" x2="888" y2="168" stroke="#334155" stroke-width="1.0"/>
    <path d="M 898,148 C 922,144 942,106 970,116 C 996,124 1014,86 1038,80" fill="none" stroke="{P['teal_deep']}" stroke-width="2.8" stroke-linecap="round"/>
    <circle cx="898" cy="148" r="4.2" fill="{P['blue_deep']}"/>
    <circle cx="970" cy="116" r="4.4" fill="{P['amber_deep']}"/>
    <circle cx="1038" cy="80" r="4.6" fill="{P['rose_deep']}"/>
    <text x="912" y="162" font-family="Helvetica, Arial, sans-serif" font-size="10.8" font-weight="700" fill="{P['blue_deep']}">Approach</text>
    <text x="970" y="105" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.8" font-weight="700" fill="{P['amber_deep']}">Grasp</text>
    <text x="1032" y="72" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.8" font-weight="700" fill="{P['rose_deep']}">Lift</text>

    <text x="968" y="192" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="11.4" font-weight="700" fill="{sub}">Gripper State</text>
    <path d="M 890,204 L 962,204 L 962,226 L 1046,226" fill="none" stroke="{P['rose_deep']}" stroke-width="2.1"/>
    <text x="924" y="220" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.4" font-weight="700" fill="{P['blue_deep']}">Open</text>
    <text x="1008" y="218" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.4" font-weight="700" fill="{P['rose_deep']}">Close &amp; Hold</text>

    <path d="M 968,234 L 968,250" fill="none" stroke="{ink}" stroke-width="1.25" marker-end="url(#arr-sm)"/>

    <rect x="884" y="254" width="168" height="66" rx="2.5" fill="{P['teal_f']}" stroke="{P['teal_deep']}" stroke-width="1.1"/>
    <text x="968" y="276" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.4" font-weight="700" fill="{ink}">Receding Horizon</text>
    <text x="968" y="295" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.0" font-style="italic" fill="{ink}">Execute H<tspan dy="1.8" font-size="8.8" font-style="normal">a</tspan><tspan dy="-1.8"> = 8 steps</tspan></text>
    <text x="968" y="312" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.4" font-style="italic" fill="{sub}">re-plan from O<tspan dy="1.8" font-size="8.6" font-style="normal">t+8</tspan></text>

    <line x1="884" y1="336" x2="1052" y2="336" stroke="#BFE2D9" stroke-width="1.0" stroke-dasharray="3,2"/>

    <g transform="translate(902,364) scale(1.34) translate(-902,-364)">{icon_bolt(902, 364)}</g>
    <text x="976" y="369" text-anchor="middle" font-family="Times New Roman, serif" font-size="16.4" font-weight="700" fill="{P['teal_deep']}">50 Hz Control</text>
    <text x="968" y="394" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="11.8" font-weight="600" fill="{sub}">Smooth Multimodal Actions</text>
  </g>

  <!-- COMPACT CENTERED SINGLE-ROW SEMANTIC LEGEND -->
  <g id="layer-legend" transform="translate(22, 0)">
    {icon_snowflake(18, 454.5, r=4.5)}
    <rect x="28" y="448.5" width="12.5" height="11.5" rx="1" fill="{P['blue_f']}" stroke="#475569" stroke-width="0.85"/>
    <text x="45.5" y="459" font-family="Times New Roman, serif" font-size="13.8" fill="{ink}">Frozen 2D+3D Enc.</text>

    {icon_flame(168, 454.5)}
    <rect x="178" y="448.5" width="12.5" height="11.5" rx="1" fill="{P['rose_f']}" stroke="{P['rose_deep']}" stroke-width="1.35"/>
    <text x="195.5" y="459" font-family="Times New Roman, serif" font-size="13.8" font-weight="700" fill="{ink}">FiLM DiT / CFG (Core)</text>

    <rect x="348" y="448.5" width="12.5" height="11.5" rx="1" fill="{P['amber_f']}" stroke="{P['amber_deep']}" stroke-width="0.85"/>
    <text x="365.5" y="459" font-family="Times New Roman, serif" font-size="13.8" fill="{ink}">Horizon / Noise</text>

    <rect x="478" y="448.5" width="12.5" height="11.5" rx="1" fill="{P['loss_f']}" stroke="{P['loss_deep']}" stroke-width="0.85"/>
    <text x="495.5" y="459" font-family="Times New Roman, serif" font-size="13.8" fill="{ink}">Score Loss (ℒ)</text>

    <rect x="606" y="448.5" width="12.5" height="11.5" rx="1" fill="{P['teal_f']}" stroke="{P['teal_deep']}" stroke-width="0.85"/>
    <text x="623.5" y="459" font-family="Times New Roman, serif" font-size="13.8" fill="{ink}">Denoised Action</text>

    <line x1="742" y1="454.5" x2="770" y2="454.5" stroke="{ink}" stroke-width="1.15" stroke-dasharray="4,2.5" marker-end="url(#arr-sm)"/>
    <text x="777" y="459" font-family="Times New Roman, serif" font-size="13.8" fill="{ink}">DDIM Denoise Loop</text>
  </g>
</svg>
'''


def main() -> None:
    out_svg = Path(__file__).resolve().parent / "agent_pipeline.svg"
    out_svg.write_text(build_agent_svg(), encoding="utf-8")
    print(f"Wrote compact Tier-1 highlighted agent SVG (1080x468) -> {out_svg}")


if __name__ == "__main__":
    main()
