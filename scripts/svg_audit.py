"""Static SVG inspection for the source, the intended print size and PDF output.

This deliberately leaves external CSS and nested viewports for manual review.
A drawing count never certifies vector quality.
"""

from __future__ import annotations

import math
import re
import xml.etree.ElementTree as ET
from pathlib import Path

NUMBER = r"[+-]?(?:\d+\.?\d*|\.\d+)(?:[eE][+-]?\d+)?"
UNITS = {"": 1, "px": 1, "pt": 96 / 72, "pc": 16, "mm": 96 / 25.4, "cm": 96 / 2.54, "in": 96}
IDENTITY = (1.0, 0.0, 0.0, 1.0, 0.0, 0.0)
DRAWING = {"path", "rect", "circle", "ellipse", "polygon", "polyline", "line"}


def tag(name):
    return name.rsplit("}", 1)[-1]


def parse_svg(source: str, *, static=False):
    """Only use self-contained SVG for rendering or embedding into a project."""
    if re.search(r"<!DOCTYPE|<!ENTITY|<\?xml-stylesheet", source, re.I):
        raise ValueError("Remove the DTD, entities or external stylesheets first")
    root = ET.fromstring(source)
    if tag(root.tag) != "svg":
        raise ValueError("Expected an SVG root")
    if not static:
        return root
    ids = set()
    for el in root.iter():
        name = tag(el.tag).lower()
        if name in {
            "script",
            "foreignobject",
            "iframe",
            "object",
            "embed",
            "audio",
            "video",
            "set",
            "animate",
            "animatetransform",
            "animatemotion",
            "discard",
            "link",
        }:
            raise ValueError(f"Unsupported active element {name}")
        if el.get("id"):
            if el.get("id") in ids:
                raise ValueError(f"Duplicate object id {el.get('id')}")
            ids.add(el.get("id"))
        for key, value in el.items():
            attr = tag(key).lower()
            if attr.startswith("on") or attr in {"src", "base"}:
                raise ValueError(f"Unsupported attribute {attr}")
            if attr == "href" and not (
                value.startswith("#")
                or (name == "image" and re.match(r"data:image/(png|jpe?g|webp);base64,", value, re.I))
            ):
                raise ValueError("Embed local PNG/JPEG/WebP bytes or reference a local #id")
        for value in [el.text or "" if name == "style" else "", *el.attrib.values()]:
            if re.search(r"@import|url\s*\(\s*['\" ]*(?![ '\"#])", value, re.I):
                raise ValueError("External CSS resources are unsupported")
    return root


def length(value, parent=16.0):
    m = re.fullmatch(rf"\s*({NUMBER})\s*(%|em|[a-z]*)\s*", value)
    if not m:
        raise ValueError(f"Cannot resolve length {value!r}")
    unit = m[2]
    factor = {"%": parent / 100, "em": parent, **UNITS}.get(unit)
    if factor is None or not math.isfinite(float(m[1])):
        raise ValueError(f"Unsupported length {value!r}")
    return float(m[1]) * factor


def viewport(root):
    vb = root.get("viewBox", "")
    box = tuple(float(v) for v in re.split(r"[\s,]+", vb.strip())) if vb else ()
    if box and (len(box) != 4 or min(box[2:]) <= 0 or not all(map(math.isfinite, box))):
        raise ValueError("Invalid viewBox")
    dim = []
    for i, key in enumerate(("width", "height")):
        raw = root.get(key, "")
        if not raw or raw.endswith("%"):
            if not box:
                raise ValueError("Specify a size or viewBox")
            dim.append(box[2 + i])
        else:
            dim.append(length(raw))
    w, h = dim
    if min(w, h) <= 0:
        raise ValueError("Canvas dimensions must be positive")
    if not box:
        return w, h, IDENTITY
    x, y, bw, bh = box
    sx, sy = w / bw, h / bh
    aspect = root.get("preserveAspectRatio", "xMidYMid meet")
    if aspect != "none":
        sx = sy = (max if "slice" in aspect else min)(sx, sy)
    tx = (w - bw * sx) * (0 if "xMin" in aspect else 1 if "xMax" in aspect else 0.5)
    ty = (h - bh * sy) * (0 if "YMin" in aspect else 1 if "YMax" in aspect else 0.5)
    return w, h, (sx, 0, 0, sy, tx - x * sx, ty - y * sy)


def compose(outer, inner):
    a, b, c, d, x, y = outer
    e, f, g, h, u, v = inner
    return (
        a * e + c * f,
        b * e + d * f,
        a * g + c * h,
        b * g + d * h,
        a * u + c * v + x,
        b * u + d * v + y,
    )


