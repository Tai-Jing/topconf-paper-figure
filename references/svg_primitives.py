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


def cycle_slab(
    x: float,
    y: float,
    w: float,
    h: float,
    fill: str,
    top_label: str,
    sym_svg: str,
    stroke: str | None = None,
    with_lora: bool = False,
    ghost: bool = False,
    extra: bool = False,
) -> str:
    """Draw a tangible 3D-layered neural slab (ideal for depth/recurrent compression).

    Supports four visual morphologies out of the box:
      - Standard frozen slab (sky blue 3D stack)
      - Highlighted extra-depth slab (`extra=True`)
      - Trainable adapter slab with rose `+ θ` cap physically attached on top (`with_lora=True`)
      - Crossed-out dashed ghost slab depicting skipped/omitted layers or cycles (`ghost=True`)
    """
    p = PALETTE
    ink = p["ink"]
    st = stroke or (p["gray_line"] if ghost else (p["blue_deep"] if extra else ink))
    da = ' stroke-dasharray="3.5,2.2"' if ghost else ""
    parts = []
    if not ghost:
        for k in (2, 1):
            ox, oy = k * 3.0, -k * 2.4
            bf = (
                "#EDF4FC"
                if (fill == p["blue_f"] or fill == p["blue_mid"])
                else ("#E4F5EF" if fill == p["teal_f"] else "#F8FAFC")
            )
            parts.append(
                f'<rect x="{x+ox:.1f}" y="{y+oy:.1f}" width="{w:.1f}" height="{h:.1f}" rx="2.0" '
                f'fill="{bf}" stroke="{st}" stroke-width="0.75"/>'
            )
    parts.append(
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="2.0" '
        f'fill="{fill}" stroke="{st}" stroke-width="{1.15 if extra else 1.0:.2f}"{da}/>'
    )
    if with_lora:
        parts.append(
            f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="16.5" rx="1.8" '
            f'fill="{p["rose_f"]}" stroke="{p["rose_deep"]}" stroke-width="0.95"/>'
            f'<text x="{x+w/2:.1f}" y="{y+12.5:.1f}" text-anchor="middle" '
            f'font-family="Times New Roman, serif" font-size="12.8" font-weight="700" fill="{p["rose_deep"]}">+ <tspan font-style="italic">θ</tspan></text>'
            f'<text x="{x+w/2:.1f}" y="{y+32.0:.1f}" text-anchor="middle" '
            f'font-family="Helvetica, Arial, sans-serif" font-size="12.0" font-weight="700" fill="{ink}">{top_label}</text>'
            f'<text x="{x+w/2:.1f}" y="{y+46.5:.1f}" text-anchor="middle" '
            f'font-family="Times New Roman, serif" font-size="14.6" font-weight="700" font-style="italic" fill="{ink}">{sym_svg}</text>'
        )
    elif ghost:
        parts.append(
            f'<line x1="{x+6:.1f}" y1="{y+6:.1f}" x2="{x+w-6:.1f}" y2="{y+h-6:.1f}" stroke="#CBD5E1" stroke-width="1.05"/>'
            f'<line x1="{x+w-6:.1f}" y1="{y+6:.1f}" x2="{x+6:.1f}" y2="{y+h-6:.1f}" stroke="#CBD5E1" stroke-width="1.05"/>'
            f'<text x="{x+w/2:.1f}" y="{y+23.5:.1f}" text-anchor="middle" '
            f'font-family="Times New Roman, serif" font-size="14.0" font-weight="700" font-style="italic" fill="#334155">{top_label}</text>'
            f'<text x="{x+w/2:.1f}" y="{y+41.0:.1f}" text-anchor="middle" '
            f'font-family="Helvetica, Arial, sans-serif" font-size="11.8" font-weight="600" fill="#475569">{sym_svg}</text>'
        )
    else:
        hc = p["blue_deep"] if extra else ink
        parts.append(
            f'<text x="{x+w/2:.1f}" y="{y+20.5:.1f}" text-anchor="middle" '
            f'font-family="Helvetica, Arial, sans-serif" font-size="12.2" font-weight="700" fill="{hc}">{top_label}</text>'
            f'<line x1="{x+8:.1f}" y1="{y+27.0:.1f}" x2="{x+w-8:.1f}" y2="{y+27.0:.1f}" stroke="{st}" stroke-width="0.6" stroke-opacity="0.35"/>'
            f'<text x="{x+w/2:.1f}" y="{y+43.5:.1f}" text-anchor="middle" '
            f'font-family="Times New Roman, serif" font-size="15.0" font-weight="700" font-style="italic" fill="{hc}">{sym_svg}</text>'
        )
    return "\n    ".join(parts)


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


