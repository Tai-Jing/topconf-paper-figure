#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = [
#   "pymupdf>=1.24.0",
#   "pillow>=10.0.0",
# ]
# ///
"""Cross-platform SVG lint, lossless vector PDF export, and pixel-QA utility.

Subcommands:
  lint       Check an SVG for rasterized <filter> tags, oversized rx corners, and print scale.
  export     Export an SVG to 100% lossless vector PDF (Chrome/Chromium -> Inkscape -> rsvg-convert -> CairoSVG).
  render-png Render a PDF page to a high-DPI PNG for visual inspection (with optional whitespace-density report).
  density    Measure PNG bounding-box fill ratio, ink coverage, and empty-tile voids to enforce compact layouts.
  zoom       Crop a normalized sub-region (x0,y0,x1,y1 in [0,1]) of a PNG for dense-junction QA.
  check-pdf  Render a compiled LaTeX paper page and report total page count + page boundary text.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path


def _parse_svg_dims(svg_text: str) -> tuple[float, float]:
    root = ET.fromstring(svg_text)
    vb = root.attrib.get("viewBox")
    w_attr = root.attrib.get("width", "")
    h_attr = root.attrib.get("height", "")

    def _num(val: str) -> float | None:
        m = re.match(r"^\s*([0-9]+(?:\.[0-9]+)?)", val)
        return float(m.group(1)) if m else None

    w, h = _num(w_attr), _num(h_attr)
    if (w is None or h is None) and vb:
        parts = [float(x) for x in re.split(r"[\s,]+", vb.strip()) if x]
        if len(parts) == 4:
            w, h = parts[2], parts[3]
    if w is None or h is None:
        raise ValueError("SVG must define numeric width/height or viewBox.")
    return w, h


def cmd_lint(args: argparse.Namespace) -> int:
    svg_path = Path(args.input).resolve()
    text = svg_path.read_text(encoding="utf-8")
    issues: list[dict[str, str]] = []

    try:
        w, h = _parse_svg_dims(text)
    except Exception as exc:
        print(f"ERROR: Invalid SVG XML/dimensions: {exc}", file=sys.stderr)
        return 1

    # 1. Rasterizing SVG filters (feDropShadow, feGaussianBlur, etc.)
    if re.search(r"<filter\b|filter\s*=\s*[\"']url\(", text, re.IGNORECASE):
        issues.append({
            "severity": "error",
            "rule": "no-svg-filters",
            "message": "Detected <filter>/filter=url(...). Headless Chrome rasterizes filtered shapes into bitmap tiles in PDF; use flat crisp strokes instead.",
        })

    # 2. Oversized SaaS-style rounded bento cards on <rect> elements
    # Allows Style 1 crisp corners (rx <= 3.5) and Style 2 soft academic outer containers (rx <= 10.5)
    # as well as thin slider-gate pill tracks (rx <= h/2 when h <= 18); flags rx > 12 SaaS cards.
    big_rx = []
    for m in re.finditer(r"<rect\b[^>]*>", text):
        tag = m.group(0)
        rm = re.search(r'\brx\s*=\s*["\']([0-9]+(?:\.[0-9]+)?)', tag)
        if rm and float(rm.group(1)) > 12.0:
            big_rx.append(float(rm.group(1)))
    if big_rx:
        issues.append({
            "severity": "warning",
            "rule": "anti-ai-corners",
            "message": f"Found {len(big_rx)} oversized rounded corners with rx > 12 (max={max(big_rx):.1f}). Use rx <= 3.5 (Style 1 Technical) or rx <= 10 (Style 2 Soft Academic outer containers).",
        })

    # 3. Print-scale readability check for two-column LaTeX (\textwidth = 486 pt)
    target_pt = args.textwidth_pt
    scale = target_pt / w
    font_sizes = [float(m) for m in re.findall(r'font-size\s*=\s*["\']([0-9]+(?:\.[0-9]+)?)', text)]
    min_printed = min(font_sizes) * scale if font_sizes else 0.0
    if w > 1300:
        issues.append({
            "severity": "warning",
            "rule": "print-scale-width",
            "message": f"Canvas width {w:.0f}px scales by {scale:.2f}x at {target_pt:.0f}pt; consider ~1080px width so labels remain legible at 100% zoom.",
        })
    if font_sizes and min_printed < 3.4:
        issues.append({
            "severity": "warning",
            "rule": "min-printed-font",
            "message": f"Smallest text ({min(font_sizes):.1f}px) prints at {min_printed:.2f}pt (at {target_pt:.0f}pt width); check legibility.",
        })

    report = {
        "input": str(svg_path),
        "width_px": w,
        "height_px": h,
        "aspect_ratio": round(w / h, 3),
        "textwidth_pt": target_pt,
        "print_scale": round(scale, 4),
        "printed_height_in": round((h * scale) / 72.0, 2),
        "min_font_px": min(font_sizes) if font_sizes else None,
        "min_printed_pt": round(min_printed, 2) if font_sizes else None,
        "issues": issues,
        "passed": not any(i["severity"] == "error" for i in issues),
    }

    if args.output:
        out_path = Path(args.output)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
        print(f"Lint report written to: {out_path} (passed={report['passed']}, issues={len(issues)})")
    else:
        print(json.dumps(report, indent=2))
    return 0 if report["passed"] else 1


def _find_chrome() -> str | None:
    candidates = [
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Chromium.app/Contents/MacOS/Chromium",
        shutil.which("google-chrome"),
        shutil.which("google-chrome-stable"),
        shutil.which("chromium"),
        shutil.which("chromium-browser"),
    ]
    for c in candidates:
        if c and Path(c).exists():
            return c
    return None


def _export_via_chrome(chrome_bin: str, svg_text: str, w: float, h: float, out_pdf: Path) -> None:
    with tempfile.TemporaryDirectory() as tmpdir:
        html_path = Path(tmpdir) / "render.html"
        html = (
            "<!doctype html><html><head><meta charset='utf-8'><style>"
            f"@page{{size:{w}px {h}px;margin:0}}"
            f"html,body{{margin:0;padding:0;width:{w}px;height:{h}px;overflow:hidden;background:#fff}}"
            "</style></head><body>"
            + svg_text
            + "</body></html>"
        )
        html_path.write_text(html, encoding="utf-8")
        subprocess.run(
            [
                chrome_bin,
                "--headless=new",
                "--disable-gpu",
                "--no-sandbox",
                f"--print-to-pdf={out_pdf}",
                "--no-pdf-header-footer",
                f"file://{html_path}",
            ],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )


def cmd_export(args: argparse.Namespace) -> int:
    svg_path = Path(args.input).resolve()
    out_pdf = Path(args.output).resolve()
    out_pdf.parent.mkdir(parents=True, exist_ok=True)
    svg_text = svg_path.read_text(encoding="utf-8")
    w, h = _parse_svg_dims(svg_text)

    if re.search(r"<filter\b|filter\s*=\s*[\"']url\(", svg_text, re.IGNORECASE):
        print("WARNING: SVG contains <filter>; PDF output may include rasterized tiles.", file=sys.stderr)

    backend = None
    chrome = _find_chrome()
    inkscape = shutil.which("inkscape")
    rsvg = shutil.which("rsvg-convert")

    if chrome and args.backend in ("auto", "chrome"):
        _export_via_chrome(chrome, svg_text, w, h, out_pdf)
        backend = f"chrome ({chrome})"
    elif inkscape and args.backend in ("auto", "inkscape"):
        subprocess.run([inkscape, str(svg_path), f"--export-filename={out_pdf}"], check=True)
        backend = f"inkscape ({inkscape})"
    elif rsvg and args.backend in ("auto", "rsvg"):
        subprocess.run([rsvg, "-f", "pdf", "-o", str(out_pdf), str(svg_path)], check=True)
        backend = f"rsvg-convert ({rsvg})"
    elif args.backend in ("auto", "cairosvg"):
        try:
            import cairosvg  # type: ignore

            cairosvg.svg2pdf(url=str(svg_path), write_to=str(out_pdf))
            backend = "cairosvg"
        except ImportError:
            pass

    if backend is None:
        print(
            "ERROR: No SVG-to-PDF vector exporter found.\n"
            "Install one of: Google Chrome / Chromium, Inkscape, librsvg (rsvg-convert), or `pip install cairosvg`.",
            file=sys.stderr,
        )
        return 1

    info: dict[str, object] = {
        "input": str(svg_path),
        "output": str(out_pdf),
        "backend": backend,
        "width_px": w,
        "height_px": h,
        "bytes": out_pdf.stat().st_size,
    }
    try:
        import pymupdf  # type: ignore

        doc = pymupdf.open(out_pdf)
        page = doc[0]
        info["pdf_rect_pt"] = [round(page.rect.width, 2), round(page.rect.height, 2)]
        info["vector_drawings"] = len(page.get_drawings())
        info["embedded_images"] = len(page.get_images())
    except ImportError:
        pass

    if args.report:
        rep_path = Path(args.report)
        rep_path.parent.mkdir(parents=True, exist_ok=True)
        rep_path.write_text(json.dumps(info, indent=2), encoding="utf-8")
    print(f"Exported lossless vector PDF -> {out_pdf} via {backend}")
    return 0


def cmd_render_png(args: argparse.Namespace) -> int:
    try:
        import pymupdf  # type: ignore
    except ImportError:
        print("ERROR: PyMuPDF is required for render-png (`uv run` or `pip install pymupdf`).", file=sys.stderr)
        return 1

    in_pdf = Path(args.input).resolve()
    out_png = Path(args.output).resolve()
    out_png.parent.mkdir(parents=True, exist_ok=True)
    doc = pymupdf.open(in_pdf)
    idx = max(0, min(len(doc) - 1, args.page - 1))
    pix = doc[idx].get_pixmap(dpi=args.dpi)
    pix.save(out_png)
    print(f"Rendered page {idx + 1}/{len(doc)} ({pix.width}x{pix.height}px @ {args.dpi} DPI) -> {out_png}")
    return 0


def cmd_density(args: argparse.Namespace) -> int:
    """Measure rendered PNG spatial fill density and detect excessive whitespace voids."""
    try:
        from PIL import Image  # type: ignore
    except ImportError:
        print("ERROR: Pillow is required for density check (`uv run` or `pip install pillow`).", file=sys.stderr)
        return 1

    in_png = Path(args.input).resolve()
    im = Image.open(in_png).convert("RGB")
    w, h = im.size
    # Downsample to ~270px wide for fast, deterministic tile analysis
    scale = min(1.0, 270.0 / max(1, w))
    sw, sh = max(1, int(w * scale)), max(1, int(h * scale))
    small = im.resize((sw, sh))
    px = small.load()

    min_x, min_y, max_x, max_y = sw, sh, 0, 0
    nonwhite = 0
    total = sw * sh
    for yy in range(sh):
        for xx in range(sw):
            r, g, b = px[xx, yy]
            if r < 248 or g < 248 or b < 248:
                nonwhite += 1
                if xx < min_x:
                    min_x = xx
                if xx > max_x:
                    max_x = xx
                if yy < min_y:
                    min_y = yy
                if yy > max_y:
                    max_y = yy

    bbox_area = max(0, (max_x - min_x + 1) * (max_y - min_y + 1)) if nonwhite else 0
    bbox_fill = bbox_area / total if total else 0.0
    ink_cov = nonwhite / total if total else 0.0

    # Check 4x3 grid tiles for large completely-empty dead zones (< 2% non-white pixels)
    gx, gy = 4, 3
    empty_tiles = []
    for ty in range(gy):
        for tx in range(gx):
            x0, x1 = int(tx * sw / gx), int((tx + 1) * sw / gx)
            y0, y1 = int(ty * sh / gy), int((ty + 1) * sh / gy)
            cnt = 0
            area = max(1, (x1 - x0) * (y1 - y0))
            for yy in range(y0, y1):
                for xx in range(x0, x1):
                    r, g, b = px[xx, yy]
                    if r < 248 or g < 248 or b < 248:
                        cnt += 1
            if cnt / area < 0.03:
                empty_tiles.append(f"r{ty+1}c{tx+1}")

    warnings = []
    if bbox_fill < 0.84:
        warnings.append(f"Content bounding box covers only {bbox_fill*100:.1f}% of canvas; trim outer margins or compress height.")
    if ink_cov < 0.22:
        warnings.append(f"Non-white visual coverage is low ({ink_cov*100:.1f}%); enlarge core modules/charts or tighten whitespace.")
    if empty_tiles:
        warnings.append(f"Detected nearly empty void tiles: {', '.join(empty_tiles)}; rebalance module sizes.")

    report = {
        "input": str(in_png),
        "size_px": [w, h],
        "bbox_fill_pct": round(bbox_fill * 100.0, 1),
        "nonwhite_coverage_pct": round(ink_cov * 100.0, 1),
        "empty_void_tiles": empty_tiles,
        "warnings": warnings,
        "compact_ok": len(warnings) == 0,
    }
    if args.output:
        out_path = Path(args.output)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
        print(f"Density report written to: {out_path} (bbox={report['bbox_fill_pct']}%, nonwhite={report['nonwhite_coverage_pct']}%, warnings={len(warnings)})")
    else:
        print(json.dumps(report, indent=2))
    return 0


def cmd_zoom(args: argparse.Namespace) -> int:
    try:
        from PIL import Image  # type: ignore
    except ImportError:
        print("ERROR: Pillow is required for zoom (`uv run` or `pip install pillow`).", file=sys.stderr)
        return 1

    x0, y0, x1, y1 = [float(v) for v in args.box.split(",")]
    if not (0.0 <= x0 < x1 <= 1.0 and 0.0 <= y0 < y1 <= 1.0):
        print("ERROR: --box must be x0,y0,x1,y1 in [0,1] with x0<x1 and y0<y1.", file=sys.stderr)
        return 1

    in_png = Path(args.input).resolve()
    out_png = Path(args.output).resolve()
    out_png.parent.mkdir(parents=True, exist_ok=True)
    im = Image.open(in_png)
    w, h = im.size
    crop = im.crop((int(w * x0), int(h * y0), int(w * x1), int(h * y1)))
    crop.save(out_png)
    print(f"Saved zoomed QA crop ({crop.width}x{crop.height}px) -> {out_png}")
    return 0


def cmd_check_pdf(args: argparse.Namespace) -> int:
    try:
        import pymupdf  # type: ignore
    except ImportError:
        print("ERROR: PyMuPDF is required for check-pdf (`uv run` or `pip install pymupdf`).", file=sys.stderr)
        return 1

    in_pdf = Path(args.input).resolve()
    out_png = Path(args.output).resolve()
    out_png.parent.mkdir(parents=True, exist_ok=True)
    doc = pymupdf.open(in_pdf)
    idx = max(0, min(len(doc) - 1, args.page - 1))
    pix = doc[idx].get_pixmap(dpi=args.dpi)
    pix.save(out_png)

    report = {
        "input": str(in_pdf),
        "total_pages": len(doc),
        "rendered_page": idx + 1,
        "output_png": str(out_png),
        "rendered_page_px": [pix.width, pix.height],
    }
    if args.boundary_page and 1 <= args.boundary_page <= len(doc):
        bp = args.boundary_page - 1
        report["boundary_page"] = args.boundary_page
        report["boundary_page_bottom"] = doc[bp].get_text()[-220:]
        if bp + 1 < len(doc):
            report["next_page_top"] = doc[bp + 1].get_text()[:220]

    if args.report:
        rep_path = Path(args.report)
        rep_path.parent.mkdir(parents=True, exist_ok=True)
        rep_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"Checked PDF ({len(doc)} pages), rendered page {idx + 1} -> {out_png}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Top-conference SVG figure export & visual QA CLI.")
    sub = parser.add_subparsers(dest="command", required=True)

    p_lint = sub.add_parser("lint", help="Check SVG for anti-AI rules, <filter> rasterization, and print scale.")
    p_lint.add_argument("--input", required=True, help="Input SVG path.")
    p_lint.add_argument("--textwidth-pt", type=float, default=486.0, help="Target LaTeX \\textwidth in pt (default: 486 for ICML/CVPR).")
    p_lint.add_argument("--output", help="Optional JSON report path.")
    p_lint.set_defaults(func=cmd_lint)

    p_exp = sub.add_parser("export", help="Export SVG to lossless pure-vector PDF.")
    p_exp.add_argument("--input", required=True, help="Input SVG path.")
    p_exp.add_argument("--output", required=True, help="Output PDF path.")
    p_exp.add_argument("--backend", choices=["auto", "chrome", "inkscape", "rsvg", "cairosvg"], default="auto")
    p_exp.add_argument("--report", help="Optional JSON export report path.")
    p_exp.set_defaults(func=cmd_export)

    p_png = sub.add_parser("render-png", help="Render PDF page to high-DPI PNG for visual QA.")
    p_png.add_argument("--input", required=True, help="Input PDF path.")
    p_png.add_argument("--output", required=True, help="Output PNG path.")
    p_png.add_argument("--page", type=int, default=1, help="1-indexed page number (default: 1).")
    p_png.add_argument("--dpi", type=int, default=260, help="Render DPI (default: 260).")
    p_png.set_defaults(func=cmd_render_png)

    p_den = sub.add_parser("density", help="Measure PNG spatial fill density and detect excessive whitespace voids.")
    p_den.add_argument("--input", required=True, help="Input rendered PNG path.")
    p_den.add_argument("--output", help="Optional JSON report path.")
    p_den.set_defaults(func=cmd_density)

    p_zoom = sub.add_parser("zoom", help="Crop a dense sub-region of a PNG for pixel-level QA.")
    p_zoom.add_argument("--input", required=True, help="Input PNG path.")
    p_zoom.add_argument("--box", required=True, help="Normalized crop box x0,y0,x1,y1 in [0,1].")
    p_zoom.add_argument("--output", required=True, help="Output cropped PNG path.")
    p_zoom.set_defaults(func=cmd_zoom)

    p_chk = sub.add_parser("check-pdf", help="Render compiled paper PDF page & check page budget.")
    p_chk.add_argument("--input", required=True, help="Compiled LaTeX PDF path.")
    p_chk.add_argument("--page", type=int, required=True, help="1-indexed figure page to render.")
    p_chk.add_argument("--output", required=True, help="Output page PNG path.")
    p_chk.add_argument("--dpi", type=int, default=220, help="Render DPI (default: 220).")
    p_chk.add_argument("--boundary-page", type=int, help="Optional main-text last page (e.g., 8 for ICML) to inspect overflow.")
    p_chk.add_argument("--report", help="Optional JSON report path.")
    p_chk.set_defaults(func=cmd_check_pdf)

    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
