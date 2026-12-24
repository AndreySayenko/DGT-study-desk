# -*- coding: utf-8 -*-
"""Original SVG drawings for Category AM, Topic 12 (riding techniques), EN/ES. No third-party artwork.

Study figures: braking on a moped, riding in a group, the space around you and helmet types are this topic's own; the
bend comes from Category A1/A2, Topic 12, with the wording changed from motorcycle to moped.
Question pictures (q_…) are small drawings for the test, built with tools/qpics.py. Positions are numbered, never
lettered (the answer options are A, B, C)."""

import math

from svgkit import NAVY, TEAL, AMBER, RED, SLATE, INK, svg, txt, lines  # noqa: F401
from qpics import (L, frame, at, scooter, tag, moped_top, car_top, bus_top, persp_road, road_x, handlebars, road_v, road_h,
                   car_rear, walker, post, arrow, ok, no, ASPH, GRASS, YOU, LINE, CARD, W, H)
from qpics import rect as R, line as Ln
from ..b10.diagrams import badge
from ..b12.diagrams import card
from ..a12.diagrams import curve_moto

SHOULDER = "#9ca3af"
SKIN = "#f1c9a5"
VISOR = "#1e3a5f"
VEST = "#d9f99d"
NIGHT = "#0f172a"


# ---------------------------------------------------------------- study figure: a bend (shared with A12, for a moped)
def curve_moped(lang):
    s = curve_moto(lang)
    swaps = {"en": [(">motorcycle upright<", ">moped upright<")],
             "es": [(">la moto<", ">el ciclomotor<"), ("Cómo tomar una curva en moto", "Cómo tomar una curva en ciclomotor")]}[lang]
    for a, b in swaps:
        assert a in s, a
        s = s.replace(a, b)
    return s


# ---------------------------------------------------------------- study figure: emergency braking on a moped
def braking_moped(lang):
    gy, s, cx = 230, 2.0, 200
    p = [R(8, 8, 400, 300, CARD, 12, LINE, 1.5), Ln(20, gy, 396, gy, "#94a3b8", 2)]
    p.append(at(scooter(NAVY, "#64748b", rider=True), cx, gy - 30 * s, s))
    p.append(arrow(232, 70, 340, 70, AMBER, 3.5, 12))
    p.append(txt(286, 60, L(lang, "weight moves forward", "el peso va hacia delante"), 11.5, 800, AMBER, "middle"))
    rx, fx = cx - 36 * s, cx + 38 * s
    for x, share, lab, col in ((rx, "30–40 %", L(lang, ["rear brake:", "left lever"], ["freno trasero:", "maneta izquierda"]), "#93c5fd"),
                               (fx, "60–70 %", L(lang, ["front brake:", "right lever"], ["freno delantero:", "maneta derecha"]), NAVY)):
        p.append(R(x - 46, gy + 12, 92, 28, col, 6) + txt(x, gy + 31, share, 13, 800, "#fff" if col == NAVY else INK, "middle"))
        p.append(lines(x, gy + 56, lab, 11, 700, INK, "middle", 13))
    p.append(txt(208, 30, L(lang, "Share of the braking in an emergency", "Reparto de la frenada de emergencia"), 12.5, 800, INK, "middle"))
    steps = [
        (L(lang, "Brake upright", "Frena recto"), L(lang, ["before the bend, or once the", "moped is upright again"], ["antes de la curva o con el", "ciclomotor ya derecho"])),
        (L(lang, "Both brakes, progressively", "Los dos frenos, progresivos"), L(lang, ["squeeze, don’t grab; an automatic", "scooter has no clutch to pull"], ["aprieta sin tirones; un scooter", "automático no tiene embrague"])),
        (L(lang, "Body firm, eyes ahead", "Cuerpo firme, vista al frente"), L(lang, ["arms straight, feet on the", "floorboard or the footrests"], ["brazos estirados, pies en la", "plataforma o los reposapiés"])),
        (L(lang, "A wheel locks?", "¿Se bloquea una rueda?"), L(lang, ["release that brake at once", "and brake again"], ["suelta ese freno enseguida", "y vuelve a frenar"])),
    ]
    for i, (title, body) in enumerate(steps):
        y = 8 + i * 74
        p.append(card(420, y, 292, 66, NAVY) + badge(442, y + 22, i + 1) + txt(460, y + 27, title, 12.5, 800, INK) + lines(442, y + 46, body, 10.5, 500, INK, "start", 13))
    p.append(lines(360, 326, L(lang, ["Many scooters link the two brakes (CBS) and some have ABS: brake progressively all the same.",
                                      "On a moped with gears, the rear brake is the right foot pedal and the left lever is the clutch."],
                                     ["Muchos scooters combinan los dos frenos (CBS) y algunos tienen ABS: frena igual de progresivo.",
                                      "En un ciclomotor con marchas, el freno trasero es el pedal derecho y la maneta izquierda, el embrague."]), 10.5, 600, SLATE, "middle", 14))
    return svg(720, 350, "".join(p), L(lang, "Emergency braking on a moped", "Frenada de emergencia en ciclomotor"))


