# -*- coding: utf-8 -*-
"""Original SVG drawings for Category AM, Topic 3 (speed), EN/ES. No third-party artwork is used.
Four study figures are shared with other courses (pedestrian risk from Category B Topic 3, the time gap from B12,
fixed distances from B2, stopping distance from A1/A2 Topic 10); the speed scale, the moped's limits and the
question pictures are drawn for this topic."""

from svgkit import NAVY, TEAL, AMBER, RED, SLATE, INK, svg, txt, lines  # noqa: F401
from qpics import (L, frame, rect, line, chip, W, H, CARD, LINE, MUTED, ASPH, GRASS, YOU, GOOD, road_v, moped_top,
                   car_top, bus_top, quad_top, bike_top, arrow, tag, sign, post, persp_road, road_x, handlebars, car_rear,
                   at, scooter)
from ..b03.diagrams import max_sign, _street, GRID
from ..b03.diagrams import pedestrian_risk  # noqa: F401  (shared with Topic B3)
from ..b12.diagrams import time_gap  # noqa: F401  (shared with Topic B12)
from ..b02.diagrams import distances  # noqa: F401  (shared with Topic B2)
from ..a10.diagrams import stop_moto as _a10_stop_moto


def stop_moto(lang):
    """The stopping-distance figure from A1/A2 Topic 10, with its accessible name saying moped instead of motorcycle."""
    old = 'aria-label="%s"' % L(lang, "Stopping distance on a motorcycle", "Distancia de detención en moto")
    new = 'aria-label="%s"' % L(lang, "Stopping distance on a moped", "Distancia de detención en ciclomotor")
    s = _a10_stop_moto(lang)
    assert s.count(old) == 1, "A10's stop_moto title changed"
    return s.replace(old, new)

M = 0.5     # moped size in the question pictures
PAVE = "#e5e7eb"
KERB = "#9ca3af"
HOUSE = "#cbd5e1"
DIRT = "#b08a57"
LOW, OKAY, FAST = "#fde7c7", "#d1fae5", "#fecaca"


def num(lang, v):
    """22.5 in English, 22,5 in Spanish."""
    s = f"{v:g}"
    return s if lang == "en" else s.replace(".", ",")


# ---------------------------------------------------------------- D1 the speed scale for a moped
def moped_band(lang):
    x0, x1, vmax = 40, 690, 60
    k = (x1 - x0) / vmax

    def X(v):
        return round(x0 + v * k, 1)

    p = [txt(360, 26, L(lang, "A moped on an ordinary road (carretera convencional)", "Un ciclomotor en una carretera convencional"), 14, 800, INK, "middle")]
    zones = [(0, 22.5, LOW, "#9a3412", L(lang, "Abnormally low", "Anormalmente reducida")),
             (22.5, 45, OKAY, "#065f46", L(lang, "Allowed: choose the adequate speed", "Permitida: elige la velocidad adecuada")),
             (45, vmax, FAST, "#991b1b", L(lang, "Speeding", "Exceso de velocidad"))]
    for lo, hi, fill, ink, label in zones:
        p.append(rect(X(lo) + 1, 70, X(hi) - X(lo) - 2, 34, fill, 6))
        p.append(txt((X(lo) + X(hi)) / 2, 92, label, 12.5, 800, ink, "middle"))
    for v in (0, 22.5, 45):
        p.append(txt(X(v), 120, num(lang, v), 11, 700, SLATE, "middle"))
    p.append(txt(X(vmax), 120, "60 km/h", 11, 600, SLATE, "end"))
    p.append(txt(X(22.5), 58, L(lang, "minimum: half of 45", "mínima: la mitad de 45"), 11.5, 700, NAVY, "middle"))
    p.append(max_sign(X(45) + 26, 50, 15, 45) + txt(X(45) + 46, 55, L(lang, "maximum", "máxima"), 11.5, 700, SLATE))
    p.append(line(X(38), 110, X(38), 140, INK, 1.5, "3 3") + f'<path d="M{X(38) - 4} 112 L{X(38)} 104 L{X(38) + 4} 112 Z" fill="{INK}"/>')
    p.append(lines(X(11), 152, L(lang, ["Below 22.5 km/h without a reason:", "you hold up the traffic behind"], ["Por debajo de 22,5 km/h sin motivo:", "entorpeces al que viene detrás"]), 11.5, 500, INK, "middle", 15))
    p.append(lines(X(38), 152, L(lang, ["Thick fog at 38 km/h: inside the limits,", "but too fast for the conditions"], ["Niebla densa a 38 km/h: dentro de los límites,", "pero demasiado rápido para las circunstancias"]), 11.5, 500, INK, "middle", 15))
    return svg(720, 190, "".join(p), L(lang, "The speed range of a moped", "El margen de velocidad de un ciclomotor"))


