# -*- coding: utf-8 -*-
"""Original SVG drawings for Category AM, Topic 10 (accidents and risk factors), EN/ES. No third-party artwork.

Study figures: blind_spots and reaction_metres are this topic's own; the accident factors, the drowsiness clock and
the alcohol curve come from Category B, Topic 10, and "upright on low grip" from Category A1/A2, Topic 10, so every
category shows the same picture.
Question pictures (q_…) are small drawings for the test, built with tools/qpics.py. Positions are numbered, never
lettered (the answer options are A, B, C)."""

from svgkit import NAVY, TEAL, AMBER, RED, SLATE, INK, svg, txt, lines  # noqa: F401
from qpics import (L, frame, rect, line, chip, spec_card, tag, post, persp_road, road_x, handlebars, road_v, moped_top, car_top, bus_top,
                   arrow, ok, no, ASPH, GRASS, YOU, LINE, MUTED, CARD, W, H)
from ..b08.signs import warn as s_warn, at as s_at, car_side as s_car
from ..b10.diagrams import risk_factors, drowsy_clock, bac_curve  # noqa: F401  (shared with Topic B10)
from ..a10.diagrams import upright_low_grip  # noqa: F401  (shared with Topic A10)

GREY_SKY = "#cbd5e1"
BLIND = "#ef4444"


def _num(lang, v, d=1):
    s = f"{v + 1e-9:.{d}f}"
    return s if lang == "en" else s.replace(".", ",")


def _rain(n=26, seed=3):
    import random
    rnd = random.Random(seed)
    out = []
    for _ in range(n):
        x, y = rnd.uniform(0, W), rnd.uniform(0, H - 40)
        out.append(line(round(x, 1), round(y, 1), round(x - 6, 1), round(y + 16, 1), "#94a3b8", 1.6))
    return "".join(out)


# ---------------------------------------------------------------- study figure: where drivers cannot see you
def blind_spots(lang):
    p = [rect(8, 8, 344, 300, CARD, 12, LINE, 1.5), rect(368, 8, 344, 300, CARD, 12, LINE, 1.5)]
    # car: blind zones just behind each side
    cx, cy = 180, 128
    for sx in (-1, 1):
        x0 = cx + sx * 26
        p.append(f'<polygon points="{x0},{cy + 8} {x0 + sx * 70},{cy + 36} {x0 + sx * 70},{cy + 124} {x0},{cy + 124}" fill="{BLIND}" opacity="0.22"/>')
    p.append(car_top(cx, cy, NAVY, 0, 2.0))
    p.append(moped_top(cx + 62, cy + 84, YOU, 0, 0.4) + no(cx + 96, cy + 70))
    p.append(moped_top(cx, cy + 150, YOU, 0, 0.4) + ok(cx + 26, cy + 140))
    p.append(txt(cx, 30, L(lang, "Car", "Turismo"), 14, 800, INK, "middle"))
    # lorry: huge zones on the right, in front and behind
    lx, ly = 520, 168
    p.append(rect(lx - 21, ly - 108, 42, 36, BLIND, 4, None, 1, ' opacity="0.22"'))
    p.append(rect(lx - 21, ly + 72, 42, 50, BLIND, 4, None, 1, ' opacity="0.22"'))
    p.append(rect(lx + 21, ly - 70, 84, 148, BLIND, 4, None, 1, ' opacity="0.22"'))
    p.append(rect(lx - 60, ly + 18, 39, 54, BLIND, 4, None, 1, ' opacity="0.22"'))
    p.append(bus_top(lx, ly, "#475569", 0, 1.4))
    p.append(moped_top(lx + 56, ly - 34, YOU, 0, 0.4) + no(lx + 90, ly - 50))
    p.append(moped_top(lx + 140, ly + 104, YOU, 0, 0.4) + ok(lx + 166, ly + 92))
    p.append(txt(lx + 20, 30, L(lang, "Lorry or bus", "Camión o autobús"), 14, 800, INK, "middle"))
    p.append(rect(236, 322, 14, 14, BLIND, 3, None, 1, ' opacity="0.4"') + txt(258, 334, L(lang, "the driver cannot see you here", "aquí el conductor no te ve"), 12, 600, SLATE))
    p.append(txt(360, 358, L(lang, "If you cannot see the driver’s face in their mirror, they cannot see you.",
                             "Si no ves la cara del conductor en su espejo, él tampoco te ve a ti."), 12.5, 700, INK, "middle"))
    return svg(720, 370, "".join(p), L(lang, "Blind spots of a car and of a lorry", "Ángulos muertos de un turismo y de un camión"))