def icon_owl(cx: float, cy: float, scale: float = 1.0) -> str:
    """Cute wise academic owl mascot (ideal for Teacher / Deep Reasoner)."""
    p = PALETTE
    ink = p["ink"]
    return (
        f'<g transform="translate({cx:.1f},{cy:.1f}) scale({scale:.2f})">'
        f'<polygon points="-6.5,-5.5 -4.0,-9.0 -1.5,-6.2" fill="#9BBCE3" stroke="{ink}" stroke-width="0.85" stroke-linejoin="round"/>'
        f'<polygon points="6.5,-5.5 4.0,-9.0 1.5,-6.2" fill="#9BBCE3" stroke="{ink}" stroke-width="0.85" stroke-linejoin="round"/>'
        f'<ellipse cx="0" cy="0.5" rx="7.6" ry="7.4" fill="{p["blue_mid"]}" stroke="{ink}" stroke-width="0.9"/>'
        f'<ellipse cx="0" cy="4.2" rx="4.4" ry="3.2" fill="#FFFFFF"/>'
        f'<circle cx="-2.9" cy="-0.8" r="2.7" fill="#FFFFFF" stroke="{ink}" stroke-width="0.8"/>'
        f'<circle cx="2.9" cy="-0.8" r="2.7" fill="#FFFFFF" stroke="{ink}" stroke-width="0.8"/>'
        f'<circle cx="-2.9" cy="-0.8" r="1.1" fill="{ink}"/>'
        f'<circle cx="2.9" cy="-0.8" r="1.1" fill="{ink}"/>'
        f'<polygon points="-1.4,1.2 1.4,1.2 0,3.3" fill="{p["amber_mid"]}" stroke="{ink}" stroke-width="0.7" stroke-linejoin="round"/>'
        f'</g>'
    )


def icon_cat(cx: float, cy: float, fill: str = "#FAD8E1", scale: float = 1.0) -> str:
    """Cute agile cat mascot (ideal for Compact Student / Fast Deployed Model)."""
    p = PALETTE
    ink = p["ink"]
    return (
        f'<g transform="translate({cx:.1f},{cy:.1f}) scale({scale:.2f})">'
        f'<polygon points="-6.4,-2.5 -5.8,-8.8 -1.2,-5.6" fill="{fill}" stroke="{ink}" stroke-width="0.85" stroke-linejoin="round"/>'
        f'<polygon points="6.4,-2.5 5.8,-8.8 1.2,-5.6" fill="{fill}" stroke="{ink}" stroke-width="0.85" stroke-linejoin="round"/>'
        f'<ellipse cx="0" cy="0.6" rx="7.4" ry="6.5" fill="{fill}" stroke="{ink}" stroke-width="0.9"/>'
        f'<circle cx="-2.6" cy="-0.2" r="1.05" fill="{ink}"/>'
        f'<circle cx="2.6" cy="-0.2" r="1.05" fill="{ink}"/>'
        f'<polygon points="-1.0,1.6 1.0,1.6 0,2.7" fill="{p["rose_deep"]}"/>'
        f'<path d="M -2.0,3.4 Q -1.0,4.5 0,3.4 Q 1.0,4.5 2.0,3.4" fill="none" stroke="{ink}" stroke-width="0.75" stroke-linecap="round"/>'
        f'<line x1="-8.8" y1="1.2" x2="-5.4" y2="1.6" stroke="{ink}" stroke-width="0.65" stroke-linecap="round"/>'
        f'<line x1="-8.6" y1="3.1" x2="-5.4" y2="2.7" stroke="{ink}" stroke-width="0.65" stroke-linecap="round"/>'
        f'<line x1="8.8" y1="1.2" x2="5.4" y2="1.6" stroke="{ink}" stroke-width="0.65" stroke-linecap="round"/>'
        f'<line x1="8.6" y1="3.1" x2="5.4" y2="2.7" stroke="{ink}" stroke-width="0.65" stroke-linecap="round"/>'
        f'</g>'
    )


