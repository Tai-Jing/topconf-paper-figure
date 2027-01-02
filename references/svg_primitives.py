"""Reusable pure-vector SVG primitives for top-conference architecture diagrams.

All primitives emit flat, crisp, pure-vector SVG markup with ZERO <filter> tags
to favor vector export. Inspect the exported PDF for text and raster content.
"""
from __future__ import annotations

import math
from html import escape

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
    highlight: bool = False,
) -> str:
    """Draw a tangible 3D-layered neural slab (ideal for depth/recurrent compression).

    Supports five visual morphologies out of the box:
      - Standard frozen slab (sky blue 3D stack)
      - Highlighted extra-depth slab (`extra=True`)
      - Tier-1 Core Innovation highlight (`highlight=True`: outer soft halo + bold 1.9px accent stroke)
      - Trainable adapter slab with rose `+ θ` cap physically attached on top (`with_lora=True`)
      - Crossed-out dashed ghost slab depicting skipped/omitted layers or cycles (`ghost=True`)
    """
    p = PALETTE
    ink = p["ink"]
    st = stroke or (p["gray_line"] if ghost else (p["blue_deep"] if extra else ink))
    da = ' stroke-dasharray="3.5,2.2"' if ghost else ""
    parts = []
    if highlight and not ghost:
        # Pure-vector soft outer halo (zero <filter>) signaling Tier-1 Core Innovation
        parts.append(
            f'<rect x="{x-3.5:.1f}" y="{y-8.0:.1f}" width="{w+13.0:.1f}" height="{h+11.5:.1f}" rx="4.5" '
            f'fill="{st}" fill-opacity="0.11" stroke="{st}" stroke-width="0.6" stroke-opacity="0.28"/>'
        )
    if not ghost:
        for k in (2, 1):
            ox, oy = k * 3.0, -k * 2.4
            bf = (
                "#EDF4FC"
                if (fill == p["blue_f"] or fill == p["blue_mid"])
                else ("#E4F5EF" if fill == p["teal_f"] else ("#FDF1F4" if fill == p["rose_f"] else "#F8FAFC"))
            )
            parts.append(
                f'<rect x="{x+ox:.1f}" y="{y+oy:.1f}" width="{w:.1f}" height="{h:.1f}" rx="2.2" '
                f'fill="{bf}" stroke="{st}" stroke-width="{0.95 if highlight else 0.72:.2f}"/>'
            )
    main_sw = 1.95 if highlight else (1.15 if extra else 0.90)
    parts.append(
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="2.2" '
        f'fill="{fill}" stroke="{st}" stroke-width="{main_sw:.2f}"{da}/>'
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


# ---------------------------------------------------------------------------
# v2.0 Scientific Object & Top-Conference Visual Primitives
# (100% pure-vector SVG, ZERO <filter> tags — inspired by authentic CVPR/ICML/IJCV/AAAI/MICCAI figures)
# ---------------------------------------------------------------------------


def highlight_frame(
    x: float,
    y: float,
    w: float,
    h: float,
    accent: str | None = None,
    fill: str | None = None,
    rx: float = 5.0,
    tag: str = "",
) -> str:
    """Draw a Tier-1 Core Innovation double-layer pure-vector highlight frame (soft outer halo + bold 1.9px border, zero <filter>).

    Optional restrained `tag` (e.g., "Core" or "Proposed") renders as a compact crisp pill on the top-right corner.
    """
    p = PALETTE
    ac = accent or p["rose_deep"]
    bg = fill or "#FFFFFF"
    parts = [
        f'<g class="tier1-highlight">',
        f'<rect x="{x-3.5:.1f}" y="{y-3.5:.1f}" width="{w+7.0:.1f}" height="{h+7.0:.1f}" rx="{rx+2.0:.1f}" '
        f'fill="{ac}" fill-opacity="0.10" stroke="{ac}" stroke-width="0.55" stroke-opacity="0.30"/>',
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx:.1f}" '
        f'fill="{bg}" stroke="{ac}" stroke-width="1.90"/>',
    ]
    if tag:
        tw = max(36.0, len(tag) * 6.4 + 12.0)
        tx = x + w - tw - 6.0
        ty = y - 8.5
        parts.append(f'<rect x="{tx:.1f}" y="{ty:.1f}" width="{tw:.1f}" height="15.5" rx="3.0" fill="{ac}"/>')
        parts.append(
            f'<text x="{tx+tw/2:.1f}" y="{ty+11.0:.1f}" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" '
            f'font-size="9.0" font-weight="700" fill="#FFFFFF">{tag}</text>'
        )
    parts.append("</g>")
    return "\n    ".join(parts)


def agent_mark(cx: float, cy: float, role: str, name: str) -> str:
    """Stable, monochrome-readable identity. Keep the same role/name across turns."""
    if not name.strip():
        raise ValueError("Provide a speaker, policy ID, group ID or routing label")
    if role == "assistant":
        icon = icon_robot(0, 0)
    elif role == "human":
        icon = ('<circle cy="-5" r="5" fill="#EDF2FA" stroke="#263E60" stroke-width="1.5"/>'
                '<path d="M-10 10 Q-10 1 0 1 T10 10Z" fill="#DDE7F6" stroke="#263E60" stroke-width="1.5"/>')
    elif role == "policy":
        icon = ('<rect x="-12" y="-10" width="24" height="20" fill="#E5F4F0" stroke="#195953"/>'
                '<text text-anchor="middle" y="5" fill="#195953" font-size="16">π</text>')
    elif role == "member":
        icon = '<circle r="5" fill="#244663"/>'
    elif role == "router":
        icon = ('<path d="M-12 0H-5L0 -7H11 M-5 0L0 7H11 M7 -10L11 -7 7 -4 M7 4L11 7 7 10" '
                'fill="none" stroke="#244663" stroke-width="1.8"/>')
    else:
        raise ValueError("Choose human, assistant, policy, member or router")
    return (f'<g transform="translate({cx} {cy})" data-role="{role}"><title>{escape(name)}</title>{icon}'
            f'<text text-anchor="middle" y="{19 if role == "member" else 27}" font-size="12" '
            f'fill="#152B46">{escape(name)}</text></g>')


def module_block(x: float, y: float, w: float, h: float, label: str, *,
                 shape: str = "box", state: str | None = None,
                 fill: str = "#E9F0FA", stroke: str = "#345982", font_size: float = 13) -> str:
    """Use equal boxes for peers, tapered blocks only for known bottlenecks."""
    if shape in ("encode", "decode"):
        return trapezoid_module(x, y, w, h, direction=shape, label=escape(label), badge=state,
                                fill=fill, stroke=stroke, font_size=font_size)
    if shape != "box":
        raise ValueError("Expected box, encode or decode")
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{fill}" stroke="{stroke}"/>'
            f'<text x="{x + w / 2}" y="{y + h / 2 + 4}" text-anchor="middle" font-size="{font_size:g}" '
            f'fill="#152B46">{escape(label)}</text>{corner_badge(x, y, w, state)}')


def corner_badge(x: float, y: float, w: float, kind: str | None = None, inset_x: float = 10.0, inset_y: float = 10.5) -> str:
    """Pin a compact frozen (snowflake) or trainable (flame) badge inside the upper-right corner of a module."""
    if kind in (None, "unknown", "mixed"):
        return ""
    if kind not in ("trainable", "frozen"):
        raise ValueError(f"Unrecognized training state {kind!r}")
    bx = x + w - inset_x
    by = y + inset_y
    if kind == "trainable":
        return (
            f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="6.8" fill="#FFF1F2" stroke="{PALETTE["rose_deep"]}" stroke-width="0.75"/>'
            f'<g transform="translate({bx:.1f},{by+0.3:.1f}) scale(0.76) translate({-bx:.1f},{-(by+0.3):.1f})">{icon_flame(bx, by + 0.3)}</g>'
        )
    return (
        f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="6.8" fill="#EFF6FF" stroke="#2B6CB0" stroke-width="0.75"/>'
        f'{icon_snowflake(bx, by, r=4.2)}'
    )


