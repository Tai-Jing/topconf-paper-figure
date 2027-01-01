"""Reusable pure-vector SVG primitives for top-conference architecture diagrams.

All primitives emit flat, crisp, pure-vector SVG markup with ZERO <filter> tags
so headless Chrome / Inkscape / rsvg-convert export 100% lossless vector PDFs.
"""
from __future__ import annotations

import math

# ---------------------------------------------------------------------------
# Paper-harmonized semantic color palette (1 color = 1 semantic meaning)
# ---------------------------------------------------------------------------
PALETTE = {
    "ink": "#1A1A1A",
    "muted": "#555E6B",
    "gray_line": "#8C95A2",
    "slate_f": "#F2F4F7",
    # Frozen backbone / real hidden states
    "blue_f": "#DCE9F7",
    "blue_mid": "#B8D3F0",
    "blue_deep": "#143973",
    # Trainable adapter / student states / gradient rail
    "rose_f": "#FAD8E1",
    "rose_mid": "#F2A8BA",
    "rose_deep": "#B83B57",
    # Counterfactual / visual contrast signal
    "amber_f": "#FCE8C7",
    "amber_mid": "#F5C272",
    "amber_deep": "#B3620A",
    # Unified training objectives (all sibling loss blocks)
    "loss_f": "#EAE7F7",
    "loss_deep": "#4A3F8C",
    # Merged / deployed static model
    "teal_f": "#D4EFE8",
    "teal_mid": "#9CD7C8",
    "teal_deep": "#1B6B5F",
}


def standard_defs() -> str:
    """Return standard <defs> block: diagonal hatch patterns and crisp arrow markers."""
    p = PALETTE
    return f"""
    <pattern id="hatch-blue" width="4.5" height="4.5" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
      <rect width="4.5" height="4.5" fill="#EAF2FB"/>
      <line x1="0" y1="0" x2="0" y2="4.5" stroke="#28588E" stroke-width="1.25"/>
    </pattern>
    <pattern id="hatch-rose" width="4.5" height="4.5" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
      <rect width="4.5" height="4.5" fill="#FDF0F3"/>
      <line x1="0" y1="0" x2="0" y2="4.5" stroke="#B83B57" stroke-width="1.25"/>
    </pattern>
    <pattern id="hatch-slate" width="4.5" height="4.5" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
      <rect width="4.5" height="4.5" fill="#F4F5F7"/>
      <line x1="0" y1="0" x2="0" y2="4.5" stroke="#555E6B" stroke-width="1.15"/>
    </pattern>
    <pattern id="hatch-teal" width="4.5" height="4.5" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
      <rect width="4.5" height="4.5" fill="#E8F6F2"/>
      <line x1="0" y1="0" x2="0" y2="4.5" stroke="#1B6B5F" stroke-width="1.25"/>
    </pattern>

    <marker id="arr" viewBox="0 0 10 10" refX="8.4" refY="5" markerWidth="6.0" markerHeight="6.0" orient="auto-start-reverse">
      <path d="M 1 1.6 L 9.2 5 L 1 8.4 z" fill="{p['ink']}"/>
    </marker>
    <marker id="arr-sm" viewBox="0 0 10 10" refX="8.2" refY="5" markerWidth="5.2" markerHeight="5.2" orient="auto-start-reverse">
      <path d="M 1 1.8 L 9.0 5 L 1 8.2 z" fill="{p['ink']}"/>
    </marker>
    <marker id="arr-navy" viewBox="0 0 10 10" refX="8.4" refY="5" markerWidth="6.2" markerHeight="6.2" orient="auto-start-reverse">
      <path d="M 1 1.6 L 9.2 5 L 1 8.4 z" fill="{p['blue_deep']}"/>
    </marker>
    <marker id="arr-rose" viewBox="0 0 10 10" refX="8.4" refY="5" markerWidth="6.2" markerHeight="6.2" orient="auto-start-reverse">
      <path d="M 1 1.6 L 9.2 5 L 1 8.4 z" fill="{p['rose_deep']}"/>
    </marker>
    <marker id="arr-amber" viewBox="0 0 10 10" refX="8.2" refY="5" markerWidth="5.8" markerHeight="5.8" orient="auto-start-reverse">
      <path d="M 1 1.6 L 9.2 5 L 1 8.4 z" fill="{p['amber_deep']}"/>
    </marker>
    <marker id="arr-muted" viewBox="0 0 10 10" refX="8.2" refY="5" markerWidth="5.4" markerHeight="5.4" orient="auto-start-reverse">
      <path d="M 1 1.8 L 9.0 5 L 1 8.2 z" fill="{p['gray_line']}"/>
    </marker>
    """