def icon_fox(cx: float, cy: float, scale: float = 1.0) -> str:
    """Cute clever fox mascot (ideal for Router / MoE Gating / Adaptive Agent)."""
    p = PALETTE
    ink = p["ink"]
    return (
        f'<g transform="translate({cx:.1f},{cy:.1f}) scale({scale:.2f})">'
        f'<polygon points="-6.8,-1.8 -6.2,-8.8 -1.2,-5.0" fill="{p["amber_mid"]}" stroke="{ink}" stroke-width="0.85" stroke-linejoin="round"/>'
        f'<polygon points="6.8,-1.8 6.2,-8.8 1.2,-5.0" fill="{p["amber_mid"]}" stroke="{ink}" stroke-width="0.85" stroke-linejoin="round"/>'
        f'<polygon points="-7.4,-1.0 0,-6.0 7.4,-1.0 4.6,5.6 0,7.2 -4.6,5.6" fill="{p["amber_mid"]}" stroke="{ink}" stroke-width="0.9" stroke-linejoin="round"/>'
        f'<polygon points="-4.6,5.6 -2.2,1.2 0,7.2" fill="#FFFFFF"/>'
        f'<polygon points="4.6,5.6 2.2,1.2 0,7.2" fill="#FFFFFF"/>'
        f'<circle cx="-2.4" cy="0.0" r="1.0" fill="{ink}"/>'
        f'<circle cx="2.4" cy="0.0" r="1.0" fill="{ink}"/>'
        f'<circle cx="0" cy="6.2" r="1.1" fill="{ink}"/>'
        f'</g>'
    )


def icon_robot(cx: float, cy: float, fill: str = "#D4EFE8", scale: float = 1.0) -> str:
    """Minimalist cute model-bot icon (ideal for Deployed Model / LLM Backbone)."""
    p = PALETTE
    ink = p["ink"]
    return (
        f'<g transform="translate({cx:.1f},{cy:.1f}) scale({scale:.2f})">'
        f'<line x1="0" y1="-8.8" x2="0" y2="-5.4" stroke="{ink}" stroke-width="0.95"/>'
        f'<circle cx="0" cy="-9.2" r="1.4" fill="{p["teal_deep"]}"/>'
        f'<rect x="-7.2" y="-5.2" width="14.4" height="11.2" rx="2.6" fill="{fill}" stroke="{ink}" stroke-width="0.9"/>'
        f'<rect x="-4.8" y="-2.6" width="9.6" height="5.2" rx="1.4" fill="#FFFFFF" stroke="{ink}" stroke-width="0.65"/>'
        f'<circle cx="-2.0" cy="0.0" r="1.05" fill="{p["teal_deep"]}"/>'
        f'<circle cx="2.0" cy="0.0" r="1.05" fill="{p["teal_deep"]}"/>'
        f'</g>'
    )


def icon_doctor(cx: float, cy: float, scale: float = 1.0) -> str:
    """Cute minimalist clinician/doctor head with medical cross badge."""
    p = PALETTE
    ink = p["ink"]
    return (
        f'<g transform="translate({cx:.1f},{cy:.1f}) scale({scale:.2f})">'
        f'<circle cx="0" cy="1.8" r="5.0" fill="#FFF7ED" stroke="{ink}" stroke-width="0.85"/>'
        f'<circle cx="-1.7" cy="1.4" r="0.85" fill="{ink}"/>'
        f'<circle cx="1.7" cy="1.4" r="0.85" fill="{ink}"/>'
        f'<path d="M -1.5,3.8 Q 0,5.0 1.5,3.8" fill="none" stroke="{ink}" stroke-width="0.7" stroke-linecap="round"/>'
        f'<rect x="-5.4" y="-6.2" width="10.8" height="4.8" rx="1.2" fill="#FFFFFF" stroke="{ink}" stroke-width="0.8"/>'
        f'<line x1="0" y1="-5.2" x2="0" y2="-2.4" stroke="{p["rose_deep"]}" stroke-width="1.35"/>'
        f'<line x1="-1.4" y1="-3.8" x2="1.4" y2="-3.8" stroke="{p["rose_deep"]}" stroke-width="1.35"/>'
        f'</g>'
    )