# ---------------------------------------------------------------- D2 the moped's limits, road by road
def _ordinary(cx, y, kind="paved"):
    x, w, h = cx - 56, 112, 40
    if kind == "dirt":
        out = [rect(x, y, w, h, GRASS, 4), rect(x, y + 7, w, h - 14, DIRT, 3)]
        out += [f'<circle cx="{x + 6 + (i * 23) % 100}" cy="{y + 11 + (i * 7) % 18}" r="1.6" fill="#7c5a2e"/>' for i in range(14)]
        return "".join(out)
    out = [rect(x, y, w, h, GRASS, 4), rect(x, y + 3, w, h - 6, ASPH, 2)]
    out += [rect(x, y + 8, w, 1.6, "#fff"), rect(x, y + h - 9.6, w, 1.6, "#fff")]
    out += [rect(x + i, y + h / 2 - 0.8, 8, 1.6, "#fff") for i in range(4, w - 6, 16)]
    return "".join(out)


def _trailer_side(x, y, s=0.42):
    """A moped pulling a small trailer, seen from the side; (x, y) is where the wheels touch the ground."""
    tr = (rect(-150, -14, 52, 24, "#64748b", 4) + line(-98, 0, -56, 8, "#334155", 4)
          + '<circle cx="-124" cy="18" r="11" fill="#fff" stroke="#334155" stroke-width="5"/>')
    return at(tr + scooter(INK, YOU, rider=True), x, y - 30 * s, s)