# ---------------------------------------------------------------- study figure: riding in a group
def group_mopeds(lang):
    top, mid, edge, sb = 70, 118, 166, 202
    p = [R(0, 0, 720, 290, GRASS), R(0, top, 720, edge - top, ASPH), R(0, edge, 720, sb - edge, SHOULDER)]
    p.append(R(0, edge - 1.5, 720, 3, "#ffffff") + "".join(R(x, mid - 1.5, 24, 3, "#ffffff") for x in range(0, 720, 44)))
    y = (edge + sb) / 2
    for x in (650, 594, 538):
        p.append(moped_top(x, y, TEAL, 90, 0.4))
    for x in (400, 344, 288):
        p.append(moped_top(x, y, NAVY, 90, 0.4))
    for x in (150, 80):
        p.append(moped_top(x, y, RED, 90, 0.4) + moped_top(x, edge - 18, RED, 90, 0.4))
    p.append(no(115, 126, 12))
    p.append(arrow(676, 140, 712, 140, "#ffffff", 2.5, 9))
    p.append(Ln(424, 218, 526, 218, AMBER, 2) + Ln(424, 210, 424, 226, AMBER, 2) + Ln(526, 210, 526, 226, AMBER, 2))
    p.append(txt(475, 242, L(lang, "gap between subgroups", "separación entre subgrupos"), 11, 800, AMBER, "middle"))
    p.append(lines(600, 22, L(lang, ["Front subgroup: the least", "experienced riders"], ["Subgrupo de cabeza: los", "menos experimentados"]), 11, 700, TEAL, "middle", 14))
    p.append(lines(350, 22, L(lang, ["Subgroups of three or four,", "one behind the other"], ["Subgrupos de tres o cuatro,", "uno detrás de otro"]), 11, 700, INK, "middle", 14))
    p.append(lines(95, 22, L(lang, ["Mopeds never side by side:", "only bicycles ride two abreast"], ["Ciclomotores nunca en paralelo:", "solo las bicicletas van de a dos"]), 11, 700, RED, "middle", 14))
    p.append(ok(40, 268, 10) + txt(58, 272, L(lang, "On the shoulder if it is usable, and each rider answers for their own riding",
                                              "Por el arcén si es transitable, y cada conductor responde de su conducción"), 11.5, 800, INK))
    return svg(720, 290, "".join(p), L(lang, "Riding in a group on mopeds", "Conducción en grupo en ciclomotor"))


