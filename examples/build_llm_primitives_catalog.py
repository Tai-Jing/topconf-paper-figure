#!/usr/bin/env python3
"""Compact visual showcase & self-test of all 20 LLM research primitives with Tier-1 highlight demo (1080 x 528 px)."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "references"))
from svg_primitives import (  # noqa: E402
    PALETTE as P,
    causal_attention_mask,
    diagnostic_sparkline,
    doc_stack_icon,
    dual_pdf_fusion,
    grpo_group_rollout,
    interleaved_modal_ribbon,
    knowledge_graph_mini,
    kv_cache_grid,
    mcts_search_tree,
    memory_hierarchy_bar,
    moe_router_bank,
    preference_pair_fork,
    react_cycle_ring,
    rope_freq_spectrum,
    sparsity_24_grid,
    speculative_verify_strip,
    ssm_chunk_matrix,
    stage_banner_box,
    standard_defs,
    step_badge,
    tool_pill,
    vector_db_cylinder,
)


def build_llm_catalog_svg() -> str:
    ink = P["ink"]
    sub = "#2C3540"

    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="528" viewBox="0 0 1080 528">
  <defs>
    {standard_defs()}
  </defs>
  <rect width="1080" height="528" fill="#FFFFFF"/>

  <!-- PANEL 1: CORE LLM (CAUSAL / SINK / FLASH ATTENTION, RoPE SPECTRUM, MAMBA/SSD) -->
  <g id="panel-core-llm">
    {stage_banner_box(10, 10, 344, 248, "1. Attention, RoPE &amp; State-Space (SSM)", header_fill=P["blue_f"], title_color=P["blue_deep"], border=P["blue_deep"])}

    {causal_attention_mask(26, 46, size=66, n=6, mode="causal", label="Causal Mask")}
    {causal_attention_mask(148, 46, size=66, n=6, mode="sink_window", label="Sink + Window")}
    {causal_attention_mask(270, 46, size=66, n=6, mode="tiled", label="Flash Tiled")}

    <line x1="22" y1="136" x2="342" y2="136" stroke="#CBD5E1" stroke-width="0.85" stroke-dasharray="3,2"/>

    {rope_freq_spectrum(30, 158, w=138, h=68, n_bars=10, label="RoPE / MrRoPE Spectrum")}
    {ssm_chunk_matrix(224, 150, size=76, n=6, label="Mamba / SSD Chunks")}
  </g>

  <!-- PANEL 2: TIER-1 HIGHLIGHTED SPARSE MoE & KV-CACHE MEMORY LAYOUTS -->
  <g id="panel-moe-kv">
    {stage_banner_box(366, 10, 348, 248, "2. Sparse MoE (Highlighted) &amp; KV-Cache", header_fill=P["rose_f"], title_color=P["rose_deep"], border=P["rose_deep"])}

    {moe_router_bank(420, 45, w=240, h=96, n_experts=4, active_idx=(1, 3), shared=True, label="Top-2 MoE + Shared Expert &amp; Softmax Router", highlight=True)}

    <line x1="378" y1="168" x2="702" y2="168" stroke="#CBD5E1" stroke-width="0.85" stroke-dasharray="3,2"/>

    {kv_cache_grid(392, 188, w=138, h=42, n_slots=8, sink=2, window=3, mode="streaming", label="StreamingLLM Sink+Win")}
    {kv_cache_grid(564, 188, w=138, h=42, n_slots=8, mode="paged", label="PagedAttention Blocks")}
  </g>

  <!-- PANEL 3: SPECULATIVE DECODING, 2:4 SPARSITY & SRAM/HBM WALL -->
  <g id="panel-efficiency">
    {stage_banner_box(726, 10, 344, 248, "3. Speculative, 2:4 Sparsity &amp; HBM Wall", header_fill=P["teal_f"], title_color=P["teal_deep"], border=P["teal_deep"])}

    <text x="898" y="51" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="11.2" font-weight="700" fill="{sub}">Parallel Target Verification &amp; Bonus Resample</text>
    {speculative_verify_strip(812, 60, tokens=("y₁", "y₂", "y₃", "y₄"), accepted=3, bonus=True, cell_w=28, cell_h=25)}

    <line x1="738" y1="120" x2="1058" y2="120" stroke="#CBD5E1" stroke-width="0.85" stroke-dasharray="3,2"/>

    {sparsity_24_grid(744, 152, w=146, h=56, rows=3, label="2:4 Pruning + 2-bit Idx")}
    {memory_hierarchy_bar(912, 142, w=142, h=76, top_label="On-Chip SRAM", bot_label="GPU HBM")}
    <text x="983" y="232" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.4" font-weight="700" fill="{ink}">SRAM ↔ HBM Tiled I/O</text>
  </g>

  <!-- PANEL 4: POST-TRAINING & RL REASONING (GRPO, MCTS/ToT, DPO, DISTRIBUTION FUSION) -->
  <g id="panel-rl-reasoning">
    {stage_banner_box(10, 270, 344, 248, "4. RL Reasoning: GRPO, DPO &amp; MCTS", header_fill=P["loss_f"], title_color=P["loss_deep"], border=P["loss_deep"])}

    {grpo_group_rollout(22, 306, w=176, h=86, rewards=(0.9, 0.2, 0.8, 0.3), label="GRPO Group Rollout")}
    {mcts_search_tree(214, 308, w=128, h=80, highlight_path=True, label="MCTS / ToT Tree")}

    <line x1="22" y1="418" x2="342" y2="418" stroke="#CBD5E1" stroke-width="0.85" stroke-dasharray="3,2"/>

    {preference_pair_fork(22, 434, w=150, h=56)}
    <text x="97" y="505" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.4" font-weight="700" fill="{ink}">DPO Preference Pair</text>

    {dual_pdf_fusion(194, 438, w=144, h=52, label="Dual-PDF Fusion")}
  </g>

  <!-- PANEL 5: RAG, KNOWLEDGE GRAPHS & AGENT TOOL LOOPS -->
  <g id="panel-rag-agent">
    {stage_banner_box(366, 270, 348, 248, "5. RAG, Knowledge Graphs &amp; Agent Loops", header_fill=P["amber_f"], title_color=P["amber_deep"], border=P["amber_deep"])}

    {doc_stack_icon(388, 312, w=38, h=46, n=3, label="Chunks")}
    <path d="M 440,334 L 470,334" fill="none" stroke="{ink}" stroke-width="1.3" marker-end="url(#arr-sm)"/>
    {vector_db_cylinder(476, 306, w=52, h=54, label="Vector DB")}
    <path d="M 534,334 L 564,334" fill="none" stroke="{ink}" stroke-width="1.3" marker-end="url(#arr-sm)"/>
    {knowledge_graph_mini(572, 304, w=124, h=60, label="GraphRAG KG")}

    <line x1="378" y1="388" x2="702" y2="388" stroke="#CBD5E1" stroke-width="0.85" stroke-dasharray="3,2"/>

    {step_badge(388, 416, 1)}
    {tool_pill(402, 404, w=108, h=24, kind="search", label="Search", status="ok")}
    {step_badge(388, 449, 2)}
    {tool_pill(402, 437, w=108, h=24, kind="code", label="Python", status="fail")}
    {step_badge(388, 482, 3)}
    {tool_pill(402, 470, w=108, h=24, kind="db", label="SQL DB", status="ok")}

    {react_cycle_ring(614, 448, r=36, labels=("Think", "Act", "Obs.", "Plan"), center="Agent", role="assistant")}
    <text x="614" y="509" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.4" font-weight="700" fill="{ink}">ReAct Decision Cycle</text>
  </g>

  <!-- PANEL 6: MULTIMODAL INTERLEAVING & DIAGNOSTIC MINI-PLOTS -->
  <g id="panel-vlm-diag">
    {stage_banner_box(726, 270, 344, 248, "6. Multimodal Ribbons &amp; Diagnostic Plots", header_fill=P["blue_f"], title_color=P["blue_deep"], border=P["blue_deep"])}

    <text x="898" y="314" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="11.2" font-weight="700" fill="{sub}">Unified Interleaved Modal Token Ribbon</text>
    {interleaved_modal_ribbon(792, 324, items=("text", "text", "vis_cont", "vis_quant", "noise", "latent", "audio", "text", "latent"), cell=19.5, gap=4.2)}

    <g font-family="Helvetica, Arial, sans-serif" font-size="9.6" font-weight="600" fill="{sub}">
      <rect x="740" y="360" width="9.5" height="9.5" rx="1.5" fill="{P['blue_mid']}" stroke="{P['blue_deep']}" stroke-width="0.8"/>
      <text x="753" y="368.5">Text</text>
      <rect x="784" y="360" width="9.5" height="9.5" rx="1.5" fill="{P['rose_mid']}" stroke="{P['rose_deep']}" stroke-width="0.8"/>
      <text x="797" y="368.5">Vis-Cont</text>
      <rect x="846" y="360" width="9.5" height="9.5" rx="1.5" fill="{P['rose_f']}" stroke="{P['rose_deep']}" stroke-width="0.8" stroke-dasharray="2,1.2"/>
      <text x="859" y="368.5">Vis-Quant</text>
      <rect x="914" y="360" width="9.5" height="9.5" rx="1.5" fill="url(#hatch-slate)" stroke="{ink}" stroke-width="0.8"/>
      <text x="927" y="368.5">Noise</text>
      <rect x="963" y="360" width="9.5" height="9.5" rx="1.5" fill="{P['teal_mid']}" stroke="{P['teal_deep']}" stroke-width="0.8"/>
      <text x="976" y="368.5">Latent</text>
      <rect x="1014" y="360" width="9.5" height="9.5" rx="1.5" fill="{P['amber_mid']}" stroke="{P['amber_deep']}" stroke-width="0.8"/>
      <text x="1027" y="368.5">Audio</text>
    </g>

    <line x1="738" y1="388" x2="1058" y2="388" stroke="#CBD5E1" stroke-width="0.85" stroke-dasharray="3,2"/>

    <text x="898" y="410" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="11.2" font-weight="700" fill="{sub}">Embedded Diagnostic Mini-Plots</text>
    {diagnostic_sparkline(742, 426, w=96, h=58, mode="eigenspectrum", label="Spike vs. Bulk")}
    {diagnostic_sparkline(850, 426, w=96, h=58, mode="inflection", label="RL Inflection")}
    {diagnostic_sparkline(958, 426, w=96, h=58, mode="sparkline", label="Head Activity")}
  </g>
</svg>
'''


def main() -> None:
    out_svg = Path(__file__).resolve().parent / "llm_primitives_catalog.svg"
    out_svg.write_text(build_llm_catalog_svg(), encoding="utf-8")
    print(f"Wrote compact Tier-1 highlighted LLM catalog SVG (1080x528) -> {out_svg}")


if __name__ == "__main__":
    main()
