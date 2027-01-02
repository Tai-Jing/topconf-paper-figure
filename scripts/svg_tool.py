#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = [
#   "pymupdf>=1.24.0",
#   "pillow>=10.0.0",
# ]
# ///
"""Cross-platform SVG lint, PDF export, and pixel-QA utility.

Subcommands:
  lint       Check an SVG for rasterized <filter> tags, oversized rx corners, and print scale.
  export     Export an SVG to PDF (Chrome/Chromium -> Inkscape -> rsvg-convert -> CairoSVG).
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
from pathlib import Path

if __package__:
    from . import svg_audit as audit
else:
    import svg_audit as audit


def _parse_svg_dims(svg_text: str) -> tuple[float, float]:
    return audit.viewport(audit.parse_svg(svg_text))[:2]


def cmd_lint(args: argparse.Namespace) -> int:
    svg_path = Path(args.input).resolve()
    width = args.textwidth_pt if args.textwidth_pt is not None else args.width
    origin = args.width_source or ("explicit" if width is not None else "estimated")
    if width is None and args.width_source:
        raise ValueError("Specify the measured width as well as its source")
    manifest = json.loads(Path(args.manifest).read_text(encoding="utf-8")) if args.manifest else {}
    try:
        root = audit.parse_svg(svg_path.read_text(encoding="utf-8"))
        report = audit.inspect_svg(root, width=486 if width is None else width, factor=args.scale,
                                   unit="pt" if args.textwidth_pt is not None or width is None else args.unit,
                                   origin=origin, strict=args.strict, regions=manifest.get("regions"),
                                   references=manifest.get("references"))
    except (ValueError, audit.ET.ParseError) as exc:
        print(f"ERROR: Invalid SVG or placement: {exc}", file=sys.stderr)
        report = {"structure_passed": False, "passed": False,
                  "issues": [{"severity": "error", "message": str(exc)}]}
    report["input"] = str(svg_path)
    if args.pdf:
        pdf = report["pdf"] = audit.pdf_layers(Path(args.pdf))
        layers = report.get("layers", {})
        if layers.get("live_text") and not pdf["searchable_text"]:
            report["issues"].append(dict(rule="pdf-text", severity="warning",
                                         message="No searchable PDF text. Inspect outlined or rasterized labels."))
        if pdf["unresolved_regions_pt"] or len(pdf["raster_regions_pt"]) > len(layers.get("images", [])):
            report["issues"].append(dict(rule="pdf-images", severity="warning",
                                         message="Review extra or unresolved placements. These can include inline images, masks and gradient tiles."))
    issues = report["issues"]

    if args.output:
        out_path = Path(args.output)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
        print(f"Lint report written to: {out_path} (passed={report['passed']}, issues={len(issues)})")
    else:
        print(json.dumps(report, indent=2))
    return 0 if report["passed"] else 1


def _find_chrome() -> str | None:
    if os.name == "nt":
        for relpath in ("Google/Chrome/Application/chrome.exe", "Microsoft/Edge/Application/msedge.exe"):
            for key in ("ProgramFiles", "ProgramFiles(x86)", "LOCALAPPDATA"):
                base = os.environ.get(key)
                if base and (Path(base) / relpath).is_file():
                    return str(Path(base) / relpath)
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
    # Use a disposable browser profile, even when the user's browser is open.
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmpdir:
        html_path = Path(tmpdir) / "render.html"
        pdf_path = Path(tmpdir) / "render.pdf"
        html = (
            "<!doctype html><html><head><meta charset='utf-8'>"
            "<meta http-equiv=\"Content-Security-Policy\" content=\"default-src 'none'; "
            "style-src 'unsafe-inline'; img-src data:; font-src data:; base-uri 'none'\"><style>"
            f"@page{{size:{w}px {h}px;margin:0}}"
            f"html,body{{margin:0;padding:0;width:{w}px;height:{h}px;overflow:hidden;background:#fff}}"
            f"body>svg{{display:block;width:{w}px;height:{h}px}}"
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
                "--no-first-run",
                "--no-default-browser-check",
                "--disable-background-networking",
                f"--user-data-dir={Path(tmpdir) / 'profile'}",
                f"--print-to-pdf={pdf_path}",
                "--no-pdf-header-footer",
                html_path.resolve().as_uri(),
            ],
            check=True,
            timeout=60,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        if not pdf_path.is_file() or pdf_path.stat().st_size == 0:
            raise RuntimeError("Browser did not create a PDF. Check Chrome or Edge installation.")
        shutil.copyfile(pdf_path, out_pdf)


def cmd_export(args: argparse.Namespace) -> int:
    svg_path = Path(args.input).resolve()
    out_pdf = Path(args.output).resolve()
    out_pdf.parent.mkdir(parents=True, exist_ok=True)
    svg_text = svg_path.read_text(encoding="utf-8")
    w, h, _ = audit.viewport(audit.parse_svg(svg_text, static=True))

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
        info.update(audit.pdf_layers(out_pdf))
    except ImportError:
        pass

    if args.report:
        rep_path = Path(args.report)
        rep_path.parent.mkdir(parents=True, exist_ok=True)
        rep_path.write_text(json.dumps(info, indent=2), encoding="utf-8")
    print(f"Exported PDF -> {out_pdf} via {backend}")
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
    width = p_lint.add_mutually_exclusive_group()
    width.add_argument("--textwidth-pt", type=float, help="Insertion width in pt (legacy spelling).")
    width.add_argument("--width", type=float, help="Measured placement width. Omit to estimate 486 pt.")
    p_lint.add_argument("--unit", choices=["pt", "mm", "cm", "in", "px"], default="pt")
    p_lint.add_argument("--width-source", choices=["columnwidth", "linewidth", "textwidth", "explicit"])
    p_lint.add_argument("--scale", type=float, default=1.0, help="Additional insertion scale.")
    p_lint.add_argument("--strict", action="store_true", help="Fail for body text under 5.2 pt or unresolved checks.")
    p_lint.add_argument("--manifest", help="JSON with allowed raster regions and provenance.")
    p_lint.add_argument("--pdf", help="Also inspect text and raster regions on PDF page 1.")
    p_lint.add_argument("--output", help="Optional JSON report path.")
    p_lint.set_defaults(func=cmd_lint)

    p_exp = sub.add_parser("export", help="Export SVG to PDF and inspect layers.")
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
