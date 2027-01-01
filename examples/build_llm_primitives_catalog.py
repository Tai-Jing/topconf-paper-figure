#!/usr/bin/env python3
"""Visual showcase & self-test of all 20 v3.0 pure-vector LLM research primitives (covering all 8 LLM subfields)."""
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
<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="568" viewBox="0 0 1080 568">
  <defs>
    {standard_defs()}
  </defs>
  <rect width="1080" height="568" fill="#FFFFFF"/>

  <!-- PANEL 1: CORE LLM (CAUSAL / SINK / FLASH ATTENTION, RoPE SPECTRUM, MAMBA/SSD) -->
  <g id="panel-core-llm">
    {stage_banner_box(14, 12, 338, 266, "1. Attention, RoPE &amp; State-Space (SSM)", header_fill=P["blue_f"], title_color=P["blue_deep"], border=P["blue_deep"])}

    {causal_attention_mask(34, 52, size=62, n=6, mode="causal", label="Causal Mask")}
    {causal_attention_mask(152, 52, size=62, n=6, mode="sink_window", label="Sink + Window")}
    {causal_attention_mask(268, 52, size=62, n=6, mode="tiled", label="Flash Tiled")}

    <line x1="30" y1="142" x2="336" y2="142" stroke="#CBD5E1" stroke-width="0.85" stroke-dasharray="3,2"/>

    {rope_freq_spectrum(38, 166, w=126, h=64, n_bars=10, label="RoPE / MrRoPE Spectrum")}
    {ssm_chunk_matrix(222, 160, size=70, n=6, label="Mamba / SSD Chunks")}
  </g>

  <!-- PANEL 2: SPARSE MoE & KV-CACHE MEMORY LAYOUTS -->
  <g id="panel-moe-kv">
    {stage_banner_box(366, 12, 348, 266, "2. Sparse MoE &amp; KV-Cache Layouts", header_fill=P["rose_f"], title_color=P["rose_deep"], border=P["rose_deep"])}

    {moe_router_bank(428, 48, w=224, h=96, n_experts=4, active_idx=(1, 3), shared=True, label="Top-2 MoE + Shared Expert &amp; Softmax Router")}

    <line x1="382" y1="170" x2="698" y2="170" stroke="#CBD5E1" stroke-width="0.85" stroke-dasharray="3,2"/>

    {kv_cache_grid(396, 190, w=134, h=42, n_slots=8, sink=2, window=3, mode="streaming", label="StreamingLLM Sink+Win")}
    {kv_cache_grid(564, 190, w=134, h=42, n_slots=8, mode="paged", label="PagedAttention Blocks")}
  </g>

  <!-- PANEL 3: SPECULATIVE DECODING, 2:4 SPARSITY & SRAM/HBM WALL -->
  <g id="panel-efficiency">
    {stage_banner_box(728, 12, 338, 266, "3. Speculative, 2:4 Sparsity &amp; HBM Wall", header_fill=P["teal_f"], title_color=P["teal_deep"], border=P["teal_deep"])}

    <text x="897" y="56" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="11.0" font-weight="700" fill="{sub}">Parallel Target Verification &amp; Bonus Resample</text>
    {speculative_verify_strip(816, 66, tokens=("y₁", "y₂", "y₃", "y₄"), accepted=3, bonus=True, cell_w=26, cell_h=24)}

    <line x1="744" y1="126" x2="1050" y2="126" stroke="#CBD5E1" stroke-width="0.85" stroke-dasharray="3,2"/>

    {sparsity_24_grid(748, 162, w=136, h=52, rows=3, label="2:4 Pruning + 2-bit Idx")}
    {memory_hierarchy_bar(912, 152, w=134, h=74, top_label="On-Chip SRAM", bot_label="GPU HBM")}
    <text x="979" y="240" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.2" font-weight="700" fill="{ink}">SRAM ↔ HBM Tiled I/O</text>
  </g>

  <!-- PANEL 4: POST-TRAINING & RL REASONING (GRPO, MCTS/ToT, DPO, DISTRIBUTION FUSION) -->
  <g id="panel-rl-reasoning">
    {stage_banner_box(14, 290, 338, 266, "4. RL Reasoning: GRPO, DPO &amp; MCTS", header_fill=P["loss_f"], title_color=P["loss_deep"], border=P["loss_deep"])}

    {grpo_group_rollout(28, 330, w=168, h=86, rewards=(0.9, 0.2, 0.8, 0.3), label="GRPO Group Rollout")}
    {mcts_search_tree(214, 334, w=122, h=76, highlight_path=True, label="MCTS / ToT Tree")}

    <line x1="30" y1="442" x2="336" y2="442" stroke="#CBD5E1" stroke-width="0.85" stroke-dasharray="3,2"/>

    {preference_pair_fork(28, 462, w=146, h=56)}
    <text x="101" y="534" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.2" font-weight="700" fill="{ink}">DPO Preference Pair</text>

    {dual_pdf_fusion(196, 466, w=136, h=50, label="Dual-PDF Fusion")}
  </g>

  <!-- PANEL 5: RAG, KNOWLEDGE GRAPHS & AGENT TOOL LOOPS -->
  <g id="panel-rag-agent">
    {stage_banner_box(366, 290, 348, 266, "5. RAG, Knowledge Graphs &amp; Agent Loops", header_fill=P["amber_f"], title_color=P["amber_deep"], border=P["amber_deep"])}

    <!-- Top RAG & KG Row -->
    {doc_stack_icon(392, 338, w=36, h=44, n=3, label="Chunks")}
    <path d="M 442,358 L 474,358" fill="none" stroke="{ink}" stroke-width="1.25" marker-end="url(#arr-sm)"/>
    {vector_db_cylinder(480, 332, w=48, h=52, label="Vector DB")}
    <path d="M 534,358 L 566,358" fill="none" stroke="{ink}" stroke-width="1.25" marker-end="url(#arr-sm)"/>
    {knowledge_graph_mini(574, 330, w=116, h=58, label="GraphRAG KG")}

    <line x1="382" y1="414" x2="698" y2="414" stroke="#CBD5E1" stroke-width="0.85" stroke-dasharray="3,2"/>

    <!-- Bottom Left: Tool Pills + Step Choreography Badges -->
    {step_badge(390, 444, 1)}
    {tool_pill(404, 432, w=104, h=24, kind="search", label="Search", status="ok")}
    {step_badge(390, 478, 2)}
    {tool_pill(404, 466, w=104, h=24, kind="code", label="Python", status="fail")}
    {step_badge(390, 512, 3)}
    {tool_pill(404, 500, w=104, h=24, kind="db", label="SQL DB", status="ok")}

    <!-- Bottom Right: ReAct Cyclic Decision Loop -->
    {react_cycle_ring(612, 478, r=36, labels=("Think", "Act", "Obs.", "Plan"))}
    <text x="612" y="541" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.2" font-weight="700" fill="{ink}">ReAct Decision Cycle</text>
  </g>

  <!-- PANEL 6: MULTIMODAL INTERLEAVING & DIAGNOSTIC MINI-PLOTS -->
  <g id="panel-vlm-diag">
    {stage_banner_box(728, 290, 338, 266, "6. Multimodal Ribbons &amp; Diagnostic Plots", header_fill=P["blue_f"], title_color=P["blue_deep"], border=P["blue_deep"])}

    <text x="897" y="336" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="11.0" font-weight="700" fill="{sub}">Unified Interleaved Modal Token Ribbon</text>
    {interleaved_modal_ribbon(800, 348, items=("text", "text", "vis_cont", "vis_quant", "noise", "latent", "audio", "text", "latent"), cell=18, gap=4.0)}

    <!-- Compact 6-state mini legend inside Panel 6 -->
    <g font-family="Helvetica, Arial, sans-serif" font-size="9.4" font-weight="600" fill="{sub}">
      <rect x="742" y="382" width="9" height="9" rx="1.5" fill="{P['blue_mid']}" stroke="{P['blue_deep']}" stroke-width="0.8"/>
      <text x="754" y="390">Text</text>
      <rect x="784" y="382" width="9" height="9" rx="1.5" fill="{P['rose_mid']}" stroke="{P['rose_deep']}" stroke-width="0.8"/>
      <text x="796" y="390">Vis-Cont</text>
      <rect x="844" y="382" width="9" height="9" rx="1.5" fill="{P['rose_f']}" stroke="{P['rose_deep']}" stroke-width="0.8" stroke-dasharray="2,1.2"/>
      <text x="856" y="390">Vis-Quant</text>
      <rect x="910" y="382" width="9" height="9" rx="1.5" fill="url(#hatch-slate)" stroke="{ink}" stroke-width="0.8"/>
      <text x="922" y="390">Noise</text>
      <rect x="958" y="382" width="9" height="9" rx="1.5" fill="{P['teal_mid']}" stroke="{P['teal_deep']}" stroke-width="0.8"/>
      <text x="970" y="390">Latent</text>
      <rect x="1008" y="382" width="9" height="9" rx="1.5" fill="{P['amber_mid']}" stroke="{P['amber_deep']}" stroke-width="0.8"/>
      <text x="1020" y="390">Audio</text>
    </g>

    <line x1="744" y1="414" x2="1050" y2="414" stroke="#CBD5E1" stroke-width="0.85" stroke-dasharray="3,2"/>

    <text x="897" y="438" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="11.0" font-weight="700" fill="{sub}">Embedded Diagnostic Mini-Plots</text>
    {diagnostic_sparkline(746, 456, w=92, h=52, mode="eigenspectrum", label="Spike vs. Bulk")}
    {diagnostic_sparkline(852, 456, w=92, h=52, mode="inflection", label="RL Inflection")}
    {diagnostic_sparkline(958, 456, w=92, h=52, mode="sparkline", label="Head Activity")}
  </g>
</svg>
'''


def main() -> None:
    out_svg = Path(__file__).resolve().parent / "llm_primitives_catalog.svg"
    out_svg.write_text(build_llm_catalog_svg(), encoding="utf-8")
    print(f"Wrote v3.0 LLM primitives catalog SVG -> {out_svg}")


if __name__ == "__main__":
    main()