def voxel_cube_3d(
    x: float,
    y: float,
    size: float = 42.0,
    nx: int = 3,
    ny: int = 3,
    nz: int = 3,
    mode: str = "feature",
    fill: str | None = None,
    stroke: str | None = None,
) -> str:
    """Draw an Illustrator-grade pure-vector 3D isometric gridded tensor or voxel cube.

    Modes:
      - "feature": directional 3-face satin shading with hairline tensor grid (full-precision W / latent Z_t)
      - "quantized": editorial Morandi-harmonized quantized cells across all 3 visible faces
      - "wireframe": layered depth-attenuated spatiotemporal wireframe lattice
    """
    p = PALETTE
    ink = stroke or "#1E293B"
    dx = size * 0.34
    dy = -size * 0.25
    fx, fy = x, y - dy
    cw, ch = size / nx, size / ny
    cdx, cdy = dx / nz, dy / nz
    gid = f"vcube-{int(x)}-{int(y)}-{int(size)}"

    # Editorial academic Morandi quantized palette (refined, publication-harmonized)
    q_front = ["#5B8FD9", "#E08E6D", "#5FA897", "#9C89C9", "#E6B86A", "#7AA6DC", "#D47A92", "#74B9A6", "#B39CD0"]
    q_top = ["#82AFE8", "#ECAB8E", "#84C2B3", "#B8A9DC", "#F0CE8E", "#9EC0EA", "#E39DB0", "#9AD0C1", "#CBBBE0"]
    q_side = ["#3D6EB5", "#C46D4D", "#438777", "#7A67AD", "#C99642", "#5A88C4", "#B55A74", "#549987", "#9179B5"]

    front_fill = fill or f"url(#{gid}-f)"
    top_fill = "#F3F8FE" if fill is None else fill
    side_fill = f"url(#{gid}-s)" if fill is None else fill

    parts = [
        '<g class="voxel-cube-3d">',
        f'<defs>'
        f'<linearGradient id="{gid}-f" x1="0%" y1="0%" x2="100%" y2="100%">'
        f'<stop offset="0%" stop-color="#EBF3FC"/><stop offset="100%" stop-color="#CFE1F6"/>'
        f'</linearGradient>'
        f'<linearGradient id="{gid}-s" x1="0%" y1="0%" x2="0%" y2="100%">'
        f'<stop offset="0%" stop-color="#BCD5F2"/><stop offset="100%" stop-color="#96BCE8"/>'
        f'</linearGradient>'
        f'</defs>',
    ]
    if mode == "wireframe":
        for k in range(nz, -1, -1):
            ox, oy = k * cdx, k * cdy
            op = 0.25 if k == nz else (0.50 if k > 0 else 0.90)
            sw = 0.55 if k > 0 else 0.85
            parts.append(
                f'<rect x="{fx+ox:.1f}" y="{fy+oy:.1f}" width="{size:.1f}" height="{size:.1f}" '
                f'fill="none" stroke="{ink}" stroke-width="{sw}" stroke-opacity="{op:.2f}"/>'
            )
        for i in range(1, nx):
            parts.append(f'<line x1="{fx+i*cw:.1f}" y1="{fy:.1f}" x2="{fx+i*cw:.1f}" y2="{fy+size:.1f}" stroke="{ink}" stroke-width="0.55" stroke-opacity="0.65"/>')
            parts.append(f'<line x1="{fx+i*cw:.1f}" y1="{fy:.1f}" x2="{fx+i*cw+dx:.1f}" y2="{fy+dy:.1f}" stroke="{ink}" stroke-width="0.5" stroke-opacity="0.45"/>')
        for j in range(1, ny):
            parts.append(f'<line x1="{fx:.1f}" y1="{fy+j*ch:.1f}" x2="{fx+size:.1f}" y2="{fy+j*ch:.1f}" stroke="{ink}" stroke-width="0.55" stroke-opacity="0.65"/>')
            parts.append(f'<line x1="{fx+size:.1f}" y1="{fy+j*ch:.1f}" x2="{fx+size+dx:.1f}" y2="{fy+j*ch+dy:.1f}" stroke="{ink}" stroke-width="0.5" stroke-opacity="0.45"/>')
        for cx0, cy0 in [(fx, fy), (fx + size, fy), (fx + size, fy + size), (fx, fy + size)]:
            parts.append(f'<line x1="{cx0:.1f}" y1="{cy0:.1f}" x2="{cx0+dx:.1f}" y2="{cy0+dy:.1f}" stroke="{ink}" stroke-width="0.65" stroke-opacity="0.6"/>')
        # Subtle corner node dots on front face for refined lattice look
        for cx0, cy0 in [(fx, fy), (fx + size, fy), (fx + size, fy + size), (fx, fy + size)]:
            parts.append(f'<circle cx="{cx0:.1f}" cy="{cy0:.1f}" r="1.4" fill="{ink}"/>')
    else:
        for i in range(nx):
            for k in range(nz):
                x0 = fx + i * cw + k * cdx
                y0 = fy + k * cdy
                cf = q_top[(i * 3 + k * 5 + 1) % len(q_top)] if mode == "quantized" else top_fill
                pts = f"{x0:.1f},{y0:.1f} {x0+cw:.1f},{y0:.1f} {x0+cw+cdx:.1f},{y0+cdy:.1f} {x0+cdx:.1f},{y0+cdy:.1f}"
                parts.append(f'<polygon points="{pts}" fill="{cf}" stroke="{ink}" stroke-width="0.52" stroke-opacity="0.78" stroke-linejoin="round"/>')
        for j in range(ny):
            for k in range(nz):
                x0 = fx + size + k * cdx
                y0 = fy + j * ch + k * cdy
                cf = q_side[(j * 4 + k * 3 + 2) % len(q_side)] if mode == "quantized" else side_fill
                pts = f"{x0:.1f},{y0:.1f} {x0+cdx:.1f},{y0+cdy:.1f} {x0+cdx:.1f},{y0+ch+cdy:.1f} {x0:.1f},{y0+ch:.1f}"
                parts.append(f'<polygon points="{pts}" fill="{cf}" stroke="{ink}" stroke-width="0.52" stroke-opacity="0.78" stroke-linejoin="round"/>')
        for i in range(nx):
            for j in range(ny):
                x0 = fx + i * cw
                y0 = fy + j * ch
                cf = q_front[(i * 2 + j * 3) % len(q_front)] if mode == "quantized" else front_fill
                parts.append(f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{cw:.1f}" height="{ch:.1f}" fill="{cf}" stroke="{ink}" stroke-width="0.52" stroke-opacity="0.78"/>')
        # Subtle white specular ridge along front-top and front-right bevel
        parts.append(f'<polyline points="{fx+0.8:.1f},{fy+0.6:.1f} {fx+size-0.4:.1f},{fy+0.6:.1f} {fx+size-0.4:.1f},{fy+size-0.8:.1f}" fill="none" stroke="#FFFFFF" stroke-width="0.85" stroke-opacity="0.55"/>')
        parts.append(
            f'<polygon points="{fx:.1f},{fy:.1f} {fx+dx:.1f},{fy+dy:.1f} {fx+size+dx:.1f},{fy+dy:.1f} '
            f'{fx+size+dx:.1f},{fy+size+dy:.1f} {fx+size:.1f},{fy+size:.1f} {fx:.1f},{fy+size:.1f}" '
            f'fill="none" stroke="{ink}" stroke-width="0.95" stroke-linejoin="round"/>'
        )
    parts.append("</g>")
    return "\n    ".join(parts)


def trapezoid_module(
    x: float,
    y: float,
    w: float,
    h: float,
    direction: str = "encode",
    fill: str | None = None,
    stroke: str | None = None,
    label: str = "",
    sub_label: str = "",
    badge: str | None = None,
    vertical: bool = False,
    highlight: bool = False,
    *, font_size: float | None = None,
) -> str:
    """Draw a refined satin-shaded trapezoid Encoder (shrinking) or Decoder (expanding) with embedded corner badge."""
    if direction not in ("encode","decode"):
        raise ValueError("Choose encode or decode")
    p = PALETTE
    base_fl = fill or (p["blue_f"] if direction == "encode" else p["rose_f"])
    st = stroke or (p["blue_deep"] if direction == "encode" else p["rose_deep"])
    ink = p["ink"]
    gid = f"trap-{int(x)}-{int(y)}-{int(w)}"

    if vertical:
        inset = min(w * 0.18, 16.0)
        if direction == "encode":
            pts = f"{x:.1f},{y:.1f} {x+w:.1f},{y:.1f} {x+w-inset:.1f},{y+h:.1f} {x+inset:.1f},{y+h:.1f}"
            bx, by = x + w - 12.0, y + 10.5
        else:
            pts = f"{x+inset:.1f},{y:.1f} {x+w-inset:.1f},{y:.1f} {x+w:.1f},{y+h:.1f} {x:.1f},{y+h:.1f}"
            bx, by = x + w - inset - 8.5, y + 10.5
    else:
        inset = min(h * 0.18, 14.0)
        if direction == "encode":
            pts = f"{x:.1f},{y:.1f} {x+w:.1f},{y+inset:.1f} {x+w:.1f},{y+h-inset:.1f} {x:.1f},{y+h:.1f}"
            bx, by = x + 11.5, y + 13.0
        else:
            pts = f"{x:.1f},{y+inset:.1f} {x+w:.1f},{y:.1f} {x+w:.1f},{y+h:.1f} {x:.1f},{y+h-inset:.1f}"
            bx, by = x + w - 11.5, y + 13.0

    parts = [
        f'<defs><linearGradient id="{gid}" x1="0%" y1="0%" x2="0%" y2="100%">'
        f'<stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.45"/>'
        f'<stop offset="100%" stop-color="{base_fl}" stop-opacity="0.0"/>'
        f'</linearGradient></defs>',
    ]
    if highlight:
        parts.append(f'<polygon points="{pts}" fill="none" stroke="{st}" stroke-width="5.5" stroke-opacity="0.16" stroke-linejoin="round"/>')
    parts.extend([
        f'<polygon points="{pts}" fill="{base_fl}" stroke="none"/>',
        f'<polygon points="{pts}" fill="url(#{gid})" stroke="{st}" stroke-width="{1.9 if highlight else 0.92:.2f}" stroke-linejoin="round"/>',
    ])
    cx, cy = x + w / 2.0, y + h / 2.0
    if label and sub_label:
        parts.append(
            f'<text x="{cx:.1f}" y="{cy-2.5:.1f}" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" '
            f'font-size="{font_size or 11.6:g}" font-weight="700" fill="{ink}">{label}</text>'
            f'<text x="{cx:.1f}" y="{cy+13.0:.1f}" text-anchor="middle" font-family="Times New Roman, serif" '
            f'font-size="12.2" font-style="italic" font-weight="700" fill="{st}">{sub_label}</text>'
        )
    elif label:
        parts.append(
            f'<text x="{cx:.1f}" y="{cy+4.2:.1f}" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" '
            f'font-size="{font_size or 11.8:g}" font-weight="700" fill="{ink}">{label}</text>'
        )
    if badge is not None:
        parts.append(corner_badge(bx - 10.0, by - 10.5, 20.0, kind=badge, inset_x=10.0, inset_y=10.5))
    return "\n    ".join(parts)


def lora_bowtie(
    x: float,
    y: float,
    w: float = 46.0,
    h: float = 44.0,
    fill_top: str | None = None,
    fill_bot: str | None = None,
    stroke: str | None = None,
    label: str = "LoRA",
    orientation: str = "vertical",
    *, gap: float = 2.6, font_size: float = 11.2, directed: bool = False,
) -> str:
    """Draw a refined paired low-rank bottleneck bowtie/hourglass with crisp A/B labels & rank-r waist."""
    p = PALETTE
    f1 = fill_top or p["rose_f"]
    f2 = fill_bot or p["loss_f"]
    st = stroke or p["rose_deep"]
    st2 = p["loss_deep"] if stroke is None else stroke
    if orientation not in ("horizontal", "vertical") or not 0 <= gap < (w if orientation == "horizontal" else h):
        raise ValueError("Check LoRA orientation and gap")
    if directed and gap < 12:
        raise ValueError("Allow at least 12 units for the A to B arrow")
    gid = f"lora-{int(x)}-{int(y)}"
    parts = [
        f'<defs><linearGradient id="{gid}" x1="0%" y1="0%" x2="0%" y2="100%">'
        f'<stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.45"/>'
        f'<stop offset="100%" stop-color="#FFFFFF" stop-opacity="0.0"/>'
        f'</linearGradient></defs>'
    ]
    if orientation == "horizontal":
        half_w = (w - gap) / 2.0
        neck = h * 0.28
        p1 = f"{x:.1f},{y:.1f} {x+half_w:.1f},{y+neck:.1f} {x+half_w:.1f},{y+h-neck:.1f} {x:.1f},{y+h:.1f}"
        p2 = f"{x+half_w+gap:.1f},{y+neck:.1f} {x+w:.1f},{y:.1f} {x+w:.1f},{y+h:.1f} {x+half_w+gap:.1f},{y+h-neck:.1f}"
        parts.append(f'<polygon points="{p1}" fill="{f1}" stroke="{st}" stroke-width="0.9" stroke-linejoin="round"/>')
        parts.append(f'<polygon points="{p2}" fill="{f2}" stroke="{st2}" stroke-width="0.9" stroke-linejoin="round"/>')
        parts.append(f'<text x="{x+half_w*0.44:.1f}" y="{y+h/2+3.6:.1f}" text-anchor="middle" font-family="Times New Roman, serif" font-size="{font_size:g}" font-style="italic" font-weight="700" fill="{st}">A</text>')
        parts.append(f'<text x="{x+w-half_w*0.44:.1f}" y="{y+h/2+3.6:.1f}" text-anchor="middle" font-family="Times New Roman, serif" font-size="{font_size:g}" font-style="italic" font-weight="700" fill="{st2}">B</text>')
    else:
        half_h = (h - gap) / 2.0
        neck = w * 0.28
        p1 = f"{x:.1f},{y:.1f} {x+w:.1f},{y:.1f} {x+w-neck:.1f},{y+half_h:.1f} {x+neck:.1f},{y+half_h:.1f}"
        p2 = f"{x+neck:.1f},{y+half_h+gap:.1f} {x+w-neck:.1f},{y+half_h+gap:.1f} {x+w:.1f},{y+h:.1f} {x:.1f},{y+h:.1f}"
        parts.append(f'<polygon points="{p1}" fill="{f1}" stroke="none"/><polygon points="{p1}" fill="url(#{gid})" stroke="{st}" stroke-width="0.9" stroke-linejoin="round"/>')
        parts.append(f'<polygon points="{p2}" fill="{f2}" stroke="none"/><polygon points="{p2}" fill="url(#{gid})" stroke="{st2}" stroke-width="0.9" stroke-linejoin="round"/>')
        if not directed:
            parts.append(f'<line x1="{x+neck-5:.1f}" y1="{y+half_h+gap/2:.1f}" x2="{x+w-neck+5:.1f}" y2="{y+half_h+gap/2:.1f}" stroke="{p["gray_line"]}" stroke-width="0.7" stroke-dasharray="2,1.5"/>')
        parts.append(f'<text x="{x+w/2:.1f}" y="{y+half_h*0.64:.1f}" text-anchor="middle" font-family="Times New Roman, serif" font-size="{font_size:g}" font-style="italic" font-weight="700" fill="{st}">A</text>')
        parts.append(f'<text x="{x+w/2:.1f}" y="{y+half_h+gap+half_h*0.72:.1f}" text-anchor="middle" font-family="Times New Roman, serif" font-size="{font_size:g}" font-style="italic" font-weight="700" fill="{st2}">B</text>')
    if directed:
        cx, cy = x+w/2, y+h/2
        wire = (f"M{cx-gap/2:g} {cy:g}h{gap-2:g}" if orientation == "horizontal"
                else f"M{cx:g} {cy-gap/2:g}v{gap-2:g}")
        parts.append(f'<path d="{wire}" stroke="{p["ink"]}" stroke-width="1.4" marker-end="url(#arr-sm)"/>')
    if label:
        parts.append(
            f'<text x="{x+w/2:.1f}" y="{y+h+14.0:.1f}" text-anchor="middle" font-family="Times New Roman, serif" '
            f'font-size="12.0" font-weight="700" fill="{p["ink"]}">{label}</text>'
        )
    return "\n    ".join(parts)


def _data_mode(source, values):
    if source is None:
        return "schematic" if values is None else "measured"
    if source not in ("measured", "schematic"):
        raise ValueError("Choose measured or schematic")
    if source == "measured" and values is None:
        raise ValueError("Missing measured values. Supply the source matrix or series and its units.")
    if source == "schematic" and values is not None:
        raise ValueError("Remove values for a schematic, or use measured for supplied data")
    return source


def _range(numbers, limits=None):
    if not numbers or any(isinstance(v, bool) or not math.isfinite(v) for v in numbers):
        raise ValueError("Provide finite numeric observations")
    low, high = min(numbers), max(numbers)
    if limits is not None:
        a, b = limits
        if not (math.isfinite(a) and math.isfinite(b) and a <= low <= high <= b):
            raise ValueError("The color scale must cover all visible observations")
        return a, b
    return low, high


def matrix_heatmap(
    x: float,
    y: float,
    size: float = 38.0,
    n: int = 6,
    kind: str = "full",
    palette: str = "coolwarm",
    border: str | None = None,
    label: str = "",
    *, values=None, source: str | None = None, limits: tuple[float, float] | None = None,
) -> str:
    """Square matrix. Row zero is at the top. Masks never transpose observations.

    Pass the same (low, high) and palette for comparable panels. Without
    observations only the structure is shown. Labels may contain trusted SVG tspans.
    """
    source = _data_mode(source, values)
    if kind not in ("full", "lower_tri", "diag", "block_diag"):
        raise ValueError(f"Unknown matrix mask {kind!r}")
    if values is not None:
        n = len(values)
        if not n or any(len(row) != n for row in values):
            raise ValueError("Provide a non-empty square matrix")
    if n <= 0 or size <= 0 or palette not in ("coolwarm", "blues", "amber"):
        raise ValueError("Check matrix dimensions and palette")
    if source == "schematic" and limits is not None:
        raise ValueError("A schematic has no numerical scale")

    def visible(i, j):
        block = max(2, n // 3)
        return (kind == "full" or (kind == "diag" and i == j)
                or (kind == "lower_tri" and i >= j)
                or (kind == "block_diag" and i // block == j // block))

    if values is not None:
        low, high = _range([v for i, row in enumerate(values)
                            for j, v in enumerate(row) if visible(i, j)], limits)
    p = PALETTE
    cw = size / n
    st = border or "#94A3B8"
    if palette == "blues":
        ramp = ["#F8FAFC", "#DBEAFE", "#93C5FD", "#3B82F6", "#1D4ED8"]
    elif palette == "amber":
        ramp = ["#FFFBEB", "#FEF3C7", "#FCD34D", "#F59E0B", "#B45309"]
    else:  # coolwarm diverging (authentic scientific matrix palette)
        ramp = ["#2563EB", "#93C5FD", "#EFF6FF", "#FED7AA", "#EA580C"]

    scale = "" if values is None else f' data-min="{low}" data-max="{high}"'
    parts = [f'<g class="matrix-heatmap" data-source="{source}"{scale}>']
    if values is None:
        parts.append("<title>Schematic</title>")
    bsize = max(2, n // 3)
    for r in range(n):
        for c in range(n):
            attr = f'data-row="{r}" data-col="{c}"'
            if not visible(r, c):
                col = "#FFFFFF"
                attr += ' data-mask="true"'
            elif values is None:
                # Strictly symmetric / mask-structured scientific schematic (never pseudo-random data)
                if kind == "diag":
                    col = ramp[0]
                elif kind == "lower_tri":
                    col = ramp[4 if r == c else ((r * 3 + c * 5) % 4)]
                elif kind == "block_diag":
                    col = ramp[4 if r == c else (3 if (r + c) % 2 == 0 else 1)]
                else:
                    dist = abs(r - c)
                    if dist == 0:
                        val_idx = 4
                    elif dist == 1:
                        val_idx = 3 if (r + c) % 3 != 0 else 1
                    else:
                        val_idx = ((r + c) * 2 + min(r, c) * max(r, c)) % 4
                    col = ramp[val_idx]
            else:
                value = values[r][c]
                t = (value - low) / (high - low) if high != low else 0.5
                col = ramp[round(t * (len(ramp) - 1))]
                attr += f' data-value="{value}"'
            parts.append(
                f'<rect {attr} x="{x+c*cw:.2f}" y="{y+r*cw:.2f}" width="{cw:.2f}" height="{cw:.2f}" '
                f'fill="{col}" stroke="#FFFFFF" stroke-width="0.35"/>'
            )
    if values is not None:
        footer = y + size + (29 if label else 14)
        for i, color in enumerate(ramp):
            parts.append(f'<rect x="{x+i*size/5}" y="{footer-9}" width="{size/5}" height="5" fill="{color}"/>')
        for xpos, anchor, value in ((x, "start", low), (x+size, "end", high)):
            parts.append(f'<text x="{xpos}" y="{footer+9}" text-anchor="{anchor}" '
                         f'font-size="12" fill="#233951">{value:g}</text>')
    parts.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{size:.1f}" height="{size:.1f}" fill="none" stroke="{st}" stroke-width="0.9"/>')
    if label:
        parts.append(
            f'<text x="{x+size/2:.1f}" y="{y+size+14.0:.1f}" text-anchor="middle" font-family="Times New Roman, serif" '
            f'font-size="12.6" font-style="italic" font-weight="700" fill="{p["ink"]}">{label}</text>'
        )
    parts.append("</g>")
    return "\n    ".join(parts)


def gaussian_bell_curve(
    x: float,
    y: float,
    w: float = 68.0,
    h: float = 40.0,
    fill: str | None = None,
    stroke: str | None = None,
    label: str = "",
    mean_line: bool = True,
) -> str:
    """Draw a pure-vector Gaussian probability density curve (for VAE/Diffusion/EBM priors)."""
    p = PALETTE
    fl = fill or p["blue_f"]
    st = stroke or p["blue_deep"]
    ink = p["ink"]
    base_y = y + h
    pts = []
    steps = 28
    for i in range(steps + 1):
        t = -3.0 + 6.0 * (i / steps)
        px = x + (i / steps) * w
        py = base_y - (h * 0.88) * math.exp(-0.5 * t * t)
        pts.append((px, py))
    line_d = " ".join(f"{'M' if i == 0 else 'L'} {px:.1f},{py:.1f}" for i, (px, py) in enumerate(pts))
    area_d = f"{line_d} L {x+w:.1f},{base_y:.1f} L {x:.1f},{base_y:.1f} Z"
    parts = [
        f'<path d="{area_d}" fill="{fl}" fill-opacity="0.72"/>',
        f'<path d="{line_d}" fill="none" stroke="{st}" stroke-width="1.5" stroke-linecap="round"/>',
        f'<line x1="{x-3:.1f}" y1="{base_y:.1f}" x2="{x+w+3:.1f}" y2="{base_y:.1f}" stroke="{ink}" stroke-width="0.95"/>',
    ]
    if mean_line:
        mx = x + w / 2.0
        parts.append(f'<line x1="{mx:.1f}" y1="{y+h*0.12:.1f}" x2="{mx:.1f}" y2="{base_y:.1f}" stroke="{st}" stroke-width="0.85" stroke-dasharray="2.5,2"/>')
    if label:
        parts.append(
            f'<text x="{x+w/2:.1f}" y="{base_y+14.5:.1f}" text-anchor="middle" font-family="Times New Roman, serif" '
            f'font-size="12.6" font-style="italic" font-weight="700" fill="{ink}">{label}</text>'
        )
    return "\n    ".join(parts)


def energy_landscape(
    x: float,
    y: float,
    w: float = 136.0,
    h: float = 58.0,
    n_steps: int = 4,
    labels: list[str] | None = None,
) -> str:
    """Draw a refined pure-vector topographic energy contour landscape with downhill gradient-refinement trajectory."""
    p = PALETTE
    ink = p["ink"]
    cid = f"clip-ebm-{int(x)}-{int(y)}"
    gid = f"grad-ebm-{int(x)}-{int(y)}"
    # Concentric topographic basin centered near bottom-right low-energy minimum
    bx, by = x + w * 0.84, y + h * 0.78
    rings = [
        (w * 0.96, h * 1.18, "#FEF3C7", "#E5B454"),
        (w * 0.78, h * 0.96, "#FDE6B8", "#DE9E48"),
        (w * 0.60, h * 0.76, "#E2F2DF", "#75B798"),
        (w * 0.44, h * 0.56, "#CBE8EE", "#58A6B8"),
        (w * 0.29, h * 0.38, "#BDD9F5", "#4D88C7"),
        (w * 0.15, h * 0.21, "#9CC3EE", "#2B6CB0"),
    ]
    parts = [
        f'<defs>'
        f'<clipPath id="{cid}"><rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="4.5"/></clipPath>'
        f'<linearGradient id="{gid}" x1="0%" y1="0%" x2="100%" y2="100%">'
        f'<stop offset="0%" stop-color="#FCE7C8"/><stop offset="100%" stop-color="#DBEAFE"/>'
        f'</linearGradient>'
        f'</defs>',
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="4.5" fill="url(#{gid})"/>',
        f'<g clip-path="url(#{cid})">',
    ]
    for rx, ry, fl, st in rings:
        parts.append(
            f'<ellipse cx="{bx:.1f}" cy="{by:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" '
            f'fill="{fl}" fill-opacity="0.72" stroke="{st}" stroke-width="0.65" stroke-opacity="0.65"/>'
        )
    parts.append("</g>")
    parts.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="4.5" fill="none" stroke="#475569" stroke-width="0.85"/>')

    # Smooth downhill refinement nodes z^(0) -> ... -> z^(K)
    n_pts = max(2, n_steps)
    node_pts = []
    for i in range(n_pts):
        t = i / (n_pts - 1)
        nx = x + 18.0 + t * (w - 36.0)
        ny = y + 23.0 + t * (h - 34.0) - 5.5 * math.sin(t * math.pi)
        node_pts.append((nx, ny))
    for i in range(n_pts - 1):
        x1, y1 = node_pts[i]
        x2, y2 = node_pts[i + 1]
        dx, dy = x2 - x1, y2 - y1
        dist = max(1e-6, math.hypot(dx, dy))
        sx, sy = x1 + dx / dist * 5.0, y1 + dy / dist * 5.0
        ex, ey = x2 - dx / dist * 6.5, y2 - dy / dist * 6.5
        mx, my = (sx + ex) / 2.0, (sy + ey) / 2.0 - 2.5
        parts.append(f'<path d="M {sx:.1f},{sy:.1f} Q {mx:.1f},{my:.1f} {ex:.1f},{ey:.1f}" fill="none" stroke="{ink}" stroke-width="1.15" marker-end="url(#arr-sm)"/>')
    default_lbls = [
        f'z<tspan dy="-3.6" font-size="8.0" font-style="normal">({i if i < n_pts - 1 else "K"})</tspan>'
        for i in range(n_pts)
    ]
    lbls = labels or default_lbls
    for i, (nx, ny) in enumerate(node_pts):
        parts.append(f'<circle cx="{nx:.1f}" cy="{ny:.1f}" r="5.4" fill="#FFFFFF" fill-opacity="0.55"/>')
        parts.append(f'<circle cx="{nx:.1f}" cy="{ny:.1f}" r="3.4" fill="{p["loss_deep"]}" stroke="#FFFFFF" stroke-width="1.0"/>')
        if i < len(lbls) and lbls[i]:
            parts.append(
                f'<text x="{nx:.1f}" y="{ny-7.8:.1f}" text-anchor="middle" font-family="Times New Roman, serif" '
                f'font-size="11.4" font-style="italic" font-weight="700" fill="{ink}">{lbls[i]}</text>'
            )
    return "\n    ".join(parts)


def slider_gate(
    x: float,
    y: float,
    w: float = 112.0,
    h: float = 12.0,
    pos: float = 0.5,
    left_label: str = "Low",
    right_label: str = "High",
    bottom_label: str = "",
) -> str:
    """Draw an intuitive horizontal slider-gauge gate (e.g., Reliability Gate α ∈ [0, 1])."""
    p = PALETTE
    ink = p["ink"]
    gid = f"grad-gate-{int(x)}-{int(y)}"
    pos_clamped = max(0.08, min(0.92, pos))
    kx = x + w * pos_clamped
    ky = y + h / 2.0
    parts = [
        f'<defs><linearGradient id="{gid}" x1="0%" y1="0%" x2="100%" y2="0%">'
        f'<stop offset="0%" stop-color="{p["teal_mid"]}"/>'
        f'<stop offset="50%" stop-color="{p["amber_f"]}"/>'
        f'<stop offset="100%" stop-color="{p["rose_mid"]}"/>'
        f'</linearGradient></defs>',
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{h/2:.1f}" fill="url(#{gid})" stroke="{ink}" stroke-width="0.95"/>',
        f'<circle cx="{kx:.1f}" cy="{ky:.1f}" r="{h*0.46:.1f}" fill="#FFFFFF" stroke="{ink}" stroke-width="1.15"/>',
        f'<circle cx="{kx:.1f}" cy="{ky:.1f}" r="{h*0.20:.1f}" fill="{ink}"/>',
    ]
    if left_label:
        parts.append(
            f'<text x="{x-5:.1f}" y="{ky+3.8:.1f}" text-anchor="end" font-family="Helvetica, Arial, sans-serif" '
            f'font-size="10.4" font-weight="700" fill="{p["teal_deep"]}">{left_label}</text>'
        )
    if right_label:
        parts.append(
            f'<text x="{x+w+5:.1f}" y="{ky+3.8:.1f}" text-anchor="start" font-family="Helvetica, Arial, sans-serif" '
            f'font-size="10.4" font-weight="700" fill="{p["rose_deep"]}">{right_label}</text>'
        )
    if bottom_label:
        parts.append(
            f'<text x="{x+w/2:.1f}" y="{y+h+14.5:.1f}" text-anchor="middle" font-family="Times New Roman, serif" '
            f'font-size="12.6" font-style="italic" font-weight="700" fill="{ink}">{bottom_label}</text>'
        )
    return "\n    ".join(parts)


def token_strip(
    x: float,
    y: float,
    n: int = 6,
    cell: float = 11.0,
    gap: float = 3.0,
    highlight_idx: int | None = 3,
    highlight_fill: str | None = None,
    base_fill: str | None = None,
    ellipsis_after: int | None = None,
) -> str:
    """Draw a clean horizontal token sequence strip with an optional highlighted special token & ellipsis."""
    p = PALETTE
    hf = highlight_fill or p["rose_deep"]
    bf = base_fill or p["blue_f"]
    parts = []
    cur_x = x
    for i in range(n):
        is_hi = highlight_idx is not None and i == highlight_idx
        fl = hf if is_hi else bf
        st = p["ink"] if is_hi else "#64748B"
        parts.append(
            f'<rect x="{cur_x:.1f}" y="{y:.1f}" width="{cell:.1f}" height="{cell:.1f}" rx="1.4" '
            f'fill="{fl}" stroke="{st}" stroke-width="{0.95 if is_hi else 0.75}"/>'
        )
        cur_x += cell + gap
        if ellipsis_after is not None and i == ellipsis_after:
            parts.append(
                f'<text x="{cur_x+5.5:.1f}" y="{y+cell*0.68:.1f}" text-anchor="middle" '
                f'font-family="Times New Roman, serif" font-size="13.0" font-weight="700" fill="{p["ink"]}">⋯</text>'
            )
            cur_x += 13.0
    return "\n    ".join(parts)


def block_arrow(
    x1: float,
    y1: float,
    x2: float,
    y2: float,
    shaft_w: float = 9.0,
    head_w: float = 18.0,
    head_len: float = 10.0,
    fill: str = "#CBD5E1",
    stroke: str = "#64748B",
) -> str:
    """Draw a thick neutral macro stage-transition block arrow (distinguishes macro stages from micro wires)."""
    dx, dy = x2 - x1, y2 - y1
    dist = max(1e-6, math.hypot(dx, dy))
    ux, uy = dx / dist, dy / dist
    px, py = -uy, ux  # perpendicular unit vector
    hl = min(head_len, dist * 0.55)
    bx, by = x2 - ux * hl, y2 - uy * hl
    sw, hw = shaft_w / 2.0, head_w / 2.0
    pts = [
        (x1 + px * sw, y1 + py * sw),
        (bx + px * sw, by + py * sw),
        (bx + px * hw, by + py * hw),
        (x2, y2),
        (bx - px * hw, by - py * hw),
        (bx - px * sw, by - py * sw),
        (x1 - px * sw, y1 - py * sw),
    ]
    pts_str = " ".join(f"{ax:.1f},{ay:.1f}" for ax, ay in pts)
    return f'<polygon points="{pts_str}" fill="{fill}" stroke="{stroke}" stroke-width="0.9" stroke-linejoin="round"/>'


def stage_banner_box(
    x: float,
    y: float,
    w: float,
    h: float,
    title: str,
    header_fill: str | None = None,
    title_color: str | None = None,
    border: str | None = None,
    body_fill: str = "#FFFFFF",
    rx: float = 8.0,
    header_h: float = 24.0,
    highlight: bool = False,
) -> str:
    """Draw a refined Style-2 Soft Academic Container; set `highlight=True` for Tier-1 bold halo emphasis."""
    p = PALETTE
    hf = header_fill or p["blue_f"]
    tc = title_color or p["blue_deep"]
    bd = border or p["blue_deep"]
    cid = f"clip-banner-{int(x)}-{int(y)}-{int(w)}"
    gid = f"grad-banner-{int(x)}-{int(y)}-{int(w)}"
    halo = (
        f'<rect x="{x-3.2:.1f}" y="{y-3.2:.1f}" width="{w+6.4:.1f}" height="{h+6.4:.1f}" rx="{rx+2.0:.1f}" '
        f'fill="{bd}" fill-opacity="0.09" stroke="{bd}" stroke-width="0.55" stroke-opacity="0.28"/>\n    '
        if highlight
        else ""
    )
    sw = "1.85" if highlight else "0.92"
    so = "1.0" if highlight else "0.82"
    return (
        f'<defs>'
        f'<clipPath id="{cid}"><rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx:.1f}"/></clipPath>'
        f'<linearGradient id="{gid}" x1="0%" y1="0%" x2="0%" y2="100%">'
        f'<stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.38"/>'
        f'<stop offset="100%" stop-color="{hf}" stop-opacity="0.0"/>'
        f'</linearGradient>'
        f'</defs>\n    '
        f'{halo}'
        f'<g clip-path="url(#{cid})">\n    '
        f'  <rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{body_fill}"/>\n    '
        f'  <rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{header_h:.1f}" fill="{hf}"/>\n    '
        f'  <rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{header_h:.1f}" fill="url(#{gid})"/>\n    '
        f'  <line x1="{x:.1f}" y1="{y+header_h:.1f}" x2="{x+w:.1f}" y2="{y+header_h:.1f}" stroke="{bd}" stroke-width="0.65" stroke-opacity="0.35"/>\n    '
        f'</g>\n    '
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx:.1f}" fill="none" stroke="{bd}" stroke-width="{sw}" stroke-opacity="{so}"/>\n    '
        f'<text x="{x+w/2:.1f}" y="{y+header_h*0.70:.1f}" text-anchor="middle" font-family="Times New Roman, serif" '
        f'font-size="{14.8 if highlight else 14.2:.1f}" font-weight="700" fill="{tc}">{title}</text>'
    )


# ---------------------------------------------------------------------------
# v3.0 Comprehensive LLM Research Primitives (Covering All 8 Mainstream LLM Subfields)
# Grounded in real NeurIPS / ICML / ICLR / ACL accepted papers & topconf-paper-figure-gallery.cn
# ---------------------------------------------------------------------------


def causal_attention_mask(
    x: float,
    y: float,
    size: float = 52.0,
    n: int = 6,
    mode: str = "causal",
    label: str = "",
) -> str:
    """Draw a pure-vector LLM attention mask matrix.

    Modes:
      - "causal": lower-triangular autoregressive attention heatmap
      - "sink_window": StreamingLLM attention sink (first column) + local sliding window
      - "tiled": FlashAttention block-tiled causal mask with dashed SRAM tile boundaries
    """
    p = PALETTE
    cw = size / n
    parts = ['<g class="causal-attn-mask">']
    for r in range(n):
        for c in range(n):
            if c > r:
                col = "#F8FAFC"
            elif mode == "sink_window":
                if c == 0:
                    col = p["amber_mid"]  # attention sink column
                elif r - c <= 2:
                    col = p["blue_deep"] if r == c else p["blue_mid"]
                else:
                    col = "#F1F5F9"  # evicted middle
            else:
                dist = r - c
                if dist == 0:
                    col = p["blue_deep"]
                elif dist == 1:
                    col = "#5B8FD9"
                elif dist <= 3:
                    col = p["blue_mid"]
                else:
                    col = p["blue_f"]
            parts.append(
                f'<rect x="{x+c*cw:.2f}" y="{y+r*cw:.2f}" width="{cw:.2f}" height="{cw:.2f}" '
                f'fill="{col}" stroke="#FFFFFF" stroke-width="0.45"/>'
            )
    if mode == "tiled":
        tile = max(2, n // 2)
        for k in range(tile, n, tile):
            pos = k * cw
            parts.append(f'<line x1="{x+pos:.1f}" y1="{y:.1f}" x2="{x+pos:.1f}" y2="{y+size:.1f}" stroke="{p["rose_deep"]}" stroke-width="1.0" stroke-dasharray="2.5,1.8"/>')
            parts.append(f'<line x1="{x:.1f}" y1="{y+pos:.1f}" x2="{x+size:.1f}" y2="{y+pos:.1f}" stroke="{p["rose_deep"]}" stroke-width="1.0" stroke-dasharray="2.5,1.8"/>')
    parts.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{size:.1f}" height="{size:.1f}" fill="none" stroke="{p["ink"]}" stroke-width="0.95"/>')
    if label:
        parts.append(
            f'<text x="{x+size/2:.1f}" y="{y+size+13.5:.1f}" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" '
            f'font-size="10.4" font-weight="700" fill="{p["ink"]}">{label}</text>'
        )
    parts.append("</g>")
    return "\n    ".join(parts)


def rope_freq_spectrum(
    x: float,
    y: float,
    w: float = 88.0,
    h: float = 44.0,
    n_bars: int = 10,
    label: str = "RoPE Freq.",
) -> str:
    """Draw a refined multi-band RoPE / MrRoPE frequency spectrum with faint gridlines & rotary phase dial."""
    p = PALETTE
    ink = p["ink"]
    base_y = y + h
    gap = 2.2
    bw = (w - gap * (n_bars - 1)) / n_bars
    parts = [
        f'<line x1="{x:.1f}" y1="{y+h*0.30:.1f}" x2="{x+w:.1f}" y2="{y+h*0.30:.1f}" stroke="#E2E8F0" stroke-width="0.65" stroke-dasharray="2,2"/>',
        f'<line x1="{x:.1f}" y1="{y+h*0.65:.1f}" x2="{x+w:.1f}" y2="{y+h*0.65:.1f}" stroke="#E2E8F0" stroke-width="0.65" stroke-dasharray="2,2"/>',
        f'<line x1="{x-2:.1f}" y1="{base_y:.1f}" x2="{x+w+2:.1f}" y2="{base_y:.1f}" stroke="#334155" stroke-width="0.85"/>',
    ]
    bar_cols = ["#1D447F", "#2F5FA3", "#4B7EC2", "#5D9BB5", "#6CB4A8", "#8DC9B7", "#C9CFA3", "#E8C37A", "#E5A25C", "#D67A6E"]
    for i in range(n_bars):
        t = i / max(1, n_bars - 1)
        bh = h * (0.16 + 0.78 * ((1.0 - t) ** 1.35))
        col = bar_cols[int(t * (len(bar_cols) - 1))]
        bx = x + i * (bw + gap)
        parts.append(
            f'<rect x="{bx:.1f}" y="{base_y-bh:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="1.4" '
            f'fill="{col}" stroke="#334155" stroke-width="0.45"/>'
        )
    # Refined circular rotary phase dial with axes & curved angle cue
    rcx, rcy = x + w - 13.0, y + 13.0
    parts.append(f'<circle cx="{rcx:.1f}" cy="{rcy:.1f}" r="9.5" fill="#F8FAFC" stroke="#94A3B8" stroke-width="0.75"/>')
    parts.append(f'<line x1="{rcx-7:.1f}" y1="{rcy:.1f}" x2="{rcx+7:.1f}" y2="{rcy:.1f}" stroke="#CBD5E1" stroke-width="0.55"/>')
    parts.append(f'<line x1="{rcx:.1f}" y1="{rcy-7:.1f}" x2="{rcx:.1f}" y2="{rcy+7:.1f}" stroke="#CBD5E1" stroke-width="0.55"/>')
    parts.append(f'<line x1="{rcx:.1f}" y1="{rcy:.1f}" x2="{rcx+6.8:.1f}" y2="{rcy-4.2:.1f}" stroke="{p["rose_deep"]}" stroke-width="1.25" stroke-linecap="round"/>')
    parts.append(f'<path d="M {rcx+4.8:.1f},{rcy-5.2:.1f} A 7.2,7.2 0 0,1 {rcx+7.0:.1f},{rcy+2.0:.1f}" fill="none" stroke="{p["blue_deep"]}" stroke-width="0.95" stroke-linecap="round"/>')
    parts.append(f'<circle cx="{rcx:.1f}" cy="{rcy:.1f}" r="1.4" fill="{p["blue_deep"]}"/>')
    if label:
        parts.append(
            f'<text x="{x+w/2:.1f}" y="{base_y+13.5:.1f}" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" '
            f'font-size="10.4" font-weight="700" fill="{ink}">{label}</text>'
        )
    return "\n    ".join(parts)


def moe_router_bank(
    x: float,
    y: float,
    w: float = 186.0,
    h: float = 92.0,
    n_experts: int = 4,
    active_idx: tuple[int, ...] = (1, 3),
    shared: bool = True,
    label: str = "Top-2 MoE",
    highlight: bool = False,
) -> str:
    """Draw a refined MoE layer: translucent expert pool, smooth Bezier routing curves, gating bypass & softmax router."""
    p = PALETTE
    ink = p["ink"]
    parts = ['<g class="moe-router-bank">']
    rx, ry, rw, rh = x, y + h / 2 - 23.0, 52.0, 46.0
    total_rows = n_experts + (1 if shared else 0)
    ex, ew = x + 78.0, 70.0
    eh = min(15.5, (h - (total_rows - 1) * 4.0) / total_rows)
    step_y = (h - eh) / max(1, total_rows - 1)
    sum_cx, sum_cy = x + w - 11.0, y + h / 2.0

    # Soft translucent zone wash behind Expert Bank (bold Tier-1 halo when highlight=True)
    if highlight:
        parts.append(highlight_frame(ex - 6.0, y - 5.0, ew + 12.0, h + 10.0, accent=p["rose_deep"], fill="#FFF9FA", rx=5.5))
    else:
        parts.append(f'<rect x="{ex-5:.1f}" y="{y-4:.1f}" width="{ew+10:.1f}" height="{h+8:.1f}" rx="5.0" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="0.75"/>')

    # Left Router capsule + inline softmax bars
    parts.append(f'<rect x="{rx:.1f}" y="{ry:.1f}" width="{rw:.1f}" height="{rh:.1f}" rx="4.0" fill="{p["amber_f"]}" stroke="{p["amber_deep"]}" stroke-width="0.9"/>')
    parts.append(f'<text x="{rx+rw/2:.1f}" y="{ry+13.5:.1f}" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="9.8" font-weight="700" fill="{p["amber_deep"]}">Router</text>')
    hist_base = ry + rh - 6.5
    parts.append(f'<line x1="{rx+6:.1f}" y1="{hist_base:.1f}" x2="{rx+rw-6:.1f}" y2="{hist_base:.1f}" stroke="#475569" stroke-width="0.65"/>')
    bw = (rw - 16.0) / n_experts
    for i in range(n_experts):
        act = i in active_idx
        bh = 17.5 if act else 5.2
        col = p["rose_deep"] if act else "#CBD5E1"
        bx = rx + 8.0 + i * bw
        parts.append(f'<rect x="{bx:.1f}" y="{hist_base-bh:.1f}" width="{bw-2.2:.1f}" height="{bh:.1f}" rx="0.9" fill="{col}" stroke="#334155" stroke-width="0.4"/>')

    # Subtle dashed amber gating bypass rail routed cleanly below FFN pool (extra clearance when highlight=True)
    gy = y + h + (10.5 if highlight else 6.5)
    parts.append(
        f'<path d="M {rx+rw/2:.1f},{ry+rh:.1f} L {rx+rw/2:.1f},{gy-5:.1f} Q {rx+rw/2:.1f},{gy:.1f} {rx+rw/2+5:.1f},{gy:.1f} '
        f'L {sum_cx-5:.1f},{gy:.1f} Q {sum_cx:.1f},{gy:.1f} {sum_cx:.1f},{gy-5:.1f} L {sum_cx:.1f},{sum_cy+11:.1f}" '
        f'fill="none" stroke="{p["amber_deep"]}" stroke-width="0.9" stroke-dasharray="2.8,1.8" marker-end="url(#arr-amber)"/>'
    )

    row_i = 0
    if shared:
        ey = y + row_i * step_y
        emid = ey + eh / 2.0
        parts.append(f'<rect x="{ex:.1f}" y="{ey:.1f}" width="{ew:.1f}" height="{eh:.1f}" rx="2.5" fill="{p["teal_f"]}" stroke="{p["teal_deep"]}" stroke-width="0.9"/>')
        parts.append(f'<text x="{ex+ew/2:.1f}" y="{ey+eh*0.72:.1f}" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="9.4" font-weight="700" fill="{p["teal_deep"]}">Shared E₀</text>')
        parts.append(f'<path d="M {rx+rw:.1f},{ry+10:.1f} C {rx+rw+12:.1f},{ry+8:.1f} {ex-14:.1f},{emid:.1f} {ex-2:.1f},{emid:.1f}" fill="none" stroke="{p["teal_deep"]}" stroke-width="0.95" marker-end="url(#arr-sm)"/>')
        parts.append(f'<path d="M {ex+ew:.1f},{emid:.1f} C {ex+ew+14:.1f},{emid:.1f} {sum_cx-18:.1f},{sum_cy-4:.1f} {sum_cx-10:.1f},{sum_cy-4:.1f}" fill="none" stroke="{p["teal_deep"]}" stroke-width="0.95"/>')
        row_i += 1

    for i in range(n_experts):
        ey = y + row_i * step_y
        emid = ey + eh / 2.0
        act = i in active_idx
        fl = p["rose_f"] if act else "#FFFFFF"
        st = p["rose_deep"] if act else "#CBD5E1"
        da = "" if act else ' stroke-dasharray="2.6,1.8"'
        tc = p["rose_deep"] if act else "#94A3B8"
        parts.append(f'<rect x="{ex:.1f}" y="{ey:.1f}" width="{ew:.1f}" height="{eh:.1f}" rx="2.5" fill="{fl}" stroke="{st}" stroke-width="{0.95 if act else 0.7}"{da}/>')
        parts.append(f'<text x="{ex+ew/2:.1f}" y="{ey+eh*0.72:.1f}" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="9.4" font-weight="700" fill="{tc}">FFN E{i+1}</text>')
        if act:
            parts.append(f'<path d="M {rx+rw:.1f},{ry+rh/2:.1f} C {rx+rw+13:.1f},{ry+rh/2:.1f} {ex-13:.1f},{emid:.1f} {ex-2:.1f},{emid:.1f}" fill="none" stroke="#334155" stroke-width="1.0" marker-end="url(#arr-sm)"/>')
            parts.append(f'<path d="M {ex+ew:.1f},{emid:.1f} C {ex+ew+13:.1f},{emid:.1f} {sum_cx-17:.1f},{sum_cy:.1f} {sum_cx-10:.1f},{sum_cy:.1f}" fill="none" stroke="{p["rose_deep"]}" stroke-width="1.0"/>')
        row_i += 1

    parts.append(op_circle(sum_cx, sum_cy, "⊕", r=8.8, fill="#FFFFFF"))
    if label:
        parts.append(
            f'<text x="{x+w/2:.1f}" y="{y+h+(22.0 if highlight else 19.0):.1f}" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" '
            f'font-size="10.4" font-weight="700" fill="{ink}">{label}</text>'
        )
    parts.append("</g>")
    return "\n    ".join(parts)


def ssm_chunk_matrix(
    x: float,
    y: float,
    size: float = 58.0,
    n: int = 6,
    label: str = "SSM / SSD",
) -> str:
    """Draw a structured State-Space Model (Mamba-2/3 SSD) chunked lower-triangular recurrence matrix."""
    p = PALETTE
    cw = size / n
    parts = ['<g class="ssm-chunk-matrix">']
    for r in range(n):
        for c in range(n):
            if c > r:
                col = "#FFFFFF"
            else:
                decay = (r - c) / max(1, n - 1)
                col = p["blue_deep"] if decay < 0.15 else (p["blue_mid"] if decay < 0.55 else p["blue_f"])
            parts.append(
                f'<rect x="{x+c*cw:.2f}" y="{y+r*cw:.2f}" width="{cw:.2f}" height="{cw:.2f}" '
                f'fill="{col}" stroke="#E2E8F0" stroke-width="0.35"/>'
            )
    # Dashed diagonal chunk boxes (2x2 or 3x3) highlighting intra-chunk attention vs inter-chunk recurrence
    chunk = max(2, n // 2)
    for k in range(0, n, chunk):
        parts.append(
            f'<rect x="{x+k*cw+0.6:.1f}" y="{y+k*cw+0.6:.1f}" width="{chunk*cw-1.2:.1f}" height="{chunk*cw-1.2:.1f}" '
            f'fill="none" stroke="{p["amber_deep"]}" stroke-width="1.2" stroke-dasharray="3,1.8"/>'
        )
    # Clean '0' in upper triangle
    parts.append(
        f'<text x="{x+size*0.72:.1f}" y="{y+size*0.33:.1f}" text-anchor="middle" font-family="Times New Roman, serif" '
        f'font-size="14.0" font-weight="700" fill="#94A3B8">0</text>'
    )
    parts.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{size:.1f}" height="{size:.1f}" fill="none" stroke="{p["ink"]}" stroke-width="0.95"/>')
    if label:
        parts.append(
            f'<text x="{x+size/2:.1f}" y="{y+size+13.5:.1f}" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" '
            f'font-size="10.4" font-weight="700" fill="{p["ink"]}">{label}</text>'
        )
    parts.append("</g>")
    return "\n    ".join(parts)


def kv_cache_grid(
    x: float,
    y: float,
    w: float = 132.0,
    h: float = 36.0,
    n_slots: int = 8,
    sink: int = 2,
    window: int = 3,
    mode: str = "streaming",
    label: str = "",
) -> str:
    """Draw a refined LLM KV-Cache memory layout strip with top structural bracket annotations."""
    p = PALETTE
    ink = p["ink"]
    gap = 2.4
    cw = (w - gap * (n_slots - 1)) / n_slots
    row_h = (h - 3.5) / 2.0
    parts = ['<g class="kv-cache-grid">']
    # Top micro-bracket tags for immediate 0.5s semantics
    if mode == "streaming":
        sink_w = sink * cw + (sink - 1) * gap
        win_x = x + (n_slots - window) * (cw + gap)
        win_w = window * cw + (window - 1) * gap
        ev_x = x + sink * (cw + gap)
        ev_w = (n_slots - sink - window) * cw + max(0, n_slots - sink - window - 1) * gap
        parts.append(f'<text x="{x+sink_w/2:.1f}" y="{y-4.5:.1f}" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="8.6" font-weight="700" fill="{p["amber_deep"]}">Sink</text>')
        if ev_w > 12:
            parts.append(f'<text x="{ev_x+ev_w/2:.1f}" y="{y-4.5:.1f}" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="8.4" font-weight="600" fill="#94A3B8">Evicted</text>')
        parts.append(f'<text x="{win_x+win_w/2:.1f}" y="{y-4.5:.1f}" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="8.6" font-weight="700" fill="{p["blue_deep"]}">Window</text>')
    elif mode == "paged":
        act_w = (n_slots - 1) * cw + (n_slots - 2) * gap
        free_x = x + (n_slots - 1) * (cw + gap)
        parts.append(f'<text x="{x+act_w/2:.1f}" y="{y-4.5:.1f}" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="8.6" font-weight="700" fill="{p["blue_deep"]}">Physical Pages</text>')
        parts.append(f'<text x="{free_x+cw/2:.1f}" y="{y-4.5:.1f}" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="8.2" font-weight="600" fill="#94A3B8">Free</text>')

    for row_idx, r_lbl in enumerate(("K", "V")):
        ry = y + row_idx * (row_h + 3.5)
        parts.append(
            f'<text x="{x-5.5:.1f}" y="{ry+row_h*0.74:.1f}" text-anchor="end" font-family="Times New Roman, serif" '
            f'font-size="10.6" font-style="italic" font-weight="700" fill="#334155">{r_lbl}</text>'
        )
        for i in range(n_slots):
            bx = x + i * (cw + gap)
            da = ""
            if mode == "streaming":
                if i < sink:
                    fl, st = p["amber_mid"], p["amber_deep"]
                elif i >= n_slots - window:
                    fl, st = (p["blue_mid"] if row_idx == 0 else p["teal_mid"]), "#334155"
                else:
                    fl, st, da = "#F8FAFC", "#CBD5E1", ' stroke-dasharray="2.2,1.6"'
            elif mode == "paged":
                page_cols = [p["blue_f"], p["teal_f"], p["rose_f"], p["amber_f"], p["blue_mid"], p["loss_f"], p["teal_mid"], "#FFFFFF"]
                fl = page_cols[i % len(page_cols)]
                st = "#CBD5E1" if i == n_slots - 1 else "#475569"
                da = ' stroke-dasharray="2.2,1.6"' if i == n_slots - 1 else ""
            else:
                if i < 2:
                    fl, st = p["blue_deep"], "#1E293B"
                elif i < 5:
                    fl, st = p["blue_mid"], p["blue_deep"]
                else:
                    fl, st = p["amber_f"], p["amber_deep"]
            parts.append(
                f'<rect x="{bx:.1f}" y="{ry:.1f}" width="{cw:.1f}" height="{row_h:.1f}" rx="2.0" '
                f'fill="{fl}" stroke="{st}" stroke-width="0.68"{da}/>'
            )
    if label:
        parts.append(
            f'<text x="{x+w/2:.1f}" y="{y+h+14.0:.1f}" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" '
            f'font-size="10.4" font-weight="700" fill="{ink}">{label}</text>'
        )
    parts.append("</g>")
    return "\n    ".join(parts)


def speculative_verify_strip(
    x: float,
    y: float,
    tokens: tuple[str, ...] = ("y₁", "y₂", "y₃", "y₄"),
    accepted: int = 3,
    bonus: bool = True,
    cell_w: float = 26.0,
    cell_h: float = 22.0,
) -> str:
    """Draw a Speculative Decoding parallel target-verification strip (draft tokens + ✓/✗ + bonus token)."""
    p = PALETTE
    ink = p["ink"]
    gap = 5.0
    parts = ['<g class="spec-verify-strip">']
    for i, tok in enumerate(tokens):
        bx = x + i * (cell_w + gap)
        ok = i < accepted
        fl = p["teal_f"] if ok else p["rose_f"]
        st = p["teal_deep"] if ok else p["rose_deep"]
        da = "" if ok else ' stroke-dasharray="2.6,1.6"'
        parts.append(f'<rect x="{bx:.1f}" y="{y:.1f}" width="{cell_w:.1f}" height="{cell_h:.1f}" rx="2.0" fill="{fl}" stroke="{st}" stroke-width="0.95"{da}/>')
        parts.append(
            f'<text x="{bx+cell_w/2:.1f}" y="{y+cell_h*0.68:.1f}" text-anchor="middle" font-family="Times New Roman, serif" '
            f'font-size="12.2" font-style="italic" font-weight="700" fill="{ink}">{tok}</text>'
        )
        badge_y = y + cell_h + 10.5
        parts.append(icon_check(bx + cell_w / 2, badge_y, r=4.8) if ok else icon_cross(bx + cell_w / 2, badge_y, r=4.8))
    if bonus:
        bx = x + len(tokens) * (cell_w + gap) + 4.0
        parts.append(f'<rect x="{bx:.1f}" y="{y:.1f}" width="{cell_w+4:.1f}" height="{cell_h:.1f}" rx="2.0" fill="{p["blue_f"]}" stroke="{p["blue_deep"]}" stroke-width="1.05"/>')
        parts.append(
            f'<text x="{bx+(cell_w+4)/2:.1f}" y="{y+cell_h*0.68:.1f}" text-anchor="middle" font-family="Times New Roman, serif" '
            f'font-size="12.0" font-style="italic" font-weight="700" fill="{p["blue_deep"]}">y*</text>'
        )
        parts.append(
            f'<text x="{bx+(cell_w+4)/2:.1f}" y="{y+cell_h+13.5:.1f}" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" '
            f'font-size="9.2" font-weight="700" fill="{p["blue_deep"]}">Bonus</text>'
        )
    parts.append("</g>")
    return "\n    ".join(parts)


def sparsity_24_grid(
    x: float,
    y: float,
    w: float = 112.0,
    h: float = 42.0,
    rows: int = 3,
    label: str = "2:4 Structured Sparsity",
) -> str:
    """Draw a hardware-friendly 2:4 semi-structured pruning weight matrix (2 active + 2 pruned per 4 weights + 2-bit index)."""
    p = PALETTE
    ink = p["ink"]
    # Left 4-col weight group + right 2-col packed active weights
    gw = w * 0.56
    cw = gw / 4.0
    rh = h / rows
    patterns = [(1, 0, 1, 0), (0, 1, 0, 1), (1, 1, 0, 0)]
    parts = ['<g class="sparsity-24">']
    for r in range(rows):
        pat = patterns[r % len(patterns)]
        for c, act in enumerate(pat):
            bx, by = x + c * cw, y + r * rh
            fl = p["blue_mid"] if act else "#F8FAFC"
            parts.append(f'<rect x="{bx:.1f}" y="{by:.1f}" width="{cw:.1f}" height="{rh:.1f}" fill="{fl}" stroke="{ink}" stroke-width="0.65"/>')
            if not act:
                parts.append(
                    f'<text x="{bx+cw/2:.1f}" y="{by+rh*0.74:.1f}" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" '
                    f'font-size="9.2" font-weight="600" fill="#94A3B8">0</text>'
                )
    # Arrow -> Packed 2-col compressed + 2-bit idx strip
    ax1, ax2 = x + gw + 3.0, x + gw + 17.0
    parts.append(f'<path d="M {ax1:.1f},{y+h/2:.1f} L {ax2:.1f},{y+h/2:.1f}" fill="none" stroke="{ink}" stroke-width="1.15" marker-end="url(#arr-sm)"/>')
    px0 = ax2 + 4.0
    pcw = (w - (px0 - x) - 10.0) / 2.0
    for r in range(rows):
        for c in range(2):
            parts.append(f'<rect x="{px0+c*pcw:.1f}" y="{y+r*rh:.1f}" width="{pcw:.1f}" height="{rh:.1f}" fill="{p["teal_mid"]}" stroke="{ink}" stroke-width="0.65"/>')
    # Tiny amber 2-bit metadata column
    mx = px0 + 2 * pcw + 3.0
    parts.append(f'<rect x="{mx:.1f}" y="{y:.1f}" width="7.0" height="{h:.1f}" rx="1.0" fill="{p["amber_f"]}" stroke="{p["amber_deep"]}" stroke-width="0.7"/>')
    if label:
        parts.append(
            f'<text x="{x+w/2:.1f}" y="{y+h+13.5:.1f}" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" '
            f'font-size="10.2" font-weight="700" fill="{ink}">{label}</text>'
        )
    parts.append("</g>")
    return "\n    ".join(parts)


def memory_hierarchy_bar(
    x: float,
    y: float,
    w: float = 122.0,
    h: float = 64.0,
    top_label: str = "On-Chip SRAM",
    bot_label: str = "GPU HBM",
) -> str:
    """Draw a FlashAttention / LLM-Systems SRAM-vs-HBM memory hierarchy wall with tiled I/O arrows."""
    p = PALETTE
    ink = p["ink"]
    top_h = 22.0
    bot_h = 24.0
    bot_y = y + h - bot_h
    mid_y = y + top_h + (bot_y - (y + top_h)) / 2.0
    parts = [
        f'<rect x="{x+14:.1f}" y="{y:.1f}" width="{w-28:.1f}" height="{top_h:.1f}" rx="2.5" fill="{p["teal_f"]}" stroke="{p["teal_deep"]}" stroke-width="1.0"/>',
        f'<text x="{x+w/2:.1f}" y="{y+14.5:.1f}" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.0" font-weight="700" fill="{p["teal_deep"]}">{top_label}</text>',
        f'<line x1="{x:.1f}" y1="{mid_y:.1f}" x2="{x+w:.1f}" y2="{mid_y:.1f}" stroke="{p["gray_line"]}" stroke-width="0.95" stroke-dasharray="3.5,2"/>',
        f'<rect x="{x:.1f}" y="{bot_y:.1f}" width="{w:.1f}" height="{bot_h:.1f}" rx="2.5" fill="{p["blue_f"]}" stroke="{p["blue_deep"]}" stroke-width="1.0"/>',
        f'<text x="{x+w/2:.1f}" y="{bot_y+15.5:.1f}" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="10.2" font-weight="700" fill="{p["blue_deep"]}">{bot_label}</text>',
        f'<path d="M {x+w*0.36:.1f},{bot_y:.1f} L {x+w*0.36:.1f},{y+top_h+2:.1f}" fill="none" stroke="{p["blue_deep"]}" stroke-width="1.15" marker-end="url(#arr-sm)"/>',
        f'<path d="M {x+w*0.64:.1f},{y+top_h:.1f} L {x+w*0.64:.1f},{bot_y-2:.1f}" fill="none" stroke="{p["rose_deep"]}" stroke-width="1.15" marker-end="url(#arr-sm)"/>',
    ]
    return "\n    ".join(parts)


def grpo_group_rollout(
    x: float,
    y: float,
    w: float = 166.0,
    h: float = 84.0,
    rewards: tuple[float, ...] | None = None,
    label: str = "GRPO Group Advantage",
) -> str:
    """Draw a refined GRPO / RLVR group-sampling rollout with smooth S-curve forks & inline reward meter fills."""
    p = PALETTE
    ink = p["ink"]
    if rewards is not None:
        _range(rewards)
    n = len(rewards) if rewards is not None else 4
    normalized = rewards is not None and all(0 <= score <= 1 for score in rewards)
    src_mode = "schematic" if rewards is None else "measured"
    parts = [f'<g class="grpo-group" data-source="{src_mode}">']
    if rewards is None:
        parts.append("<title>Schematic</title>")
    py = y + h / 2.0
    parts.append(f'<rect x="{x:.1f}" y="{py-15:.1f}" width="32.0" height="30.0" rx="3.5" fill="{p["blue_f"]}" stroke="{p["blue_deep"]}" stroke-width="0.9"/>')
    parts.append(f'<text x="{x+16:.1f}" y="{py+4.2:.1f}" text-anchor="middle" font-family="Times New Roman, serif" font-size="13.2" font-style="italic" font-weight="700" fill="{p["blue_deep"]}">π<tspan dy="2" font-size="9.0">θ</tspan></text>')

    ox, ow = x + 50.0, 48.0
    rh = min(15.0, (h - (n - 1) * 4.5) / n)
    step = (h - rh) / max(1, n - 1)
    gx, gw = x + w - 52.0, 52.0
    parts.append(f'<rect x="{gx:.1f}" y="{py-23:.1f}" width="{gw:.1f}" height="46.0" rx="4.0" fill="{p["loss_f"]}" stroke="{p["loss_deep"]}" stroke-width="0.9"/>')
    parts.append(f'<text x="{gx+gw/2:.1f}" y="{py-4.0:.1f}" text-anchor="middle" font-family="Times New Roman, serif" font-size="12.4" font-style="italic" font-weight="700" fill="{p["loss_deep"]}">A<tspan dy="1.8" font-size="8.6">i</tspan></text>')
    parts.append(f'<line x1="{gx+8:.1f}" y1="{py+2.5:.1f}" x2="{gx+gw-8:.1f}" y2="{py+2.5:.1f}" stroke="{p["loss_deep"]}" stroke-width="0.55" stroke-opacity="0.4"/>')
    parts.append(f'<text x="{gx+gw/2:.1f}" y="{py+15.0:.1f}" text-anchor="middle" font-family="Times New Roman, serif" font-size="9.8" fill="{ink}">(rᵢ−μ)/σ</text>')

    mean_r = (sum(rewards) / len(rewards)) if rewards else 0.5
    for i in range(n):
        ry = y + i * step
        rmid = ry + rh / 2.0
        if normalized:
            good = rewards[i] >= mean_r
            fl = "#F2FBF8" if good else "#FFF5F7"
            meter = p["teal_mid"] if good else p["rose_mid"]
            st = p["teal_deep"] if good else p["rose_deep"]
        else:
            fl, st, meter = p["blue_f"], p["blue_deep"], p["blue_mid"]
        caption = f"o{i+1}" if rewards is None else f"o{i+1}: {rewards[i]:g}"
        # Smooth S-curve cubic Bezier fan-out & converge
        parts.append(f'<path d="M {x+32:.1f},{py:.1f} C {x+42:.1f},{py:.1f} {ox-10:.1f},{rmid:.1f} {ox-2:.1f},{rmid:.1f}" fill="none" stroke="#475569" stroke-width="0.9" marker-end="url(#arr-sm)"/>')
        parts.append(f'<rect x="{ox:.1f}" y="{ry:.1f}" width="{ow:.1f}" height="{rh:.1f}" rx="2.5" fill="{fl}" stroke="{st}" stroke-width="0.8"/>')
        # Inline proportional reward fill bar inside pill
        if normalized:
            mw = max(3.0, (ow - 1.6) * rewards[i])
            parts.append(f'<rect x="{ox+0.8:.1f}" y="{ry+0.8:.1f}" width="{mw:.1f}" height="{rh-1.6:.1f}" rx="1.8" fill="{meter}" fill-opacity="0.45"/>')
        parts.append(
            f'<text x="{ox+ow/2:.1f}" y="{ry+rh*0.74:.1f}" text-anchor="middle" font-family="Times New Roman, serif" '
            f'font-size="9.8" font-weight="700" fill="{st}">{caption}</text>'
        )
        parts.append(f'<path d="M {ox+ow:.1f},{rmid:.1f} C {ox+ow+9:.1f},{rmid:.1f} {gx-9:.1f},{py:.1f} {gx-2:.1f},{py:.1f}" fill="none" stroke="{st}" stroke-width="0.9"/>')

    if label:
        parts.append(
            f'<text x="{x+w/2:.1f}" y="{y+h+14.0:.1f}" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" '
            f'font-size="10.4" font-weight="700" fill="{ink}">{label}</text>'
        )
    parts.append("</g>")
    return "\n    ".join(parts)


def mcts_search_tree(
    x: float,
    y: float,
    w: float = 114.0,
    h: float = 70.0,
    highlight_path: bool = True,
    label: str = "MCTS / ToT Search",
) -> str:
    """Draw a refined MCTS / Tree-of-Thoughts search tree with smooth Bezier branches, halo ring & leaf cues."""
    p = PALETTE
    ink = p["ink"]
    n0 = (x + w * 0.50, y + 9.0)
    n1 = (x + w * 0.24, y + h * 0.48)
    n2 = (x + w * 0.74, y + h * 0.48)
    n3 = (x + w * 0.11, y + h - 8.0)
    n4 = (x + w * 0.37, y + h - 8.0)
    n5 = (x + w * 0.62, y + h - 8.0)
    n6 = (x + w * 0.89, y + h - 8.0)
    edges = [(n0, n1, True), (n0, n2, False), (n1, n3, False), (n1, n4, True), (n2, n5, False), (n2, n6, False)]
    parts = ['<g class="mcts-tree">']
    for (x1, y1), (x2, y2), best in edges:
        st = p["blue_deep"] if (highlight_path and best) else "#CBD5E1"
        sw = 1.9 if (highlight_path and best) else 1.0
        cy_m = (y1 + y2) / 2.0
        parts.append(f'<path d="M {x1:.1f},{y1:.1f} C {x1:.1f},{cy_m:.1f} {x2:.1f},{cy_m:.1f} {x2:.1f},{y2:.1f}" fill="none" stroke="{st}" stroke-width="{sw}"/>')
    if highlight_path:
        parts.append(
            f'<path d="M {n4[0]+9:.1f},{n4[1]-5:.1f} Q {n1[0]+26:.1f},{n1[1]+1:.1f} {n0[0]+9:.1f},{n0[1]+4:.1f}" '
            f'fill="none" stroke="{p["rose_deep"]}" stroke-width="1.15" stroke-dasharray="3,1.8" marker-end="url(#arr-rose)"/>'
        )
    # Soft outer selection halo around expanded amber node n1 & winning teal leaf n4
    parts.append(f'<circle cx="{n1[0]:.1f}" cy="{n1[1]:.1f}" r="9.2" fill="{p["amber_f"]}" fill-opacity="0.75"/>')
    parts.append(f'<circle cx="{n4[0]:.1f}" cy="{n4[1]:.1f}" r="9.2" fill="{p["teal_f"]}" fill-opacity="0.75"/>')
    nodes = [
        (n0, "#FFFFFF", "#334155", 1.15, ""),
        (n1, p["amber_mid"], p["amber_deep"], 1.45, ""),
        (n2, p["rose_f"], p["rose_deep"], 0.85, ""),
        (n3, p["rose_f"], p["rose_deep"], 0.85, "×"),
        (n4, p["teal_mid"], p["teal_deep"], 1.4, "+"),
        (n5, "#F8FAFC", "#94A3B8", 0.8, ""),
        (n6, p["rose_f"], p["rose_deep"], 0.85, "×"),
    ]
    for (nx, ny), fl, st, sw, sym in nodes:
        parts.append(f'<circle cx="{nx:.1f}" cy="{ny:.1f}" r="6.2" fill="{fl}" stroke="{st}" stroke-width="{sw}"/>')
        if sym:
            parts.append(f'<text x="{nx:.1f}" y="{ny+3.1:.1f}" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="8.6" font-weight="700" fill="{st}">{sym}</text>')
    if label:
        parts.append(
            f'<text x="{x+w/2:.1f}" y="{y+h+14.0:.1f}" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" '
            f'font-size="10.4" font-weight="700" fill="{ink}">{label}</text>'
        )
    parts.append("</g>")
    return "\n    ".join(parts)


def dual_pdf_fusion(
    x: float,
    y: float,
    w: float = 112.0,
    h: float = 48.0,
    label: str = "Distribution Fusion",
) -> str:
    """Draw two overlapping probability density curves (e.g., RAG vs. LLM logits or Benign vs. Shifted Gaussian)."""
    p = PALETTE
    ink = p["ink"]
    base_y = y + h
    pts1, pts2 = [], []
    steps = 30
    for i in range(steps + 1):
        t = i / steps
        px = x + t * w
        v1 = math.exp(-0.5 * ((t - 0.36) / 0.16) ** 2)
        v2 = math.exp(-0.5 * ((t - 0.64) / 0.17) ** 2)
        pts1.append((px, base_y - h * 0.84 * v1))
        pts2.append((px, base_y - h * 0.78 * v2))
    d1 = " ".join(f"{'M' if i == 0 else 'L'} {px:.1f},{py:.1f}" for i, (px, py) in enumerate(pts1))
    d2 = " ".join(f"{'M' if i == 0 else 'L'} {px:.1f},{py:.1f}" for i, (px, py) in enumerate(pts2))
    a1 = f"{d1} L {x+w:.1f},{base_y:.1f} L {x:.1f},{base_y:.1f} Z"
    a2 = f"{d2} L {x+w:.1f},{base_y:.1f} L {x:.1f},{base_y:.1f} Z"
    cid = f"clip-pdf-{int(x)}-{int(y)}"
    parts = [
        f'<defs><clipPath id="{cid}"><path d="{a1}"/></clipPath></defs>',
        f'<path d="{a1}" fill="{p["blue_f"]}" fill-opacity="0.72"/>',
        f'<path d="{a2}" fill="{p["amber_f"]}" fill-opacity="0.72"/>',
        f'<path d="{a2}" fill="url(#hatch-teal)" clip-path="url(#{cid})" fill-opacity="0.85"/>',
        f'<path d="{d1}" fill="none" stroke="{p["blue_deep"]}" stroke-width="1.35"/>',
        f'<path d="{d2}" fill="none" stroke="{p["amber_deep"]}" stroke-width="1.35" stroke-dasharray="3.2,1.8"/>',
        f'<line x1="{x-2:.1f}" y1="{base_y:.1f}" x2="{x+w+2:.1f}" y2="{base_y:.1f}" stroke="{ink}" stroke-width="0.95"/>',
    ]
    if label:
        parts.append(
            f'<text x="{x+w/2:.1f}" y="{base_y+13.5:.1f}" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" '
            f'font-size="10.4" font-weight="700" fill="{ink}">{label}</text>'
        )
    return "\n    ".join(parts)


def preference_pair_fork(
    x: float,
    y: float,
    w: float = 136.0,
    h: float = 56.0,
    win_label: str = 'y<tspan dy="1.8" font-size="7.8">w</tspan><tspan dy="-1.8"> (Chosen)</tspan>',
    lose_label: str = 'y<tspan dy="1.8" font-size="7.8">l</tspan><tspan dy="-1.8"> (Rejected)</tspan>',
) -> str:
    """Draw a DPO / RLHF symmetric preference-pair fork (prompt -> winning ✓ vs. losing ✗ response)."""
    p = PALETTE
    ink = p["ink"]
    mid_y = y + h / 2.0
    bx, bw, bh = x + 34.0, w - 34.0, 22.0
    parts = [
        f'<circle cx="{x+8:.1f}" cy="{mid_y:.1f}" r="8.0" fill="{p["slate_f"]}" stroke="{ink}" stroke-width="0.95"/>',
        f'<text x="{x+8:.1f}" y="{mid_y+3.8:.1f}" text-anchor="middle" font-family="Times New Roman, serif" font-size="11.8" font-style="italic" font-weight="700" fill="{ink}">x</text>',
        f'<path d="M {x+16:.1f},{mid_y:.1f} L {x+24:.1f},{mid_y:.1f} L {x+24:.1f},{y+bh/2:.1f} L {bx-2:.1f},{y+bh/2:.1f}" fill="none" stroke="{p["teal_deep"]}" stroke-width="1.15" marker-end="url(#arr-sm)"/>',
        f'<path d="M {x+24:.1f},{mid_y:.1f} L {x+24:.1f},{y+h-bh/2:.1f} L {bx-2:.1f},{y+h-bh/2:.1f}" fill="none" stroke="{p["rose_deep"]}" stroke-width="1.15" marker-end="url(#arr-sm)"/>',
        f'<rect x="{bx:.1f}" y="{y:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="2.5" fill="{p["teal_f"]}" stroke="{p["teal_deep"]}" stroke-width="0.95"/>',
        icon_check(bx + 11.0, y + bh / 2.0, r=5.2),
        f'<text x="{bx+22:.1f}" y="{y+bh*0.68:.1f}" font-family="Helvetica, Arial, sans-serif" font-size="10.2" font-weight="700" fill="{p["teal_deep"]}">{win_label}</text>',
        f'<rect x="{bx:.1f}" y="{y+h-bh:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="2.5" fill="{p["rose_f"]}" stroke="{p["rose_deep"]}" stroke-width="0.95"/>',
        icon_cross(bx + 11.0, y + h - bh / 2.0, r=5.2),
        f'<text x="{bx+22:.1f}" y="{y+h-bh*0.32:.1f}" font-family="Helvetica, Arial, sans-serif" font-size="10.2" font-weight="700" fill="{p["rose_deep"]}">{lose_label}</text>',
    ]
    return "\n    ".join(parts)


def vector_db_cylinder(
    x: float,
    y: float,
    w: float = 48.0,
    h: float = 54.0,
    fill: str | None = None,
    stroke: str | None = None,
    label: str = "Vector DB",
) -> str:
    """Draw an Illustrator-grade 3D database cylinder with cylindrical specular gradient & vector-index seams."""
    p = PALETTE
    st = stroke or p["blue_deep"]
    rx, ry = w / 2.0, min(7.8, h * 0.15)
    cx = x + rx
    top_cy = y + ry
    bot_cy = y + h - ry
    gid = f"vdb-{int(x)}-{int(y)}"
    body_fl = fill or f"url(#{gid})"
    parts = [
        f'<defs><linearGradient id="{gid}" x1="0%" y1="0%" x2="100%" y2="0%">'
        f'<stop offset="0%" stop-color="#C8DDF5"/><stop offset="30%" stop-color="#F2F7FE"/>'
        f'<stop offset="72%" stop-color="#D4E5F8"/><stop offset="100%" stop-color="#A6C7EC"/>'
        f'</linearGradient></defs>',
        f'<path d="M {x:.1f},{top_cy:.1f} L {x:.1f},{bot_cy:.1f} A {rx:.1f},{ry:.1f} 0 0,0 {x+w:.1f},{bot_cy:.1f} L {x+w:.1f},{top_cy:.1f} Z" fill="{body_fl}" stroke="{st}" stroke-width="0.95"/>',
        f'<ellipse cx="{cx:.1f}" cy="{top_cy:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="#F4F9FF" stroke="{st}" stroke-width="0.95"/>',
        f'<ellipse cx="{cx:.1f}" cy="{top_cy:.1f}" rx="{rx*0.65:.1f}" ry="{ry*0.55:.1f}" fill="none" stroke="{st}" stroke-width="0.45" stroke-opacity="0.35"/>',
    ]
    for frac in (0.38, 0.70):
        sy = top_cy + (bot_cy - top_cy) * frac
        parts.append(f'<path d="M {x:.1f},{sy:.1f} A {rx:.1f},{ry:.1f} 0 0,0 {x+w:.1f},{sy:.1f}" fill="none" stroke="{st}" stroke-width="0.7" stroke-opacity="0.5"/>')
        # Subtle vector-embedding status dots on right-front curve
        parts.append(f'<circle cx="{cx+w*0.24:.1f}" cy="{sy-ry*0.42:.1f}" r="1.4" fill="{p["teal_deep"]}"/>')
        parts.append(f'<circle cx="{cx+w*0.12:.1f}" cy="{sy-ry*0.30:.1f}" r="1.2" fill="{st}" fill-opacity="0.55"/>')
    if label:
        parts.append(
            f'<text x="{cx:.1f}" y="{y+h+14.0:.1f}" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" '
            f'font-size="10.4" font-weight="700" fill="{p["ink"]}">{label}</text>'
        )
    return "\n    ".join(parts)


def doc_stack_icon(
    x: float,
    y: float,
    w: float = 34.0,
    h: float = 40.0,
    n: int = 3,
    fill: str = "#FFFFFF",
    stroke: str | None = None,
    label: str = "Chunks",
) -> str:
    """Draw a refined stacked document icon with folded dog-ear corner & editorial heading bar."""
    p = PALETTE
    st = stroke or "#334155"
    fold = 8.0
    parts = []
    # Back stacked sheets
    for k in range(n - 1, 0, -1):
        ox, oy = k * 3.8, -k * 3.0
        bf = "#F1F5F9" if k == n - 1 else "#F8FAFC"
        parts.append(f'<rect x="{x+ox:.1f}" y="{y+oy:.1f}" width="{w:.1f}" height="{h:.1f}" rx="2.0" fill="{bf}" stroke="{st}" stroke-width="0.8" stroke-opacity="0.75"/>')
    # Front sheet with crisp folded top-right dog-ear
    parts.append(
        f'<path d="M {x+2:.1f},{y:.1f} L {x+w-fold:.1f},{y:.1f} L {x+w:.1f},{y+fold:.1f} '
        f'L {x+w:.1f},{y+h-2:.1f} Q {x+w:.1f},{y+h:.1f} {x+w-2:.1f},{y+h:.1f} '
        f'L {x+2:.1f},{y+h:.1f} Q {x:.1f},{y+h:.1f} {x:.1f},{y+h-2:.1f} '
        f'L {x:.1f},{y+2:.1f} Q {x:.1f},{y:.1f} {x+2:.1f},{y:.1f} Z" fill="{fill}" stroke="{st}" stroke-width="0.9"/>'
    )
    parts.append(f'<polygon points="{x+w-fold:.1f},{y:.1f} {x+w-fold:.1f},{y+fold:.1f} {x+w:.1f},{y+fold:.1f}" fill="{p["blue_f"]}" stroke="{st}" stroke-width="0.75" stroke-linejoin="round"/>')
    # Accent title line + clean body rows
    parts.append(f'<line x1="{x+5.5:.1f}" y1="{y+11.5:.1f}" x2="{x+w-fold-2.5:.1f}" y2="{y+11.5:.1f}" stroke="{p["blue_deep"]}" stroke-width="1.65" stroke-linecap="round"/>')
    for i, frac in enumerate((0.46, 0.62, 0.78)):
        lw = w - (11.0 if i < 2 else 17.0)
        parts.append(f'<line x1="{x+5.5:.1f}" y1="{y+h*frac:.1f}" x2="{x+5.5+lw:.1f}" y2="{y+h*frac:.1f}" stroke="#94A3B8" stroke-width="1.15" stroke-linecap="round"/>')
    if label:
        parts.append(
            f'<text x="{x+w/2+3:.1f}" y="{y+h+14.0:.1f}" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" '
            f'font-size="10.4" font-weight="700" fill="{p["ink"]}">{label}</text>'
        )
    return "\n    ".join(parts)


def knowledge_graph_mini(
    x: float,
    y: float,
    w: float = 98.0,
    h: float = 58.0,
    label: str = "KG Subgraph",
) -> str:
    """Draw a refined GraphRAG community-clustered Knowledge Graph with translucent community halos & multi-hop query path."""
    p = PALETTE
    ink = p["ink"]
    pts = [
        (x + w * 0.18, y + h * 0.30, p["blue_mid"], p["blue_deep"], True),
        (x + w * 0.52, y + h * 0.18, p["amber_mid"], p["amber_deep"], False),
        (x + w * 0.84, y + h * 0.36, p["teal_mid"], p["teal_deep"], True),
        (x + w * 0.26, y + h * 0.78, p["rose_mid"], p["rose_deep"], False),
        (x + w * 0.68, y + h * 0.76, p["loss_f"], p["loss_deep"], False),
    ]
    edges = [(0, 1, True), (1, 2, True), (0, 3, False), (1, 4, False), (3, 4, False), (4, 2, True)]
    parts = ['<g class="kg-mini">']
    # Translucent GraphRAG community halos
    parts.append(f'<ellipse cx="{x+w*0.24:.1f}" cy="{y+h*0.54:.1f}" rx="{w*0.25:.1f}" ry="{h*0.42:.1f}" fill="{p["blue_f"]}" fill-opacity="0.38" stroke="{p["blue_mid"]}" stroke-width="0.7" stroke-dasharray="2.5,1.8"/>')
    parts.append(f'<ellipse cx="{x+w*0.74:.1f}" cy="{y+h*0.54:.1f}" rx="{w*0.26:.1f}" ry="{h*0.42:.1f}" fill="{p["teal_f"]}" fill-opacity="0.38" stroke="{p["teal_mid"]}" stroke-width="0.7" stroke-dasharray="2.5,1.8"/>')
    for a, b, hi in edges:
        x1, y1 = pts[a][0], pts[a][1]
        x2, y2 = pts[b][0], pts[b][1]
        dx, dy = x2 - x1, y2 - y1
        dist = max(1e-6, math.hypot(dx, dy))
        ex, ey = (x2 - dx / dist * 8.2, y2 - dy / dist * 8.2) if hi else (x2, y2)
        mk = ' marker-end="url(#arr-navy)"' if hi else ""
        parts.append(
            f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{ex:.1f}" y2="{ey:.1f}" '
            f'stroke="{p["blue_deep"] if hi else "#94A3B8"}" stroke-width="{1.35 if hi else 0.85}"{mk}/>'
        )
    for nx, ny, fl, st, anchor in pts:
        if anchor:
            parts.append(f'<circle cx="{nx:.1f}" cy="{ny:.1f}" r="9.4" fill="#FFFFFF" stroke="{st}" stroke-width="0.65" stroke-opacity="0.5"/>')
        parts.append(f'<circle cx="{nx:.1f}" cy="{ny:.1f}" r="6.4" fill="{fl}" stroke="{st}" stroke-width="1.05"/>')
        parts.append(f'<circle cx="{nx-1.8:.1f}" cy="{ny-1.8:.1f}" r="1.4" fill="#FFFFFF" fill-opacity="0.65"/>')
    if label:
        parts.append(
            f'<text x="{x+w/2:.1f}" y="{y+h+14.0:.1f}" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" '
            f'font-size="10.4" font-weight="700" fill="{ink}">{label}</text>'
        )
    parts.append("</g>")
    return "\n    ".join(parts)


def tool_pill(
    x: float,
    y: float,
    w: float = 92.0,
    h: float = 24.0,
    kind: str = "tool",
    label: str = "",
    status: str | None = None,
    *, font_size: float = 10.5, rx: float = 4.,
) -> str:
    """Status belongs to this call only. Leave unset for capability lists."""
    if kind not in ("code", "db", "search", "calculator", "tool"):
        raise ValueError(f"Unsupported tool {kind!r}. Use kind='tool' with an explicit label.")
    if status not in (None, "ok", "fail"):
        raise ValueError("Expected ok, fail or None for execution status")
    label = escape(label or kind.capitalize())
    p = PALETTE
    ink = p["ink"]
    cy = y + h / 2.0
    ix = x + 13.0
    fl = p["teal_f"] if status == "ok" else (p["rose_f"] if status == "fail" else p["slate_f"])
    st = p["teal_deep"] if status == "ok" else (p["rose_deep"] if status == "fail" else p["blue_deep"])
    parts = [f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx:g}" fill="{fl}" stroke="{st}" stroke-width="0.95"/>']
    if kind == "code":
        parts.append(
            f'<text x="{ix:.1f}" y="{cy+3.4:.1f}" text-anchor="middle" font-family="Courier New, monospace" '
            f'font-size="9.2" font-weight="700" fill="{st}">&lt;/&gt;</text>'
        )
    elif kind == "db":
        parts.append(f'<ellipse cx="{ix:.1f}" cy="{cy-3.5:.1f}" rx="4.5" ry="2.0" fill="#FFFFFF" stroke="{st}" stroke-width="0.9"/>')
        parts.append(f'<path d="M {ix-4.5:.1f},{cy-3.5:.1f} L {ix-4.5:.1f},{cy+3.5:.1f} A 4.5,2.0 0 0,0 {ix+4.5:.1f},{cy+3.5:.1f} L {ix+4.5:.1f},{cy-3.5:.1f}" fill="none" stroke="{st}" stroke-width="0.9"/>')
    elif kind == "calculator":
        parts.append(
            f'<g transform="translate({ix} {cy})" stroke="{st}" fill="none">'
            '<rect x="-5" y="-7" width="10" height="14" rx="1"/>'
            '<path d="M-3 -4H3 M-3 0H-1 M1 0H3 M-3 3H-1 M1 3H3" stroke-width="1.6"/></g>')
    elif kind == "tool":
        parts.append(f'<path d="M{ix-4} {cy-5}h-2v10h2m8 0h2v-10h-2M{ix-2} {cy}h4" '
                     f'fill="none" stroke="{st}" stroke-width="1.4"/>')
    elif kind == "search":
        parts.append(f'<circle cx="{ix-1.2:.1f}" cy="{cy-1.2:.1f}" r="4.0" fill="#FFFFFF" stroke="{st}" stroke-width="1.1"/>')
        parts.append(f'<line x1="{ix+1.8:.1f}" y1="{cy+1.8:.1f}" x2="{ix+5.0:.1f}" y2="{cy+5.0:.1f}" stroke="{st}" stroke-width="1.35" stroke-linecap="round"/>')
    parts.append(
        f'<text x="{x+26:.1f}" y="{cy+font_size*.36:.1f}" font-family="Helvetica, Arial, sans-serif" '
        f'font-size="{font_size:g}" font-weight="700" fill="{ink}">{label}</text>'
    )
    if status == "ok":
        parts.append(icon_check(x + w - 11.0, cy, r=5.0))
    elif status == "fail":
        parts.append(icon_cross(x + w - 11.0, cy, r=5.0))
    return "\n    ".join(parts)


def react_cycle_ring(
    cx: float,
    cy: float,
    r: float = 34.0,
    labels: tuple[str, str, str, str] = ("Think", "Act", "Obs.", "Plan"),
    *, center: str | None = None, role: str | None = None,
) -> str:
    """Draw a refined 4-node cyclic ReAct decision loop with smooth Bezier arcs & concentric core halo."""
    p = PALETTE
    ink = p["ink"]
    fills = [p["blue_f"], p["amber_f"], p["teal_f"], p["rose_f"]]
    strokes = [p["blue_deep"], p["amber_deep"], p["teal_deep"], p["rose_deep"]]
    coords = [(cx, cy - r), (cx + r + 14.0, cy), (cx, cy + r), (cx - r - 14.0, cy)]
    parts = ['<g class="react-ring">']
    # No implied actor. A role needs a name, even in a monochrome loop.
    if role and not center:
        raise ValueError("A center role needs a name")
    if role or center:
        parts.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="18.5" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="0.85"/>')
    if role:
        parts.append(f'<g transform="translate({cx} {cy-5}) scale(.68)">{agent_mark(0, 0, role, center)}</g>')
    elif center:
        parts.append(f'<text x="{cx}" y="{cy+4}" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="11" font-weight="700" fill="{ink}">{escape(center)}</text>')
    rx_o, ry_o = r + 14.0, r
    arcs = [
        (cx + 24, cy - ry_o, cx + rx_o - 2, cy - ry_o, cx + rx_o, cy - 12),
        (cx + rx_o, cy + 12, cx + rx_o - 2, cy + ry_o, cx + 24, cy + ry_o),
        (cx - 24, cy + ry_o, cx - rx_o + 2, cy + ry_o, cx - rx_o, cy + 12),
        (cx - rx_o, cy - 12, cx - rx_o + 2, cy - ry_o, cx - 24, cy - ry_o),
    ]
    for x1, y1, qx, qy, x2, y2 in arcs:
        parts.append(f'<path d="M {x1:.1f},{y1:.1f} Q {qx:.1f},{qy:.1f} {x2:.1f},{y2:.1f}" fill="none" stroke="#334155" stroke-width="1.2" marker-end="url(#arr-sm)"/>')
    for (nx, ny), lbl, fl, st in zip(coords, labels, fills, strokes):
        parts.append(f'<rect x="{nx-23:.1f}" y="{ny-10:.1f}" width="46.0" height="20.0" rx="5.0" fill="{fl}" stroke="{st}" stroke-width="0.9"/>')
        parts.append(
            f'<text x="{nx:.1f}" y="{ny+3.6:.1f}" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" '
            f'font-size="10.0" font-weight="700" fill="{st}">{lbl}</text>'
        )
    parts.append("</g>")
    return "\n    ".join(parts)


def step_badge(cx: float, cy: float, num: int | str, r: float = 8.5, fill: str | None = None) -> str:
    """Draw a high-contrast circular numbered step badge (1, 2, 3...) to anchor reading order in cyclic loops."""
    fl = fill or PALETTE["blue_deep"]
    return (
        f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fl}"/>'
        f'<text x="{cx:.1f}" y="{cy+3.6:.1f}" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" '
        f'font-size="10.2" font-weight="700" fill="#FFFFFF">{num}</text>'
    )


def interleaved_modal_ribbon(
    x: float,
    y: float,
    items: tuple[str, ...] = ("text", "text", "vis_cont", "vis_quant", "noise", "latent", "audio"),
    cell: float = 14.0,
    gap: float = 3.5,
) -> str:
    """Draw an interleaved multimodal token ribbon encoding modality & state via fill, border, and hatch.

    Supported item types: "text", "vis_cont", "vis_quant", "noise", "latent", "audio".
    """
    p = PALETTE
    ink = p["ink"]
    styles = {
        "text": (p["blue_mid"], p["blue_deep"], ""),
        "vis_cont": (p["rose_mid"], p["rose_deep"], ""),
        "vis_quant": (p["rose_f"], p["rose_deep"], ' stroke-dasharray="2.4,1.5"'),
        "noise": ("url(#hatch-slate)", ink, ""),
        "latent": (p["teal_mid"], p["teal_deep"], ""),
        "audio": (p["amber_mid"], p["amber_deep"], ""),
    }
    parts = ['<g class="modal-ribbon">']
    for i, item in enumerate(items):
        fl, st, da = styles.get(item, (p["slate_f"], ink, ""))
        bx = x + i * (cell + gap)
        parts.append(
            f'<rect x="{bx:.1f}" y="{y:.1f}" width="{cell:.1f}" height="{cell:.1f}" rx="2.0" '
            f'fill="{fl}" stroke="{st}" stroke-width="0.95"{da}/>'
        )
    parts.append("</g>")
    return "\n    ".join(parts)


def diagnostic_sparkline(
    x: float,
    y: float,
    w: float = 96.0,
    h: float = 46.0,
    mode: str = "eigenspectrum",
    label: str = "",
    *, values=None, source: str | None = None,
) -> str:
    """Supplied series are connected in index order, without smoothing or extrapolation."""
    source = _data_mode(source, values)
    if w <= 0 or h <= 0 or mode not in ("eigenspectrum", "inflection", "sparkline"):
        raise ValueError("Check dimensions and diagnostic mode")
    if source == "measured":
        if len(values) < 2:
            raise ValueError("A trace needs at least two observations")
        lo, hi = _range(values)
        points = " ".join(
            f"{x + w*i/(len(values)-1):.4f},{y+h*(1-(v-lo)/(hi-lo) if hi!=lo else 0.5):.4f}"
            for i, v in enumerate(values))
        return (f'<polyline data-source="measured" data-min="{lo}" data-max="{hi}" '
                f'points="{points}" stroke="#195953" stroke-width="1.6" fill="none"/>'
                f'<text x="{x+w/2}" y="{y+h+13}" text-anchor="middle" font-size="11">{escape(label)}</text>')
    label = escape(label) if label else ""
    p = PALETTE
    ink = p["ink"]
    base_y = y + h
    gid = f"diag-{mode}-{int(x)}-{int(y)}"
    parts = ['<g data-source="schematic"><title>Schematic</title>']
    parts += [
        f'<defs>'
        f'<linearGradient id="{gid}-b" x1="0%" y1="0%" x2="0%" y2="100%">'
        f'<stop offset="0%" stop-color="{p["blue_mid"]}" stop-opacity="0.55"/><stop offset="100%" stop-color="{p["blue_f"]}" stop-opacity="0.05"/>'
        f'</linearGradient>'
        f'<linearGradient id="{gid}-t" x1="0%" y1="0%" x2="0%" y2="100%">'
        f'<stop offset="0%" stop-color="{p["teal_mid"]}" stop-opacity="0.55"/><stop offset="100%" stop-color="{p["teal_f"]}" stop-opacity="0.05"/>'
        f'</linearGradient>'
        f'</defs>',
        f'<line x1="{x:.1f}" y1="{y+h*0.33:.1f}" x2="{x+w:.1f}" y2="{y+h*0.33:.1f}" stroke="#E2E8F0" stroke-width="0.6" stroke-dasharray="2,2"/>',
        f'<line x1="{x:.1f}" y1="{y+h*0.66:.1f}" x2="{x+w:.1f}" y2="{y+h*0.66:.1f}" stroke="#E2E8F0" stroke-width="0.6" stroke-dasharray="2,2"/>',
        f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x:.1f}" y2="{base_y:.1f}" stroke="#334155" stroke-width="0.85"/>',
        f'<line x1="{x:.1f}" y1="{base_y:.1f}" x2="{x+w:.1f}" y2="{base_y:.1f}" stroke="#334155" stroke-width="0.85"/>',
    ]
    if mode == "eigenspectrum":
        split_x = x + w * 0.25
        parts.append(f'<rect x="{x+0.8:.1f}" y="{y+2:.1f}" width="{split_x-x-0.8:.1f}" height="{h-2.8:.1f}" fill="{p["rose_f"]}" fill-opacity="0.42"/>')
        parts.append(f'<rect x="{split_x:.1f}" y="{y+2:.1f}" width="{x+w-split_x:.1f}" height="{h-2.8:.1f}" fill="{p["blue_f"]}" fill-opacity="0.35"/>')
        spike_pts = [(x + w * 0.04, y + 5), (x + w * 0.10, y + 15), (x + w * 0.17, y + 23), (split_x, y + 28)]
        bulk_pts = [(split_x, y + 28), (x + w * 0.45, y + 33), (x + w * 0.72, y + 37), (x + w * 0.96, y + 40)]
        d_s = " ".join(f"{'M' if i == 0 else 'L'} {px:.1f},{py:.1f}" for i, (px, py) in enumerate(spike_pts))
        d_b = " ".join(f"{'M' if i == 0 else 'L'} {px:.1f},{py:.1f}" for i, (px, py) in enumerate(bulk_pts))
        parts.append(f'<path d="{d_s}" fill="none" stroke="{p["rose_deep"]}" stroke-width="1.75" stroke-linecap="round"/>')
        parts.append(f'<path d="{d_b}" fill="none" stroke="{p["blue_deep"]}" stroke-width="1.75" stroke-linecap="round"/>')
        for px, py in spike_pts[:3]:
            parts.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="1.9" fill="{p["rose_deep"]}" stroke="#FFFFFF" stroke-width="0.5"/>')
    elif mode == "inflection":
        pts = [(x + 4, base_y - 6), (x + w * 0.28, base_y - 24), (x + w * 0.52, base_y - 35), (x + w * 0.74, base_y - 28), (x + w - 4, base_y - 12)]
        d = f"M {pts[0][0]:.1f},{pts[0][1]:.1f} Q {pts[1][0]:.1f},{pts[1][1]-8:.1f} {pts[2][0]:.1f},{pts[2][1]:.1f} T {pts[4][0]:.1f},{pts[4][1]:.1f}"
        area_d = f"{d} L {pts[4][0]:.1f},{base_y:.1f} L {pts[0][0]:.1f},{base_y:.1f} Z"
        parts.append(f'<path d="{area_d}" fill="url(#{gid}-b)"/>')
        parts.append(f'<path d="{d}" fill="none" stroke="{p["blue_deep"]}" stroke-width="1.65" stroke-linecap="round"/>')
        ix, iy = pts[2]
        parts.append(f'<line x1="{ix:.1f}" y1="{iy:.1f}" x2="{ix:.1f}" y2="{base_y:.1f}" stroke="{p["rose_deep"]}" stroke-width="0.95" stroke-dasharray="2.5,1.8"/>')
        parts.append(f'<circle cx="{ix:.1f}" cy="{iy:.1f}" r="5.5" fill="{p["rose_f"]}" fill-opacity="0.75"/>')
        parts.append(f'<circle cx="{ix:.1f}" cy="{iy:.1f}" r="3.0" fill="{p["rose_deep"]}" stroke="#FFFFFF" stroke-width="0.9"/>')
    else:  # sparkline with soft translucent area fill
        ys = [0.22, 0.78, 0.35, 0.88, 0.42, 0.30, 0.72, 0.25, 0.60]
        pts = [(x + 4 + i * (w - 8) / (len(ys) - 1), base_y - v * (h - 6)) for i, v in enumerate(ys)]
        d = " ".join(f"{'M' if i == 0 else 'L'} {px:.1f},{py:.1f}" for i, (px, py) in enumerate(pts))
        area_d = f"{d} L {pts[-1][0]:.1f},{base_y:.1f} L {pts[0][0]:.1f},{base_y:.1f} Z"
        parts.append(f'<path d="{area_d}" fill="url(#{gid}-t)"/>')
        parts.append(f'<path d="{d}" fill="none" stroke="{p["teal_deep"]}" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/>')
        for px, py in pts:
            parts.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="1.4" fill="{p["teal_deep"]}"/>')
    if label:
        parts.append(
            f'<text x="{x+w/2:.1f}" y="{base_y+13.5:.1f}" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" '
            f'font-size="10.2" font-weight="700" fill="{ink}">{label}</text>'
        )
    parts.append("</g>")
    return "\n    ".join(parts)
