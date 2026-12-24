# -*- coding: utf-8 -*-
"""Original SVG drawings for Category AM, Topic 7 (lights), EN/ES. No third-party artwork is used. Four study figures
are shared (beam tilt from A1/A2 Topic 7; overtaking, bend and dazzle figures from Category B Topic 7); the overview
of when to use each light and the question pictures are drawn for mopeds."""

from svgkit import NAVY, TEAL, AMBER, RED, SLATE, INK, svg, txt, lines  # noqa: F401
from qpics import (L, frame, rect, line, chip, at, scooter, W, H, MUTED, ASPH, GRASS, YOU, tag, sign, post, persp_road, road_x,
                   handlebars, car_rear, SKY)
from ..a07.diagrams import beam_tilt  # noqa: F401  (shared with Topic A7)
from ..b07.diagrams import overtake_dazzle, curve_dazzle, dazzled_view  # noqa: F401  (shared with Topic B7)

CARD = "#f8fafc"
EDGE = "#cbd5e1"
NIGHT = "#0f172a"
NIGHT_GROUND = "#1e293b"
BEAM = "#fde68a"


# ---------------------------------------------------------------- study figure: which light when, on a moped
def _icon_sun(cx, cy):
    rays = "".join(line(cx + 15 * c, cy + 15 * s, cx + 21 * c, cy + 21 * s, AMBER, 3)
                   for c, s in ((1, 0), (-1, 0), (0, 1), (0, -1), (0.7, 0.7), (-0.7, 0.7), (0.7, -0.7), (-0.7, -0.7)))
    return f'<circle cx="{cx}" cy="{cy}" r="10" fill="{AMBER}"/>' + rays


def _icon_moon(cx, cy):
    return f'<circle cx="{cx}" cy="{cy}" r="13" fill="#facc15"/><circle cx="{cx + 7}" cy="{cy - 5}" r="12" fill="{CARD}"/>'


def _icon_tunnel(cx, cy):
    return f'<path d="M{cx - 22} {cy + 14} L{cx - 22} {cy - 2} Q{cx} {cy - 26} {cx + 22} {cy - 2} L{cx + 22} {cy + 14} Z" fill="#475569"/><path d="M{cx - 12} {cy + 14} L{cx - 12} {cy} Q{cx} {cy - 14} {cx + 12} {cy} L{cx + 12} {cy + 14} Z" fill="#111827"/>'


def _icon_fog(cx, cy):
    return "".join(line(cx - 20 + 4 * (i % 2), cy - 12 + 8 * i, cx + 20 - 4 * (i % 2), cy - 12 + 8 * i, "#94a3b8", 4) for i in range(4))


def _icon_cloud(cx, cy):
    return (f'<circle cx="{cx - 8}" cy="{cy}" r="10" fill="#64748b"/><circle cx="{cx + 6}" cy="{cy - 5}" r="12" fill="#64748b"/>'
            f'<rect x="{cx - 18}" y="{cy}" width="36" height="10" rx="5" fill="#64748b"/>'
            + "".join(line(cx - 12 + 8 * i, cy + 16, cx - 15 + 8 * i, cy + 23, "#2563eb", 2.5) for i in range(4)))