def tensor_slices(
    x: float,
    y: float,
    w: float,
    h: float,
    fill: str,
    label_svg: str,
    n: int = 3,
    dash: str | None = None,
) -> str:
    """Draw a 3D-offset stack of tensor slices with a clean inner label."""
    ink = PALETTE["ink"]
    da = f' stroke-dasharray="{dash}"' if dash else ""
    parts = []
    for k in range(n - 1, -1, -1):
        ox, oy = k * 3.0, -k * 3.0
        parts.append(
            f'<rect x="{x+ox:.1f}" y="{y+oy:.1f}" width="{w:.1f}" height="{h:.1f}" rx="1.2" '
            f'fill="{fill}" stroke="{ink}" stroke-width="0.95"{da}/>'
        )
    parts.append(label_svg)
    return "\n    ".join(parts)


def op_circle(cx: float, cy: float, sym: str, r: float = 9.5, fill: str = "#FFFFFF") -> str:
    """Draw a mathematical operator circle (e.g., '+', '−', '×')."""
    ink = PALETTE["ink"]
    return (
        f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}" stroke="{ink}" stroke-width="1.05"/>'
        f'<text x="{cx:.1f}" y="{cy+4.6:.1f}" text-anchor="middle" '
        f'font-family="Times New Roman, serif" font-size="15.0" font-weight="700" fill="{ink}">{sym}</text>'
    )


def icon_snowflake(cx: float, cy: float, r: float = 5.0) -> str:
    """Pure-vector snowflake icon indicating frozen parameters."""
    col = "#2B6CB0"
    segs = []
    for deg in (0, 60, 120):
        rad = math.radians(deg)
        dx, dy = r * math.cos(rad), r * math.sin(rad)
        segs.append(
            f'<line x1="{cx-dx:.1f}" y1="{cy-dy:.1f}" x2="{cx+dx:.1f}" y2="{cy+dy:.1f}" '
            f'stroke="{col}" stroke-width="1.05" stroke-linecap="round"/>'
        )
    segs.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="1.3" fill="#FFFFFF" stroke="{col}" stroke-width="0.8"/>')
    return "".join(segs)


def icon_flame(cx: float, cy: float) -> str:
    """Pure-vector flame icon indicating trainable parameters."""
    ink = PALETTE["ink"]
    return (
        f'<path d="M {cx:.1f},{cy-6.0:.1f} '
        f'C {cx+4.2:.1f},{cy-2.2:.1f} {cx+4.8:.1f},{cy+1.8:.1f} {cx+2.8:.1f},{cy+4.6:.1f} '
        f'C {cx+1.6:.1f},{cy+5.8:.1f} {cx-1.6:.1f},{cy+5.8:.1f} {cx-2.8:.1f},{cy+4.6:.1f} '
        f'C {cx-4.8:.1f},{cy+1.8:.1f} {cx-4.0:.1f},{cy-1.8:.1f} {cx-1.2:.1f},{cy-3.8:.1f} '
        f'C {cx-1.2:.1f},{cy-1.8:.1f} {cx-0.2:.1f},{cy-1.2:.1f} {cx:.1f},{cy-6.0:.1f} Z" '
        f'fill="#E05263" stroke="{ink}" stroke-width="0.7"/>'
        f'<path d="M {cx:.1f},{cy-1.2:.1f} '
        f'C {cx+1.8:.1f},{cy+0.8:.1f} {cx+1.8:.1f},{cy+3.5:.1f} {cx:.1f},{cy+4.4:.1f} '
        f'C {cx-1.8:.1f},{cy+3.5:.1f} {cx-1.8:.1f},{cy+0.8:.1f} {cx:.1f},{cy-1.2:.1f} Z" '
        f'fill="#FCE8C7"/>'
    )


def icon_teacher(cx: float, cy: float) -> str:
    """Minimalist academic teacher head with mortarboard cap and glasses."""
    p = PALETTE
    return (
        f'<circle cx="{cx:.1f}" cy="{cy+2.0:.1f}" r="4.6" fill="#FFF7ED" stroke="{p["ink"]}" stroke-width="0.85"/>'
        f'<circle cx="{cx-1.8:.1f}" cy="{cy+1.8:.1f}" r="1.4" fill="#FFFFFF" stroke="{p["ink"]}" stroke-width="0.65"/>'
        f'<circle cx="{cx+1.8:.1f}" cy="{cy+1.8:.1f}" r="1.4" fill="#FFFFFF" stroke="{p["ink"]}" stroke-width="0.65"/>'
        f'<line x1="{cx-0.4:.1f}" y1="{cy+1.8:.1f}" x2="{cx+0.4:.1f}" y2="{cy+1.8:.1f}" stroke="{p["ink"]}" stroke-width="0.65"/>'
        f'<path d="M {cx-1.4:.1f},{cy+4.2:.1f} Q {cx:.1f},{cy+5.2:.1f} {cx+1.4:.1f},{cy+4.2:.1f}" fill="none" stroke="{p["ink"]}" stroke-width="0.65" stroke-linecap="round"/>'
        f'<polygon points="{cx-7.0:.1f},{cy-2.4:.1f} {cx:.1f},{cy-5.6:.1f} {cx+7.0:.1f},{cy-2.4:.1f} {cx:.1f},{cy-0.2:.1f}" '
        f'fill="{p["blue_deep"]}" stroke="{p["ink"]}" stroke-width="0.7"/>'
        f'<line x1="{cx+5.8:.1f}" y1="{cy-2.0:.1f}" x2="{cx+6.4:.1f}" y2="{cy+1.4:.1f}" stroke="{p["amber_deep"]}" stroke-width="0.9"/>'
    )