def transform(value):
    result = IDENTITY
    while value.strip():
        m = re.match(r"\s*,?\s*(\w+)\s*\(([^()]*)\)", value)
        if not m:
            raise ValueError(f"Unresolved transform {value}")
        args = [float(v) for v in re.split(r"[\s,]+", m[2].strip())]
        a = args[0]
        if m[1] == "matrix" and len(args) == 6:
            t = args
        elif m[1] == "scale" and len(args) in (1, 2):
            t = a, 0, 0, args[-1], 0, 0
        elif m[1] == "translate" and len(args) in (1, 2):
            t = 1, 0, 0, 1, a, args[1] if len(args) == 2 else 0
        elif m[1] == "rotate" and len(args) in (1, 3):
            c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
            x, y = args[1:] if len(args) == 3 else (0, 0)
            t = c, s, -s, c, x - c * x + s * y, y - s * x - c * y
        else:
            raise ValueError(f"Unresolved transform {m[0]}")
        result = compose(result, t)
        if not all(map(math.isfinite, result)):
            raise ValueError("Non-finite transform")
        value = value[m.end() :]
    return result


def bounds(el, matrix):
    x, y, w, h = (length(el.get(k, "0")) for k in ("x", "y", "width", "height"))
    a, b, c, d, u, v = matrix
    pts = [(a * i + c * j + u, b * i + d * j + v) for i in (x, x + w) for j in (y, y + h)]
    return [fn(p[k] for p in pts) for fn in (min, max) for k in (0, 1)]


