# -*- coding: utf-8 -*-
"""Original SVG drawings for Category AM, Topic 4 (priority), EN/ES. No third-party artwork is used.
Seven study figures are shared with Category B Topic 4 and A1/A2 Topic 4 (signs, the right-hand rule, the box
junction, turning across pedestrians and cyclists, narrow stretches, emergency vehicles, the police order to stop);
the order in a narrow stretch is redrawn to mark the AM vehicles, and the question pictures are drawn for mopeds."""

from svgkit import NAVY, TEAL, AMBER, RED, SLATE, INK, svg, txt, lines  # noqa: F401
from qpics import (L, frame, rect, line, W, H, MUTED, ASPH, GRASS, YOU, GOOD, moped_top, car_top, bus_top, quad_top,
                   bike_top, arrow, tag, sign, post, persp_road, road_x, handlebars)
from ..b04.diagrams import priority_signs, right_rule, blocking_box, vulnerable_turn, narrowing, emergency_signals  # noqa: F401  (shared with Topic B4)
from ..a04.diagrams import police_stop  # noqa: F401  (shared with Topic A4)
from ..b10.diagrams import badge

M = 0.5     # moped size in the question pictures
AM_COL, AM_BG, BAR_BG = "#d97706", "#fef3c7", "#e2e8f0"
PAVE = "#e5e7eb"
DIRT = "#b08a57"
GREY = "#64748b"


# ---------------------------------------------------------------- D1 order of priority in a narrow stretch, AM vehicles marked
def narrow_order_am(lang):
    rows = {
        "en": ["Special vehicles and special transport over the set masses or dimensions",
               "Vehicle combinations (except those in 4)",
               "Animal-drawn vehicles",
               "Cars towing a trailer up to 750 kg MMA, motorhomes",
               "Buses",
               "Lorries, tractor units and large vans",
               "Cars, car-derived vans, adaptable mixed vehicles",
               "Special vehicles within the limits, quadricycles, light quadricycles",
               "Three-wheeled vehicles, motorcycles with sidecar, three-wheeled mopeds",
               "Motorcycles, two-wheeled mopeds, bicycles"],
        "es": ["Especiales y transporte especial que exceden masas o dimensiones",
               "Conjuntos de vehículos (salvo los del punto 4)",
               "Vehículos de tracción animal",
               "Turismos con remolque de hasta 750 kg de MMA, autocaravanas",
               "Autobuses",
               "Camiones, tractocamiones y furgones",
               "Turismos, derivados de turismo, mixtos adaptables",
               "Especiales que no exceden los límites, cuadriciclos y cuadriciclos ligeros",
               "Vehículos de tres ruedas, motos con sidecar, ciclomotores de tres ruedas",
               "Motocicletas, ciclomotores de dos ruedas y bicicletas"],
    }[lang]
    p = [txt(48, 20, L(lang, "▲ Goes first: harder to manoeuvre", "▲ Pasa primero: mayor dificultad de maniobra"), 12, 800, INK)]
    top, rh = 30, 27
    for i, label in enumerate(rows):
        y = top + i * rh
        am = i >= 7
        w = 660 - i * 24
        p.append(rect(48, y, w, rh - 5, AM_BG if am else BAR_BG, 6, AM_COL if am else None, 1.5))
        p.append(badge(28, y + (rh - 5) / 2, i + 1, AM_COL if am else NAVY))
        p.append(txt(58, y + 15.5, label, 11.5, 800 if am else 600, INK))
    yb = top + 10 * rh
    p.append(txt(48, yb + 14, L(lang, "▼ Gives way and reverses", "▼ Cede el paso y retrocede"), 12, 800, INK))
    p.append(txt(712, yb + 14, L(lang, "AM: light quadricycle 8 · three-wheeled moped 9 · two-wheeled moped 10",
                                 "AM: cuatriciclo ligero 8 · ciclomotor de tres ruedas 9 · de dos ruedas 10"), 10.5, 800, "#b45309", "end"))
    p.append(lines(48, yb + 38, L(lang, ["Same step, or a type not on the list: the one that would have to reverse further goes first;",
                                         "if that is equal, the one with the greater width, length or MMA."],
                                        ["Mismo puesto o tipo no enumerado: pasa el que tuviera que dar marcha atrás mayor distancia;",
                                         "si es igual, el de mayor anchura, longitud o masa máxima autorizada."]), 11, 600, SLATE, "start", 15))
    return svg(720, yb + 66, "".join(p), L(lang, "Order of priority in a narrow stretch without signs", "Orden de preferencia en un estrechamiento sin señalizar"))


# ---------------------------------------------------------------- question pictures: junctions seen from above
VX, HY = (140, 180, 220), (80, 110, 140)      # the vertical road's edges and centre; the horizontal road's


