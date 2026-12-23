# -*- coding: utf-8 -*-
"""Small drawings for test questions (the fig= of a question in bank.py). Same style as the study figures
(svgkit.py: fixed colours on a light paper background), but a smaller canvas, 360 × 220, so a picture stays legible
when it shrinks to a phone screen. Every function here draws in viewBox units; a question picture is

    def q_something(lang):
        return frame(L(lang, "Title", "Título"), inner)

Texts in the drawings are written with L(lang, en, es) like the study figures, so an extra language can swap them."""

from svgkit import NAVY, TEAL, AMBER, RED, SLATE, INK, FONT, txt, lines  # noqa: F401

W, H = 360, 220
CARD = "#f8fafc"
LINE = "#cbd5e1"
MUTED = "#64748b"
ASPH = "#4b5563"
GRASS = "#d9ead3"
YEL = "#facc15"
YOU = "#d97706"         # "your" vehicle in a scene: amber, the same everywhere


def L(lang, en, es):
    return en if lang == "en" else es


def frame(title, inner, h=H):
    """A question picture: the drawing on paper. `title` is the accessible name (read aloud, not shown)."""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" width="100%" role="img" aria-label="{title}" '
            f'style="font-family:{FONT};"><rect x="0" y="0" width="{W}" height="{h}" fill="#ffffff"/>{inner}</svg>')


def rect(x, y, w, h, fill, rx=0, stroke=None, sw=1.5, extra=""):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"{s}{extra}/>'


def line(x1, y1, x2, y2, color=INK, width=2, dash=None, cap="round"):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{width}" stroke-linecap="{cap}"{d}/>'


def chip(cx, y, text, fill, size=12, cw=None):
    """A rounded label centred on cx."""
    cw = cw or size * 0.62
    w = 16 + cw * len(text)
    return rect(cx - w / 2, y, w, size + 10, fill, (size + 10) / 2) + txt(cx, y + size + 3, text, size, 800, "#fff", "middle")


def _tw(s, size, bold=False):
    """Rough text width in viewBox units (Arial-like); enough to decide whether a row fits on one line."""
    import re
    s = re.sub(r"&[a-z]+;", "x", s)
    return len(s) * size * (0.6 if bold else 0.53)


def spec_card(x, y, w, title, rows, size=11.5):
    """A technical-data plate: a title bar and rows of (label, value). A row whose label and value do not fit side
    by side puts the value on a second line."""
    rh = size + 9
    out, yy = [], y + 26
    for i, (k, v) in enumerate(rows):
        two = _tw(k, size - 1) + _tw(v, size, True) + 26 > w
        if i:
            out.append(line(x + 8, yy + 2, x + w - 8, yy + 2, "#e2e8f0", 1))
        out.append(txt(x + 10, yy + rh - 6, k, size - 1, 500, SLATE))
        if two:
            yy += rh - 6
        out.append(txt(x + w - 10, yy + rh - 6, v, size, 800, INK, "end"))
        yy += rh
    h = yy - y + 6
    return "".join([rect(x, y, w, h, "#ffffff", 8, LINE), rect(x, y, w, 24, NAVY, 8), rect(x, y + 14, w, 10, NAVY),
                    txt(x + 10, y + 16.5, title, 11, 800, "#fff")] + out)


def at(inner, x, y, s=1.0, fx=False):
    tr = f"translate({x} {y})" + (f" scale({-s if fx else s} {s})" if s != 1 or fx else "")
    return f'<g transform="{tr}">{inner}</g>'


# ------------------------------------------------------------------------------------------ side views (centred on 0,0)
# About 120 units long at scale 1; the wheels touch y = 30.
def scooter(c=INK, body="#64748b", rider=False, passenger=False, twin_front=False):
    """A moped of the scooter type, facing right. twin_front: a three-wheeler with two front wheels side by side
    (the far one shows just behind the near one)."""
    out = ([f'<circle cx="44" cy="18" r="12" fill="#e2e8f0" stroke="#64748b" stroke-width="5"/>'
            f'<path d="M34 -24 L44 18" stroke="#64748b" stroke-width="4" stroke-linecap="round"/>'] if twin_front else []) + [f'<circle cx="-36" cy="18" r="12" fill="#fff" stroke="{c}" stroke-width="5"/>',
           f'<circle cx="38" cy="18" r="12" fill="#fff" stroke="{c}" stroke-width="5"/>',
           f'<path d="M-52 10 Q-52 -6 -34 -8 L-4 -8 L6 12 L-30 14 Q-44 16 -52 10 Z" fill="{body}"/>',     # rear body
           f'<path d="M-46 -12 L-6 -12 Q-2 -12 -2 -8 L-46 -8 Z" fill="{c}"/>',                              # seat
           f'<path d="M-4 12 L22 12 L30 -26 L24 -28 L16 4 L0 4 Z" fill="{body}"/>',                          # floor + leg shield
           f'<path d="M30 -26 L38 18" stroke="{c}" stroke-width="5" stroke-linecap="round"/>',                # fork
           f'<path d="M20 -32 L36 -32" stroke="{c}" stroke-width="5" stroke-linecap="round"/>',               # handlebar
           f'<path d="M26 -30 L30 -26" stroke="{c}" stroke-width="5"/>',
           f'<path d="M36 -26 L44 -26 L44 -20 L37 -20 Z" fill="#fde68a" stroke="{c}" stroke-width="1.5"/>']   # headlight
    if passenger:
        out.append(_person(-36, -12, c, lean=-4))
    if rider:
        out.append(_person(-16, -12, c, arm_to=(22, -30)))
    return "".join(out)


