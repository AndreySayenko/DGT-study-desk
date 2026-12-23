# -*- coding: utf-8 -*-
"""Original SVG drawings for Category AM, Topic 2 (use of the road), EN/ES. No third-party artwork is used.
Two study figures are shared with other courses (road parts from Category B, islands and roundabouts from A1/A2);
the rest are drawn for mopeds: where a moped may ride, the hard-shoulder rules, and the question pictures."""

from svgkit import NAVY, TEAL, RED, SLATE, INK, svg, txt, lines  # noqa: F401
from qpics import (L, frame, rect, line, chip, W, H, CARD, LINE, MUTED, ASPH, GRASS, YOU, GOOD, road_v, road_h, moped_top,
                   car_top, bus_top, quad_top, bike_top, arrow, ok, no, tag, sign, post, painted, persp_road, road_x, handlebars,
                   car_rear)

M = 0.5     # moped size in the question pictures
from ..b02.diagrams import road_parts  # noqa: F401  (shared with Topic B2)
from ..a02.diagrams import island_sides  # noqa: F401  (shared with Topic A2)

PAVE = "#e5e7eb"
KERB = "#9ca3af"
HOUSE = "#cbd5e1"
GRAVEL = "#a16207"
BIKE_LANE = "#15803d"


def _gravel(x, y, w, h):
    out = [rect(x, y, w, h, "#d6c7a1")]
    for i in range(int(w * h / 90)):
        gx = x + 3 + (i * 37) % max(1, int(w - 6))
        gy = y + 3 + (i * 53) % max(1, int(h - 6))
        out.append(f'<circle cx="{gx}" cy="{gy}" r="{1.6 + (i % 3) * 0.7}" fill="{GRAVEL}"/>')
    return "".join(out)


def _cone(cx, cy, s=1.0):
    return (f'<g transform="translate({cx} {cy}) scale({s})"><path d="M-6 8 L0 -10 L6 8 Z" fill="#f97316"/>'
            f'<rect x="-4" y="-2" width="8" height="3" fill="#fff"/><rect x="-8" y="8" width="16" height="3" rx="1" fill="#ea580c"/></g>')


# ---------------------------------------------------------------- D1 where a moped may ride
def _card(ox, oy, w, h, title, verdict, note, lang):
    out = [rect(ox, oy, w, h, CARD, 12, LINE, 1.5), txt(ox + 10, oy + 21, title, 11.5, 800, INK)]
    out.append(lines(ox + 10, oy + h - 26, note, 10.5, 500, SLATE, "start", 13))
    return "".join(out)


def _ped_top(cx, cy, color=TEAL):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="9" ry="5" fill="{color}"/><circle cx="{cx}" cy="{cy}" r="4.5" fill="#1e293b"/>'