# ---------------------------------------------------------------- study figure: metres before you even brake
def reaction_metres(lang):
    rows = [(L(lang, "30 km/h, alert", "30 km/h, atento"), "0,75 s" if lang == "es" else "0.75 s", 30 / 3.6 * 0.75, TEAL),
            (L(lang, "45 km/h, alert", "45 km/h, atento"), "0,75 s" if lang == "es" else "0.75 s", 45 / 3.6 * 0.75, NAVY),
            (L(lang, "45 km/h, tired, drunk or on the phone", "45 km/h, cansado, bebido o con el móvil"), "1,5 s" if lang == "es" else "1.5 s", 45 / 3.6 * 1.5, RED)]
    x0, k = 300, 18
    p = [txt(x0, 22, L(lang, "metres covered before you even touch the brake", "metros recorridos antes incluso de tocar el freno"), 12, 700, SLATE)]
    for m in range(0, 21, 5):
        p.append(line(x0 + m * k, 32, x0 + m * k, 160, LINE, 1) + txt(x0 + m * k, 176, f"{m} m", 11, 500, MUTED, "middle"))
    for i, (lab, t, d, col) in enumerate(rows):
        y = 44 + i * 40
        p.append(txt(x0 - 12, y + 12, lab, 12.5, 700, INK, "end") + txt(x0 - 12, y + 27, L(lang, f"reaction {t}", f"reacción {t}"), 10.5, 500, MUTED, "end"))
        p.append(rect(x0, y, d * k, 26, col, 4) + txt(x0 + d * k + 8, y + 18, f"{_num(lang, d)} m", 13, 800, INK))
    p.append(txt(360, 202, L(lang, "km/h ÷ 3.6 = metres per second. At 45 km/h you cover 12.5 m every second.",
                             "km/h ÷ 3,6 = metros por segundo. A 45 km/h recorres 12,5 m cada segundo."), 12, 600, SLATE, "middle"))
    return svg(720, 212, "".join(p), L(lang, "Reaction distance on a moped", "Distancia de reacción en ciclomotor"))


# ---------------------------------------------------------------- question pictures: traffic around you
def q_blind_lorry(lang):
    inner = [road_v([60, 170, 280], 0, H, ["dash"]), rect(280, 28, 80, 64, ASPH), rect(280, 26, 80, 3, "#ffffff"), rect(280, 91, 80, 3, "#ffffff"),
             bus_top(215, 140, "#e2e8f0", 0, 1.15),
             f'<circle cx="230" cy="85" r="5" fill="{AMBER}"/><circle cx="230" cy="196" r="5" fill="{AMBER}"/>',
             '<path d="M215 78 Q215 58 270 58" fill="none" stroke="#f59e0b" stroke-width="3" stroke-dasharray="7 5"/>',
             moped_top(258, 150, YOU, 0, 0.4)]
    return frame(L(lang, "A lorry indicating right; you are beside it, on its right", "Un camión señaliza a la derecha; tú vas a su lado, por su derecha"), "".join(inner))


def q_turn_across(lang):
    inner = [road_v([90, 180, 270], 0, H, ["dash"]), rect(270, 40, 90, 60, ASPH), rect(270, 38, 90, 3, "#ffffff"), rect(270, 99, 90, 3, "#ffffff"),
             car_top(135, 62, "#64748b", 180, 1.0), f'<circle cx="146" cy="88" r="4.5" fill="{AMBER}"/>',
             '<path d="M135 92 C140 122, 230 118, 300 70" fill="none" stroke="#f59e0b" stroke-width="3" stroke-dasharray="7 5"/>',
             moped_top(225, 182, YOU, 0, 0.42)]
    return frame(L(lang, "An oncoming car waits to turn left, across your lane", "Un turismo de frente espera para girar a la izquierda, cruzando tu carril"), "".join(inner))