def _person(hx, seat_y, c, lean=0, arm_to=None):
    """A seated person with a helmet; hips at (hx, seat_y)."""
    top = seat_y - 40
    out = [f'<path d="M{hx} {seat_y} L{hx + lean + 4} {top + 12}" stroke="{c}" stroke-width="10" stroke-linecap="round"/>',
           f'<circle cx="{hx + lean + 6}" cy="{top}" r="9" fill="{c}"/>',
           f'<path d="M{hx + lean + 6} {top - 9} A9 9 0 0 1 {hx + lean + 15} {top}" fill="none" stroke="#94a3b8" stroke-width="3"/>',
           f'<path d="M{hx} {seat_y} L{hx + 14} {seat_y + 4} L{hx + 16} {seat_y + 20}" fill="none" stroke="{c}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>']
    if arm_to:
        out.append(f'<path d="M{hx + lean + 5} {top + 16} L{arm_to[0]} {arm_to[1]}" stroke="{c}" stroke-width="5.5" stroke-linecap="round"/>')
    else:
        out.append(f'<path d="M{hx + lean + 5} {top + 16} L{hx + lean + 18} {top + 30}" stroke="{c}" stroke-width="5.5" stroke-linecap="round"/>')
    return "".join(out)


def walker(c=INK):
    """A standing person, facing right, feet at y = 30 (to stand next to a vehicle)."""
    return (f'<circle cx="0" cy="-42" r="8" fill="{c}"/>'
            f'<path d="M0 -33 L0 0" stroke="{c}" stroke-width="10" stroke-linecap="round"/>'
            f'<path d="M0 0 L-6 30 M0 0 L7 30" stroke="{c}" stroke-width="6.5" stroke-linecap="round"/>'
            f'<path d="M1 -26 L16 -16" stroke="{c}" stroke-width="5" stroke-linecap="round"/>')


def microcar(c=INK, body="#64748b"):
    """A light quadricycle (microcar), facing right."""
    return (f'<path d="M-56 18 L-56 -10 Q-56 -20 -46 -22 L-30 -24 L-14 -44 Q-10 -48 -2 -48 L22 -48 Q30 -48 34 -40 L46 -14 L56 -10 Q62 -8 62 0 L62 18 Z" fill="{body}"/>'
            f'<path d="M-8 -42 L20 -42 Q24 -42 26 -38 L36 -16 L-24 -16 Z" fill="#dbeafe"/>'
            f'<line x1="6" y1="-42" x2="6" y2="-16" stroke="{body}" stroke-width="4"/>'
            f'<circle cx="-34" cy="18" r="12" fill="#fff" stroke="{c}" stroke-width="5"/>'
            f'<circle cx="40" cy="18" r="12" fill="#fff" stroke="{c}" stroke-width="5"/>'
            f'<rect x="54" y="-6" width="8" height="7" rx="2" fill="#fde68a" stroke="{c}" stroke-width="1.2"/>')


def motorbike(c=INK, body="#475569"):
    """A motorcycle, facing right."""
    return (f'<circle cx="-40" cy="16" r="14" fill="#fff" stroke="{c}" stroke-width="5"/>'
            f'<circle cx="42" cy="16" r="14" fill="#fff" stroke="{c}" stroke-width="5"/>'
            f'<path d="M-40 16 L-14 -2 L18 -2 L42 16" fill="none" stroke="{c}" stroke-width="4"/>'
            f'<path d="M-22 -6 Q-8 -24 14 -18 L20 -4 L-18 0 Z" fill="{body}"/>'
            f'<path d="M-42 -8 L-18 -12 L-16 -6 L-40 -4 Z" fill="{c}"/>'
            f'<path d="M-8 -2 L10 -2 L12 12 L-6 12 Z" fill="#94a3b8" stroke="{c}" stroke-width="1.5"/>'
            f'<path d="M24 -26 L42 16" stroke="{c}" stroke-width="5" stroke-linecap="round"/>'
            f'<path d="M16 -30 L30 -28" stroke="{c}" stroke-width="5" stroke-linecap="round"/>'
            f'<rect x="28" y="-24" width="9" height="8" rx="2" fill="#fde68a" stroke="{c}" stroke-width="1.2"/>')