def when_lights(lang):
    cards = [
        (_icon_sun, L(lang, ["By day,", "normal weather"], ["De día,", "tiempo normal"]),
         L(lang, ["No light is", "compulsory on a moped;", "dipped beam is", "strongly advised.", "Motorcycles: always."],
               ["En ciclomotor no es", "obligatoria ninguna;", "la de cruce es muy", "recomendable.", "Motocicletas: siempre."]), TEAL),
        (_icon_moon, L(lang, ["Night, lit road", "(or any town street)"], ["Noche, vía iluminada", "(o calle de poblado)"]),
         L(lang, ["Position + dipped.", "Main beam is not", "for well-lit roads."], ["Posición + cruce.", "La de carretera no", "es para vías iluminadas."]), NAVY),
        (_icon_moon, L(lang, ["Night, out of town,", "poorly lit road"], ["Noche, interurbana", "mal iluminada"]),
         L(lang, ["Above 40 km/h:", "main beam", "(if fitted).", "Dipped whenever you", "could dazzle anyone."], ["Más de 40 km/h:", "luz de carretera", "(si la tiene).", "Cruce siempre que", "puedas deslumbrar."]), NAVY),
        (_icon_tunnel, L(lang, ["Tunnel, any hour"], ["Túnel, a cualquier hora"]),
         L(lang, ["Lit: position +", "dipped. Poorly lit,", "above 40 km/h: main", "beam (if fitted)."], ["Iluminado: posición", "+ cruce. Mal", "iluminado, a más de", "40 km/h: carretera", "(si la tiene)."]), NAVY),
        (_icon_fog, L(lang, ["Fog, heavy rain,", "snow, dust, smoke"], ["Niebla, lluvia intensa,", "nieve, polvo, humo"]),
         L(lang, ["By day too: dipped", "beam (or main beam).", "Fog lights: only on", "vehicles fitted with", "them."], ["También de día: cruce", "(o carretera).", "Antiniebla: solo los", "vehículos que las", "llevan."]), AMBER),
    ]
    p = []
    for i, (icon, title, body, col) in enumerate(cards):
        x = 8 + i * 142
        p.append(rect(x, 8, 134, 226, CARD, 12, EDGE, 1.5) + rect(x, 8, 134, 6, col, 3))
        p.append(icon(x + 67, 52))
        p.append(lines(x + 67, 96, title, 12, 800, INK, "middle", 15))
        p.append(lines(x + 67, 150, body, 11, 600, SLATE, "middle", 15))
    p.append(txt(360, 256, L(lang, "Also by day, every vehicle: dipped beam on reversible, temporary extra and contraflow lanes.",
                             "También de día, todos los vehículos: cruce en carriles reversibles, adicionales circunstanciales y en sentido contrario."), 11.5, 700, INK, "middle"))
    return svg(720, 268, "".join(p), L(lang, "Which light to use on a moped", "Qué luz usar en el ciclomotor"))