# ---------------------------------------------------------------- study figure: the space around you
def space_cushion(lang):
    p = [R(0, 0, 360, 340, GRASS), R(40, 0, 220, 340, ASPH), R(260, 0, 44, 340, "#6b7280"), R(304, 0, 56, 340, "#e2e8f0")]
    p.append("".join(R(148.5, y, 3, 16, "#ffffff") for y in range(4, 340, 28)))
    for y in (50, 130, 290):
        p.append(car_top(282, y, "#94a3b8", 0, 1.1))
    p.append(car_top(282, 210, "#94a3b8", 0, 1.1) + '<g transform="translate(268 200) rotate(-35)">' + R(-24, -3, 24, 7, "#94a3b8", 2, INK, 1.2) + "</g>")
    p.append(car_top(208, 92, "#64748b", 0, 1.3))
    p.append(moped_top(190, 238, YOU, 0, 0.42))
    p.append(car_top(200, 322, "#475569", 0, 1.3))
    # 1 the gap in front
    p.append(Ln(236, 124, 236, 206, AMBER, 2.5) + Ln(229, 124, 243, 124, AMBER, 2.5) + Ln(229, 206, 243, 206, AMBER, 2.5) + badge(236, 165, 1, AMBER))
    # 2 the door zone
    p.append(R(240, 172, 20, 60, RED, 3, None, 1, ' opacity="0.25"') + badge(250, 248, 2, RED))
    # 3 seen in the mirror of the car ahead
    p.append(f'<path d="M192 84 L136 262 L216 262 Z" fill="#bfdbfe" opacity="0.4"/>' + badge(160, 226, 3, NAVY))
    # 4 behind
    p.append(badge(160, 300, 4, SLATE))
    # 5 a way out
    p.append(f'<path d="M184 212 Q172 186 112 150" fill="none" stroke="{TEAL}" stroke-width="3" stroke-dasharray="7 6"/>' + arrow(124, 155, 108, 148, TEAL, 3, 10) + badge(96, 168, 5, TEAL))
    notes = [
        (1, AMBER, L(lang, "In front", "Delante"), L(lang, ["At least 2 seconds in town, 3 outside; at least", "one more in rain, on a bad surface or tired."],
                                                       ["Al menos 2 segundos en ciudad y 3 en carretera;", "uno más con lluvia, mal firme o cansancio."])),
        (2, RED, L(lang, "To the side", "Al lado"), L(lang, ["About a metre from parked cars: a door can", "open in front of you."],
                                                     ["Un metro de los coches aparcados: una puerta", "se puede abrir delante de ti."])),
        (3, NAVY, L(lang, "Be seen", "Hazte ver"), L(lang, ["Ride where the driver ahead sees you in the", "mirror, with your dipped beam on, by day too."],
                                                     ["Circula donde el conductor de delante te vea en", "el espejo, con la luz de cruce, también de día."])),
        (4, SLATE, L(lang, "Behind", "Detrás"), L(lang, ["Mirror before you slow down; turn your head", "before you move sideways."],
                                                   ["Espejo antes de frenar; gira la cabeza antes", "de desplazarte a un lado."])),
        (5, TEAL, L(lang, "A way out", "Una salida"), L(lang, ["Always know where you would go if the", "car ahead stopped dead."],
                                                       ["Ten siempre pensado hacia dónde irías si el", "coche de delante frenase en seco."])),
    ]
    for i, (n, col, title, body) in enumerate(notes):
        y = 6 + i * 66
        p.append(card(376, y, 336, 60, col) + badge(398, y + 20, n, col) + txt(416, y + 25, title, 12.5, 800, INK) + lines(398, y + 42, body, 10.5, 500, INK, "start", 13))
    return svg(720, 340, "".join(p), L(lang, "The space around your moped", "El espacio alrededor de tu ciclomotor"))


# ---------------------------------------------------------------- helmets (side view, facing right, about 100 wide)
def _helmet(kind, color=NAVY, cracked=False):
    shell = "M-42 26 C-54 -12 -36 -46 4 -46 C36 -46 50 -24 48 -2 L44 30 Q42 38 32 38 L-34 36 Q-42 34 -42 26 Z"
    out = []
    if kind == "jet":
        out.append('<path d="M18 -8 L40 -8 Q44 4 50 9 Q44 13 42 17 Q47 26 38 34 L10 36 Q12 12 18 -8 Z" fill="%s"/>' % SKIN)
        shell = "M-42 26 C-54 -12 -36 -46 4 -46 C36 -46 50 -24 48 -8 L18 -8 Q10 12 8 36 L-34 36 Q-42 34 -42 26 Z"
        out.append(f'<path d="{shell}" fill="{color}"/>')
        out.append(f'<path d="M14 -20 Q34 -22 54 -14 L54 -6 L16 -8 Z" fill="#bfdbfe" opacity="0.7"/>')
    elif kind == "open":   # a modular helmet ridden with the chin bar up
        out.append('<path d="M18 -8 L40 -8 Q44 4 50 9 Q44 13 42 17 Q47 26 38 34 L10 36 Q12 12 18 -8 Z" fill="%s"/>' % SKIN)
        out.append(f'<path d="M-42 26 C-54 -12 -36 -46 4 -46 C36 -46 50 -24 48 -8 L18 -8 Q10 12 8 36 L-34 36 Q-42 34 -42 26 Z" fill="{color}"/>')
        out.append(f'<path d="M-6 -44 Q30 -66 56 -40 L50 -32 Q28 -52 0 -36 Z" fill="{color}" stroke="#fff" stroke-width="1.5"/>')
        out.append('<circle cx="-4" cy="2" r="5" fill="#fff"/>')
    else:
        out.append(f'<path d="{shell}" fill="{color}"/>')
        out.append(f'<path d="M10 -24 Q30 -26 47 -20 L46 4 L12 4 Q6 -10 10 -24 Z" fill="{VISOR}"/>')
        out.append('<path d="M14 -20 L30 -21" stroke="#93c5fd" stroke-width="2.5" stroke-linecap="round"/>')
        if kind == "modular":
            out.append('<circle cx="-4" cy="2" r="5" fill="#fff"/><path d="M-4 2 Q16 18 44 18" fill="none" stroke="#fff" stroke-width="2"/>')
    if cracked:
        out.append('<path d="M-14 -44 L-8 -32 L-16 -22 L-8 -10 L-14 0" fill="none" stroke="#fff" stroke-width="2.5" stroke-linejoin="round"/>'
                   '<path d="M-8 -32 L2 -30" stroke="#fff" stroke-width="2"/>')
    return "".join(out)