def q_door_zone(lang):
    inner = [road_v([30, 170, 280, 334], 0, H, ["dash", "edge"]), rect(334, 0, 26, H, "#cbd5e1")]
    for y in (40, 100, 160):
        inner.append(car_top(307, y, "#cbd5e1", 0, 1.0))
    inner.append('<g transform="translate(294 88) rotate(-35)">' + rect(-24, -3, 24, 7, "#cbd5e1", 2, INK, 1.2) + "</g>")
    for n, x in ((1, 266), (2, 226), (3, 140)):
        inner.append(arrow(x, 200, x, 168, "#ffffff", 3, 9) + tag(x, 190, str(n)))
    return frame(L(lang, "Parked cars on your right; one door is opening", "Coches aparcados a tu derecha; una puerta se está abriendo"), "".join(inner))


# ---------------------------------------------------------------- question pictures: the road surface
def q_rails(lang):
    hy = 70
    inner = [persp_road(hy)]
    for off in (0, 16):
        y1, y2 = 168 + off, 108 + off
        l1, _ = road_x(hy, y1)
        _, r2 = road_x(hy, y2)
        inner.append(line(round(l1, 1), y1, round(r2, 1), y2, "#4b5563", 6) + line(round(l1, 1), y1 - 2, round(r2, 1), y2 - 2, "#d1d5db", 2))
    inner.append(handlebars())
    return frame(L(lang, "Tram rails cross the road at a slant", "Unos raíles de tranvía cruzan la calzada en diagonal"), "".join(inner))


def q_wet_zebra(lang):
    hy = 70
    inner = [persp_road(hy, sky=GREY_SKY)]
    y1, y2 = 120, 150
    l1, r1 = road_x(hy, y1)
    l2, r2 = road_x(hy, y2)
    for i in range(7):
        f0, f1 = 0.06 + i * 0.13, 0.06 + i * 0.13 + 0.07
        pts = [(l1 + (r1 - l1) * f0, y1), (l1 + (r1 - l1) * f1, y1), (l2 + (r2 - l2) * f1, y2), (l2 + (r2 - l2) * f0, y2)]
        inner.append('<polygon points="%s" fill="#f8fafc"/>' % " ".join(f"{x:.1f},{y}" for x, y in pts))
    inner.append('<ellipse cx="200" cy="166" rx="46" ry="6" fill="#bfdbfe" opacity="0.7"/>' + _rain() + handlebars())
    return frame(L(lang, "Rain, and a pedestrian crossing ahead", "Lluvia y un paso de peatones delante"), "".join(inner))


def q_manhole(lang):
    hy = 70
    grid = "".join(line(196 + i * 8, 152, 196 + i * 8, 168, "#9ca3af", 1.4) for i in range(-3, 4))
    inner = [persp_road(hy, sky=GREY_SKY), '<ellipse cx="196" cy="160" rx="34" ry="11" fill="#6b7280" stroke="#d1d5db" stroke-width="2"/>', grid,
             '<ellipse cx="140" cy="186" rx="30" ry="4" fill="#bfdbfe" opacity="0.7"/>', _rain(seed=7), handlebars()]
    return frame(L(lang, "A metal cover on the wet road ahead", "Una tapa metálica en la calzada mojada"), "".join(inner))


def q_gravel_bend(lang):
    import random
    rnd = random.Random(5)
    dots = "".join(f'<circle cx="{rnd.uniform(118, 230):.1f}" cy="{rnd.uniform(112, 150):.1f}" r="{rnd.uniform(1.4, 3):.1f}" fill="#a8a29e"/>' for _ in range(70))
    inner = [rect(0, 0, W, 76, "#e0f2fe"), rect(0, 76, W, H - 76, GRASS),
             f'<path d="M80 220 Q120 116 360 90 L360 112 Q262 130 300 220 Z" fill="{ASPH}"/>',
             '<path d="M190 220 Q196 124 360 101" fill="none" stroke="#ffffff" stroke-width="3" stroke-dasharray="14 12"/>', dots, handlebars()]
    return frame(L(lang, "Loose gravel on a right-hand bend", "Gravilla suelta en una curva a la derecha"), "".join(inner))


