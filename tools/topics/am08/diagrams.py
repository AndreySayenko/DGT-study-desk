# -*- coding: utf-8 -*-
"""Original SVG drawings for Category AM, Topic 8 (signs), EN/ES. No third-party artwork is used. The study figures
are shared: the no-entry matrix, the advanced stop box and the guidance marks from A1/A2 Topic 8, and the vehicle
signs from A1/A2 Topic 6. The question pictures show a sign, a light or a marking as the rider meets it."""

from svgkit import NAVY, TEAL, AMBER, RED, SLATE, INK, txt  # noqa: F401
from qpics import (L, frame, rect, line, at, scooter, W, H, ASPH, GRASS, YOU, sign, post, persp_road, road_x, handlebars,
                   car_rear, SKY, tag)
from ..a08.diagrams import entry_matrix, advance_box, guide_marks  # noqa: F401  (shared with Topic A8)
from ..a06.diagrams import moto_plates, _sign as vsign  # noqa: F401  (shared with Topic A6)
from ..b08.diagrams import officer


# ---------------------------------------------------------------- helpers
def _roadside(code, en, es, w=78, hy=86):
    """The rider's view of a straight road with one sign on a post at the right-hand verge."""
    _, r = road_x(hy, 150)
    x = min(W - w - 8, r + 34)
    inner = persp_road(hy) + post(x + w / 2, 60, 170) + sign(code, x, 18, w) + handlebars()
    return lambda lang: frame(L(lang, en, es), inner)


def _big(code, en, es, w=110, bg="#e2e8f0", y=16):
    """One sign, light or marking drawn large in the middle of the picture."""
    inner = rect(0, 0, W, H, bg) + sign(code, W / 2 - w / 2, y, w)
    return lambda lang: frame(L(lang, en, es), inner)


# ---------------------------------------------------------------- signs met on the road
q_r105 = _roadside("R-105", "A sign at the entrance of a road", "Una señal a la entrada de una vía")
q_r102 = _roadside("R-102", "A sign at the entrance of a road", "Una señal a la entrada de una vía")
q_r104 = _roadside("R-104", "A sign at the entrance of a road", "Una señal a la entrada de una vía")
q_r407b = _roadside("R-407b", "A sign at the start of a track", "Una señal al comienzo de una vía")
q_s1 = _roadside("S-1", "A sign at the start of a road", "Una señal al comienzo de una vía", w=70)
q_r413 = _roadside("R-413", "A sign on an interurban road by day", "Una señal en una vía interurbana de día")
q_p29 = _roadside("P-29", "A warning sign on an interurban road", "Una señal de advertencia en una vía interurbana")
q_p28 = _roadside("P-28", "A warning sign on an interurban road", "Una señal de advertencia en una vía interurbana")
q_p19 = _roadside("P-19", "A warning sign on an interurban road", "Una señal de advertencia en una vía interurbana")
q_r305 = _roadside("R-305", "A sign on an interurban road", "Una señal en una vía interurbana")
q_r2 = _roadside("R-2", "A sign before a junction", "Una señal antes de una intersección", w=70)
q_s28 = _roadside("S-28", "A sign at the entrance of a street", "Una señal a la entrada de una calle", w=110)
q_s49 = _roadside("S-49", "A sign before a junction with traffic lights", "Una señal antes de una intersección con semáforo", w=70)

# ---------------------------------------------------------------- lights, agents, markings
q_flash_amber = _big("tl-flash-amber", "The traffic light ahead of you", "El semáforo que tienes delante", w=200, y=6)
q_arrow_green = _big("tl-arrow-green", "The traffic light ahead of you", "El semáforo que tienes delante", w=200, y=6)
q_hatch = _big("mk-hatch", "A marking on the road, seen from above", "Una marca en la calzada, vista desde arriba", w=150)


# ---------------------------------------------------------------- signs on vehicles
def q_v13(lang):
    p = [rect(0, 0, W, H, "#e2e8f0"), rect(0, 176, W, 44, ASPH)]
    p.append(at(scooter(c=INK, body="#64748b", rider=True), 190, 146, 1.5))
    p.append(rect(98, 104, 26, 32, "#16a34a", 3) + txt(111, 128, "L", 24, 900, "#fff", "middle"))
    return frame(L(lang, "A sign on the back of a moped", "Una señal en la parte trasera de un ciclomotor"), "".join(p))


def q_v2(lang):
    p = [persp_road(86), car_rear(180, 158, 1.5, "#e5e7eb"), vsign("V-2", 180, 72, lang), handlebars()]
    return frame(L(lang, "A works vehicle ahead of you, with this light on its roof", "Un vehículo de servicio delante de ti, con esta luz en el techo"), "".join(p))


def q_v1(lang):
    p = [persp_road(86), car_rear(180, 158, 1.5, "#e5e7eb"), vsign("V-1", 180, 76, lang), handlebars()]
    return frame(L(lang, "A vehicle ahead of you with this blue light on its roof", "Un vehículo delante de ti con esta luz azul en el techo"), "".join(p))


def q_agent_up(lang):
    """An agent facing you with one arm raised vertically."""
    p = [persp_road(96), at(officer(0, 0, [(-22, -8), (14, -112)]), 180, 150, 1.25), handlebars()]
    return frame(L(lang, "An agent in the middle of the junction ahead of you", "Un agente en el centro de la intersección que tienes delante"), "".join(p))


def q_agent_side(lang):
    """An agent with an arm out sideways, moving it up and down."""
    p = [persp_road(96), at(officer(0, 0, [(-22, -8), (52, -46)]), 170, 150, 1.25),
         line(256, 58, 256, 102, AMBER, 3, "5 4") + '<polygon points="249,60 263,60 256,48" fill="#b45309"/><polygon points="249,100 263,100 256,112" fill="#b45309"/>', handlebars()]
    return frame(L(lang, "An agent at the roadside moves the arm out sideways up and down", "Un agente al borde de la vía mueve el brazo extendido de arriba abajo"), "".join(p))