def helmet_types(lang):
    p = []
    items = [("full", TEAL, L(lang, "Full-face", "Integral"), L(lang, ["Protects the face and", "the chin: the best choice"], ["Protege la cara y la", "barbilla: la mejor opción"])),
             ("modular", NAVY, L(lang, "Modular", "Modular"), L(lang, ["Ride with the chin", "bar closed and locked"], ["Circula con la", "mentonera cerrada"])),
             ("jet", AMBER, L(lang, "Open-face (jet)", "Abierto (jet)"), L(lang, ["Allowed if approved, but", "the face and chin are bare"], ["Permitido si está homologado,", "pero cara y barbilla al aire"]))]
    for i, (kind, col, name, body) in enumerate(items):
        x = 8 + i * 238
        p.append(card(x, 8, 226, 214, col) + at(_helmet(kind, col), x + 118, 92, 1.25))
        p.append(txt(x + 118, 168, name, 13, 800, INK, "middle") + lines(x + 118, 188, body, 11, 500, INK, "middle", 14))
    p.append(lines(360, 246, L(lang, ["Any type: approved (UNECE R22 label), your size, strap fastened, visor clean;",
                                      "replace it after a hard knock, even if you see no damage."],
                                     ["Cualquier tipo: homologado (etiqueta UNECE R22), de tu talla, con la correa abrochada y la pantalla limpia;",
                                      "cámbialo tras un golpe fuerte, aunque no veas daños."]), 11, 700, SLATE, "middle", 15))
    return svg(720, 276, "".join(p), L(lang, "Types of helmet", "Tipos de casco"))


# ================================================================ question pictures
def _ped_top(cx, cy, c="#7c3aed"):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="10" ry="6" fill="{c}"/><circle cx="{cx}" cy="{cy}" r="5" fill="#1e293b"/>'