def _dashes_v(x, y0, y1):
    return "".join(rect(x - 1.5, y, 3, 12, "#fff") for y in range(int(y0) + 3, int(y1) - 6, 22))


def _dashes_h(y, x0, x1):
    return "".join(rect(x, y - 1.5, 12, 3, "#fff") for x in range(int(x0) + 3, int(x1) - 6, 22))


def _junction(south=True, north=True, west=True, east=True, east_fill=ASPH, ground=GRASS):
    """A crossroads seen from above: a road up the picture (lanes either side of x = 180) and a road across it
    (lanes either side of y = 110). Arms can be left out to make a T; east_fill paints the east arm (e.g. dirt)."""
    out = [rect(0, 0, W, H, ground), rect(VX[0], HY[0], VX[2] - VX[0], HY[2] - HY[0], ASPH)]
    if north:
        out += [rect(VX[0], 0, 80, HY[0], ASPH), _dashes_v(180, 0, HY[0])]
    if south:
        out += [rect(VX[0], HY[2], 80, H - HY[2], ASPH), _dashes_v(180, HY[2], H)]
    if west:
        out += [rect(0, HY[0], VX[0], 60, ASPH), _dashes_h(110, 0, VX[0])]
    if east:
        out += [rect(VX[2], HY[0], W - VX[2], 60, east_fill)]
        out += [_dashes_h(110, VX[2], W)] if east_fill == ASPH else [f'<circle cx="{236 + (i * 37) % 118}" cy="{86 + (i * 13) % 48}" r="1.8" fill="#7c5a2e"/>' for i in range(22)]
    return "".join(out)


def _you(y=186, s=M):
    return moped_top(200, y, YOU, 0, s)


def _ped(cx, cy, color=TEAL, angle=0):
    return f'<g transform="translate({cx} {cy}) rotate({angle})"><ellipse cx="0" cy="0" rx="9" ry="5" fill="{color}"/><circle cx="0" cy="0" r="4.5" fill="#1e293b"/></g>'


def q_give_way(lang):
    p = [_junction(north=False)]
    p += [rect(x, HY[2] + 4, 6, 3, "#fff") for x in range(182, 218, 11)]
    p += [post(244, 150, 196), sign("R-1", 226, 142, 36), _you()]
    p += [car_top(70, 125, GREY, 90), tag(70, 166, "1"), car_top(300, 95, "#94a3b8", -90), tag(300, 56, "2")]
    return frame(L(lang, "A moped at a give-way sign at a T-junction; vehicle 1 comes from the left, vehicle 2 from the right",
                         "Un ciclomotor ante un ceda el paso en un cruce en T; el vehículo 1 viene por la izquierda y el 2 por la derecha"), "".join(p))


def q_stop(lang):
    hy = 70
    p = [persp_road(hy, 180, 40, 300), rect(0, hy + 2, W, 14, ASPH)]
    l, r = road_x(hy, 160, 180, 40, 300)
    p += [rect(l + 8, 156, r - l - 16, 6, "#fff"), post(318, 84, 150), sign("R-2", 290, 40, 56), handlebars()]
    return frame(L(lang, "A STOP sign before an empty crossroad, seen from a moped", "Una señal de STOP ante un cruce vacío, vista desde un ciclomotor"), "".join(p))


def q_right_car(lang):
    p = [_junction(), _you(), car_top(286, 95, GREY, -90)]
    return frame(L(lang, "A junction without signs: a car comes from the moped’s right", "Intersección sin señales: un turismo llega por la derecha del ciclomotor"), "".join(p))


def q_three(lang):
    p = [_junction(), _you(), car_top(286, 95, GREY, -90), tag(286, 56, "1"), car_top(74, 125, "#94a3b8", 90), tag(74, 166, "2")]
    return frame(L(lang, "A junction without signs: you from below, vehicle 1 from your right, vehicle 2 from your left",
                         "Intersección sin señales: tú desde abajo, el vehículo 1 por tu derecha y el 2 por tu izquierda"), "".join(p))


def q_dirt(lang):
    p = [_junction(west=False, east_fill=DIRT), _you(), car_top(292, 98, GREY, -90)]
    return frame(L(lang, "A paved road crossed by a dirt track; a car comes along the track from the right",
                         "Una vía pavimentada cruzada por un camino de tierra; un turismo llega por el camino desde la derecha"), "".join(p))