def moped_limits(lang):
    cards = [
        ("ord", L(lang, "Ordinary road", "Carretera convencional"), 45, None,
         L(lang, ["Minimum: 22.5 (half of 45).", "Light quadricycle: also 45."], ["Mínima: 22,5 (la mitad de 45).", "Cuatriciclo ligero: también 45."])),
        ("dirt", L(lang, "Road without a paved surface", "Vía sin pavimentar"), 30, None,
         L(lang, ["30 km/h for every vehicle", "on unpaved roads."], ["30 km/h para cualquier vehículo", "en vías sin pavimentar."])),
        ("trailer", L(lang, "Towing a trailer", "Con remolque"), 45, num(lang, 40.5),
         L(lang, ["45 − 10 %. Only by day,", "nobody in the trailer."], ["45 − 10 %. Solo de día y", "sin nadie en el remolque."])),
        ("platform", L(lang, "Single-platform street", "Calle de plataforma única"), 20, None,
         L(lang, ["Road and pavement at the", "same level."], ["Calzada y acera al mismo", "nivel."])),
        ("one", L(lang, "One lane per direction", "Un carril por sentido"), 30, None,
         L(lang, ["The usual town street.", ""], ["La calle urbana habitual.", ""])),
        ("two", L(lang, "Two or more lanes per direction", "Dos o más carriles por sentido"), 50, "45",
         L(lang, ["Travesías too (50). A moped", "never goes above 45."], ["También travesías (50). Un", "ciclomotor nunca pasa de 45."])),
    ]
    w, h, gap = 232, 172, 8
    p = []
    for i, (kind, title, lim, you, note) in enumerate(cards):
        ox, oy = 4 + (i % 3) * (w + gap), 4 + (i // 3) * (h + gap)
        p.append(rect(ox, oy, w, h, CARD, 12, LINE, 1.5) + txt(ox + 12, oy + 22, title, 12, 800, INK))
        cx = ox + 68
        if kind in ("ord", "dirt"):
            p.append(_ordinary(cx, oy + 50, "dirt" if kind == "dirt" else "paved"))
        elif kind == "trailer":
            p.append(line(ox + 12, oy + 92, ox + 128, oy + 92, "#94a3b8", 2) + _trailer_side(cx + 26, oy + 92, 0.42))
        else:
            p.append(_street(kind, cx, oy + 50))
        sx = ox + 176
        p.append(max_sign(sx, oy + 70, 25, lim))
        if you:
            p.append(f'<path d="M{sx - 6} {oy + 100} L{sx - 6} {oy + 108}" stroke="{SLATE}" stroke-width="2"/>')
            p.append(chip(sx, oy + 108, L(lang, f"you: {you}", f"tú: {you}"), YOU, 11.5))
        p.append(lines(ox + 12, oy + h - 30, [s for s in note if s], 11, 500, SLATE, "start", 14))
    p.append(txt(364, 2 * h + gap + 30, L(lang, "Autopistas, autovías and vías para automóviles: closed to mopeds and light quadricycles.",
                                         "Autopistas, autovías y vías para automóviles: prohibidas a ciclomotores y cuatriciclos ligeros."), 12, 700, RED, "middle"))
    return svg(3 * w + 2 * gap + 8, 2 * h + gap + 44, "".join(p), L(lang, "Generic speed limits for a moped", "Límites genéricos de velocidad de un ciclomotor"))


# ---------------------------------------------------------------- question pictures
def _sign_post(x, top, bot, n, r=20):
    """A speed-limit sign on its post, right of the road; x is the post."""
    return post(x, top, bot) + max_sign(x, top, r, n)


def _ordinary_view(hy=78):
    """The rider's view of an ordinary two-way road with edge lines."""
    out = [persp_road(hy, 180, 18, 300)]
    for side in (-1, 1):
        x_far = 180 + side * 7
        x_near = 180 + side * 128
        out.append(f'<polygon points="{x_far},{hy} {x_far + side * 0.8},{hy} {x_near + side * 4},{H} {x_near},{H}" fill="#fff"/>')
    return "".join(out)


def q_sign60(lang):
    p = [_ordinary_view(), _sign_post(318, 70, 150, 60, 22), handlebars()]
    return frame(L(lang, "A 60 km/h speed-limit sign on an ordinary road, seen from a moped", "Señal de velocidad máxima de 60 km/h en una carretera convencional, vista desde un ciclomotor"), "".join(p))


def q_sign30(lang):
    hy = 78
    p = [persp_road(hy, 180, 18, 300)]
    p += [_sign_post(318, 70, 150, 30, 22), handlebars()]
    return frame(L(lang, "A 30 km/h speed-limit sign before a bend, seen from a moped", "Señal de velocidad máxima de 30 km/h antes de una curva, vista desde un ciclomotor"), "".join(p))


def q_unpaved(lang):
    hy = 78
    p = [persp_road(hy, 180, 18, 300, DIRT)]
    p += [f'<circle cx="{120 + (i * 41) % 130}" cy="{hy + 10 + (i * 29) % 110}" r="{1.4 + (i % 3) * 0.9}" fill="#7c5a2e"/>' for i in range(26)]
    p += [rect(0, hy - 30, 60, 30, "#86a96b", 8), rect(300, hy - 24, 60, 24, "#86a96b", 8), handlebars()]
    return frame(L(lang, "An unpaved country track, seen from a moped", "Un camino sin pavimentar, visto desde un ciclomotor"), "".join(p))


def q_trailer(lang):
    p = [rect(0, 0, W, 150, "#e0f2fe"), rect(0, 150, W, 70, GRASS), rect(0, 150, W, 26, ASPH), rect(0, 160, W, 2, "#fff")]
    p += [_trailer_side(236, 170, 0.85)]
    return frame(L(lang, "A moped towing a small trailer on an ordinary road", "Un ciclomotor con un pequeño remolque en una carretera convencional"), "".join(p))


def q_quad(lang):
    p = [road_v([60, 74, 180, 286, 300], 0, H, ["edge", "dash", "edge"])]
    p += [quad_top(233, 140, YOU, 0, 0.55), car_top(127, 50, "#64748b", 180)]
    return frame(L(lang, "A light quadricycle on an ordinary road", "Un cuatriciclo ligero en una carretera convencional"), "".join(p))


def _town(xs, marks):
    out = [road_v(xs, 0, H, marks, PAVE)]
    out += [rect(0, 0, xs[0] - 8, H, HOUSE), rect(xs[0] - 8, 0, 8, H, KERB), rect(xs[-1], 0, 8, H, KERB), rect(xs[-1] + 8, 0, W - xs[-1] - 8, H, HOUSE)]
    return "".join(out)


def q_platform(lang):
    p = [rect(0, 0, W, H, "#d6d3d1"), rect(0, 0, 34, H, HOUSE), rect(326, 0, 34, H, HOUSE)]
    p += [rect(x, y, 22, 10, "#c4bfba", 2) for x in range(40, 320, 30) for y in range(6, H, 18)]
    p += [f'<circle cx="{x}" cy="{y}" r="5" fill="#57534e"/>' for x in (70, 290) for y in (30, 110, 190)]
    p += [moped_top(200, 160, YOU, 0, M), f'<ellipse cx="120" cy="80" rx="9" ry="5" fill="{TEAL}"/><circle cx="120" cy="80" r="4.5" fill="#1e293b"/>']
    p += [f'<ellipse cx="250" cy="40" rx="9" ry="5" fill="#7c3aed"/><circle cx="250" cy="40" r="4.5" fill="#1e293b"/>']
    return frame(L(lang, "A street where the road and the pavement are at the same level, no kerbs", "Una calle en la que calzada y acera están al mismo nivel, sin bordillos"), "".join(p))


def q_one_lane(lang):
    p = [_town([90, 180, 270], ["dash"]), car_top(135, 60, "#94a3b8", 180), moped_top(225, 160, YOU, 0, M)]
    return frame(L(lang, "A town street with one lane in each direction", "Una calle urbana con un carril por sentido"), "".join(p))


def q_two_lanes(lang):
    p = [_town([30, 105, 180, 255, 330], ["dash", "solid", "dash"]), car_top(68, 60, "#94a3b8", 180), car_top(142, 120, "#64748b", 180)]
    p += [moped_top(292, 150, YOU, 0, M), car_top(217, 70, "#64748b")]
    return frame(L(lang, "A town street with two lanes in each direction", "Una calle urbana con dos carriles por sentido"), "".join(p))


def _kid(cx, cy, c="#db2777"):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="7" ry="4" fill="{c}"/><circle cx="{cx}" cy="{cy}" r="3.6" fill="#1e293b"/>'


def q_school_bus(lang):
    p = [_town([90, 180, 270], ["dash"]), bus_top(250, 70, "#eab308"), moped_top(225, 186, YOU, 0, M)]
    p += [rect(236, 34, 28, 10, "#1e293b", 2) + txt(250, 42, L(lang, "SCHOOL", "ESCOLAR"), 6, 800, "#fde047", "middle")]
    p += [_kid(284, 56), _kid(292, 74, "#2563eb"), _kid(286, 96, "#16a34a")]
    return frame(L(lang, "A school bus stopped at the kerb with children beside it, and a moped coming up behind", "Un autobús escolar parado junto a la acera, con niños al lado, y un ciclomotor que se acerca por detrás"), "".join(p))


def q_children(lang):
    p = [_ordinary_view(), rect(8, 46, 74, 40, "#f1f5f9", 3, "#cbd5e1", 1) + rect(8, 36, 74, 12, "#b91c1c", 2)]
    p += [rect(16 + i * 22, 56, 12, 12, "#93c5fd", 1) for i in range(3)]
    p += [post(318, 70, 150), sign("P-21a", 290, 34, 56)]
    p += [handlebars()]
    return frame(L(lang, "A children warning sign near a school, seen from a moped", "Señal de peligro por niños cerca de un colegio, vista desde un ciclomotor"), "".join(p))


def q_puddle(lang):
    p = [_town([60, 180, 300], ["dash"]), f'<ellipse cx="270" cy="100" rx="24" ry="40" fill="#60a5fa" opacity="0.85"/>']
    p += [_kid(320, 86, TEAL), _kid(326, 112, "#7c3aed"), rect(312, 60, 3, 70, "#64748b")]
    p += [moped_top(262, 196, YOU, 0, M), arrow(262, 160, 262, 140, YOU, 3, 9)]
    return frame(L(lang, "A large puddle at the edge of the road next to people waiting on the pavement", "Un gran charco junto al bordillo, al lado de personas que esperan en la acera"), "".join(p))


def q_cyclist(lang):
    p = [_town([90, 180, 270], ["dash"]), bike_top(225, 70, "#7c3aed", 0, 0.42), moped_top(225, 180, YOU, 0, M)]
    p += [line(256, 96, 256, 146, NAVY, 2.5), line(250, 96, 262, 96, NAVY, 2.5), line(250, 146, 262, 146, NAVY, 2.5), txt(276, 128, "?", 22, 800, NAVY, "middle")]
    return frame(L(lang, "In town, a moped behind a cyclist in the same lane", "En poblado, un ciclomotor detrás de un ciclista en el mismo carril"), "".join(p))


def q_post(lang):
    hy = 78
    p = [_ordinary_view(hy)]
    l, r = road_x(hy, 120, 180, 18, 300)
    p += [post(r + 22, 64, 124), f'<circle cx="{r + 22}" cy="64" r="6" fill="#fde047" stroke="#94a3b8" stroke-width="2"/>']
    p += [car_rear(r - 34, 124, 0.62), handlebars()]
    return frame(L(lang, "On an ordinary road, the car in front is passing a lamp post", "En una carretera convencional, el turismo de delante pasa junto a una farola"), "".join(p))


def q_ice(lang):
    hy = 78
    p = [persp_road(hy, 180, 18, 300, "#64748b", "#e2e8f0", "#f8fafc")]
    p += [f'<path d="M{150 + i * 9} {120 + (i % 4) * 18} l18 -3" stroke="#e0f2fe" stroke-width="3" stroke-linecap="round"/>' for i in range(8)]
    p += [post(318, 70, 150), sign("P-34", 290, 34, 56), handlebars()]
    return frame(L(lang, "An ice-or-snow warning sign on a cold, white road, seen from a moped", "Señal de pavimento deslizante por hielo o nieve en una carretera fría y blanca, vista desde un ciclomotor"), "".join(p))


def q_tailgater(lang):
    p = [road_v([60, 74, 180, 286, 300], 0, H, ["edge", "dash", "edge"]), moped_top(233, 84, YOU, 0, M), car_top(233, 148, "#0f766e", 0, 1.05)]
    p += [line(268, 113, 268, 124, RED, 2.5), line(262, 113, 274, 113, RED, 2.5), line(262, 124, 274, 124, RED, 2.5)]
    return frame(L(lang, "A car following a moped far too closely on an ordinary road", "Un turismo pegado a un ciclomotor en una carretera convencional"), "".join(p))