def q_levers(lang):
    inner = [R(0, 0, W, H, CARD)]
    for sx in (1, -1):
        x0 = 180 + sx * 60
        inner.append(Ln(x0, 112, 180 + sx * 76, 52, "#334155", 3) + f'<ellipse cx="{180 + sx * 80}" cy="44" rx="22" ry="13" fill="#334155"/>')
    inner.append(f'<path d="M40 136 Q110 116 180 116 Q250 116 320 136" fill="none" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>')
    inner.append(R(18, 124, 60, 24, "#334155", 10) + R(282, 124, 60, 24, "#334155", 10))
    inner.append(R(84, 114, 18, 22, "#1e293b", 4) + R(258, 114, 18, 22, "#1e293b", 4))
    inner.append(f'<path d="M96 116 Q66 100 26 106" fill="none" stroke="#94a3b8" stroke-width="7" stroke-linecap="round"/>')
    inner.append(f'<path d="M264 116 Q294 100 334 106" fill="none" stroke="#94a3b8" stroke-width="7" stroke-linecap="round"/>')
    inner.append('<circle cx="180" cy="80" r="38" fill="#1e293b"/><circle cx="180" cy="80" r="31" fill="#f8fafc"/>')
    for k in range(7):
        a = math.radians(210 - k * 40)
        inner.append(Ln(round(180 + 24 * math.cos(a), 1), round(80 - 24 * math.sin(a), 1), round(180 + 29 * math.cos(a), 1), round(80 - 29 * math.sin(a), 1), INK, 2))
    inner.append(Ln(180, 80, 162, 70, RED, 3) + '<circle cx="180" cy="80" r="4" fill="#1e293b"/>')
    inner.append(R(130, 170, 100, 50, "#64748b", 10) + R(150, 176, 60, 30, "#475569", 6))
    inner.append(tag(30, 86, "1") + tag(330, 86, "2"))
    return frame(L(lang, "The handlebar of an automatic scooter seen from the seat, with levers 1 and 2", "El manillar de un scooter automático visto desde el asiento, con las manetas 1 y 2"), "".join(inner))


def _bend_left(inner):
    """A left-hand bend: the road comes in from the left and turns up. Returns (cx, cy, r) of your lane's centre line."""
    cx, cy, R0 = 170, 40, 120
    road = f"M-10 {cy + R0} L{cx} {cy + R0} A{R0} {R0} 0 0 0 {cx + R0} {cy} L{cx + R0} -10"
    inner += [R(0, 0, W, H, GRASS), f'<path d="{road}" fill="none" stroke="{ASPH}" stroke-width="66"/>',
              f'<path d="{road}" fill="none" stroke="#fff" stroke-width="2.5" stroke-dasharray="12 10"/>']
    return cx, cy, R0 + 16


def _on_bend(cx, cy, r, deg):
    a = math.radians(deg)
    return round(cx + r * math.sin(a), 1), round(cy + r * math.cos(a), 1)


def q_brake_point(lang):
    inner = []
    cx, cy, r = _bend_left(inner)
    inner.append(moped_top(30, cy + r, YOU, 90, 0.36))
    inner.append(tag(100, cy + r, "1"))
    for n, d in ((2, 25), (3, 60)):
        x, y = _on_bend(cx, cy, r, d)
        inner.append(tag(x, y, str(n)))
    return frame(L(lang, "A left-hand bend ahead; points 1, 2 and 3 on your line", "Una curva a la izquierda; los puntos 1, 2 y 3 en tu trayectoria"), "".join(inner))


def q_look_exit(lang):
    inner = []
    cx, cy, r = _bend_left(inner)
    x, y = _on_bend(cx, cy, r, 30)
    inner.append(moped_top(x, y, YOU, 60, 0.36))
    inner.append(tag(cx + r, 12, "1"))
    inner.append(tag(*_on_bend(cx, cy, r + 46, 52), "2"))
    inner.append(tag(*_on_bend(cx, cy, r, 44), "3"))
    return frame(L(lang, "You are in the middle of a left-hand bend; 1 the exit, 2 the outer edge, 3 just in front of your wheel",
                   "Estás en mitad de una curva a la izquierda; 1 la salida, 2 el borde exterior, 3 justo delante de tu rueda"), "".join(inner))


def q_lock(lang):
    s, gy = 1.6, 176
    inner = [R(0, 0, W, gy, "#e0f2fe"), R(0, gy, W, H - gy, "#9ca3af")]
    inner.append(R(110, gy - 1, 160, 5, "#111827", 2, None, 1, ' opacity="0.85"'))
    inner.append(at(scooter(NAVY, "#64748b", rider=True), 200, gy - 30 * s, s))
    for i, yy in enumerate((70, 92, 114)):
        inner.append(Ln(40 + i * 6, yy, 90 + i * 6, yy, "#94a3b8", 3))
    return frame(L(lang, "Braking hard, the front wheel has locked and leaves a black mark", "Al frenar fuerte, la rueda delantera se ha bloqueado y deja una marca negra"), "".join(inner))