# ---------------------------------------------------------------- study figure: the lights of a two-wheeled moped
def moped_lights(lang):
    S, OX, OY = 2.6, 200, 168

    def P(x, y):
        return OX + S * x, OY + S * y

    p = [rect(8, 8, 380, 314, CARD, 12, EDGE, 1.5), line(30, OY + S * 30, 366, OY + S * 30, "#94a3b8", 3)]
    p.append(at(scooter(c="#334155", body="#94a3b8"), OX, OY, S))
    hx, hy = P(40, -23)
    p.append(f'<circle cx="{hx}" cy="{hy}" r="9" fill="#fef9c3" stroke="#334155" stroke-width="2"/>')
    fx, fy = P(41, -15)
    p.append(f'<circle cx="{fx}" cy="{fy}" r="4.5" fill="#fff" stroke="#334155" stroke-width="1.5" stroke-dasharray="2 2"/>')
    ix, iy = P(37, -32)
    p.append(rect(ix, iy - 4, 12, 8, AMBER, 2, "#334155", 1.2, ' stroke-dasharray="2 2"'))
    tx, ty = P(-52, -2)
    p.append(rect(tx - 6, ty - 8, 9, 12, RED, 2))
    rx, ry = P(-50, 7)
    p.append(rect(rx - 7, ry - 4, 8, 9, "#b91c1c", 2) + rect(rx - 14, ry + 5, 12, 22, "#fff", 2, "#334155", 1.5))
    p.append(rect(tx - 4, ty - 17, 9, 6, AMBER, 2, "#334155", 1.2, ' stroke-dasharray="2 2"'))
    s1x, s1y = P(-38, 2)
    p.append(rect(s1x - 6, s1y - 3, 12, 6, AMBER, 3))
    s2x, s2y = P(33, 2)
    p.append(rect(s2x - 6, s2y - 3, 12, 6, AMBER, 3))
    for n, (x, y) in enumerate([(hx + 26, hy + 2), (fx + 22, fy + 16), (ix - 2, iy - 22), (tx - 24, ty - 6),
                                (rx - 34, ry + 4), (rx - 34, ry + 30), (s1x, s1y + 30)], 1):
        p.append(tag(x, y, str(n)))
    req = L(lang, ["Dipped beam (white)", "", "", "Rear position light + brake light (red)", "Rear reflector (red, not triangular)", "", "Side reflectors (amber)"],
                  ["Luz de cruce (blanca)", "", "", "Luz de posición trasera + de freno (rojas)", "Catadióptrico trasero (rojo, no triangular)", "", "Catadióptricos laterales (ámbar)"])
    opt = L(lang, ["Main beam, same headlamp (white)", "Front position light (white)", "Indicators (amber), front and rear", "", "", "Rear number-plate light", ""],
                  ["Luz de carretera, en el mismo faro (blanca)", "Luz de posición delantera (blanca)", "Intermitentes (ámbar), delante y detrás", "", "", "Luz de la placa de matrícula", ""],)
    y = 32
    p.append(txt(410, y, L(lang, "COMPULSORY", "OBLIGATORIAS"), 12, 800, RED))
    y += 22
    for n in (1, 4, 5, 7):
        p.append(tag(420, y - 4, str(n)) + txt(440, y, req[n - 1], 12, 600, INK))
        y += 24
    y += 6
    p.append(txt(410, y, L(lang, "OPTIONAL (dashed)", "OPCIONALES (discontinuas)"), 12, 800, TEAL))
    y += 22
    for n in (1, 2, 3, 6):
        p.append(tag(420, y - 4, str(n)) + txt(440, y, opt[n - 1], 12, 600, INK))
        y += 24
    p.append(lines(410, y + 4, L(lang, ["Pedals that do not fold away: reflectors on them.", "Light quadricycles and three-wheelers: front position",
                                         "light compulsory too; indicators if the body is closed."],
                                  ["Pedales no retráctiles: catadióptricos en ellos.", "Cuadriciclos ligeros y de 3 ruedas: también posición",
                                   "delantera; intermitentes si la carrocería es cerrada."]), 11, 600, SLATE, "start", 15))
    return svg(720, 330, "".join(p), L(lang, "The lights of a two-wheeled moped", "Las luces de un ciclomotor de dos ruedas"))


# ---------------------------------------------------------------- question pictures (the rider's view)
def _night_road(hy=86, top_w=12, bot_w=210):
    return persp_road(hy, 180, top_w, bot_w, "#334155", NIGHT, NIGHT_GROUND)


def _beam(hy, reach, spread=1.0, color=BEAM, op=0.35):
    """A headlight pool on the road, reaching up to y = reach."""
    l1, r1 = road_x(hy, H, 180, 12, 210)
    l2, r2 = road_x(hy, reach, 180, 12, 210)
    return f'<polygon points="{l1 + 40},{H} {r1 - 40},{H} {r2 - 2},{reach} {l2 + 2},{reach}" fill="{color}" opacity="{op}"/>'


def _headlights(cx, cy, s=1.0, glare=True):
    g = f'<circle cx="{cx}" cy="{cy}" r="{30 * s}" fill="#fef9c3" opacity="0.35"/>' if glare else ""
    return g + f'<circle cx="{cx - 9 * s}" cy="{cy}" r="{5 * s}" fill="#fff"/><circle cx="{cx + 9 * s}" cy="{cy}" r="{5 * s}" fill="#fff"/>'


