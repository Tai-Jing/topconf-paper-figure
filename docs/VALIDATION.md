# Figure Validation & Acceptance Suite (`T01–T09`)

The automated checks in [`tests/test_acceptance.py`](../tests/test_acceptance.py) enforce 33 regression conditions across 9 empirical failure modes observed in scientific paper figures (agents, tool semantics, module states, PDF layer provenance, figure purpose triage, fair method comparisons, traceable text/code spans, schematic-vs-measured plots, and placement-aware print typography).

| Suite | Checks | Risk Prevented | Verification Coverage |
| --- | ---: | --- | --- |
| **T01 · Agent Roles** | 3 | Using one generic robot avatar for speakers, policy parameters, swarms, and routers | `agent_mark` monochrome-distinguishable roles (`human`, `assistant`, `policy`, `member`, `router`) and optional/named `react_cycle_ring` centers |
| **T02 · Tool & Memory Semantics** | 4 | Silently rendering unknown tools as magnifying-glass search or conflating tool call status with answer correctness | Typed `tool_pill` (`search`, `code`, `db`, `calculator`, `tool`), capability-vs-execution status, and read/write/multi-hop `retrieval_edges` |
| **T03 · Module Shape vs. State** | 3 | Silently stamping unknown update states as frozen snowflakes or forcing every encoder into a trapezoid | `module_block` (`box` / `encode` / `decode`) decoupled from `corner_badge` (`frozen` / `trainable` / `None`), plus directed `lora_bowtie` |
| **T04 · Layer-Level Vector & PDF Audit** | 4 | Certifying vector quality via path count alone or hiding a flattened bitmap diagram behind vector borders | `svg_audit.py` SVG layer composition (`vector` / `hybrid` / `raster`), authorized image regions, and PyMuPDF searchable-text + XRef inspection |
| **T05 · Figure Purpose Triage** | 3 | Forcing motivation examples, causal DAGs, or missing-data plots into rigid pipeline grids | `figure_plan.plan` triage across `motivation`, `mechanism`, `comparison`, `evidence`, `concept`, and `quantitative` |
| **T06 · Fair Aligned Comparisons** | 4 | Unfair scale/crop differences across Baseline vs. Ours panels or misleading cross-panel sequential arrows | `figure_plan.panels` & `aligned_methods` shared-input verification, constant viewing geometry, and reserved empty column slots |
| **T07 · Traceable Evidence Spans** | 4 | Dropping decisive words (e.g., `"not"`), losing code indentation, or implying unverified multimodal clock sync | `figure_plan.excerpt` grayscale-safe underlined spans with line/turn locators and `modality_plan` clock/sample checks |
| **T08 · Schematic vs. Measured Data** | 4 | Mistaking illustrative template curves/heatmaps for experimental results or asymmetrical covariance schematics | Explicit `data-source="schematic"|"measured"` tagging, symmetric `full` schematic matrices, shared `limits`, and index-faithful `values` polylines |
| **T09 · Placement-Aware Print Scale** | 4 | Ignoring single-column widths (`~220 pt`) or nested `<g transform="scale(...)">` reductions during font checks | Full viewport + affine transform + inherited `font-size` propagation in `svg_audit.py` and `svg_tool.py lint --width ... --strict` |

## Running the Test Suite

```bash
uv run --with pytest --with pymupdf --with pillow pytest -q
# or in an existing virtualenv:
python3 -m pytest -q
```