def q_group_pick(lang):
    inner = [R(0, 0, W, H, "#ffffff")]
    for k in range(3):
        y0 = k * 74
        inner.append(R(0, y0, W, 70, GRASS) + R(46, y0 + 6, 314, 38, ASPH) + R(46, y0 + 44, 314, 18, SHOULDER) + R(46, y0 + 43, 314, 2.5, "#ffffff"))
        sh, ln = y0 + 53, y0 + 32
        if k == 0:
            for x in (110, 170, 230, 290):
                inner.append(moped_top(x, sh, YOU, 90, 0.28))
        elif k == 1:
            for x in (150, 250):
                inner.append(moped_top(x, sh, YOU, 90, 0.28) + moped_top(x, ln, YOU, 90, 0.28))
        else:
            for x, y in ((200, ln - 6), (226, ln + 6), (200, sh), (230, sh)):
                inner.append(moped_top(x, y, YOU, 90, 0.28))
        inner.append(tag(22, y0 + 35, str(k + 1)))
    return frame(L(lang, "Three ways for four mopeds to ride together on an interurban road", "Tres formas de circular juntos cuatro ciclomotores por una vía interurbana"), "".join(inner))


def q_pass_pressure(lang):
    s, gy = 1.45, 186
    inner = [R(0, 0, W, gy, "#f1f5f9"), R(0, gy, W, H - gy, "#cbd5e1")]
    inner.append(at(scooter(NAVY, "#64748b", rider=True, passenger=True), 150, gy - 30 * s, s))
    rx, ry = 150 - 36 * s, gy - 12 * s
    gx, gyy = 286, 78
    inner.append(f'<path d="M{rx + 8} {ry + 6} Q{rx + 60} {gy + 20} {gx - 30} {gyy + 40}" fill="none" stroke="#1e293b" stroke-width="3"/>')
    inner.append(f'<circle cx="{gx}" cy="{gyy}" r="44" fill="#1e293b"/><circle cx="{gx}" cy="{gyy}" r="37" fill="#ffffff"/>')
    for k in range(9):
        a = math.radians(220 - k * 32.5)
        inner.append(Ln(round(gx + 28 * math.cos(a), 1), round(gyy - 28 * math.sin(a), 1), round(gx + 34 * math.cos(a), 1), round(gyy - 34 * math.sin(a), 1), INK, 2))
    inner.append(Ln(gx, gyy, gx - 14, gyy - 20, RED, 3) + f'<circle cx="{gx}" cy="{gyy}" r="4" fill="#1e293b"/>' + txt(gx, gyy + 24, "bar", 11, 700, SLATE, "middle"))
    return frame(L(lang, "A rider with a passenger checks the rear tyre pressure", "Un conductor con pasajero comprueba la presión del neumático trasero"), "".join(inner))


def q_car_pullout(lang):
    inner = [road_h([60, 105, 150], 0, W, ["dash"])]
    inner.append(R(232, 150, 76, 70, ASPH) + "".join(R(x, 152, 8, 3, "#ffffff") for x in range(236, 304, 14)))
    inner.append(car_top(270, 182, "#64748b", 0, 1.2))
    inner.append(moped_top(80, 128, YOU, 90, 0.4))
    inner.append(arrow(120, 128, 170, 128, "#ffffff", 3, 10))
    return frame(L(lang, "A car waits to pull out of a side road on your right, just ahead of you", "Un turismo espera para salir de una vía a tu derecha, justo delante de ti"), "".join(inner))


def q_head_check(lang):
    inner = [road_v([80, 180, 280], 0, H, ["dash"])]
    inner.append(f'<path d="M222 110 L170 220 L238 220 Z" fill="#bfdbfe" opacity="0.6"/>')
    inner.append(moped_top(230, 96, YOU, 0, 0.42))
    inner.append(car_top(130, 122, "#64748b", 0, 1.3))
    inner.append(arrow(222, 66, 178, 40, "#ffffff", 3, 10))
    return frame(L(lang, "You want to move into the left lane; the blue area is what your mirror shows, and a car is level with your back wheel",
                   "Quieres pasar al carril izquierdo; la zona azul es lo que muestra tu espejo, y un coche va a la altura de tu rueda trasera"), "".join(inner))