def q_day(lang):
    return frame(L(lang, "Riding a moped by day in clear weather on an interurban road", "Circulando en ciclomotor de día y con buen tiempo por una vía interurbana"),
                 persp_road(86) + f'<circle cx="300" cy="34" r="16" fill="{AMBER}"/>' + handlebars())


def q_tunnel(lang):
    hy = 90
    p = [persp_road(hy)]
    p.append(f'<path d="M70 {hy + 20} L70 {hy - 30} Q180 {hy - 96} 290 {hy - 30} L290 {hy + 20} Z" fill="#78716c"/>')
    p.append(f'<path d="M120 {hy + 20} L120 {hy - 10} Q180 {hy - 56} 240 {hy - 10} L240 {hy + 20} Z" fill="#111827"/>')
    p.append(post(322, 70, 150) + sign("S-5", 304, 34, 36))
    p.append(handlebars())
    return frame(L(lang, "A moped approaching the entrance of a tunnel by day, with the Tunnel sign", "Un ciclomotor se acerca de día a la boca de un túnel con la señal de túnel"), "".join(p))


def q_reversible(lang):
    p = [persp_road(92, 180, 40, 330)]
    p.append(rect(40, 20, 280, 12, "#475569", 2) + post(44, 20, 120) + post(316, 20, 120))
    p.append(rect(90, 32, 40, 32, "#111827", 4) + f'<path d="M102 40 L118 56 M118 40 L102 56" stroke="{RED}" stroke-width="5" stroke-linecap="round"/>')
    p.append(rect(160, 32, 40, 32, "#111827", 4) + f'<path d="M180 38 L180 58 M172 50 L180 58 L188 50" stroke="#22c55e" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    p.append(rect(230, 32, 40, 32, "#111827", 4) + f'<path d="M250 38 L250 58 M242 50 L250 58 L258 50" stroke="#22c55e" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    p.append(handlebars())
    return frame(L(lang, "By day, overhead lane signals open a lane in the opposite direction to traffic (a reversible lane)", "De día, semáforos de carril abren un carril en sentido contrario al habitual (carril reversible)"), "".join(p))


def q_night_dark(lang):
    hy = 86
    p = [_night_road(hy), _beam(hy, 130), handlebars(color="#94a3b8")]
    return frame(L(lang, "At night on an unlit interurban road, no other vehicles in sight", "De noche por una vía interurbana sin iluminación, sin otros vehículos a la vista"), "".join(p))


def q_oncoming(lang):
    hy = 86
    p = [_night_road(hy), _beam(hy, 112), _headlights(200, hy + 12, 0.8), handlebars(color="#94a3b8")]
    return frame(L(lang, "At night on an unlit road, a car is coming the other way", "De noche por una vía sin iluminar viene un turismo de frente"), "".join(p))


def q_follow(lang):
    hy = 86
    p = [_night_road(hy), _beam(hy, 120), car_rear(170, 150, 0.85), handlebars(color="#94a3b8")]
    return frame(L(lang, "At night on an unlit road, you follow a car a short distance behind", "De noche por una vía sin iluminar sigues a un turismo a poca distancia"), "".join(p))


def q_town_night(lang):
    hy = 80
    p = [persp_road(hy, 180, 30, 300, "#334155", NIGHT, "#334155")]
    for x, y, s in ((40, 30, 1), (300, 30, 1), (110, 64, 0.6), (240, 64, 0.6)):
        p.append(post(x, y, y + 80 * s) + f'<circle cx="{x}" cy="{y}" r="{10 * s}" fill="#fde68a"/><circle cx="{x}" cy="{y}" r="{26 * s}" fill="#fde68a" opacity="0.25"/>')
    p.append(rect(0, 40, 26, 80, "#475569") + rect(334, 40, 26, 80, "#475569"))
    p.append(handlebars(color="#94a3b8"))
    return frame(L(lang, "At night on a town street lit by street lamps", "De noche por una calle de poblado iluminada por farolas"), "".join(p))


def q_fog(lang):
    p = [persp_road(86, 180, 12, 210, "#64748b", "#cbd5e1", "#cbd5e1"), car_rear(184, 120, 0.4)]
    p.append(rect(0, 0, W, H, "#e2e8f0", 0, None, 1.5, ' opacity="0.78"'))
    p.append(handlebars())
    return frame(L(lang, "Thick fog by day; a car ahead is barely visible", "Niebla espesa de día; el turismo de delante apenas se ve"), "".join(p))


def q_bends(lang):
    hy = 86
    p = [persp_road(hy, 180, 10, 150)]
    p.append(post(300, 70, 160) + sign("P-14a", 274, 30, 52))
    p.append(handlebars())
    return frame(L(lang, "Clear weather on a narrow road; a sign warns of a series of bends ahead", "Buen tiempo en una carretera estrecha; una señal avisa de una sucesión de curvas"), "".join(p))


def q_dazzled(lang):
    hy = 86
    p = [_night_road(hy), f'<circle cx="198" cy="{hy + 14}" r="120" fill="#fef9c3" opacity="0.2"/><circle cx="198" cy="{hy + 14}" r="70" fill="#fef9c3" opacity="0.4"/>',
         _headlights(198, hy + 14, 1.8), handlebars(color="#94a3b8")]
    return frame(L(lang, "At night the oncoming vehicle’s lights dazzle the rider", "De noche las luces del vehículo que viene de frente deslumbran al conductor"), "".join(p))


def q_weak_light(lang):
    hy = 86
    p = [_night_road(hy), _beam(hy, 186, op=0.18), handlebars(color="#94a3b8")]
    return frame(L(lang, "At night the moped’s headlight has failed and only a weak light reaches a few metres ahead", "De noche el faro del ciclomotor se ha averiado y solo una luz débil alumbra unos metros"), "".join(p))


def q_passenger_beam(lang):
    p = [rect(0, 0, W, H, NIGHT), rect(0, 170, W, 50, "#334155"), "".join(rect(x, 192, 16, 3, "#94a3b8") for x in range(6, W, 30))]
    inner = scooter(c="#e2e8f0", body="#64748b", rider=True, passenger=True)
    p.append(f'<polygon points="148,{170 - 52 + 14} 360,70 360,130" fill="{BEAM}" opacity="0.45"/>')
    p.append(at(inner, 90, 170 - 30, 1.1))
    p.append(rect(284, 142, 66, 24, "#64748b", 7) + rect(296, 128, 42, 18, "#64748b", 6) + rect(300, 131, 14, 11, "#cbd5e1", 2)
             + f'<circle cx="300" cy="168" r="8" fill="#1e293b"/><circle cx="338" cy="168" r="8" fill="#1e293b"/>' + rect(283, 148, 6, 7, "#fef9c3", 2))
    return frame(L(lang, "At night a moped with a passenger: its headlight beam points upwards towards an oncoming car", "De noche, un ciclomotor con pasajero: el haz de su faro apunta hacia arriba, hacia un turismo que viene de frente"), "".join(p))


def q_shoulder_night(lang):
    p = [rect(0, 0, W, H, NIGHT), rect(0, 104, W, 26, "#3f4a3a"), rect(0, 130, W, 90, "#334155"), rect(0, 158, W, 4, "#e2e8f0"),
         "".join(rect(x, 196, 18, 3, "#94a3b8") for x in range(6, W, 32))]
    p.append(f'<circle cx="103" cy="115" r="22" fill="{RED}" opacity="0.25"/>')
    p.append(at(scooter(c="#cbd5e1", body="#64748b"), 160, 117, 1.1))
    p.append(f'<circle cx="103" cy="115" r="4" fill="{RED}"/>')
    return frame(L(lang, "At night, a broken-down moped has to be left on the shoulder of an interurban road", "De noche, un ciclomotor averiado tiene que quedarse en el arcén de una vía interurbana"), "".join(p))