def _mini(ox, oy, w, kind):
    """A small piece of road seen from above, traffic left to right, 70 units high."""
    h = 70
    out = [rect(ox, oy, w, h, GRASS, 6)]
    if kind == "motorway":
        out += [rect(ox, oy + 4, w, 28, ASPH), rect(ox, oy + 32, w, 6, "#86a96b"), rect(ox, oy + 38, w, 28, ASPH)]
        out += [rect(ox + x, oy + 17, 10, 2, "#fff") for x in range(4, int(w) - 8, 20)]
        out += [rect(ox + x, oy + 51, 10, 2, "#fff") for x in range(12, int(w) - 8, 20)]
        out += [car_top(ox + 40, oy + 58, "#64748b", 90, 0.6), car_top(ox + w - 44, oy + 11, "#94a3b8", -90, 0.6)]
    elif kind == "auto":
        out += [rect(ox, oy + 10, w, 50, ASPH), rect(ox, oy + 34, w, 2, "#fff")]
        out += [car_top(ox + 40, oy + 47, "#64748b", 90, 0.6), car_top(ox + w - 50, oy + 22, "#94a3b8", -90, 0.6)]
    elif kind == "conv":
        out += [rect(ox, oy + 2, w, 66, ASPH), rect(ox, oy + 13, w, 2, "#fff"), rect(ox, oy + 47, w, 2, "#fff")]
        out += [rect(ox + x, oy + 30, 10, 2, "#fff") for x in range(4, int(w) - 8, 20)]
        out += [moped_top(ox + w / 2 - 14, oy + 58, YOU, 90, 0.3), car_top(ox + w / 2 + 30, oy + 39, "#94a3b8", 90, 0.55)]
    elif kind == "town":
        out = [rect(ox, oy, w, h, PAVE, 6), rect(ox, oy + 12, w, 46, ASPH), rect(ox, oy + 34, w, 2, "#fff"), _ped_top(ox + 30, oy + 6)]
        out += [moped_top(ox + w / 2, oy + 47, YOU, 90, 0.3), car_top(ox + w - 30, oy + 23, "#94a3b8", -90, 0.6)]
    elif kind == "pave":
        out = [rect(ox, oy, w, h, PAVE, 6), rect(ox, oy + 30, w, 20, BIKE_LANE), rect(ox, oy + 50, w, 20, ASPH)]
        out += [_ped_top(ox + 24, oy + 12), _ped_top(ox + 70, oy + 18), bike_top(ox + w - 40, oy + 40, "#7c3aed", 90, 0.3)]
        out += [f'<g transform="translate({ox + 52} {oy + 40})"><circle cx="-6" cy="0" r="5" fill="none" stroke="#fff" stroke-width="1.6"/>'
                f'<circle cx="7" cy="0" r="5" fill="none" stroke="#fff" stroke-width="1.6"/><path d="M-6 0 L0 -6 L7 0" stroke="#fff" stroke-width="1.6" fill="none"/></g>']
    elif kind == "reserved":
        out += [rect(ox, oy + 2, w, 66, ASPH), rect(ox, oy + 34, w, 3, "#fff"), painted(ox + w / 2, oy + 60, "BUS", 15), painted(ox + w / 2, oy + 26, "VAO", 15)]
    return "".join(out)