def q_bus_peds(lang):
    inner = [road_v([40, 160, 280], 0, H, ["solid"]), R(280, 0, 80, H, "#e2e8f0")]
    inner.append(bus_top(258, 100, "#0f766e", 0, 1.0))
    inner.append(_ped_top(244, 34) + arrow(232, 34, 210, 34, "#7c3aed", 2.5, 8))
    inner.append(moped_top(210, 192, YOU, 0, 0.4))
    return frame(L(lang, "A bus is stopped at a stop; you come up behind it, and someone is walking out in front of it",
                   "Un autobús está detenido en una parada; llegas por detrás y alguien sale por delante de él"), "".join(inner))


def q_elderly_cross(lang):
    hy = 60
    inner = [persp_road(hy, bot_w=260)]
    y1, y2 = 118, 146
    l1, r1 = road_x(hy, y1, bot_w=260)
    l2, r2 = road_x(hy, y2, bot_w=260)
    n = 9
    for i in range(n):
        a, b = i / n + 0.02, (i + 0.55) / n
        pts = [(l1 + (r1 - l1) * a, y1), (l1 + (r1 - l1) * b, y1), (l2 + (r2 - l2) * b, y2), (l2 + (r2 - l2) * a, y2)]
        inner.append('<polygon points="%s" fill="#ffffff"/>' % " ".join(f"{x:.1f},{y:.1f}" for x, y in pts))
    inner.append(at(walker("#7c3aed"), 150, 100, 0.95, fx=True) + Ln(140, 82, 134, 128, "#78350f", 3))
    inner.append('<path d="M146 64 Q150 58 156 64" fill="none" stroke="#e5e7eb" stroke-width="3"/>')
    inner.append(post(306, 40, 150) + R(294, 20, 24, 62, "#1e293b", 5) + '<circle cx="306" cy="34" r="7" fill="#4b5563"/>'
                 '<circle cx="306" cy="51" r="7" fill="#4b5563"/><circle cx="306" cy="68" r="7" fill="#22c55e"/>')
    inner.append(handlebars())
    return frame(L(lang, "Your light has turned green; an elderly person with a stick is still on the crossing",
                   "Tu semáforo se ha puesto verde; una persona mayor con bastón sigue en el paso"), "".join(inner))


def q_ball(lang):
    hy = 60
    inner = [persp_road(hy, bot_w=240)]
    inner.append(car_rear(262, 168, 1.1, "#94a3b8") + car_rear(224, 104, 0.55, "#64748b"))
    inner.append('<circle cx="196" cy="128" r="10" fill="#ef4444"/><path d="M186 128 Q196 120 206 128 M196 118 L196 138" fill="none" stroke="#fff" stroke-width="2"/>')
    for i, yy in enumerate((122, 128, 134)):
        inner.append(Ln(212 + i * 2, yy, 230 + i * 2, yy, "#e5e7eb", 2))
    inner.append(handlebars())
    return frame(L(lang, "A ball rolls into the road from between parked cars", "Un balón sale rodando a la calzada entre coches aparcados"), "".join(inner))


def q_idle(lang):
    s, gy = 1.35, 180
    inner = [R(0, 0, W, gy, "#e0f2fe"), R(0, gy, W, H - gy, "#9ca3af")]
    inner.append(post(256, 70, gy) + R(250, 100, 110, 10, "#ffffff", 3, INK, 1.2) + "".join(R(262 + k * 22, 100, 11, 10, RED) for k in range(5)))
    inner.append('<g transform="translate(256 50)">' + R(-24, -4, 48, 8, "#ffffff", 2, RED, 2, ' transform="rotate(30)"') + R(-24, -4, 48, 8, "#ffffff", 2, RED, 2, ' transform="rotate(-30)"') + "</g>")
    inner.append(at(scooter(NAVY, "#64748b", rider=True), 150, gy - 30 * s, s))
    for i, (x, y, r) in enumerate(((70, 168, 6), (58, 160, 8), (44, 150, 10))):
        inner.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#94a3b8" opacity="{0.7 - i * 0.15:.2f}"/>')
    inner.append('<circle cx="46" cy="46" r="24" fill="#ffffff" stroke="#1e293b" stroke-width="3"/>' + Ln(46, 46, 46, 30, INK, 3) + Ln(46, 46, 58, 52, INK, 3)
                 + txt(80, 52, "5 min", 15, 800, INK))
    return frame(L(lang, "You are stopped at a closed level crossing; the wait will be several minutes", "Estás detenido ante un paso a nivel cerrado; la espera será de varios minutos"), "".join(inner))


