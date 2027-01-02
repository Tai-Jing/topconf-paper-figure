# Drawing from evidence

Apply these rules before choosing an architecture template. Code snippets run
from the main skill directory. Use `from references import svg_primitives as v, figure_plan as f` in your generator. Place `v.standard_defs()` once inside SVG.

## Actors, tools and update rules

| Source meaning | Encoding |
| --- | --- |
| Two turns from the same assistant | Keep the same side, name and `v.agent_mark(x,y,"assistant","Ada")`. Pair with a named human. |
| One model switches roles | Show one shared model. Name each operation, e.g. planning, using a tool or summarizing. |
| Policy identity | Use `policy` and a stable index. For a population use `member` dots, IDs and a count. Preserve real coordinates when supplied. |
| Select a model | Use `router` with fan-out and distinguish the selected branch by weight and text only when known. |
| Action cycle | `v.react_cycle_ring(x,y)` leaves the center empty. Use `center="Act"` for text or add `role="assistant"` for a named role. |
| Available tools | `v.tool_pill(x,y,kind="calculator",label="Calc")` has no status. Use `kind="tool"` for unlisted actions. Use `search` only for search. |
| Called tool | `status="ok"` or `"fail"` applies only to execution. Separately label the observation, relevance and answer. No return is distinct from a failure. |
| Memory | Use a labeled store for the source, one page per document or a stack for multiple results. Use `f.retrieval_edges("Agent","DB",result="D4")`. Pass `write=` or ordered `hops=` only when supported. |
| Modules | `v.module_block(0,0,120,60,"Encoder",shape="box")`. Change shape to `encode` or `decode` for dimensional change. Use `state="trainable"` or `"frozen"` only with evidence. Mark mixed states on individual children. Give the symbols a key. |

## Coordinated comparisons

Use `f.panels` before drawing. Pass actual shared inputs (or verified
identifiers) as `sample`. Different or missing inputs require independent cases.
Keep row/column order, camera, crop coordinates, orientation and magnification
constant. Show magnified insets separately. If field of view or resolution *is*
the variable, set `changed_view=True` and print each `view_label` on the figure.
Only connect panels for a documented iteration or stage transition.

```python
rows = [
    dict(name="Baseline", sample="Q", slots=["Q", "E", None, "D", "Answer"]),
    dict(name="Ours", sample="Q", slots=["Q", "E", "V", "D", "Answer"], emphasis=[2]),
]
markup = f.aligned_methods(rows)  # leave the absent slot open
```

## Traceable examples

For a motivation panel, keep the task, observed failure and expected response
together. For methods show all verified paths. Retain minimal sufficient context,
source IDs and exact locations. `f.excerpt("it is not open", "D4 · S3", 6, 9)`
returns a tspan with a literal underline. Add an explicit verdict or a gap cue
for omissions. Keep abstract tokens only when studying structure. Preserve
indentation in code and split long excerpts across rows with original line IDs.
Keep untimed modalities in parallel lanes. `f.modality_plan` requires timestamps
in one clock for alignment, and source samples plus sampling rate for a waveform.

## Measurements and print

- Use `v.matrix_heatmap(0,0,size=160,values=M,source="measured",limits=(lo,hi))`.
  Rows run down, columns right. Add axis names, order and units. Use identical
  palette and limits for comparable panels. Otherwise show separate ranges.
  Masks hide excluded cells. The footer reserves up to 38 extra units.
- `v.diagnostic_sparkline(0,0,values=ys,source="measured")` uses index order.
  For irregular observations draw the actual x/y coordinates. Supply a legend,
  units and range. No observations means no measured chart. Default miniature
  plots without data carry `data-source="schematic"` and `<title>Schematic</title>`
  metadata without adding visual label clutter.
- Use `lint --width 85 --unit mm --scale 1 --width-source linewidth --strict`
  after measuring the paper. With no width the 486 pt result is an estimate.
  The 5.2 pt threshold is a project target. Mark scripts via `baseline-shift`
  or `data-script="sub"` / `"super"`. Inspect them separately. Check snowflakes,
  flames, check/cross and arrowheads in the placed PDF and grayscale preview.
- Use `--manifest sources.json --pdf diagram.pdf`. Region bounds below are in
  rendered SVG viewport pixels. Record separate evidence for each inference.
  Include only assets authorized for the intended use. Unverified fields remain
  unknown. PDF image placements can include renderer tiles and masks. Inspect
  their extent against authorized source regions. Searchable text indicates
  some text is extractable. Verify the actual words manually.

```json
{
  "regions": {"sample": {"purpose": "photo", "box": [10, 10, 90, 90]}},
  "references": [{
    "source": "sample.png", "source_evidence": "provided image",
    "license": "unknown", "software": "unknown"
  }]
}
```