def q_tram(lang):
    p = [_junction(), rect(0, 113, W, 2, "#94a3b8"), rect(0, 131, W, 2, "#94a3b8"), _you()]
    p += [rect(20, 112, 100, 22, "#dc2626", 6), rect(26, 116, 88, 14, "#fecaca", 3)]
    p += [rect(30 + i * 22, 117, 16, 12, "#7f1d1d", 2) for i in range(4)]
    return frame(L(lang, "A tram approaching a junction without signs from the moped’s left", "Un tranvía se acerca por la izquierda del ciclomotor a una intersección sin señales"), "".join(p))


def q_roundabout(lang):
    cx, cy = 180, 92
    p = [rect(0, 0, W, H, GRASS), rect(150, 100, 60, 120, ASPH), rect(0, 66, 360, 52, ASPH)]
    p += [f'<circle cx="{cx}" cy="{cy}" r="80" fill="{ASPH}"/>', f'<circle cx="{cx}" cy="{cy}" r="36" fill="#86a96b" stroke="#fff" stroke-width="3"/>']
    p += [moped_top(196, 196, YOU, 0, 0.42), car_top(124, 142, GREY, 135, 0.9)]
    return frame(L(lang, "A moped about to enter a roundabout; a car is already going round it towards the moped’s entry",
                         "Un ciclomotor a punto de entrar en una glorieta; un turismo ya circula por ella hacia su entrada"), "".join(p))


def _light(x, y, lit="g"):
    cols = {"r": ("#ef4444", "#3f1d1d", "#3f1d1d"), "g": ("#3f1d1d", "#3f1d1d", "#22c55e")}[lit]
    return (post(x + 9, y + 50, y + 90) + rect(x, y, 18, 50, "#111827", 4)
            + "".join(f'<circle cx="{x + 9}" cy="{y + 9 + i * 16}" r="5.5" fill="{c}"/>' for i, c in enumerate((cols[0], "#3f3a1d", cols[2]))))


def q_box(lang):
    p = [_junction()]
    grid = "".join(line(VX[0] + i * 20, HY[0], VX[0] + i * 20 - 60, HY[2], "#facc15", 2) + line(VX[0] + i * 20 - 60, HY[0], VX[0] + i * 20, HY[2], "#facc15", 2) for i in range(8))
    p += [f'<clipPath id="am04box"><rect x="{VX[0]}" y="{HY[0]}" width="80" height="60"/></clipPath><g clip-path="url(#am04box)">{grid}</g>']
    p += [rect(VX[0], HY[0], 80, 60, "none", 0, "#facc15", 3)]
    p += [car_top(200, 6, GREY), car_top(200, 56, "#94a3b8"), _you(), _light(236, 150, "g")]
    return frame(L(lang, "A yellow criss-cross box at a junction; the moped’s light is green but cars are queued just after the junction",
                         "Cuadrícula amarilla en una intersección; el semáforo del ciclomotor está en verde, pero hay coches parados justo después del cruce"), "".join(p))


def q_turn_ped(lang):
    p = [_junction(ground=PAVE), _you(), _ped(262, 92, TEAL, 0), _ped(268, 128, "#7c3aed", 0)]
    p += [f'<path d="M200 156 Q 204 124 236 124 L 320 124" fill="none" stroke="{YOU}" stroke-width="3" stroke-dasharray="7 5"/>', arrow(318, 124, 334, 124, YOU, 3, 9)]
    return frame(L(lang, "A moped turning right into a street that two pedestrians are crossing, with no pedestrian crossing",
                         "Un ciclomotor gira a la derecha hacia una calle que cruzan dos peatones, sin paso de peatones"), "".join(p))


def q_turn_bike(lang):
    p = [_junction(), rect(VX[2], HY[2], 18, H - HY[2], "#15803d"), rect(VX[2], 0, 18, HY[0], "#15803d")]
    p += [moped_top(200, 196, YOU, 0, M), bike_top(229, 164, "#7c3aed", 0, 0.36)]
    p += [f'<path d="M200 166 Q 204 126 244 126 L 320 126" fill="none" stroke="{YOU}" stroke-width="3" stroke-dasharray="7 5"/>', arrow(318, 126, 334, 126, YOU, 3, 9)]
    return frame(L(lang, "A moped about to turn right across a cycle lane where a cyclist rides straight on",
                         "Un ciclomotor va a girar a la derecha cruzando un carril bici por el que un ciclista sigue recto"), "".join(p))


def _narrow_view(code):
    hy = 70
    p = [persp_road(hy, 180, 26, 300)]
    # the road narrows to one lane at a small bridge ahead
    p += [rect(120, hy + 14, 120, 16, "#94a3b8"), rect(150, hy + 10, 60, 24, ASPH), rect(146, hy + 6, 4, 28, "#e5e7eb"), rect(210, hy + 6, 4, 28, "#e5e7eb")]
    p += [post(318, 90, 156), sign(code, 290, 40, 56), handlebars()]
    return "".join(p)