def icon_medical_cross(cx: float, cy: float, r: float = 5.5) -> str:
    """Crisp clinical cross badge for medical AI diagrams."""
    p = PALETTE
    return (
        f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{p["teal_f"]}" stroke="{p["ink"]}" stroke-width="0.8"/>'
        f'<line x1="{cx:.1f}" y1="{cy-2.8:.1f}" x2="{cx:.1f}" y2="{cy+2.8:.1f}" stroke="{p["teal_deep"]}" stroke-width="1.6" stroke-linecap="round"/>'
        f'<line x1="{cx-2.8:.1f}" y1="{cy:.1f}" x2="{cx+2.8:.1f}" y2="{cy:.1f}" stroke="{p["teal_deep"]}" stroke-width="1.6" stroke-linecap="round"/>'
    )


def icon_ecg_wave(x: float, y: float, w: float = 54.0, h: float = 20.0) -> str:
    """Crisp pure-vector physiological ECG waveform inside a clean frame."""
    p = PALETTE
    mid = y + h / 2
    pts = [
        (x + 3, mid),
        (x + w * 0.22, mid),
        (x + w * 0.30, mid - h * 0.14),
        (x + w * 0.38, mid + h * 0.18),
        (x + w * 0.48, mid - h * 0.42),
        (x + w * 0.56, mid + h * 0.34),
        (x + w * 0.64, mid),
        (x + w * 0.76, mid - h * 0.18),
        (x + w * 0.85, mid),
        (x + w - 3, mid),
    ]
    d = " ".join(f"{'M' if i == 0 else 'L'} {px:.1f},{py:.1f}" for i, (px, py) in enumerate(pts))
    return (
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="1.8" fill="#FFFDF8" stroke="{p["ink"]}" stroke-width="0.85"/>'
        f'<path d="{d}" fill="none" stroke="{p["rose_deep"]}" stroke-width="1.35" stroke-linecap="round" stroke-linejoin="round"/>'
    )


def icon_mri_slice(x: float, y: float, size: float = 48.0) -> str:
    """Crisp pure-vector stylized medical brain/organ MRI axial slice."""
    p = PALETTE
    cx, cy = x + size / 2, y + size / 2
    rx, ry = size * 0.34, size * 0.39
    return (
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{size:.1f}" height="{size:.1f}" rx="2" fill="#1F2937" stroke="{p["ink"]}" stroke-width="0.95"/>'
        f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="#4B5563" stroke="#E5E7EB" stroke-width="1.0"/>'
        f'<path d="M {cx:.1f},{cy-ry*0.78:.1f} L {cx:.1f},{cy+ry*0.78:.1f}" stroke="#1F2937" stroke-width="1.2"/>'
        f'<ellipse cx="{cx-rx*0.36:.1f}" cy="{cy-ry*0.1:.1f}" rx="{rx*0.24:.1f}" ry="{ry*0.42:.1f}" fill="#9CA3AF" fill-opacity="0.75"/>'
        f'<ellipse cx="{cx+rx*0.36:.1f}" cy="{cy-ry*0.1:.1f}" rx="{rx*0.24:.1f}" ry="{ry*0.42:.1f}" fill="#9CA3AF" fill-opacity="0.75"/>'
        f'<circle cx="{cx+rx*0.32:.1f}" cy="{cy-ry*0.22:.1f}" r="{size*0.09:.1f}" fill="{p["amber_mid"]}" stroke="#FFFFFF" stroke-width="0.8"/>'
    )