def ebike(c=INK, battery=True):
    """A bicycle with a small motor in the hub and a battery on the frame, facing right."""
    out = (f'<circle cx="-38" cy="14" r="16" fill="none" stroke="{c}" stroke-width="4"/>'
           f'<circle cx="38" cy="14" r="16" fill="none" stroke="{c}" stroke-width="4"/>'
           f'<path d="M-38 14 L-18 -16 L22 -16 L38 14 M-18 -16 L-4 14 L22 -16 M-38 14 L-4 14" fill="none" stroke="{c}" stroke-width="4" stroke-linejoin="round"/>'
           f'<path d="M-24 -24 L-12 -24 M-18 -24 L-18 -16 M22 -16 L18 -30 L28 -30" fill="none" stroke="{c}" stroke-width="4" stroke-linecap="round"/>'
           f'<circle cx="38" cy="14" r="6" fill="{c}"/>'
           f'<circle cx="-4" cy="14" r="5" fill="none" stroke="{c}" stroke-width="3"/>')
    if battery:
        out += f'<rect x="-6" y="-12" width="22" height="9" rx="2" fill="{AMBER}" stroke="{c}" stroke-width="1.5" transform="rotate(-38 5 -8)"/>'
    return out


def kickscooter(c=INK):
    """An electric kick scooter (VMP), facing right."""
    return (f'<circle cx="-34" cy="22" r="8" fill="#fff" stroke="{c}" stroke-width="4"/>'
            f'<circle cx="34" cy="22" r="8" fill="#fff" stroke="{c}" stroke-width="4"/>'
            f'<path d="M-38 16 L26 16" stroke="{c}" stroke-width="6" stroke-linecap="round"/>'
            f'<path d="M34 22 L24 -40" stroke="{c}" stroke-width="5" stroke-linecap="round"/>'
            f'<path d="M14 -40 L34 -40" stroke="{c}" stroke-width="5" stroke-linecap="round"/>'
            f'<rect x="-14" y="8" width="24" height="7" rx="2" fill="{AMBER}"/>')


def chair_car(c=INK, body="#0f766e"):
    """A small single-seat vehicle built for a person with reduced mobility, facing right, with the access symbol."""
    return (f'<path d="M-44 18 L-44 -18 Q-44 -38 -20 -40 L14 -40 Q30 -40 36 -24 L44 -8 Q50 -4 50 4 L50 18 Z" fill="{body}"/>'
            f'<path d="M-6 -34 L14 -34 Q24 -34 28 -24 L32 -12 L-6 -12 Z" fill="#dbeafe"/>'
            f'<circle cx="-26" cy="18" r="11" fill="#fff" stroke="{c}" stroke-width="5"/>'
            f'<circle cx="32" cy="18" r="11" fill="#fff" stroke="{c}" stroke-width="5"/>'
            f'<rect x="-38" y="-30" width="26" height="26" rx="4" fill="#1d4ed8"/>'
            f'<g transform="translate(-25 -17) scale(0.55)" fill="none" stroke="#fff" stroke-width="3.2">'
            f'<circle cx="-2" cy="9" r="10"/><path d="M-8 -2 L6 -2 L12 14"/><circle cx="-4" cy="-18" r="3.5" fill="#fff"/><path d="M-4 -13 L-5 -2"/></g>')


# ------------------------------------------------------------------------------------------ top views (centred on 0,0, front up)
def _wheel(cx, cy, w=10, h=24):
    return rect(cx - w / 2, cy - h / 2, w, h, "#334155", 4)


def top_two(cx=0, cy=0):
    return _wheel(cx, cy - 46) + _wheel(cx, cy + 46) + rect(cx - 9, cy - 36, 18, 74, "#64748b", 8) + rect(cx - 24, cy - 34, 48, 6, INK, 3)


def top_sidecar(cx=0, cy=0):
    return (top_two(cx, cy) + rect(cx + 18, cy - 14, 34, 50, "#94a3b8", 14) + _wheel(cx + 60, cy + 12)
            + line(cx + 9, cy + 8, cx + 18, cy + 8, INK, 3))


def top_trike_front(cx=0, cy=0):
    """Three symmetric wheels: two in front, one behind (a tilting three-wheeled scooter)."""
    return (_wheel(cx - 22, cy - 46) + _wheel(cx + 22, cy - 46) + rect(cx - 30, cy - 44, 60, 6, "#334155", 3)
            + _wheel(cx, cy + 46) + rect(cx - 10, cy - 36, 20, 74, "#64748b", 8) + rect(cx - 26, cy - 34, 52, 6, INK, 3))


def top_quad(cx=0, cy=0):
    return (rect(cx - 30, cy - 50, 60, 100, "#94a3b8", 14) + rect(cx - 22, cy - 38, 44, 6, INK, 3)
            + _wheel(cx - 38, cy - 32) + _wheel(cx + 38, cy - 32) + _wheel(cx - 38, cy + 32) + _wheel(cx + 38, cy + 32))


def axis(cx, y1, y2):
    return line(cx, y1, cx, y2, "#94a3b8", 1.5, "6 4", "butt")
