#!/usr/bin/env python3
"""Generate Example 3: Embodied Robot Diffusion Policy (Layout C: Clean Horizontal Flow, Morphology-First).

Classic CoRL / RSS / NeurIPS robotics architecture showcasing:
  - Stage I (Observation & Goal): Real tabletop camera image + natural language command + 6-DoF robot proprioception.
  - Stage II (Embodied Robot Policy): Hero 3D AI researcher robot centerpiece + Temporal Observation History & Conditioning Token c_t.
  - Stage III (Denoising Action Diffusion): Physical noisy-to-smooth trajectory denoising chain
    (Gaussian noise squiggle a^(T) -> 3D Diffusion DiT Slab ε_θ -> clean action chunk a^(0)) + Score Matching objective.
  - Stage IV (Closed-Loop Control): Smooth unboxed grasp trajectory curve (Approach -> Grasp -> Lift) & 50 Hz receding-horizon loop.
  - 100% pure-vector SVG (zero <filter> tags) + 2 crisp royalty-free assets, calibrated to 1080 x 504 px.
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

    # Stage I: Compact 6-DoF Joint State Bar Indicator
    joints = [("J1", 0.72), ("J2", 0.44), ("J3", 0.86), ("J4", 0.35), ("J5", 0.62), ("G", 0.90)]
    j_svg = [f'<line x1="26" y1="366" x2="138" y2="366" stroke="{ink}" stroke-width="0.9"/>']
    for i, (jl, v) in enumerate(joints):
        bx = 30 + i * 17.5
        bh = v * 34.0
        col = P["teal_mid"] if jl == "G" else P["blue_mid"]
        j_svg.append(
            f'<rect x="{bx:.1f}" y="{366-bh:.1f}" width="12.0" height="{bh:.1f}" fill="{col}" stroke="{ink}" stroke-width="0.7"/>'
            f'<text x="{bx+6.0:.1f}" y="381" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.2" font-weight="700" fill="{sub}">{jl}</text>'
        )

    # Stage III-B: Reverse Diffusion Step Schedule Bars (t=T -> t=0 noise decay)
    noise_bars = [("T", 0.96, P["amber_deep"]), ("3T/4", 0.72, P["amber_mid"]), ("T/2", 0.46, P["amber_f"]),
                  ("T/4", 0.24, P["rose_f"]), ("0", 0.08, P["teal_mid"])]
    sched_svg = [f'<line x1="472" y1="344" x2="848" y2="344" stroke="{ink}" stroke-width="0.95"/>']
    for i, (lbl, v, col) in enumerate(noise_bars):
        bx = 492 + i * 70.0
        bh = v * 46.0
        sched_svg.append(
            f'<rect x="{bx:.1f}" y="{344-bh:.1f}" width="32.0" height="{bh:.1f}" rx="1.5" fill="{col}" stroke="{ink}" stroke-width="0.8"/>'
            f'<text x="{bx+16.0:.1f}" y="361" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.2" font-style="italic" font-weight="700" fill="{ink}">t={lbl}</text>'
        )

    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="504" viewBox="0 0 1080 504">
  <defs>
    {standard_defs()}
    <clipPath id="clip-hero-robot"><rect x="197" y="48" width="124" height="124" rx="4"/></clipPath>
    <clipPath id="clip-cam-view"><rect x="34" y="138" width="96" height="96" rx="2.5"/></clipPath>
  </defs>
  <rect width="1080" height="504" fill="#FFFFFF"/>

  <!-- LAYER 0: CLEAN 4-ZONE HORIZONTAL FRAME (Layout C — Diffusion Policy!) -->
  <g id="layer-frame">
    <rect x="872" y="10" width="196" height="432" fill="#F4FBF8"/>
    <rect x="12" y="10" width="1056" height="432" rx="3" fill="none" stroke="{ink}" stroke-width="1.05" stroke-dasharray="5,3"/>
    <line x1="152" y1="10" x2="152" y2="442" stroke="{ink}" stroke-width="0.95" stroke-dasharray="4,3"/>
    <line x1="444" y1="10" x2="444" y2="442" stroke="{ink}" stroke-width="0.95" stroke-dasharray="4,3"/>
    <line x1="872" y1="10" x2="872" y2="442" stroke="{ink}" stroke-width="1.25" stroke-dasharray="6,3.5"/>

    <text x="82" y="464" text-anchor="middle" font-family="Times New Roman, serif" font-size="16.0" font-weight="700" fill="{ink}">(I) Observations</text>
    <text x="298" y="464" text-anchor="middle" font-family="Times New Roman, serif" font-size="16.0" font-weight="700" fill="{ink}">(II) Embodied VLA Core</text>
    <text x="658" y="464" text-anchor="middle" font-family="Times New Roman, serif" font-size="16.0" font-weight="700" fill="{ink}">(III) Denoising Action Diffusion</text>
    <text x="970" y="464" text-anchor="middle" font-family="Times New Roman, serif" font-size="16.0" font-weight="700" fill="{ink}">(IV) Control</text>
  </g>

  <!-- STAGE I: COMMAND + REAL CAMERA VIEW + 6-DoF JOINT STATE -->
  <g id="layer-stage1">
    <rect x="22" y="34" width="120" height="74" rx="2.5" fill="{P['slate_f']}" stroke="{ink}" stroke-width="1.0"/>
    <text x="82" y="57" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="12.4" font-weight="700" fill="{ink}">Command <tspan font-family="Times New Roman, serif" font-style="italic">l</tspan></text>
    <text x="82" y="79" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.2" font-style="italic" font-weight="600" fill="{ink}">“Pick up the</text>
    <text x="82" y="97" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.2" font-style="italic" font-weight="600" fill="{ink}">red mug”</text>

    <!-- Real Camera Observation O_t -->
    <image href="{scene_uri}" x="34" y="138" width="96" height="96" preserveAspectRatio="xMidYMid slice" clip-path="url(#clip-cam-view)"/>
    <rect x="34" y="138" width="96" height="96" rx="2.5" fill="none" stroke="{ink}" stroke-width="1.1"/>
    <text x="82" y="253" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.8" font-weight="700" fill="{ink}">RGB View <tspan font-style="italic">O<tspan dy="2" font-size="9.4" font-style="normal">t</tspan></tspan></text>

    <!-- 6-DoF Robot Joint State q_t -->
    <text x="82" y="318" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.8" font-weight="700" fill="{ink}">Joint State <tspan font-style="italic">q<tspan dy="2" font-size="9.4" font-style="normal">t</tspan></tspan></text>
    {"".join(j_svg)}

    <!-- Orthogonal routing into VLA Core -->
    <path d="M 142,71 L 158,71 L 158,150 L 170,150" fill="none" stroke="{ink}" stroke-width="1.2" marker-end="url(#arr)"/>
    <path d="M 130,186 L 170,186" fill="none" stroke="{ink}" stroke-width="1.25" marker-end="url(#arr)"/>
    <path d="M 138,348 L 158,348 L 158,284 L 170,284" fill="none" stroke="{ink}" stroke-width="1.2" marker-end="url(#arr)"/>
  </g>

  <!-- STAGE II: HERO 3D ROBOT VLA CONDITIONER -->
  <g id="layer-stage2">
    <rect x="174" y="24" width="170" height="360" rx="3.5" fill="#FFFFFF" stroke="{ink}" stroke-width="1.1" stroke-dasharray="5,2.5,1.5,2.5"/>
    <text x="252" y="44" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="13.8" font-weight="700" fill="{P['blue_deep']}">VLA Conditioner</text>
    {icon_snowflake(329, 39, r=5.4)}

    <!-- HUGE CRISP 3D ROBOT VISUAL HERO -->
    <image href="{robot_uri}" x="197" y="48" width="124" height="124" preserveAspectRatio="xMidYMid meet" clip-path="url(#clip-hero-robot)"/>

    <!-- Vision-Language Encoder Block -->
    <rect x="186" y="180" width="146" height="58" rx="2.5" fill="{P['blue_f']}" stroke="{ink}" stroke-width="1.0"/>
    <text x="259" y="202" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="12.2" font-weight="700" fill="{ink}">Scene Tokenizer</text>
    <line x1="196" y1="210" x2="322" y2="210" stroke="{ink}" stroke-width="0.55" stroke-opacity="0.3"/>
    <text x="259" y="229" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.4" font-weight="700" font-style="italic" fill="{ink}">E(O<tspan dy="2" font-size="9.4" font-style="normal">t</tspan><tspan dy="-2">, l, q</tspan><tspan dy="2" font-size="9.4" font-style="normal">t</tspan><tspan dy="-2">)</tspan></text>

    <!-- Observation Horizon History Buffer -->
    <rect x="186" y="254" width="146" height="56" rx="2.5" fill="{P['amber_f']}" stroke="{P['amber_deep']}" stroke-width="0.95"/>
    <text x="259" y="276" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="12.2" font-weight="700" fill="{P['amber_deep']}">History Buffer</text>
    <text x="259" y="298" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.8" font-style="italic" fill="{ink}">[O<tspan dy="2" font-size="9.2" font-style="normal">t−2</tspan><tspan dy="-2">, O</tspan><tspan dy="2" font-size="9.2" font-style="normal">t−1</tspan><tspan dy="-2">, O</tspan><tspan dy="2" font-size="9.2" font-style="normal">t</tspan><tspan dy="-2">]</tspan></text>

    <!-- Temporal Fusion Projector -->
    <rect x="186" y="326" width="146" height="40" rx="2.5" fill="{P['rose_f']}" stroke="{P['rose_deep']}" stroke-width="1.0"/>
    <text x="250" y="351" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.4" font-weight="700" fill="{P['rose_deep']}">Cross-Proj <tspan font-style="italic">φ</tspan></text>
    {icon_flame(317, 346)}

    <!-- Conditioning Latent c_t -> Diffusion Head -->
    <path d="M 344,118 L 364,118" fill="none" stroke="{ink}" stroke-width="1.25" marker-end="url(#arr-sm)"/>
    {tensor_slices(368, 102, 58, 32, P["blue_f"],
                   f'<text x="397" y="123.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.8" font-weight="700" font-style="italic" fill="{ink}">c<tspan dy="2.2" font-size="10.4" font-style="normal">t</tspan></text>')}
  </g>

  <!-- STAGE III: DENOISING ACTION DIFFUSION (TOP) & NOISE SCHEDULE + SCORE OBJECTIVE (BOTTOM) -->
  <g id="layer-stage3">
    <line x1="464" y1="224" x2="858" y2="224" stroke="#CBD5E1" stroke-width="0.95" stroke-dasharray="4,3"/>

    <!-- A. PHYSICAL NOISE-TO-TRAJECTORY DENOISING CHAIN -->
    <text x="466" y="32" font-family="Times New Roman, serif" font-size="16.0" font-weight="700" fill="{P['blue_deep']}">A. Iterative Action Denoising</text>

    <!-- Conditioning c_t enters top of Denoising DiT Slab -->
    <path d="M 432,118 L 456,118 L 456,56 L 656,56 L 656,74" fill="none" stroke="{P['blue_deep']}" stroke-width="1.25" marker-end="url(#arr-navy)"/>
    <text x="556" y="50" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.2" font-style="italic" font-weight="700" fill="{P['blue_deep']}">condition c<tspan dy="1.8" font-size="9.0" font-style="normal">t</tspan></text>

    <!-- Noisy Gaussian Action Prior a^(T) (visual jittery waveform!) -->
    <rect x="468" y="88" width="94" height="72" rx="2.5" fill="{P['amber_f']}" stroke="{P['amber_deep']}" stroke-width="1.0" stroke-dasharray="3.5,2"/>
    <path d="M 476,128 L 484,108 L 492,140 L 500,104 L 508,136 L 516,112 L 524,142 L 532,108 L 540,134 L 548,116 L 554,126"
          fill="none" stroke="{P['amber_deep']}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>
    <text x="515" y="179" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.2" font-weight="700" font-style="italic" fill="{P['amber_deep']}">a<tspan dy="-4.5" font-size="9.6" font-style="normal">(T)</tspan><tspan dy="4.5" font-style="normal"> ~ 𝒩(0, I)</tspan></text>

    <path d="M 562,124 L 598,124" fill="none" stroke="{ink}" stroke-width="1.35" marker-end="url(#arr)"/>

    <!-- 3D Denoising DiT / 1D-UNet Slab -->
    {cycle_slab(602, 82, 108, 84, P["rose_f"], "Diffusion DiT", 'ε<tspan dy="2.2" font-size="10.2" font-style="italic">θ</tspan><tspan dy="-2.2">(a</tspan><tspan dy="2.2" font-size="10.0" font-style="normal">t</tspan><tspan dy="-2.2">, c</tspan><tspan dy="2.2" font-size="10.0" font-style="normal">t</tspan><tspan dy="-2.2">, t)</tspan>', stroke=P["rose_deep"])}
    <!-- Iterative Denoise Loop Arrow underneath DiT -->
    <path d="M 696,166 L 696,192 L 616,192 L 616,170" fill="none" stroke="{P['rose_deep']}" stroke-width="1.3" stroke-dasharray="3.5,2" marker-end="url(#arr-rose)"/>
    <text x="656" y="208" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.0" font-style="italic" font-weight="700" fill="{P['rose_deep']}">T → 0 steps</text>

    <path d="M 716,124 L 748,124" fill="none" stroke="{ink}" stroke-width="1.35" marker-end="url(#arr)"/>

    <!-- Clean Smooth Denoised Action Chunk a^(0) -->
    <rect x="752" y="88" width="98" height="72" rx="2.5" fill="{P['teal_f']}" stroke="{P['teal_deep']}" stroke-width="1.1"/>
    <path d="M 762,144 C 782,142 796,104 840,104" fill="none" stroke="{P['teal_deep']}" stroke-width="2.4" stroke-linecap="round"/>
    <circle cx="762" cy="144" r="3.0" fill="{P['teal_deep']}"/>
    <circle cx="801" cy="118" r="3.0" fill="#FFFFFF" stroke="{P['teal_deep']}" stroke-width="1.4"/>
    <circle cx="840" cy="104" r="3.4" fill="{P['rose_deep']}"/>
    <text x="801" y="179" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.2" font-weight="700" font-style="italic" fill="{P['teal_deep']}">a<tspan dy="-4.5" font-size="9.6" font-style="normal">(0)</tspan><tspan dy="4.5" font-style="normal"> (H=16)</tspan></text>

    <!-- Forward wire into Closed-Loop Control -->
    <path d="M 850,124 L 892,124" fill="none" stroke="{ink}" stroke-width="1.35" marker-end="url(#arr)"/>

    <!-- B. REVERSE NOISE SCHEDULE & SCORE MATCHING OBJECTIVE -->
    <text x="466" y="248" font-family="Times New Roman, serif" font-size="16.0" font-weight="700" fill="{P['amber_deep']}">B. Reverse Noise Schedule &amp; Score Objective</text>
    <text x="658" y="274" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.4" font-weight="700" fill="{ink}">Noise Variance Decay (<tspan font-style="italic">β<tspan dy="2" font-size="9.6" font-style="normal">t</tspan></tspan><tspan dy="-2">)</tspan></text>
    {"".join(sched_svg)}

    <!-- Generous Borderless Lavender Diffusion Objective Strip (16.4 px!) -->
    <rect x="464" y="384" width="394" height="40" rx="2.5" fill="{P['loss_f']}"/>
    <text x="661" y="410" text-anchor="middle" font-family="Times New Roman, serif" font-size="16.4" font-weight="700" fill="{ink}">
      ℒ<tspan dy="2.2" font-size="10.8">diff</tspan><tspan dy="-2.2"> = 𝔼</tspan><tspan dy="2.2" font-size="10.0" font-style="italic">t,ε</tspan><tspan dy="-2.2" font-weight="400"> ‖ <tspan font-style="italic">ε</tspan> − <tspan font-style="italic">ε</tspan></tspan><tspan dy="2.2" font-size="10.2" font-style="italic" font-weight="400">θ</tspan><tspan dy="-2.2" font-weight="400">(<tspan font-style="italic">a</tspan></tspan><tspan dy="2.2" font-size="10.0" font-style="normal" font-weight="400">t</tspan><tspan dy="-2.2" font-weight="400">, <tspan font-style="italic">c</tspan></tspan><tspan dy="2.2" font-size="10.0" font-style="normal" font-weight="400">t</tspan><tspan dy="-2.2" font-weight="400">, <tspan font-style="italic">t</tspan>) ‖</tspan><tspan dy="-5.0" font-size="10.0" font-weight="400">2</tspan>
    </text>

    <!-- Rose Gradient Return updating φ & ε_θ -->
    <path d="M 464,404 L 259,404 L 259,370" fill="none" stroke="{P['rose_deep']}" stroke-width="1.5" marker-end="url(#arr-rose)"/>
    <rect x="294" y="394" width="136" height="19" fill="#FFFFFF"/>
    <text x="362" y="408.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.8" font-weight="700" fill="{P['rose_deep']}">∇ℒ<tspan dy="2" font-size="9.2">diff</tspan><tspan dy="-2"> → </tspan><tspan font-style="italic">θ, φ</tspan></text>
  </g>

  <!-- STAGE IV: CLOSED-LOOP ROBOT CONTROL (UNBOXED!) -->
  <g id="layer-stage4">
    <text x="970" y="34" text-anchor="middle" font-family="Times New Roman, serif" font-size="16.2" font-weight="700" fill="{P['teal_deep']}">Closed-Loop Control</text>

    <!-- Smooth Unboxed 3-Phase End-Effector Trajectory Curve -->
    <text x="970" y="70" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="13.0" font-weight="700" fill="{sub}">End-Effector Path</text>
    <line x1="896" y1="204" x2="1044" y2="204" stroke="{ink}" stroke-width="1.0"/>
    <line x1="896" y1="92" x2="896" y2="204" stroke="{ink}" stroke-width="1.0"/>
    <path d="M 906,184 C 928,180 946,136 972,146 C 996,154 1012,110 1034,104" fill="none" stroke="{P['teal_deep']}" stroke-width="2.6" stroke-linecap="round"/>
    <circle cx="906" cy="184" r="4.0" fill="{P['blue_deep']}"/>
    <circle cx="972" cy="146" r="4.2" fill="{P['amber_deep']}"/>
    <circle cx="1034" cy="104" r="4.4" fill="{P['rose_deep']}"/>
    <text x="920" y="198" font-family="Helvetica, Arial, sans-serif" font-size="11.0" font-weight="700" fill="{P['blue_deep']}">Approach</text>
    <text x="972" y="135" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="11.0" font-weight="700" fill="{P['amber_deep']}">Grasp</text>
    <text x="1028" y="95" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="11.0" font-weight="700" fill="{P['rose_deep']}">Lift</text>

    <path d="M 970,222 L 970,248" fill="none" stroke="{ink}" stroke-width="1.25" marker-end="url(#arr)"/>

    <!-- Action Chunk Execution Card -->
    <rect x="890" y="252" width="160" height="72" rx="2.5" fill="{P['teal_f']}" stroke="{P['teal_deep']}" stroke-width="1.05"/>
    <text x="970" y="278" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.6" font-weight="700" fill="{ink}">Receding Horizon</text>
    <text x="970" y="300" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.4" font-style="italic" fill="{ink}">Execute first 8 steps</text>
    <text x="970" y="317" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.0" font-style="italic" fill="{sub}">re-plan from O<tspan dy="1.8" font-size="8.8" font-style="normal">t+8</tspan></text>

    <line x1="890" y1="348" x2="1050" y2="348" stroke="#BFE2D9" stroke-width="1.0" stroke-dasharray="3,2"/>

    <!-- Unboxed Control Rate Footer -->
    <g transform="translate(906,379) scale(1.36) translate(-906,-379)">{icon_bolt(906, 379)}</g>
    <text x="978" y="384" text-anchor="middle" font-family="Times New Roman, serif" font-size="16.4" font-weight="700" fill="{P['teal_deep']}">50 Hz Control</text>
    <text x="970" y="408" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="12.2" font-weight="600" fill="{sub}">Smooth Multimodal Actions</text>
  </g>

  <!-- CENTERED SINGLE-ROW SEMANTIC LEGEND -->
  <g id="layer-legend" transform="translate(26, 0)">
    {icon_snowflake(18, 488.5, r=4.6)}
    <rect x="28" y="482.5" width="12.5" height="11.5" rx="1" fill="{P['blue_f']}" stroke="{ink}" stroke-width="0.85"/>
    <text x="45.5" y="493" font-family="Times New Roman, serif" font-size="14.2" fill="{ink}">Frozen VLA Enc.</text>

    {icon_flame(164, 488.5)}
    <rect x="174" y="482.5" width="12.5" height="11.5" rx="1" fill="{P['rose_f']}" stroke="{P['rose_deep']}" stroke-width="0.85"/>
    <text x="191.5" y="493" font-family="Times New Roman, serif" font-size="14.2" fill="{ink}">Diffusion DiT / Proj</text>

    <rect x="336" y="482.5" width="12.5" height="11.5" rx="1" fill="{P['amber_f']}" stroke="{P['amber_deep']}" stroke-width="0.85"/>
    <text x="353.5" y="493" font-family="Times New Roman, serif" font-size="14.2" fill="{ink}">History / Noise</text>

    <rect x="468" y="482.5" width="12.5" height="11.5" rx="1" fill="{P['loss_f']}" stroke="{P['loss_deep']}" stroke-width="0.85"/>
    <text x="485.5" y="493" font-family="Times New Roman, serif" font-size="14.2" fill="{ink}">Diffusion Loss (ℒ)</text>

    <rect x="620" y="482.5" width="12.5" height="11.5" rx="1" fill="{P['teal_f']}" stroke="{P['teal_deep']}" stroke-width="0.85"/>
    <text x="637.5" y="493" font-family="Times New Roman, serif" font-size="14.2" fill="{ink}">Clean Trajectory</text>

    <line x1="762" y1="488.5" x2="790" y2="488.5" stroke="{ink}" stroke-width="1.15" stroke-dasharray="4,2.5" marker-end="url(#arr-sm)"/>
    <text x="797" y="493" font-family="Times New Roman, serif" font-size="14.2" fill="{ink}">Denoise Loop</text>
  </g>
</svg>
'''


def main() -> None:
    out_svg = Path(__file__).resolve().parent / "agent_pipeline.svg"
    out_svg.write_text(build_agent_svg(), encoding="utf-8")
    print(f"Wrote agent SVG (Embodied Diffusion Policy, Layout C) -> {out_svg}")


if __name__ == "__main__":
    main()