def where_moped(lang):
    w, h, gap = 176, 170, 8
    cards = [
        ("motorway", L(lang, "Autopista, autovía", "Autopista, autovía"), False,
         L(lang, ["Forbidden to mopeds and light", "quadricycles (art. 38 RGC)."], ["Prohibidas para ciclomotores y", "cuatriciclos ligeros (art. 38 RGC)."])),
        ("auto", L(lang, "Vía para automóviles", "Vía para automóviles"), False,
         L(lang, ["Reserved for automóviles —", "a moped is not one."], ["Reservada a automóviles, y el", "ciclomotor no lo es."])),
        ("conv", L(lang, "Ordinary road", "Carretera convencional"), True,
         L(lang, ["On the right-hand shoulder,", "if passable and wide enough."], ["Por el arcén derecho, si es", "transitable y suficiente."])),
        ("town", L(lang, "Streets and travesías", "Calles y travesías"), True,
         L(lang, ["Keep right; two lanes each", "way: the right-hand lane."], ["Por la derecha; con dos carriles", "por sentido, el derecho."])),
        ("pave", L(lang, "Pavement, cycle lane", "Acera, carril bici"), False,
         L(lang, ["Pavements: no vehicle at all.", "Cycle routes: cycles only."], ["Aceras: ningún vehículo.", "Vías ciclistas: solo ciclos."])),
        ("reserved", L(lang, "Bus and VAO lanes", "Carril bus y VAO"), False,
         L(lang, ["Only for the vehicles they", "are signed for. Mopeds: no."], ["Solo para los vehículos", "señalizados. Ciclomotor: no."])),
        ("R-105", L(lang, "This sign", "Esta señal"), False,
         L(lang, ["No mopeds (nor vehicles for", "reduced mobility)."], ["Prohibido ciclomotores (y", "vehículos de movilidad reducida)."])),
        ("R-407b", L(lang, "This sign", "Esta señal"), True,
         L(lang, ["A track for mopeds: if there", "is one, you must use it."], ["Vía para ciclomotores: si la", "hay, es obligatoria."])),
    ]
    p = []
    for i, (kind, title, verdict, note) in enumerate(cards):
        ox, oy = 4 + (i % 4) * (w + gap), 4 + (i // 4) * (h + gap)
        p.append(_card(ox, oy, w, h, title, verdict, note, lang))
        if kind.startswith("R-"):
            p.append(sign(kind, ox + w / 2 - 34, oy + 32, 68))
        else:
            p.append(_mini(ox + 10, oy + 32, w - 20, kind))
        p.append((ok if verdict else no)(ox + w - 16, oy + 34, 11))
    return svg(4 * w + 3 * gap + 8, 2 * h + gap + 8, "".join(p), L(lang, "Where a moped may ride", "Por dónde puede circular un ciclomotor"))


# ---------------------------------------------------------------- D2 the hard-shoulder rules
def shoulder_rules(lang):
    pw, top, bot = 226, 44, 282
    titles = [L(lang, "Shoulder fit to ride on", "Arcén transitable y suficiente"), L(lang, "Two mopeds on the shoulder", "Dos ciclomotores en el arcén"),
              L(lang, "Shoulder not fit to ride on", "Arcén no transitable")]
    notes = [L(lang, ["Ride on the right-hand", "shoulder, not in the lane."], ["Circula por el arcén derecho,", "no por el carril."]),
             L(lang, ["One behind the other. Side by", "side: only bicycles may."], ["Uno detrás de otro. En paralelo", "solo pueden las bicicletas."]),
             L(lang, ["Use only the part of the", "carriageway you need."], ["Usa solo la parte imprescindible", "de la calzada."])]
    p = []
    for i in range(3):
        ox = 8 + i * (pw + 12)
        p.append(rect(ox, 8, pw, 330, CARD, 12, LINE, 1.5) + txt(ox + pw / 2, 32, titles[i], 12.5, 800, INK, "middle"))
        sh = 52 if i == 1 else 36
        xs = [ox + 14, ox + 14 + 22, ox + 14 + 22 + 64, ox + pw - 14 - sh - 64, ox + pw - 14 - sh, ox + pw - 14]
        p.append(road_v(xs, top, bot, ["edge", "dash", "", "edge"], GRASS, (ox + 6, ox + pw - 6)))
        rx = ox + pw - 14 - sh / 2          # centre of the right shoulder
        if i == 0:
            p.append(moped_top(rx, 220, YOU) + arrow(rx, 186, rx, 92, GOOD, 3, 10) + ok(rx, 70))
            p.append(moped_top(xs[3] - 32, 150, YOU, 0, 0.42, ghost=True) + no(xs[3] - 32, 106))
        elif i == 1:
            p.append(moped_top(rx - 12, 230, YOU) + moped_top(rx + 12, 230, "#0f766e") + no(rx, 182))
            p.append(moped_top(rx, 136, YOU) + moped_top(rx, 80, "#0f766e") + ok(rx - 34, 108))
        else:
            p.append(_gravel(xs[4] + 2, top + 10, sh - 4, 150) + _cone(rx, 186, 1.2))
            p.append(moped_top(xs[4] - 14, 222, YOU) + arrow(xs[4] - 14, 190, xs[4] - 14, 92, GOOD, 3, 10) + ok(xs[4] - 40, 160))
        p.append(lines(ox + pw / 2, 302, notes[i], 11, 600, INK, "middle", 14))
    return svg(3 * pw + 2 * 12 + 16, 346, "".join(p), L(lang, "The hard-shoulder rules for mopeds", "Normas del arcén para ciclomotores"))


# ================================================================ question pictures (360 × 220)
def _conv(top=0, bot=H, sh=34):
    """An ordinary two-way road with a shoulder on each side; returns (svg, xs)."""
    lane = 78
    x0 = (W - (2 * sh + 2 * lane)) / 2
    xs = [x0, x0 + sh, x0 + sh + lane, x0 + sh + 2 * lane, x0 + 2 * sh + 2 * lane]
    return road_v(xs, top, bot, ["edge", "dash", "edge"]), xs


def q_r105(lang):
    xs = [110, 180, 250]
    p = [road_v(xs, 0, H, ["dash"], PAVE), rect(0, 0, 100, H, HOUSE), rect(100, 0, 10, H, KERB), rect(250, 0, 10, H, KERB), rect(260, 0, 100, H, HOUSE)]
    p += [post(280, 70, 150), sign("R-105", 252, 14, 56), moped_top(216, 170, YOU, 0, M)]
    return frame(L(lang, "A no-mopeds sign at the entrance of a street", "Señal de entrada prohibida a ciclomotores"), "".join(p))


def q_r407b(lang):
    xs = [70, 150, 230, 250, 300]
    p = [road_v(xs, 0, H, ["dash", "", "edge"]), rect(230, 0, 20, H, "#86a96b")]
    p += [post(326, 76, 160), sign("R-407b", 300, 22, 52), moped_top(196, 170, YOU, 0, M), arrow(214, 140, 268, 90, YOU, 3, 10)]
    return frame(L(lang, "A track signed for mopeds beside the road", "Vía señalizada para ciclomotores junto a la carretera"), "".join(p))


def q_shoulder_pos(lang):
    road, xs = _conv(sh=40)
    p = [road, car_top((xs[1] + xs[2]) / 2, 50, "#64748b", 180)]
    p += [moped_top((xs[3] + xs[4]) / 2, 130, YOU, 0, M, ghost=True), tag((xs[3] + xs[4]) / 2, 58, "1")]
    p += [moped_top((xs[2] + xs[3]) / 2, 130, YOU, 0, M, ghost=True), tag((xs[2] + xs[3]) / 2, 58, "2")]
    return frame(L(lang, "Two possible positions for a moped on an ordinary road", "Dos posiciones posibles de un ciclomotor en una carretera convencional"), "".join(p))


def q_shoulder_gravel(lang):
    road, xs = _conv()
    p = [road, _gravel(xs[3] + 3, 10, xs[4] - xs[3] - 6, 120), _cone((xs[3] + xs[4]) / 2, 142, 1.2), _cone((xs[3] + xs[4]) / 2, 30, 1.2)]
    p += [moped_top((xs[3] + xs[4]) / 2, 184, YOU, 0, M), car_top((xs[1] + xs[2]) / 2, 60, "#64748b", 180)]
    return frame(L(lang, "Loose gravel and cones on the shoulder ahead of a moped", "Gravilla suelta y conos en el arcén por delante de un ciclomotor"), "".join(p))


def q_two_abreast(lang):
    road, xs = _conv(sh=56)
    cx = (xs[3] + xs[4]) / 2
    p = [road, moped_top(cx - 14, 130, YOU, 0, M), moped_top(cx + 14, 130, "#0f766e", 0, M), arrow(cx, 66, cx, 18, MUTED, 3, 10)]
    return frame(L(lang, "Two mopeds riding side by side on a wide shoulder", "Dos ciclomotores en paralelo por un arcén ancho"), "".join(p))


def q_overtake_shoulder(lang):
    road, xs = _conv(sh=56)
    cx = (xs[3] + xs[4]) / 2
    p = [road, moped_top(cx + 14, 112, "#0f766e", 0, M), moped_top(cx - 14, 150, YOU, 0, M), arrow(cx - 14, 112, cx - 14, 40, YOU, 3, 10)]
    p += [txt(cx - 44, 36, "?", 26, 800, NAVY, "middle")]
    return frame(L(lang, "A moped overtaking another moped on the shoulder", "Un ciclomotor adelanta a otro por el arcén"), "".join(p))


def q_quad_narrow(lang):
    road, xs = _conv(sh=22)
    p = [road, quad_top((xs[3] + xs[4]) / 2 + 6, 176, YOU, 0, 0.5)]
    p += [line(xs[3], 92, xs[4], 92, NAVY, 2), line(xs[3], 86, xs[3], 98, NAVY, 2), line(xs[4], 86, xs[4], 98, NAVY, 2)]
    p += [txt(xs[4] + 8, 80, L(lang, "narrow", "estrecho"), 11, 800, NAVY), txt(xs[4] + 8, 94, L(lang, "shoulder", "arcén"), 11, 800, NAVY)]
    return frame(L(lang, "A light quadricycle in front of a narrow shoulder", "Un cuatriciclo ligero ante un arcén estrecho"), "".join(p))


def q_town_lanes(lang):
    xs = [30, 105, 180, 255, 330]
    p = [road_v(xs, 0, H, ["dash", "solid", "dash"], PAVE)]
    p += [rect(0, 0, 22, H, HOUSE), rect(338, 0, 22, H, HOUSE), rect(22, 0, 8, H, KERB), rect(330, 0, 8, H, KERB)]
    p += [car_top(68, 60, "#94a3b8", 180), car_top(142, 120, "#64748b", 180)]
    p += [moped_top(292, 150, YOU, 0, M, ghost=True), tag(292, 76, "1"), moped_top(217, 150, YOU, 0, M, ghost=True), tag(217, 76, "2")]
    return frame(L(lang, "A street with two lanes in each direction", "Calle con dos carriles por sentido"), "".join(p))


def q_bus_lane(lang):
    xs = [40, 125, 210, 300]
    p = [road_v(xs, 0, H, ["dash", "solid"], PAVE)]
    p += [rect(0, 0, 32, H, HOUSE), rect(32, 0, 8, H, KERB), rect(300, 0, 8, H, KERB), rect(308, 0, 52, H, HOUSE)]
    p += [painted(255, 60, "BUS", 22, 0), moped_top(255, 160, YOU, 0, M)]
    p += [car_top(167, 120, "#64748b"), car_top(82, 50, "#94a3b8")]
    return frame(L(lang, "A moped in a lane painted BUS", "Un ciclomotor en un carril pintado BUS"), "".join(p))


def q_bike_lane(lang):
    p = [rect(0, 0, W, H, PAVE), rect(30, 0, 200, H, ASPH), rect(229, 0, 3, H, "#ffffff"), rect(232, 0, 46, H, BIKE_LANE), rect(278, 0, 6, H, KERB)]
    p += ["".join(rect(129, y, 3, 14, "#ffffff") for y in range(4, H, 26))]
    p += [bike_top(255, 44, "#7c3aed", 0, 0.42), moped_top(255, 166, YOU, 0, 0.42)]
    p += [f'<g transform="translate(255 108)"><circle cx="-6" cy="0" r="7" fill="none" stroke="#fff" stroke-width="2"/><circle cx="8" cy="0" r="7" fill="none" stroke="#fff" stroke-width="2"/>'
          f'<path d="M-6 0 L0 -8 L8 0 M0 -8 L4 -8" stroke="#fff" stroke-width="2" fill="none"/></g>']
    return frame(L(lang, "A moped in a cycle lane", "Un ciclomotor por un carril bici"), "".join(p))


def q_roundabout(lang):
    cx, cy = 180, 100
    p = [rect(0, 0, W, H, GRASS), rect(150, 100, 60, 120, ASPH), rect(0, 70, 360, 60, ASPH)]
    p += [f'<circle cx="{cx}" cy="{cy}" r="78" fill="{ASPH}"/>', f'<circle cx="{cx}" cy="{cy}" r="34" fill="#86a96b" stroke="#fff" stroke-width="3"/>']
    p += [moped_top(196, 192, YOU, 0, 0.42)]
    p += [f'<path d="M 198 160 A 58 58 0 0 0 236 110" fill="none" stroke="{GOOD}" stroke-width="3"/>', arrow(236, 112, 238, 96, GOOD, 3, 10), tag(252, 132, "1")]
    p += [f'<path d="M 190 160 A 58 58 0 0 1 128 120" fill="none" stroke="{RED}" stroke-width="3" stroke-dasharray="7 5"/>', arrow(130, 122, 124, 106, RED, 3, 10), tag(108, 140, "2")]
    return frame(L(lang, "Entering a roundabout: two possible paths", "Entrada a una glorieta: dos trayectorias posibles"), "".join(p))


def q_island(lang):
    xs = [100, 180, 260]
    p = [road_v(xs, 0, H, [""]), rect(160, 62, 40, 80, "#e5e7eb", 18, "#9ca3af"), rect(168, 74, 24, 56, "#16a34a", 12)]
    p += [moped_top(222, 190, YOU, 0, 0.42), car_top(140, 24, "#64748b", 180)]
    p += [arrow(222, 168, 222, 20, GOOD, 3, 10), tag(244, 100, "1"), f'<path d="M216 170 L150 140 L150 40" fill="none" stroke="{RED}" stroke-width="3" stroke-dasharray="7 5"/>', arrow(150, 50, 150, 30, RED, 3, 10), tag(122, 100, "2")]
    return frame(L(lang, "A traffic island between the two directions", "Una isleta entre los dos sentidos"), "".join(p))


def q_tunnel(lang):
    hy = 74
    p = [persp_road(hy, 180, 40, 230)]
    p += [f'<path d="M0 {hy} Q60 18 140 26 Q220 8 290 30 Q330 40 360 {hy + 6} L360 {hy + 40} L0 {hy + 40} Z" fill="#7c8a5c"/>']
    l, r = road_x(hy, hy + 30, 180, 40, 230)
    p += [f'<path d="M{l - 26} {hy + 30} L{l - 26} {hy - 4} Q180 {hy - 50} {r + 26} {hy - 4} L{r + 26} {hy + 30} Z" fill="#9ca3af"/>',
          f'<path d="M{l - 8} {hy + 30} L{l - 8} {hy + 2} Q180 {hy - 34} {r + 8} {hy + 2} L{r + 8} {hy + 30} Z" fill="#111827"/>']
    l2, r2 = road_x(hy, hy + 30, 180, 40, 230)
    p += [f'<polygon points="{l2},{hy + 30} {r2},{hy + 30} {r2 + 18},{hy + 56} {l2 - 18},{hy + 56}" fill="{ASPH}"/>']
    p += [car_rear(196, 136, 0.9)]
    p += [line(150, 140, 150, 180, NAVY, 2.5), line(142, 140, 158, 140, NAVY, 2.5), line(142, 180, 158, 180, NAVY, 2.5), txt(132, 168, "?", 22, 800, NAVY, "middle")]
    p += [handlebars()]
    return frame(L(lang, "Following a car into a tunnel, seen from the moped", "Siguiendo a un turismo al entrar en un túnel, visto desde el ciclomotor"), "".join(p))


def _rails_persp(hy, y, cx=180, top_w=14, bot_w=230):
    l, r = road_x(hy, y, cx, top_w, bot_w)
    out = [rect(0, y - 8, l, 16, "#a8a29e"), rect(r, y - 8, W - r, 16, "#a8a29e")]
    out += [rect(x, y - 7, 5, 14, "#78716c") for x in range(2, int(l) - 4, 12)] + [rect(x, y - 7, 5, 14, "#78716c") for x in range(int(r) + 4, W - 4, 12)]
    out += [rect(0, y - 5, W, 2.5, "#44403c"), rect(0, y + 3, W, 2.5, "#44403c")]
    return "".join(out)


def _barrier(x1, y1, x2, y2, w=6):
    return (line(x1, y1, x2, y2, "#ffffff", w, None, "butt") + line(x1, y1, x2, y2, RED, w, "8 8", "butt"))


def _lights(cx, top, lit=(True, False)):
    return (rect(cx - 2.5, top, 5, 112 - top + 20, "#94a3b8", 2) + sign("P-11", cx - 22, top - 34, 44)
            + rect(cx - 20, top + 4, 40, 18, "#111827", 9)
            + f'<circle cx="{cx - 10}" cy="{top + 13}" r="6" fill="{"#ef4444" if lit[0] else "#7f1d1d"}"/>'
            + f'<circle cx="{cx + 10}" cy="{top + 13}" r="6" fill="{"#ef4444" if lit[1] else "#7f1d1d"}"/>'
            + (f'<circle cx="{cx - 10}" cy="{top + 13}" r="11" fill="#ef4444" opacity="0.25"/>' if lit[0] else ""))


def q_barriers(lang):
    hy = 70
    p = [persp_road(hy, 180, 14, 230), _rails_persp(hy, 118)]
    l, r = road_x(hy, 124, 180, 14, 230)
    p += [rect(r + 6, 96, 8, 32, "#475569", 2), _barrier(r + 10, 100, 186, 70)]
    p += [_lights(r + 58, 70)]
    p += [handlebars()]
    return frame(L(lang, "A level crossing: the half-barrier is coming down and a red light flashes", "Paso a nivel: la semibarrera está bajando y parpadea una luz roja"), "".join(p))


def q_no_barriers(lang):
    hy = 70
    p = [persp_road(hy, 180, 14, 230), _rails_persp(hy, 118)]
    l, r = road_x(hy, 124, 180, 14, 230)
    p += [post(r + 40, 92, 150), sign("P-11", r + 18, 66, 44)]
    p += [handlebars()]
    return frame(L(lang, "A level crossing without barriers or lights", "Paso a nivel sin barreras ni semáforos"), "".join(p))
