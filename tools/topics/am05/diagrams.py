# -*- coding: utf-8 -*-
"""Original SVG drawings for Category AM, Topic 5 (manoeuvres), EN/ES. No third-party artwork is used.
Four study figures are shared with other courses (arm signals from A1/A2 Topic 5; the cyclist overtaking, turning
positions and the three kinds of standing still from Category B Topic 5); the question pictures are drawn for mopeds."""

from svgkit import NAVY, TEAL, AMBER, RED, SLATE, INK, svg, txt, lines  # noqa: F401
from qpics import (L, frame, rect, line, chip, W, H, MUTED, ASPH, GRASS, YOU, GOOD, road_v, moped_top, car_top, bus_top,
                   quad_top, arrow, tag, sign, post, painted, persp_road, road_x, handlebars, car_rear)
from ..a05.diagrams import rider_arm_signals, _rider_rear  # noqa: F401  (shared with Topic A5)
from ..b05.diagrams import overtake_cyclist, turn_positions, immobilisations  # noqa: F401  (shared with Topic B5)

M = 0.5     # moped size in the question pictures
PAVE = "#e5e7eb"
KERB = "#9ca3af"
HOUSE = "#cbd5e1"
GREY = "#64748b"
YEL = "#facc15"


# ---------------------------------------------------------------- question pictures: arm signals
def _arm_pic(pose, lang):
    return frame(L(lang, "A moped rider seen from behind making an arm signal", "Un ciclomotorista visto desde atrás haciendo una señal con el brazo"),
                 rect(0, 0, W, 196, "#e0f2fe") + rect(0, 196, W, 24, ASPH) + _rider_rear(196, 206, pose))


def q_arm_right(lang):
    return _arm_pic("right", lang)


def q_arm_left(lang):
    return _arm_pic("left", lang)


def q_arm_slow(lang):
    return _arm_pic("slow", lang)


# ---------------------------------------------------------------- question pictures: roads seen from above
def _ordinary(solid=False, sh=24):
    """An ordinary two-way road running up the picture, with shoulders; returns the drawing and the x of the edges."""
    xs = [80, 80 + sh, 180, 280 - sh, 280]
    return road_v(xs, 0, H, ["edge", "solid" if solid else "dash", "edge"]), xs


def q_left_turn(lang):
    road, xs = _ordinary(sh=30)
    p = [road, rect(0, 50, xs[0], 50, ASPH), rect(xs[0], 50, xs[1] - xs[0], 50, ASPH)]
    p += [moped_top((xs[3] + xs[4]) / 2, 150, YOU, 0, M, ghost=True), tag((xs[3] + xs[4]) / 2 + 26, 150, "1")]
    p += [moped_top(196, 150, YOU, -20, M, ghost=True), tag(170, 150, "2")]
    p += [f'<path d="M180 116 Q 150 76 70 76" fill="none" stroke="{MUTED}" stroke-width="2.5" stroke-dasharray="6 5"/>', arrow(76, 76, 60, 76, MUTED, 2.5, 8)]
    return frame(L(lang, "Out of town, a moped wants to turn left into a side road: position 1 on the right-hand shoulder, position 2 next to the centre line",
                         "Fuera de poblado, un ciclomotor quiere girar a la izquierda hacia un camino: posición 1 en el arcén derecho, posición 2 junto a la línea central"), "".join(p))


def _gap(x1, x2, y, color=NAVY):
    return line(x1, y, x2, y, color, 2.5) + line(x1, y - 6, x1, y + 6, color, 2.5) + line(x2, y - 6, x2, y + 6, color, 2.5)


def q_overtake_gap(lang):
    road, xs = _ordinary()
    p = [road, car_top(232, 120, GREY), moped_top(160, 104, YOU, 0, M)]
    p += [_gap(173, 218, 150), txt(196, 172, "?", 20, 800, NAVY, "middle")]
    return frame(L(lang, "A moped overtaking a car on an ordinary road out of town; the side gap is marked", "Un ciclomotor adelanta a un turismo en una carretera convencional; se marca la separación lateral"), "".join(p))