# ---------------------------------------------------------------- question pictures: the rider
def _breathalyser(lang, value, rows):
    v = value if lang == "en" else value.replace(".", ",")
    return frame(L(lang, f"A breath test: {v} mg/l", f"Una prueba de alcohol: {v} mg/l"),
                 rect(0, 0, W, H, "#f1f5f9") + rect(58, 14, 20, 26, "#e5e7eb", 4, "#94a3b8", 1.2) + rect(26, 34, 84, 166, "#1f2937", 18)
                 + rect(38, 54, 60, 46, "#a7f3d0", 6) + txt(68, 82, v, 19, 900, INK, "middle") + txt(68, 95, "mg/l", 10, 700, SLATE, "middle")
                 + f'<circle cx="54" cy="130" r="9" fill="#475569"/><circle cx="82" cy="130" r="9" fill="#475569"/>' + rect(44, 156, 48, 10, "#475569", 4)
                 + spec_card(134, 40, 212, L(lang, "RIDER", "CONDUCTOR"), rows))


def q_breath_16(lang):
    return _breathalyser(lang, "0.12", [(L(lang, "Age", "Edad"), L(lang, "16", "16 años")), (L(lang, "Licence", "Permiso"), L(lang, "AM, 8 months", "AM, 8 meses")),
                                        (L(lang, "Vehicle", "Vehículo"), L(lang, "moped", "ciclomotor"))])


def q_breath_new(lang):
    return _breathalyser(lang, "0.18", [(L(lang, "Age", "Edad"), L(lang, "19", "19 años")), (L(lang, "Licence", "Permiso"), L(lang, "AM, 1 year", "AM, 1 año")),
                                        (L(lang, "Vehicle", "Vehículo"), L(lang, "moped", "ciclomotor"))])


def q_breath_adult(lang):
    return _breathalyser(lang, "0.20", [(L(lang, "Age", "Edad"), L(lang, "30", "30 años")), (L(lang, "Licence", "Permiso"), L(lang, "AM, 12 years", "AM, 12 años")),
                                        (L(lang, "Vehicle", "Vehículo"), L(lang, "moped", "ciclomotor"))])


def q_medicine(lang):
    picto = f'<svg x="214" y="88" width="64" height="64" viewBox="0 0 100 100">{s_warn(s_at(s_car(), 50, 63, 1.25))}</svg>'
    return frame(L(lang, "A medicine box with a pictogram", "Una caja de medicamento con un pictograma"),
                 rect(0, 0, W, H, "#f1f5f9") + '<polygon points="70,70 100,44 310,44 280,70" fill="#e2e8f0" stroke="#94a3b8" stroke-width="1.5"/>'
                 + '<polygon points="280,70 310,44 310,154 280,180" fill="#cbd5e1" stroke="#94a3b8" stroke-width="1.5"/>'
                 + rect(70, 70, 210, 110, "#ffffff", 4, "#94a3b8", 1.5) + rect(70, 70, 210, 16, "#0ea5e9", 3)
                 + txt(86, 112, L(lang, "TABLETS", "COMPRIMIDOS"), 15, 900, INK) + txt(86, 132, "20 × 10 mg", 12, 600, SLATE)
                 + txt(86, 160, L(lang, "Oral use", "Vía oral"), 11, 500, MUTED) + picto)


def q_gps(lang):
    hy = 70
    phone = (rect(150, 104, 60, 84, "#111827", 9) + rect(155, 110, 50, 70, "#e0f2fe", 4)
             + '<path d="M162 172 L170 150 L188 140 L196 118" fill="none" stroke="#2563eb" stroke-width="4" stroke-linecap="round"/>'
             + f'<circle cx="162" cy="172" r="4" fill="{AMBER}"/>' + line(180, 186, 180, 196, "#334155", 5))
    return frame(L(lang, "A phone used as sat-nav, mounted on the handlebar", "Un móvil usado como navegador, sujeto al manillar"),
                 persp_road(hy) + handlebars() + phone)