def inspect_svg(
    root,
    *,
    width=486.0,
    factor=1.0,
    unit="pt",
    origin="estimated",
    regions=None,
    references=None,
    strict=False,
):
    w, h, initial = viewport(root)
    if min(width, factor) <= 0 or not all(map(math.isfinite, (width, factor))):
        raise ValueError("Expected a finite positive insertion width and scale")
    target_pt = width * UNITS[unit] * 72 / 96
    scale = target_pt * factor / w
    issues, labels, images, manual = [], [], [], []
    ids, refs = set(), set()
    drawings = 0
    regions = regions or {}

    def issue(rule, message, severity="warning"):
        issues.append(dict(rule=rule, message=message, severity=severity))

    for el in root.iter():
        name = tag(el.tag)
        key = el.get("id")
        if key:
            if key in ids:
                issue("duplicate-id", f"Duplicate id {key}", "error")
            ids.add(key)
        for attr, val in el.items():
            refs.update(re.findall(r"""url\(\s*['"]?#([^\s'")]+)""", val))
            if tag(attr) == "href" and val.startswith("#"):
                refs.add(val[1:])
        if name == "filter" or "filter" in el.attrib or "filter:" in el.get("style", ""):
            issue("no-svg-filters", "Filters can rasterize a layer during PDF export", "error")
        if name == "style" and el.text:
            manual.append("CSS stylesheet present. Verify computed styles and raster effects")
        if name == "rect":
            try:
                if length(el.get("rx", "0")) > 12:
                    issue("anti-ai-corners", "Review large corner radii")
            except ValueError:
                manual.append("Unresolved corner radius")
    if refs - ids:
        issue("broken-reference", f"Missing objects {sorted(refs - ids)}", "error")
    if any(root.get(k, "").endswith("%") for k in ("width", "height")):
        manual.append("Relative root size. Verify actual viewport")

    def walk(el, matrix, size, script=False, known=True):
        nonlocal drawings
        name = tag(el.tag)
        style = {
            k.strip(): v.strip()
            for k, _, v in (item.partition(":") for item in el.get("style", "").split(";"))
        }
        if name in ("defs", "marker", "clipPath", "mask", "pattern", "symbol", "metadata"):
            return
        if style.get("display", el.get("display")) == "none":
            return
        if (name == "svg" and el is not root) or name in ("use", "textPath", "foreignObject"):
            known = False
            manual.append(f"Resolve <{name}> in the rendered output")
        parent_size = size
        try:
            matrix = compose(matrix, transform(el.get("transform", "")))
            font = style.get("font-size", el.get("font-size", "inherit"))
            if font != "inherit":
                size = length(font, size)
            if "font" in style or "transform" in style:
                raise ValueError("CSS shorthand/transform requires computed styles")
        except ValueError as exc:
            known = False
            manual.append(str(exc))
        dy_attr = (el.get("dy") or "").strip()
        is_dy_script = False
        if name == "tspan" and dy_attr and size <= parent_size * 0.85:
            try:
                is_dy_script = abs(length(dy_attr, parent_size)) > 0.2
            except ValueError:
                pass
        script = (
            script
            or is_dy_script
            or style.get("baseline-shift", el.get("baseline-shift")) in ("sub", "super")
            or el.get("data-script") in ("sub", "super")
        )
        if name in DRAWING:
            drawings += 1
        if name == "image":
            key = el.get("id")
            region = regions.get(key, {})
            box = None
            try:
                if known and not any("%" in el.get(k, "") for k in ("x", "y", "width", "height")):
                    box = bounds(el, matrix)
            except ValueError:
                pass
            valid = False
            if box and region.get("purpose") in ("photo", "result", "screenshot"):
                x0, y0, x1, y1 = region["box"]
                valid = 0 <= x0 <= box[0] < box[2] <= x1 <= w and 0 <= y0 <= box[1] < box[3] <= y1 <= h
            if not valid:
                issue("review-raster", f"Unapproved or out-of-region image {key!r}")
            images.append(dict(id=key, box=box, approved=valid))
        if name in ("text", "tspan", "textPath"):
            content = (el.text or "") + "".join(child.tail or "" for child in el)
            if content.strip():
                px = size * math.hypot(matrix[2], matrix[3]) if known else None
                labels.append(
                    dict(
                        id=el.get("id"),
                        text=content.strip(),
                        script=script,
                        px=px,
                        pt=px * scale if known else None,
                    )
                )
        for child in el:
            walk(child, matrix, size, script, known)

    walk(root, initial, 16.0)

    if not labels:
        manual.append("No measurable live text. Check outlines or a flattened screenshot")
    if images and not all(i["approved"] for i in images):
        manual.append("Check raster objects and allowed regions")
    for item in references or []:
        for field in ("source", "license", "software"):
            if not item.get(field) or not item.get(field + "_evidence"):
                item[field] = "unknown"
    for note in dict.fromkeys(manual):
        issue("manual-review", note)
    small = [
        label
        for label in labels
        if label["pt"] is not None and label["pt"] < 5.2 - 1e-9 and not label["script"]
    ]
    scripts = [label for label in labels if label["script"]]
    body_min = min(
        (label["pt"] for label in labels if not label["script"] and label["pt"] is not None),
        default=None,
    )
    structure_ok = not any(i["severity"] == "error" for i in issues)
    if small:
        issue(
            "min-printed-font",
            f"{len(small)} labels below 5.2 pt, minimum {body_min:.2f} pt",
            "error" if strict else "warning",
        )
    if scripts:
        issue("script-review", "Check superscripts/subscripts in the inserted figure separately")
    if w > 1300:
        issue("print-scale-width", "Check final size for this wide canvas")
    if strict and manual:
        issue("review-required", "Strict mode needs a resolved figure", "error")
    min_px = min((r["px"] for r in labels if r["px"] is not None), default=None)
    return {
        "width_px": w,
        "height_px": h,
        "aspect_ratio": round(w / h, 3),
        "placement": {
            "width": width,
            "unit": unit,
            "scale": factor,
            "source": origin,
            "estimated": origin == "estimated",
        },
        "textwidth_pt": target_pt,
        "print_scale": round(scale, 6),
        "printed_height_in": round(h * scale / 72, 2),
        "min_font_px": min_px,
        "min_printed_pt": round(min_px * scale, 2) if min_px is not None else None,
        "structure_passed": structure_ok,
        "readability": {
            "status": "fail" if small else "review" if manual else "pass",
            "body_min_pt": body_min,
            "body_target_pt": 5.2,
            "small": small,
            "scripts": scripts,
            "labels": labels,
            "manual": list(dict.fromkeys(manual)),
        },
        "layers": {
            "composition": ("hybrid" if drawings or labels else "raster") if images else "vector",
            "live_text": bool(labels),
            "images": images,
            "drawings": drawings,
            "references": references or [],
        },
        "issues": issues,
        "passed": not any(i["severity"] == "error" for i in issues),
    }


def pdf_layers(path: Path):
    import pymupdf

    with pymupdf.open(path) as doc:
        page = doc[0]
        # Some readers also report gradient tiles as image placements with xref=0.
        # Keep those separate from PDF image resources, including repeated photos.
        images = page.get_image_info(xrefs=True)
        resources = {item[0] for item in page.get_images(full=True)}
        text = page.get_text().strip()
        return {
            "pages": len(doc),
            "pdf_rect_pt": [round(page.rect.width, 2), round(page.rect.height, 2)],
            "vector_drawings": len(page.get_drawings()),
            "embedded_images": len(resources),
            "raster_regions_pt": [row["bbox"] for row in images if row.get("xref")],
            "unresolved_regions_pt": [row["bbox"] for row in images if not row.get("xref")],
            "searchable_text": bool(text),
        }