def q_overtaken_solid(lang):
    road, xs = _ordinary(solid=True, sh=18)
    p = [road, moped_top(250, 96, YOU, 0, M), car_top(160, 112, GREY), arrow(160, 80, 160, 40, GREY, 2.5, 8)]
    return frame(L(lang, "On a road with a continuous centre line, a car overtakes a moped by crossing the line", "En una vía con línea continua, un turismo adelanta a un ciclomotor cruzando la línea"), "".join(p))


def q_junction_overtake(lang):
    p = [rect(0, 0, W, H, GRASS), rect(130, 0, 100, H, ASPH), rect(0, 80, W, 56, ASPH)]
    p += ["".join(rect(178.5, y, 3, 12, "#fff") for y in range(4, 76, 22)), "".join(rect(178.5, y, 3, 12, "#fff") for y in range(142, H, 22))]
    p += [sign("R-1", 30, 140, 34), sign("R-1", 296, 40, 34)]
    p += [moped_top(205, 108, YOU, 0, M), car_top(155, 150, GREY), arrow(155, 120, 155, 60, GREY, 2.5, 8)]
    return frame(L(lang, "At a junction where the side roads have give-way signs, a car overtakes a moped", "En una intersección donde las vías laterales tienen ceda el paso, un turismo adelanta a un ciclomotor"), "".join(p))


def _rails_h(y):
    out = [rect(0, y, W, 22, "#a8a29e")]
    out += [rect(x, y + 1, 6, 20, "#78716c") for x in range(2, W, 13)]
    return "".join(out) + rect(0, y + 5, W, 3, "#44403c") + rect(0, y + 14, W, 3, "#44403c")


def q_level_crossing(lang):
    road, xs = _ordinary(sh=18)
    p = [road, _rails_h(30), moped_top(250, 120, YOU, 0, M), car_top(250, 196, GREY), post(318, 120, 196), sign("P-8", 296, 86, 44)]
    return frame(L(lang, "A moped approaching a level crossing, with a car behind it", "Un ciclomotor se acerca a un paso a nivel con un turismo detrás"), "".join(p))


def _zebra(y, x0, x1):
    return "".join(rect(x, y, 10, 30, "#fff") for x in range(int(x0) + 4, int(x1) - 8, 18))


def q_zebra(lang):
    p = [road_v([60, 180, 300], 0, H, ["dash"], PAVE), rect(0, 0, 52, H, HOUSE), rect(52, 0, 8, H, KERB), rect(300, 0, 8, H, KERB), rect(308, 0, 52, H, HOUSE)]
    p += [_zebra(40, 60, 300), moped_top(250, 120, YOU, 0, M), car_top(250, 196, GREY)]
    return frame(L(lang, "A moped near a pedestrian crossing, with a car behind it", "Un ciclomotor cerca de un paso de peatones, con un turismo detrás"), "".join(p))


def q_bus_stop(lang):
    p = [road_v([60, 180, 300], 0, H, ["dash"], PAVE), rect(0, 0, 52, H, HOUSE), rect(52, 0, 8, H, KERB), rect(300, 0, 8, H, KERB), rect(308, 0, 52, H, HOUSE)]
    p += [rect(272, 30, 28, 90, "none", 0, YEL, 2), painted(286, 128, "BUS", 11, 0)]
    p += [bus_top(278, 76, "#0f766e", 0, 0.9), f'<circle cx="264" cy="40" r="5" fill="{AMBER}"/><circle cx="264" cy="40" r="10" fill="{AMBER}" opacity="0.3"/>']
    p += [moped_top(250, 186, YOU, 0, M)]
    return frame(L(lang, "In town, a bus at a signed stop flashes its left indicator to pull out; a moped is coming up behind",
                         "En poblado, un autobús en una parada señalizada pone el intermitente izquierdo para salir; un ciclomotor se acerca por detrás"), "".join(p))


def q_uturn(lang):
    road, xs = _ordinary(solid=True, sh=18)
    p = [road, moped_top(240, 170, YOU, 0, M)]
    p += [f'<path d="M232 140 Q 230 90 180 90 Q 130 90 128 140" fill="none" stroke="{MUTED}" stroke-width="2.5" stroke-dasharray="6 5"/>', arrow(128, 132, 128, 150, MUTED, 2.5, 8)]
    return frame(L(lang, "A moped rider thinking of turning round on a road with a continuous centre line", "Un ciclomotorista piensa en cambiar de sentido en una vía con línea continua"), "".join(p))