def q_night_clock(lang):
    import math
    cx, cy, r = 150, 112, 70
    ticks = "".join(line(round(cx + (r - 8) * math.sin(a), 1), round(cy - (r - 8) * math.cos(a), 1), round(cx + (r - 2) * math.sin(a), 1), round(cy - (r - 2) * math.cos(a), 1), INK, 3)
                    for a in [i * math.pi / 6 for i in range(12)])
    ha = (3.5 / 12) * 2 * math.pi
    hands = (line(cx, cy, round(cx + 36 * math.sin(ha), 1), round(cy - 36 * math.cos(ha), 1), INK, 6) + line(cx, cy, cx, cy + 54, INK, 4)
             + f'<circle cx="{cx}" cy="{cy}" r="5" fill="{INK}"/>')
    stars = "".join(f'<circle cx="{x}" cy="{y}" r="2" fill="#fde68a"/>' for x, y in [(250, 40), (300, 70), (330, 30), (270, 150), (320, 180), (30, 30)])
    return frame(L(lang, "3:30 in the morning", "Las 3:30 de la madrugada"),
                 rect(0, 0, W, H, "#1e293b") + stars + '<path d="M292 96 A28 28 0 1 1 262 128 A22 22 0 1 0 292 96 Z" fill="#fde68a"/>'
                 + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#ffffff" stroke="#94a3b8" stroke-width="4"/>' + ticks + hands)


def q_windsock(lang):
    sock = "".join(f'<polygon points="{226 - i * 22},{48 + i * 2.5} {204 - i * 22},{50.5 + i * 2.5} {204 - i * 22},{75.5 - i * 2.5} {226 - i * 22},{78 - i * 2.5}" fill="{c}" stroke="#7f1d1d" stroke-width="1"/>'
                   for i, c in enumerate(["#dc2626", "#ffffff", "#dc2626", "#ffffff", "#dc2626"]))
    return frame(L(lang, "A windsock beside the road", "Una manga de viento junto a la carretera"),
                 rect(0, 0, W, 150, "#e0f2fe") + rect(0, 150, W, 70, GRASS) + rect(0, 168, W, 40, ASPH) + rect(0, 186, W, 3, "#ffffff")
                 + post(232, 40, 168) + sock
                 + '<path d="M40 60 Q70 50 100 60 M30 90 Q64 80 96 90" fill="none" stroke="#94a3b8" stroke-width="3" stroke-linecap="round"/>')


def q_speedo(lang):
    import math
    cx, cy, r = 180, 150, 104
    out = [rect(0, 0, W, H, "#0f172a"), f'<path d="M{cx - r} {cy} A{r} {r} 0 0 1 {cx + r} {cy}" fill="none" stroke="#334155" stroke-width="16"/>']
    for v in range(0, 61, 10):
        a = math.pi * (1 - v / 60)
        x1, y1 = cx + (r - 18) * math.cos(a), cy - (r - 18) * math.sin(a)
        x2, y2 = cx + (r - 2) * math.cos(a), cy - (r - 2) * math.sin(a)
        tx, ty = cx + (r - 34) * math.cos(a), cy - (r - 34) * math.sin(a)
        out.append(line(round(x1, 1), round(y1, 1), round(x2, 1), round(y2, 1), "#e2e8f0", 3) + txt(round(tx, 1), round(ty + 5, 1), str(v), 14, 700, "#e2e8f0", "middle"))
    a = math.pi * (1 - 45 / 60)
    out.append(line(cx, cy, round(cx + (r - 26) * math.cos(a), 1), round(cy - (r - 26) * math.sin(a), 1), "#f97316", 5) + f'<circle cx="{cx}" cy="{cy}" r="9" fill="#f97316"/>')
    out.append(txt(cx, cy + 34, "km/h", 14, 700, "#94a3b8", "middle") + txt(cx, cy + 58, "45", 22, 900, "#ffffff", "middle"))
    return frame(L(lang, "Your speedometer shows 45 km/h", "Tu velocímetro marca 45 km/h"), "".join(out))