def q_r6(lang):
    return frame(L(lang, "A narrow bridge ahead with a square blue sign, seen from a moped", "Un puente estrecho delante con una señal cuadrada azul, visto desde un ciclomotor"), _narrow_view("R-6"))


def q_r5(lang):
    return frame(L(lang, "A narrow bridge ahead with a round red-bordered sign, seen from a moped", "Un puente estrecho delante con una señal redonda de borde rojo, vista desde un ciclomotor"), _narrow_view("R-5"))


def _narrow_top():
    return (rect(0, 0, W, H, GRASS) + rect(110, 0, 140, 64, ASPH) + rect(110, 156, 140, 64, ASPH)
            + f'<polygon points="110,64 250,64 214,84 146,84" fill="{ASPH}"/><polygon points="146,136 214,136 250,156 110,156" fill="{ASPH}"/>'
            + rect(146, 84, 68, 52, ASPH) + rect(140, 84, 6, 52, "#9ca3af") + rect(214, 84, 6, 52, "#9ca3af"))


def q_narrow_bus(lang):
    p = [_narrow_top(), bus_top(180, 34, "#0f766e", 180, 0.9), moped_top(190, 184, YOU, 0, M)]
    return frame(L(lang, "A narrow stretch without signs: a bus and a moped reach it at the same time from opposite ends",
                         "Un estrechamiento sin señales: un autobús y un ciclomotor llegan a la vez por extremos opuestos"), "".join(p))


def q_narrow_quad(lang):
    p = [_narrow_top(), moped_top(180, 36, GREY, 180, M), quad_top(186, 186, YOU, 0, 0.5)]
    return frame(L(lang, "A narrow stretch without signs: a light quadricycle and a two-wheeled moped reach it at the same time",
                         "Un estrechamiento sin señales: un cuatriciclo ligero y un ciclomotor de dos ruedas llegan a la vez"), "".join(p))


def _flash(cx, cy, color):
    return f'<circle cx="{cx}" cy="{cy}" r="10" fill="{color}" opacity="0.35"/><circle cx="{cx}" cy="{cy}" r="3.6" fill="{color}"/>'


def _ordinary_top():
    return (rect(0, 0, W, H, GRASS) + rect(90, 0, 180, H, ASPH) + rect(104, 0, 3, H, "#fff") + rect(253, 0, 3, H, "#fff") + _dashes_v(180, 0, H))


def q_police(lang):
    p = [_ordinary_top(), moped_top(218, 64, YOU, 0, M), car_top(218, 166, "#1e3a8a", 0, 1.1)]
    p += [rect(208, 160, 20, 6, "#60a5fa", 2), _flash(212, 163, "#3b82f6"), _flash(224, 163, "#3b82f6")]
    p += [line(212, 138, 206, 124, RED, 2.6), line(218, 138, 218, 122, RED, 2.6), line(224, 138, 230, 124, RED, 2.6), _flash(218, 141, RED)]
    return frame(L(lang, "A police car behind a moped, with blue lights and a red light flashing forward", "Un coche de policía detrás de un ciclomotor, con luces azules y una luz roja que destella hacia delante"), "".join(p))


def q_ambulance(lang):
    p = [_ordinary_top(), moped_top(218, 70, YOU, 0, M), car_top(218, 168, "#f8fafc", 0, 1.15, 28, 54)]
    p += [rect(211, 172, 14, 4, RED), rect(216, 167, 4, 14, RED), _flash(210, 146, "#3b82f6"), _flash(226, 146, "#3b82f6")]
    return frame(L(lang, "An ambulance with blue lights and siren coming up behind a moped", "Una ambulancia con luces azules y sirena se acerca por detrás de un ciclomotor"), "".join(p))


def q_platform_ped(lang):
    p = [rect(0, 0, W, H, "#d6d3d1"), rect(0, 0, 34, H, "#cbd5e1"), rect(326, 0, 34, H, "#cbd5e1")]
    p += [rect(x, y, 22, 10, "#c4bfba", 2) for x in range(40, 320, 30) for y in range(6, H, 18)]
    p += [f'<circle cx="{x}" cy="{y}" r="5" fill="#57534e"/>' for x in (70, 290) for y in (30, 110, 190)]
    p += [moped_top(196, 176, YOU, 0, M), _ped(186, 84, TEAL, 90), arrow(196, 70, 230, 70, MUTED, 2, 7)]
    return frame(L(lang, "A pedestrian crossing a single-platform street in front of a moped, away from any crossing",
                         "Un peatón cruza una calle de plataforma única delante de un ciclomotor, lejos de cualquier paso"), "".join(p))