def q_reverse(lang):
    p = [rect(0, 0, W, H, GRASS), rect(0, 40, W, 130, ASPH), "".join(rect(x, 97.5, 14, 3, "#fff") for x in range(4, W, 26)), rect(0, 170, W, 16, PAVE), rect(0, 168, W, 3, KERB)]
    p += [car_top(96, 155, GREY, 90, 0.95), car_top(262, 155, "#94a3b8", 90, 0.95), quad_top(276, 120, YOU, 90, 0.42)]
    p += [f'<path d="M252 124 Q 212 128 196 150" fill="none" stroke="{YOU}" stroke-width="2.5" stroke-dasharray="6 5"/>', arrow(200, 144, 194, 154, YOU, 2.5, 8)]
    return frame(L(lang, "A light quadricycle about to reverse into a parking space between two cars", "Un cuatriciclo ligero va a entrar marcha atrás en un hueco entre dos coches"), "".join(p))


def q_park_out(lang):
    road, xs = _ordinary(sh=26)
    p = [road, rect(xs[4], 0, 80, H, "#d6c7a1")]
    p += [moped_top(318, 120, YOU, 0, M, ghost=True), tag(344, 120, "1"), moped_top((xs[3] + xs[4]) / 2, 120, YOU, 0, M, ghost=True), tag((xs[3] + xs[4]) / 2 - 26, 120, "2")]
    return frame(L(lang, "Out of town: a moped parked off the road beyond the shoulder (1) or on the shoulder (2)", "Fuera de poblado: un ciclomotor estacionado fuera de la vía, más allá del arcén (1), o en el arcén (2)"), "".join(p))


def _kerb_street(mark):
    p = [rect(0, 0, W, H, PAVE), rect(0, 0, 60, H, HOUSE), rect(90, 0, 210, H, ASPH), rect(84, 0, 6, H, KERB), rect(300, 0, 6, H, KERB), rect(306, 0, 54, H, HOUSE)]
    p.append("".join(rect(193.5, y, 3, 12, "#fff") for y in range(4, H, 22)))
    if mark == "broken":
        p.append("".join(rect(296, y, 4, 16, YEL) for y in range(4, H, 28)))
    else:
        p.append(rect(296, 0, 4, H, YEL))
    return "".join(p)


def q_yellow_broken(lang):
    return frame(L(lang, "A moped next to the kerb where a broken yellow line is painted", "Un ciclomotor junto al bordillo donde hay pintada una línea amarilla discontinua"),
                 _kerb_street("broken") + moped_top(278, 110, YOU, 0, M))


def q_yellow_solid(lang):
    return frame(L(lang, "A moped next to the kerb where a continuous yellow line is painted", "Un ciclomotor junto al bordillo donde hay pintada una línea amarilla continua"),
                 _kerb_street("solid") + moped_top(278, 110, YOU, 0, M))


def q_pavement(lang):
    p = [rect(0, 0, W, H, PAVE), rect(0, 0, W, 50, HOUSE), rect(0, 150, W, 70, ASPH), rect(0, 144, W, 6, KERB)]
    p += [rect(x, 60, 26, 26, "#d6d3d1", 2) for x in range(10, W, 34)]
    p += [moped_top(110, 104, YOU, 90, M), f'<g transform="translate(250 104)"><ellipse rx="15" ry="8" fill="{TEAL}"/><circle r="7" fill="#1e293b"/></g>']
    p += [car_top(60, 186, GREY, 90), car_top(300, 186, "#94a3b8", 90)]
    return frame(L(lang, "A moped parked on a pavement, with a pedestrian walking along it", "Un ciclomotor estacionado en una acera por la que camina un peatón"), "".join(p))


def q_tunnel_jam(lang):
    hy = 70
    p = [rect(0, 0, W, H, "#1f2937"), f'<polygon points="60,{H} 300,{H} 196,{hy} 164,{hy}" fill="#374151"/>']
    p += [f'<circle cx="{x}" cy="34" r="5" fill="#fde68a"/>' for x in (40, 110, 180, 250, 320)]
    p += [car_rear(180, 150, 0.9), car_rear(176, 104, 0.5), handlebars()]
    return frame(L(lang, "Traffic stopped inside a tunnel, seen from a moped", "Tráfico detenido dentro de un túnel, visto desde un ciclomotor"), "".join(p))