def q_rev(lang):
    s, gy = 1.35, 186
    inner = [R(0, 0, W, gy, NIGHT), R(0, gy, W, H - gy, "#1f2937")]
    for x, w, h in ((10, 70, 90), (90, 60, 120), (160, 80, 80), (250, 60, 110)):
        inner.append(R(x, gy - h, w, h, "#1e293b"))
        for wx in range(x + 10, x + w - 10, 20):
            for wy in range(gy - h + 14, gy - 20, 26):
                inner.append(R(wx, wy, 9, 12, "#fde68a" if (wx + wy) % 3 else "#334155"))
    inner.append('<circle cx="320" cy="30" r="13" fill="#e5e7eb"/><circle cx="326" cy="26" r="12" fill="#0f172a"/>')
    inner.append(at(scooter("#e2e8f0", "#64748b", rider=True), 180, gy - 30 * s, s))
    for k, rr in enumerate((14, 26, 38)):
        inner.append(f'<path d="M{106 - rr * 0.3:.1f} {gy - 30 - rr} A{rr} {rr} 0 0 0 {106 - rr * 0.3:.1f} {gy - 30 + rr}" fill="none" stroke="#f59e0b" stroke-width="3" opacity="{0.95 - k * 0.25:.2f}"/>')
    inner.append(post(334, 100, gy) + R(324, 70, 20, 52, "#111827", 4) + '<circle cx="334" cy="84" r="6" fill="#ef4444"/><circle cx="334" cy="106" r="6" fill="#374151"/>')
    return frame(L(lang, "At night in a residential street, a rider waits at a red light and revs the engine", "De noche en una calle residencial, un conductor espera en rojo y acelera el motor en vacío"), "".join(inner))


def q_helmet_pick(lang):
    inner = [R(0, 0, W, H, CARD)]
    for i, kind in enumerate(("full", "jet", "open")):
        x = 62 + i * 118
        inner.append(at(_helmet(kind, NAVY), x, 92, 1.0) + tag(x, 182, str(i + 1)))
    return frame(L(lang, "Three helmets: 1 full-face, 2 open-face, 3 modular with the chin bar up", "Tres cascos: 1 integral, 2 abierto, 3 modular con la mentonera levantada"), "".join(inner))


def q_helmet_dropped(lang):
    inner = [R(0, 0, W, 170, "#f1f5f9"), R(0, 170, W, 50, "#9ca3af")]
    inner.append('<g transform="translate(180 126) rotate(12) scale(1.15)">' + _helmet("full", NAVY, cracked=True) + "</g>")
    for x1, y1, x2, y2 in ((112, 150, 96, 136), (112, 168, 90, 168), (248, 150, 264, 136), (248, 168, 270, 168)):
        inner.append(Ln(x1, y1, x2, y2, AMBER, 3))
    return frame(L(lang, "Your helmet has hit the ground hard in a fall", "Tu casco ha golpeado fuerte contra el suelo en una caída"), "".join(inner))


def q_night_visible(lang):
    s, gy = 1.15, 176
    inner = [R(0, 0, W, gy, NIGHT), R(0, gy, W, H - gy, "#1f2937")]
    for x, vest in ((100, False), (262, True)):
        inner.append(f'<path d="M{x + 50} {gy - 52} L{x + 96} {gy - 30} L{x + 96} {gy - 4} Z" fill="#fde68a" opacity="0.35"/>')
        inner.append(at(scooter("#334155", "#1e293b", rider=True), x, gy - 30 * s, s))
        if vest:
            hx, sy = x - 16 * s, gy - 30 * s - 12 * s
            inner.append(Ln(round(hx, 1), round(sy, 1), round(hx + 4 * s, 1), round(sy - 28 * s, 1), VEST, 13 * s))
            for d in (10, 20):
                inner.append(Ln(round(hx - 6, 1), round(sy - d * s, 1), round(hx + 10, 1), round(sy - d * s - 1, 1), "#e5e7eb", 3))
        inner.append(tag(x, 200, "1" if not vest else "2"))
    return frame(L(lang, "Two riders at night: 1 in dark clothes, 2 in a reflective vest", "Dos conductores de noche: 1 con ropa oscura, 2 con chaleco reflectante"), "".join(inner))
