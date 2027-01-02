"""Small contracts for scientific figures. Determine intent from the user's brief first."""

from __future__ import annotations

from html import escape
from math import isfinite

PURPOSES = {
    "motivation": ("anchored example", ("input", "observation", "expected")),
    "mechanism": ("data flow", ("inputs", "operations", "outputs")),
    "comparison": ("aligned panels", ("panels",)),
    "concept": ("relations", ("variables", "relations")),
    "quantitative": ("plot", ("observations", "axes", "units")),
    "evidence": ("located excerpts", ("excerpts",)),
}


def plan(purpose: str, **facts) -> dict:
    """Request any missing evidence before drawing. One request produces one plan."""
    layout, required = PURPOSES[purpose]
    missing = [
        key
        for key in required
        if facts.get(key) is None or (hasattr(facts[key], "__len__") and not len(facts[key]))
    ]
    return dict(
        layout=layout, missing=missing, ready=not missing, orthogonal_module_edges=purpose == "mechanism"
    )


def panels(items: list[dict], relation="alternatives", *, changed_view=False) -> dict:
    """Plan aligned panels. Supply the actual sample (bytes or exact input), not just its label.

    crop is (x0,y0,x1,y1) in source coordinates. Pass view labels on *every*
    panel if view or resolution is an experimental variable.
    """
    if relation not in ("alternatives", "iteration", "stages") or len(items) < 2:
        raise ValueError("Specify alternatives, iteration or stages and at least two panels")
    first = items[0]
    paired = first.get("sample") not in (None, "", b"") and all(
        row.get("sample") == first["sample"] for row in items
    )
    if relation == "alternatives" and not paired:
        return dict(layout="independent cases", paired=False, transitions=[], align=False)
    if relation == "iteration" and not paired:
        raise ValueError("Iterations must refer to the same object")
    views = []
    for item in items:
        crop = item.get("crop")
        if crop is not None:
            a, b, c, d = crop
            if not (0 <= a < c and 0 <= b < d and all(map(isfinite, crop))):
                raise ValueError("Invalid crop")
        zoom = item.get("zoom", 1)
        if not isfinite(zoom) or zoom <= 0:
            raise ValueError("Invalid magnification")
        views.append((crop, zoom, item.get("orientation"), item.get("resolution")))
    if relation == "alternatives" and any(v != views[0] for v in views):
        if not changed_view or not all(item.get("view_label") for item in items):
            raise ValueError("Match crop, scale, orientation and resolution or label each view")
    order = [] if relation == "alternatives" else [(i, i + 1) for i in range(len(items) - 1)]
    return dict(layout=relation, paired=paired, align=True, views=views, transitions=order)


def aligned_methods(rows: list[dict], *, cell=108, row_height=64) -> str:
    """Render coordinated method rows. A None slot reserves the same column without a node."""
    layout = panels(rows)
    n = len(rows[0]["slots"])
    if not n or any(len(row["slots"]) != n for row in rows):
        raise ValueError("Use the same number of slots. Reserve absent blocks with None")
    parts = [
        f'<g data-layout="{layout["layout"]}" font-family="Arial, sans-serif" '
        'font-size="14" fill="#172E4C">'
    ]
    if not layout["paired"]:
        parts.append('<text x="0" y="14" font-weight="bold">Independent cases</text>')
    for i, row in enumerate(rows):
        y = i * row_height + row_height / 2 + (0 if layout["paired"] else 18)
        parts.append(f'<text x="0" y="{y + 5:g}" font-weight="bold">{escape(row["name"])}</text>')
        previous = None
        for j, label in enumerate(row["slots"]):
            if label is None:
                continue
            x = (j + 1) * cell
            if previous is not None:
                parts.append(
                    f'<path d="M{previous:g} {y:g}H{x - 4:g}" stroke="#334155" '
                    'stroke-width="1.6" marker-end="url(#arr-sm)"/>'
                )
            changed = j in row.get("emphasis", ())
            stroke = "#1D6159" if changed else "#68819C"
            fill = "#DEF1EB" if changed else "#F1F5FA"
            width = cell * 0.72
            parts.append(
                f'<rect x="{x:g}" y="{y - 18:g}" width="{width:g}" height="36" '
                f'rx="4" fill="{fill}" stroke="{stroke}" stroke-width="{2.5 if changed else 1}"/>'
                f'<text text-anchor="middle" x="{x + width / 2:g}" y="{y + 5:g}">{escape(label)}</text>'
            )
            previous = x + width
    return "\n".join(parts) + "</g>"


def retrieval_edges(caller, store, *, result=None, write=None, hops=()):
    """Return directed, labelled connections. Never infer a write from a lookup."""
    edges = [(caller, store, "query")]
    last = store
    for hop in hops:
        edges.append((last, hop, "traverse"))
        last = hop
    if result:
        edges.extend([(last, result, "return"), (result, caller, "observation")])
    if write:
        edges.append((caller, store, f"write {write}"))
    return edges


def excerpt(
    text: str,
    locator: str,
    start: int,
    end: int,
    *,
    kind="text",
    structural=False,
    body_x: float | None = None,
) -> str:
    """Exact Unicode offsets. The underlined span survives grayscale and keeps code whitespace."""
    if not locator.strip() or not 0 <= start < end <= len(text):
        raise ValueError("Locate the evidence by turn, sentence, line or frame and exact offsets")
    if "\n" in text:
        raise ValueError("Use one line per excerpt, with its original line number")
    if kind == "tokens" and not structural:
        raise ValueError("Keep original words for semantic claims")
    family = "monospace" if kind == "code" else "Arial, sans-serif"
    start_body = "  " if body_x is None else f'<tspan x="{body_x:g}">'
    end_body = "" if body_x is None else "</tspan>"
    return (
        f'<tspan xml:space="preserve" font-family="{family}" data-location="{escape(locator)}">'
        f"{escape(locator)}{start_body}{escape(text[:start])}"
        f'<tspan font-weight="bold" text-decoration="underline" fill="#973C27">'
        f"{escape(text[start:end])}</tspan>{escape(text[end:])}{end_body}</tspan>"
    )


def modality_plan(tracks):
    """Time mapping requires a common clock and timestamps on every track."""
    aligned = bool(tracks) and all(
        row.get("clock")
        and row["clock"] == tracks[0]["clock"]
        and row.get("times")
        and all(map(isfinite, row["times"]))
        and row["times"] == sorted(row["times"])
        for row in tracks
    )
    return dict(
        layout="timeline" if aligned else "parallel",
        waveform=any(
            t.get("kind") == "audio" and t.get("samples") and t.get("rate", 0) > 0 for t in tracks
        ),
    )
