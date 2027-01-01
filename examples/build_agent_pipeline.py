#!/usr/bin/env python3
"""Generate Example 3: FiLM-Conditioned 3D Visuomotor Diffusion Policy with CFG (Layout C — CoRL/NeurIPS Oral Grade).

Rich, publication-grade classic robotics diffusion policy showcasing:
  - Stage I (Multi-View Observations): Language command + Real External RGB View + 3D Point-Cloud Grid + 6-DoF Joint State.
  - Stage II (Embodied VLA Conditioner): Hero 3D Robot Mascot + Multi-Modal Fusion (RGB + 3D + Proprio)
    + Observation Horizon Window + Sinusoidal Timestep Embedding t_emb -> FiLM (γ, β).
  - Stage III (FiLM-Conditioned Diffusion DiT & CFG):
      * A. Noisy Gaussian action prior a^(T) -> Stacked 3D Diffusion DiT (Self-Attn + Cross-Attn + FiLM(γ,β))
           with DDIM fast-sampling loop (T -> 0) -> Clean 16-step 6-DoF action chunk a^(0).
      * B. Left: Classifier-Free Guidance (CFG) Score Vector Steering Plot (ε_∅ -> ε_c steered by w);
           Right: DDIM Variance Decay Schedule; Bottom: large borderless Score Matching objective ℒ_diff.
  - Stage IV (Closed-Loop Control): 3-Phase End-Effector Path (Approach -> Grasp -> Lift)
    + Binary Gripper Aperture Timeline + 50 Hz Receding-Horizon Execution.
  - 100% pure-vector SVG (zero <filter> tags) + 2 royalty-free assets, calibrated to 1080 x 512 px.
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
    j_svg = [f'<line x1="24" y1="398" x2="138" y2="398" stroke="{ink}" stroke-width="0.9"/>']
    for i, (jl, v) in enumerate(joints):
        bx = 28 + i * 17.8
        bh = v * 30.0
        col = P["teal_mid"] if jl == "G" else P["blue_mid"]
        j_svg.append(
            f'<rect x="{bx:.1f}" y="{398-bh:.1f}" width="12.0" height="{bh:.1f}" fill="{col}" stroke="{ink}" stroke-width="0.7"/>'
            f'<text x="{bx+6.0:.1f}" y="413" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.2" font-weight="700" fill="{sub}">{jl}</text>'
        )

    # Stage I: 3D Point-Cloud Mini Grid (visual voxel dots)
    pc_dots = []
    pts_3d = [(36, 266), (48, 258), (62, 262), (76, 256), (92, 264), (108, 260),
              (42, 278), (58, 274), (72, 280), (88, 274), (104, 278), (118, 270),
              (52, 290), (68, 292), (84, 288), (98, 292)]
    for i, (px, py) in enumerate(pts_3d):
        col = P["rose_deep"] if i in (1, 2, 7, 8) else P["blue_deep"]
        pc_dots.append(f'<circle cx="{px}" cy="{py}" r="2.2" fill="{col}"/>')

    # Stage III-B Right: DDIM Reverse Noise Decay Bars (x=668..850)
    noise_bars = [("T", 0.96, P["amber_deep"]), ("3T/4", 0.72, P["amber_mid"]), ("T/2", 0.46, P["amber_f"]),
                  ("T/4", 0.24, P["rose_f"]), ("0", 0.08, P["teal_mid"])]
    sched_svg = [f'<line x1="670" y1="350" x2="852" y2="350" stroke="{ink}" stroke-width="0.95"/>']
    for i, (lbl, v, col) in enumerate(noise_bars):
        bx = 678 + i * 34.5
        bh = v * 46.0
        sched_svg.append(
            f'<rect x="{bx:.1f}" y="{350-bh:.1f}" width="21.0" height="{bh:.1f}" rx="1.2" fill="{col}" stroke="{ink}" stroke-width="0.75"/>'
            f'<text x="{bx+10.5:.1f}" y="366" text-anchor="middle" font-family="Times New Roman, serif" font-size="11.6" font-style="italic" font-weight="700" fill="{ink}">{lbl}</text>'
        )

    # Stage III-B Left: CFG Score Steering Vector Geometry (cleanly below subtitle)
    ox, oy = 488.0, 354.0
    ux, uy = ox + 74.0, oy - 14.0
    cx, cy = ox + 90.0, oy - 44.0
    gx, gy = ox + 112.0, oy - 64.0

    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="512" viewBox="0 0 1080 512">
  <defs>
    {standard_defs()}
    <clipPath id="clip-hero-robot"><rect x="197" y="46" width="122" height="122" rx="4"/></clipPath>
    <clipPath id="clip-cam-view"><rect x="34" y="122" width="92" height="92" rx="2.5"/></clipPath>
  </defs>
  <rect width="1080" height="512" fill="#FFFFFF"/>

  <!-- LAYER 0: CLEAN 4-ZONE HORIZONTAL FRAME (Layout C — CoRL/NeurIPS Diffusion Policy) -->
  <g id="layer-frame">
    <rect x="872" y="10" width="196" height="438" fill="#F4FBF8"/>
    <rect x="12" y="10" width="1056" height="438" rx="3" fill="none" stroke="{ink}" stroke-width="1.05" stroke-dasharray="5,3"/>
    <line x1="152" y1="10" x2="152" y2="448" stroke="{ink}" stroke-width="0.95" stroke-dasharray="4,3"/>
    <line x1="444" y1="10" x2="444" y2="448" stroke="{ink}" stroke-width="0.95" stroke-dasharray="4,3"/>
    <line x1="872" y1="10" x2="872" y2="448" stroke="{ink}" stroke-width="1.25" stroke-dasharray="6,3.5"/>

    <text x="82" y="470" text-anchor="middle" font-family="Times New Roman, serif" font-size="16.0" font-weight="700" fill="{ink}">(I) Multi-View Obs.</text>
    <text x="298" y="470" text-anchor="middle" font-family="Times New Roman, serif" font-size="16.0" font-weight="700" fill="{ink}">(II) Embodied VLA Core</text>
    <text x="658" y="470" text-anchor="middle" font-family="Times New Roman, serif" font-size="16.0" font-weight="700" fill="{ink}">(III) FiLM-Conditioned Diffusion &amp; CFG</text>
    <text x="970" y="470" text-anchor="middle" font-family="Times New Roman, serif" font-size="16.0" font-weight="700" fill="{ink}">(IV) Control</text>
  </g>

  <!-- STAGE I: COMMAND + RGB VIEW + 3D POINT CLOUD + 6-DoF JOINT STATE -->
  <g id="layer-stage1">
    <rect x="22" y="28" width="118" height="68" rx="2.5" fill="{P['slate_f']}" stroke="{ink}" stroke-width="1.0"/>
    <text x="81" y="48" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="12.0" font-weight="700" fill="{ink}">Command <tspan font-family="Times New Roman, serif" font-style="italic">l</tspan></text>
    <text x="81" y="68" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.0" font-style="italic" font-weight="600" fill="{ink}">“Pick up the</text>
    <text x="81" y="85" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.0" font-style="italic" font-weight="600" fill="{ink}">red mug”</text>

    <!-- Real Camera RGB Observation O_t -->
    <image href="{scene_uri}" x="34" y="122" width="92" height="92" preserveAspectRatio="xMidYMid slice" clip-path="url(#clip-cam-view)"/>
    <rect x="34" y="122" width="92" height="92" rx="2.5" fill="none" stroke="{ink}" stroke-width="1.1"/>
    <text x="81" y="232" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.2" font-weight="700" fill="{ink}">RGB View <tspan font-style="italic">O<tspan dy="1.8" font-size="9.0" font-style="normal">t</tspan></tspan></text>

    <!-- 3D Point-Cloud Mini Representation P_t -->
    <rect x="24" y="246" width="114" height="58" rx="2" fill="#FAFCFF" stroke="{P['blue_deep']}" stroke-width="0.9"/>
    {"".join(pc_dots)}
    <text x="81" y="321" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.2" font-weight="700" fill="{P['blue_deep']}">3D Cloud <tspan font-style="italic">P<tspan dy="1.8" font-size="9.0" font-style="normal">t</tspan></tspan></text>

    <!-- 6-DoF Robot Joint State q_t -->
    <text x="81" y="356" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.2" font-weight="700" fill="{ink}">Joints <tspan font-style="italic">q<tspan dy="1.8" font-size="9.0" font-style="normal">t</tspan></tspan></text>
    {"".join(j_svg)}

    <!-- Orthogonal routing into VLA Core -->
    <path d="M 140,62 L 158,62 L 158,144 L 170,144" fill="none" stroke="{ink}" stroke-width="1.2" marker-end="url(#arr)"/>
    <path d="M 126,168 L 170,168" fill="none" stroke="{ink}" stroke-width="1.25" marker-end="url(#arr)"/>
    <path d="M 138,275 L 170,275" fill="none" stroke="{P['blue_deep']}" stroke-width="1.2" marker-end="url(#arr-navy)"/>
    <path d="M 138,382 L 158,382 L 158,342 L 170,342" fill="none" stroke="{ink}" stroke-width="1.2" marker-end="url(#arr)"/>
  </g>

  <!-- STAGE II: HERO 3D ROBOT VLA CONDITIONER + FiLM GENERATOR -->
  <g id="layer-stage2">
    <rect x="174" y="24" width="170" height="366" rx="3.5" fill="#FFFFFF" stroke="{ink}" stroke-width="1.1" stroke-dasharray="5,2.5,1.5,2.5"/>
    <text x="252" y="43" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="13.6" font-weight="700" fill="{P['blue_deep']}">VLA Conditioner</text>
    {icon_snowflake(329, 38, r=5.4)}

    <!-- HUGE CRISP 3D ROBOT VISUAL HERO -->
    <image href="{robot_uri}" x="197" y="46" width="122" height="122" preserveAspectRatio="xMidYMid meet" clip-path="url(#clip-hero-robot)"/>

    <!-- Multi-Modal 2D+3D Tokenizer -->
    <rect x="186" y="176" width="146" height="58" rx="2.5" fill="{P['blue_f']}" stroke="{ink}" stroke-width="1.0"/>
    <text x="259" y="197" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="12.0" font-weight="700" fill="{ink}">2D + 3D Fusion</text>
    <line x1="196" y1="205" x2="322" y2="205" stroke="{ink}" stroke-width="0.55" stroke-opacity="0.3"/>
    <text x="259" y="224" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.0" font-weight="700" font-style="italic" fill="{ink}">E(O<tspan dy="2" font-size="9.0" font-style="normal">t</tspan><tspan dy="-2">, P</tspan><tspan dy="2" font-size="9.0" font-style="normal">t</tspan><tspan dy="-2">, l, q</tspan><tspan dy="2" font-size="9.0" font-style="normal">t</tspan><tspan dy="-2">)</tspan></text>

    <!-- Observation Horizon History Buffer -->
    <rect x="186" y="248" width="146" height="54" rx="2.5" fill="{P['amber_f']}" stroke="{P['amber_deep']}" stroke-width="0.95"/>
    <text x="259" y="269" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="12.0" font-weight="700" fill="{P['amber_deep']}">Horizon Window</text>
    <text x="259" y="290" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.6" font-style="italic" fill="{ink}">[O<tspan dy="2" font-size="9.0" font-style="normal">t−2</tspan><tspan dy="-2">, O</tspan><tspan dy="2" font-size="9.0" font-style="normal">t−1</tspan><tspan dy="-2">, O</tspan><tspan dy="2" font-size="9.0" font-style="normal">t</tspan><tspan dy="-2">]</tspan></text>

    <!-- FiLM Scale/Shift Conditioning MLP -->
    <rect x="186" y="318" width="146" height="54" rx="2.5" fill="{P['rose_f']}" stroke="{P['rose_deep']}" stroke-width="1.0"/>
    <text x="250" y="340" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="12.2" font-weight="700" fill="{P['rose_deep']}">FiLM Proj <tspan font-family="Times New Roman, serif" font-style="italic">φ</tspan></text>
    <text x="259" y="361" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.4" font-style="italic" fill="{ink}">(c<tspan dy="1.8" font-size="9.0" font-style="normal">t</tspan><tspan dy="-1.8">, t</tspan><tspan dy="1.8" font-size="9.0" font-style="normal">emb</tspan><tspan dy="-1.8">) → (γ, β)</tspan></text>
    {icon_flame(317, 336)}

    <!-- Conditioning Latent c_t & FiLM (γ, β) -> Diffusion Head -->
    <path d="M 344,116 L 364,116" fill="none" stroke="{ink}" stroke-width="1.25" marker-end="url(#arr-sm)"/>
    {tensor_slices(368, 100, 58, 32, P["blue_f"],
                   f'<text x="397" y="121.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="15.4" font-weight="700" font-style="italic" fill="{ink}">c<tspan dy="2.2" font-size="10.0" font-style="normal">t</tspan></text>')}

    <!-- Sinusoidal Timestep Embedding Pill -->
    <rect x="366" y="156" width="62" height="28" rx="2" fill="{P['amber_f']}" stroke="{P['amber_deep']}" stroke-width="0.95"/>
    <text x="397" y="175" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.8" font-weight="700" font-style="italic" fill="{P['amber_deep']}">t<tspan dy="2" font-size="9.2" font-style="normal">emb</tspan></text>
    <path d="M 397,156 L 397,136" fill="none" stroke="{P['amber_deep']}" stroke-width="1.15" marker-end="url(#arr-amber)"/>
  </g>

  <!-- STAGE III: FiLM-CONDITIONED DIFFUSION DiT (TOP) & CFG VECTOR STEERING + SCHEDULE (BOTTOM) -->
  <g id="layer-stage3">
    <line x1="464" y1="226" x2="858" y2="226" stroke="#CBD5E1" stroke-width="0.95" stroke-dasharray="4,3"/>

    <!-- A. PHYSICAL NOISE-TO-TRAJECTORY FiLM-DiT DENOISING CHAIN -->
    <text x="466" y="32" font-family="Times New Roman, serif" font-size="16.0" font-weight="700" fill="{P['blue_deep']}">A. FiLM-Conditioned Action Denoising</text>

    <!-- Conditioning (c_t, γ, β) enters top of Denoising DiT Slab -->
    <path d="M 432,116 L 456,116 L 456,56 L 656,56 L 656,74" fill="none" stroke="{P['blue_deep']}" stroke-width="1.25" marker-end="url(#arr-navy)"/>
    <text x="556" y="50" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.2" font-style="italic" font-weight="700" fill="{P['blue_deep']}">FiLM(γ, β) from (c<tspan dy="1.8" font-size="9.0" font-style="normal">t</tspan><tspan dy="-1.8">, t</tspan><tspan dy="1.8" font-size="9.0" font-style="normal">emb</tspan><tspan dy="-1.8">)</tspan></text>

    <!-- Noisy Gaussian Action Prior a^(T) -->
    <rect x="468" y="86" width="90" height="76" rx="2.5" fill="{P['amber_f']}" stroke="{P['amber_deep']}" stroke-width="1.0" stroke-dasharray="3.5,2"/>
    <path d="M 476,128 L 484,106 L 491,142 L 499,104 L 506,138 L 514,110 L 521,144 L 529,106 L 537,136 L 545,114 L 551,126"
          fill="none" stroke="{P['amber_deep']}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>
    <text x="513" y="182" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.8" font-weight="700" font-style="italic" fill="{P['amber_deep']}">a<tspan dy="-4.2" font-size="9.4" font-style="normal">(T)</tspan><tspan dy="4.2" font-style="normal"> ~ 𝒩(0,I)</tspan></text>

    <path d="M 558,124 L 590,124" fill="none" stroke="{ink}" stroke-width="1.35" marker-end="url(#arr)"/>

    <!-- Rich 3D Diffusion DiT Block showing internal sub-layers -->
    {cycle_slab(594, 78, 124, 92, P["rose_f"], "N × Diffusion DiT", 'ε<tspan dy="2.2" font-size="10.0" font-style="italic">θ</tspan><tspan dy="-2.2">(a</tspan><tspan dy="2.2" font-size="9.8" font-style="normal">t</tspan><tspan dy="-2.2">, c</tspan><tspan dy="2.2" font-size="9.8" font-style="normal">t</tspan><tspan dy="-2.2">, t)</tspan>', stroke=P["rose_deep"])}
    <rect x="603" y="138" width="106" height="22" rx="1.8" fill="#FFFFFF" stroke="{P['rose_deep']}" stroke-width="0.75"/>
    <text x="656" y="153" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.2" font-weight="700" fill="{P['rose_deep']}">Attn + FiLM(γ,β)</text>

    <!-- Iterative DDIM Denoising Loop Arrow underneath DiT -->
    <path d="M 702,170 L 702,196 L 610,196 L 610,174" fill="none" stroke="{P['rose_deep']}" stroke-width="1.3" stroke-dasharray="3.5,2" marker-end="url(#arr-rose)"/>
    <text x="656" y="212" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.0" font-style="italic" font-weight="700" fill="{P['rose_deep']}">DDIM 10-step (T → 0)</text>

    <path d="M 724,124 L 750,124" fill="none" stroke="{ink}" stroke-width="1.35" marker-end="url(#arr)"/>

    <!-- Clean Smooth Denoised Action Chunk a^(0) -->
    <rect x="754" y="86" width="96" height="76" rx="2.5" fill="{P['teal_f']}" stroke="{P['teal_deep']}" stroke-width="1.1"/>
    <path d="M 764,146 C 784,144 798,104 840,104" fill="none" stroke="{P['teal_deep']}" stroke-width="2.4" stroke-linecap="round"/>
    <circle cx="764" cy="146" r="3.0" fill="{P['teal_deep']}"/>
    <circle cx="802" cy="118" r="3.0" fill="#FFFFFF" stroke="{P['teal_deep']}" stroke-width="1.4"/>
    <circle cx="840" cy="104" r="3.4" fill="{P['rose_deep']}"/>
    <text x="802" y="182" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.8" font-weight="700" font-style="italic" fill="{P['teal_deep']}">a<tspan dy="-4.2" font-size="9.4" font-style="normal">(0)</tspan><tspan dy="4.2" font-style="normal"> (H=16)</tspan></text>

    <path d="M 850,124 L 890,124" fill="none" stroke="{ink}" stroke-width="1.35" marker-end="url(#arr)"/>

    <!-- B. CLASSIFIER-FREE GUIDANCE (LEFT) & DDIM VARIANCE DECAY (RIGHT) -->
    <text x="466" y="249" font-family="Times New Roman, serif" font-size="16.0" font-weight="700" fill="{P['amber_deep']}">B. Classifier-Free Guidance &amp; Score Objective</text>

    <!-- Left Pillar: Unboxed CFG Vector Steering Diagram -->
    <text x="546" y="270" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.0" font-weight="700" fill="{ink}">CFG Steering (<tspan font-style="italic">w</tspan>)</text>
    <line x1="472" y1="{oy:.1f}" x2="634" y2="{oy:.1f}" stroke="#E2E8F0" stroke-width="0.9"/>
    <line x1="{ox:.1f}" y1="278" x2="{ox:.1f}" y2="366" stroke="#E2E8F0" stroke-width="0.9"/>
    <line x1="{ox:.1f}" y1="{oy:.1f}" x2="{ux:.1f}" y2="{uy:.1f}" stroke="{P['gray_line']}" stroke-width="1.6" stroke-dasharray="3.5,2" marker-end="url(#arr-muted)"/>
    <line x1="{ox:.1f}" y1="{oy:.1f}" x2="{cx:.1f}" y2="{cy:.1f}" stroke="{P['blue_deep']}" stroke-width="2.3" marker-end="url(#arr-navy)"/>
    <line x1="{ux:.1f}" y1="{uy:.1f}" x2="{gx:.1f}" y2="{gy:.1f}" stroke="{P['amber_deep']}" stroke-width="1.6" stroke-dasharray="3,2"/>
    <line x1="{ox:.1f}" y1="{oy:.1f}" x2="{gx:.1f}" y2="{gy:.1f}" stroke="{P['rose_deep']}" stroke-width="2.6" marker-end="url(#arr-rose)"/>
    <circle cx="{ox:.1f}" cy="{oy:.1f}" r="3.6" fill="{ink}"/>
    <text x="{ux+6:.1f}" y="{uy+6:.1f}" font-family="Times New Roman, serif" font-size="13.4" font-style="italic" font-weight="700" fill="{sub}">ε<tspan dy="1.8" font-size="9.0" font-style="normal">∅</tspan></text>
    <text x="{cx-26:.1f}" y="{cy+19:.1f}" font-family="Times New Roman, serif" font-size="13.6" font-style="italic" font-weight="700" fill="{P['blue_deep']}">ε<tspan dy="1.8" font-size="9.0" font-style="normal">c</tspan></text>
    <text x="{gx+6:.1f}" y="{gy+4:.1f}" font-family="Times New Roman, serif" font-size="14.2" font-style="italic" font-weight="700" fill="{P['rose_deep']}">ε̃</text>
    <text x="556" y="376" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.4" font-style="italic" font-weight="700" fill="{P['rose_deep']}">ε̃ = ε<tspan dy="1.6" font-size="8.4" font-style="normal">∅</tspan><tspan dy="-1.6"> + w(ε</tspan><tspan dy="1.6" font-size="8.4" font-style="normal">c</tspan><tspan dy="-1.6">−ε</tspan><tspan dy="1.6" font-size="8.4" font-style="normal">∅</tspan><tspan dy="-1.6">)</tspan></text>

    <line x1="654" y1="262" x2="654" y2="378" stroke="#E5D5BE" stroke-width="0.9" stroke-dasharray="3,2"/>

    <!-- Right Pillar: DDIM Noise Variance Decay Schedule -->
    <text x="760" y="271" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.2" font-weight="700" fill="{ink}">Noise Schedule (<tspan font-style="italic">β<tspan dy="1.8" font-size="9.2" font-style="normal">t</tspan></tspan><tspan dy="-1.8">)</tspan></text>
    {"".join(sched_svg)}

    <!-- Generous Borderless Lavender Diffusion Objective Strip -->
    <rect x="464" y="390" width="394" height="40" rx="2.5" fill="{P['loss_f']}"/>
    <text x="661" y="416" text-anchor="middle" font-family="Times New Roman, serif" font-size="16.4" font-weight="700" fill="{ink}">
      ℒ<tspan dy="2.2" font-size="10.8">diff</tspan><tspan dy="-2.2"> = 𝔼</tspan><tspan dy="2.2" font-size="10.0" font-style="italic">t,ε</tspan><tspan dy="-2.2" font-weight="400"> ‖ <tspan font-style="italic">ε</tspan> − <tspan font-style="italic">ε</tspan></tspan><tspan dy="2.2" font-size="10.2" font-style="italic" font-weight="400">θ</tspan><tspan dy="-2.2" font-weight="400">(<tspan font-style="italic">a</tspan></tspan><tspan dy="2.2" font-size="10.0" font-style="normal" font-weight="400">t</tspan><tspan dy="-2.2" font-weight="400">, <tspan font-style="italic">c</tspan></tspan><tspan dy="2.2" font-size="10.0" font-style="normal" font-weight="400">t</tspan><tspan dy="-2.2" font-weight="400">, <tspan font-style="italic">t</tspan>) ‖</tspan><tspan dy="-5.0" font-size="10.0" font-weight="400">2</tspan>
    </text>

    <!-- Rose Gradient Return updating φ & ε_θ -->
    <path d="M 464,410 L 259,410 L 259,376" fill="none" stroke="{P['rose_deep']}" stroke-width="1.5" marker-end="url(#arr-rose)"/>
    <rect x="294" y="400" width="136" height="19" fill="#FFFFFF"/>
    <text x="362" y="414.5" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.8" font-weight="700" fill="{P['rose_deep']}">∇ℒ<tspan dy="2" font-size="9.2">diff</tspan><tspan dy="-2"> → </tspan><tspan font-style="italic">θ, φ</tspan></text>
  </g>

  <!-- STAGE IV: CLOSED-LOOP CONTROL + GRIPPER APERTURE TIMELINE -->
  <g id="layer-stage4">
    <text x="970" y="34" text-anchor="middle" font-family="Times New Roman, serif" font-size="16.2" font-weight="700" fill="{P['teal_deep']}">Closed-Loop Control</text>

    <!-- 1. Smooth 3-Phase End-Effector Trajectory Curve -->
    <text x="970" y="64" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="12.6" font-weight="700" fill="{sub}">6-DoF End-Effector Path</text>
    <line x1="896" y1="186" x2="1044" y2="186" stroke="{ink}" stroke-width="1.0"/>
    <line x1="896" y1="84" x2="896" y2="186" stroke="{ink}" stroke-width="1.0"/>
    <path d="M 906,166 C 928,162 946,122 972,132 C 996,140 1012,102 1034,96" fill="none" stroke="{P['teal_deep']}" stroke-width="2.6" stroke-linecap="round"/>
    <circle cx="906" cy="166" r="4.0" fill="{P['blue_deep']}"/>
    <circle cx="972" cy="132" r="4.2" fill="{P['amber_deep']}"/>
    <circle cx="1034" cy="96" r="4.4" fill="{P['rose_deep']}"/>
    <text x="920" y="180" font-family="Helvetica, Arial, sans-serif" font-size="10.8" font-weight="700" fill="{P['blue_deep']}">Approach</text>
    <text x="972" y="121" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.8" font-weight="700" fill="{P['amber_deep']}">Grasp</text>
    <text x="1028" y="88" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.8" font-weight="700" fill="{P['rose_deep']}">Lift</text>

    <!-- 2. Gripper Aperture Step Signal (Open -> Close -> Hold) -->
    <text x="970" y="214" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="11.6" font-weight="700" fill="{sub}">Gripper State</text>
    <path d="M 898,226 L 964,226 L 964,248 L 1042,248" fill="none" stroke="{P['rose_deep']}" stroke-width="2.0"/>
    <text x="928" y="242" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.4" font-weight="700" fill="{P['blue_deep']}">Open</text>
    <text x="1008" y="240" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.4" font-weight="700" fill="{P['rose_deep']}">Close &amp; Hold</text>

    <path d="M 970,258 L 970,276" fill="none" stroke="{ink}" stroke-width="1.2" marker-end="url(#arr-sm)"/>

    <!-- 3. Receding Horizon Execution Card -->
    <rect x="890" y="280" width="160" height="68" rx="2.5" fill="{P['teal_f']}" stroke="{P['teal_deep']}" stroke-width="1.05"/>
    <text x="970" y="304" text-anchor="middle" font-family="Times New Roman, serif" font-size="14.4" font-weight="700" fill="{ink}">Receding Horizon</text>
    <text x="970" y="324" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.2" font-style="italic" fill="{ink}">Execute H<tspan dy="1.8" font-size="8.8" font-style="normal">a</tspan><tspan dy="-1.8"> = 8 steps</tspan></text>
    <text x="970" y="340" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.6" font-style="italic" fill="{sub}">re-plan from O<tspan dy="1.8" font-size="8.6" font-style="normal">t+8</tspan></text>

    <line x1="890" y1="364" x2="1050" y2="364" stroke="#BFE2D9" stroke-width="1.0" stroke-dasharray="3,2"/>

    <g transform="translate(906,393) scale(1.34) translate(-906,-393)">{icon_bolt(906, 393)}</g>
    <text x="978" y="398" text-anchor="middle" font-family="Times New Roman, serif" font-size="16.4" font-weight="700" fill="{P['teal_deep']}">50 Hz Control</text>
    <text x="970" y="422" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="12.0" font-weight="600" fill="{sub}">Smooth Multimodal Actions</text>
  </g>

  <!-- CENTERED SINGLE-ROW SEMANTIC LEGEND -->
  <g id="layer-legend" transform="translate(26, 0)">
    {icon_snowflake(18, 496.5, r=4.6)}
    <rect x="28" y="490.5" width="12.5" height="11.5" rx="1" fill="{P['blue_f']}" stroke="{ink}" stroke-width="0.85"/>
    <text x="45.5" y="501" font-family="Times New Roman, serif" font-size="14.2" fill="{ink}">Frozen 2D+3D Enc.</text>

    {icon_flame(172, 496.5)}
    <rect x="182" y="490.5" width="12.5" height="11.5" rx="1" fill="{P['rose_f']}" stroke="{P['rose_deep']}" stroke-width="0.85"/>
    <text x="199.5" y="501" font-family="Times New Roman, serif" font-size="14.2" fill="{ink}">FiLM DiT / CFG</text>

    <rect x="316" y="490.5" width="12.5" height="11.5" rx="1" fill="{P['amber_f']}" stroke="{P['amber_deep']}" stroke-width="0.85"/>
    <text x="333.5" y="501" font-family="Times New Roman, serif" font-size="14.2" fill="{ink}">Horizon / Noise</text>

    <rect x="448" y="490.5" width="12.5" height="11.5" rx="1" fill="{P['loss_f']}" stroke="{P['loss_deep']}" stroke-width="0.85"/>
    <text x="465.5" y="501" font-family="Times New Roman, serif" font-size="14.2" fill="{ink}">Score Loss (ℒ)</text>

    <rect x="578" y="490.5" width="12.5" height="11.5" rx="1" fill="{P['teal_f']}" stroke="{P['teal_deep']}" stroke-width="0.85"/>
    <text x="595.5" y="501" font-family="Times New Roman, serif" font-size="14.2" fill="{ink}">Denoised Action</text>

    <line x1="718" y1="496.5" x2="746" y2="496.5" stroke="{ink}" stroke-width="1.15" stroke-dasharray="4,2.5" marker-end="url(#arr-sm)"/>
    <text x="753" y="501" font-family="Times New Roman, serif" font-size="14.2" fill="{ink}">DDIM Denoise Loop</text>
  </g>
</svg>
'''


def main() -> None:
    out_svg = Path(__file__).resolve().parent / "agent_pipeline.svg"
    out_svg.write_text(build_agent_svg(), encoding="utf-8")
    print(f"Wrote agent SVG (FiLM-CFG 3D Diffusion Policy, Layout C) -> {out_svg}")


if __name__ == "__main__":
    main()