def icon_student(cx: float, cy: float) -> str:
    """Minimalist student head with cap."""
    p = PALETTE
    return (
        f'<circle cx="{cx:.1f}" cy="{cy+2.0:.1f}" r="4.6" fill="#FFF7ED" stroke="{p["ink"]}" stroke-width="0.85"/>'
        f'<circle cx="{cx-1.6:.1f}" cy="{cy+1.7:.1f}" r="0.8" fill="{p["ink"]}"/>'
        f'<circle cx="{cx+1.6:.1f}" cy="{cy+1.7:.1f}" r="0.8" fill="{p["ink"]}"/>'
        f'<path d="M {cx-1.5:.1f},{cy+3.9:.1f} Q {cx:.1f},{cy+5.1:.1f} {cx+1.5:.1f},{cy+3.9:.1f}" fill="none" stroke="{p["ink"]}" stroke-width="0.7" stroke-linecap="round"/>'
        f'<path d="M {cx-4.8:.1f},{cy-0.8:.1f} A 4.8,4.2 0 0,1 {cx+4.8:.1f},{cy-0.8:.1f} Z" '
        f'fill="{p["rose_deep"]}" stroke="{p["ink"]}" stroke-width="0.75"/>'
        f'<line x1="{cx-5.0:.1f}" y1="{cy-0.8:.1f}" x2="{cx+6.6:.1f}" y2="{cy-0.8:.1f}" stroke="{p["ink"]}" stroke-width="1.05" stroke-linecap="round"/>'
    )


def icon_shield_check(cx: float, cy: float) -> str:
    """Pure-vector verification shield icon."""
    p = PALETTE
    return (
        f'<path d="M {cx:.1f},{cy-6.2:.1f} L {cx+5.2:.1f},{cy-3.8:.1f} L {cx+5.2:.1f},{cy+0.6:.1f} '
        f'C {cx+5.2:.1f},{cy+3.8:.1f} {cx+2.6:.1f},{cy+5.6:.1f} {cx:.1f},{cy+6.6:.1f} '
        f'C {cx-2.6:.1f},{cy+5.6:.1f} {cx-5.2:.1f},{cy+3.8:.1f} {cx-5.2:.1f},{cy+0.6:.1f} '
        f'L {cx-5.2:.1f},{cy-3.8:.1f} Z" fill="{p["teal_f"]}" stroke="{p["ink"]}" stroke-width="0.85"/>'
        f'<path d="M {cx-2.4:.1f},{cy+0.2:.1f} L {cx-0.6:.1f},{cy+2.2:.1f} L {cx+2.8:.1f},{cy-2.0:.1f}" '
        f'fill="none" stroke="{p["teal_deep"]}" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>'
    )


def icon_check(cx: float, cy: float, r: float = 5.0) -> str:
    """Crisp green checkmark badge."""
    td = PALETTE["teal_deep"]
    return (
        f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="#D1FAE5" stroke="{td}" stroke-width="0.85"/>'
        f'<path d="M {cx-2.3:.1f},{cy+0.1:.1f} L {cx-0.6:.1f},{cy+2.0:.1f} L {cx+2.6:.1f},{cy-2.0:.1f}" '
        f'fill="none" stroke="{td}" stroke-width="1.35" stroke-linecap="round" stroke-linejoin="round"/>'
    )


def icon_cross(cx: float, cy: float, r: float = 5.0) -> str:
    """Crisp rose cross badge."""
    rd = PALETTE["rose_deep"]
    return (
        f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="#FCE7EC" stroke="{rd}" stroke-width="0.85"/>'
        f'<line x1="{cx-2.1:.1f}" y1="{cy-2.1:.1f}" x2="{cx+2.1:.1f}" y2="{cy+2.1:.1f}" stroke="{rd}" stroke-width="1.3" stroke-linecap="round"/>'
        f'<line x1="{cx+2.1:.1f}" y1="{cy-2.1:.1f}" x2="{cx-2.1:.1f}" y2="{cy+2.1:.1f}" stroke="{rd}" stroke-width="1.3" stroke-linecap="round"/>'
    )


def icon_bolt(cx: float, cy: float) -> str:
    """Pure-vector lightning bolt icon for inference speedup."""
    p = PALETTE
    return (
        f'<polygon points="{cx+1.2:.1f},{cy-6.8:.1f} {cx-4.2:.1f},{cy+0.6:.1f} {cx-0.4:.1f},{cy+0.6:.1f} '
        f'{cx-1.6:.1f},{cy+6.8:.1f} {cx+4.2:.1f},{cy-0.8:.1f} {cx+0.4:.1f},{cy-0.8:.1f}" '
        f'fill="{p["amber_mid"]}" stroke="{p["ink"]}" stroke-width="0.75" stroke-linejoin="round"/>'
    )
