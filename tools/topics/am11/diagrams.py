# -*- coding: utf-8 -*-
"""Original SVG drawings for Category AM, Topic 11 (first aid), EN/ES. No third-party artwork.

Study figures: pas_moped and protect_moped are the moped versions of the rider's PAS and scene drawings (no V-16
duty and no vest duty on a moped); the helmet drawing comes from Category A1/A2, Topic 11, and the other first-aid
drawings (112, assessment, airway, recovery position, CPR, bleeding, shock) come with the blocks of Category B,
Topic 11.
Question pictures (q_…) are small drawings for the test, built with tools/qpics.py. Positions are numbered, never
lettered (the answer options are A, B, C)."""

from svgkit import NAVY, TEAL, AMBER, RED, SLATE, INK, svg, txt, lines  # noqa: F401
from qpics import L, frame, at, scooter, tag, moped_top, car_top, ASPH, GRASS, YOU, W, H
from qpics import rect as R, line as Ln
from ..b02.diagrams import rect, car_h, ASPHALT, VERGE, WHITE
from ..b09.diagrams import LINE
from ..b10.diagrams import arrow, rot, badge
from ..b11.diagrams import limb, poly, head, _standing, SKIN, CLOTH, DARK, BLOOD
from ..a11.diagrams import helmet_off  # noqa: F401  (shared with Topic A11)

PALE = "#efe2d0"
GLOVE = "#60a5fa"
SHELL = "#facc15"
VISOR = "#1e3a5f"


# ---------------------------------------------------------------- study figure: the PAS rule on a moped
def pas_moped(lang):
    steps = [
        (TEAL, L(lang, "1 · PROTECT", "1 · PROTEGER"),
         L(lang, ["Yourself: stop somewhere safe,", "off the carriageway, engine off;", "vest on, if you carry one.", "The scene: vehicles off the", "road, engine off, no smoking.", "The victims: don’t move them", "unless there is danger."],
           ["A ti: para en un lugar seguro,", "fuera de la calzada, motor", "parado; mejor con chaleco.", "El lugar: vehículos fuera de", "la calzada, motor parado, no", "fumar. A las víctimas: no", "moverlas salvo peligro."])),
        (AMBER, L(lang, "2 · ALERT", "2 · AVISAR"),
         L(lang, ["Call 112: free, works without", "credit, the same in the whole", "EU, answered in your language.", "Say where, how many are hurt", "and how, what happened, and", "who you are."],
           ["Llama al 112: gratuito, sin", "saldo, común en toda la UE,", "te atienden en tu idioma.", "Di dónde, cuántos heridos y", "cómo están, qué ha pasado y", "quién eres."])),
        (RED, L(lang, "3 · HELP", "3 · SOCORRER"),
         L(lang, ["Only if you know how; if not,", "wait for the medical team.", "Stay calm, worst cases first.", "Loosen tight clothing, cover", "them, nothing to eat or drink,", "don’t remove the helmet,", "stay with them."],
           ["Solo si sabes hacerlo; si no,", "espera a los sanitarios.", "Calma, primero los más graves.", "Afloja la ropa, abrígales, nada", "de comer ni beber, no quites", "el casco, acompáñales."])),
    ]
    p = []
    for i, (col, title, body) in enumerate(steps):
        x = 14 + i * 238
        p.append(rect(x, 10, 216, 46, col, 10) + txt(x + 108, 40, title, 17, 800, "#fff", "middle"))
        p.append(rect(x, 64, 216, 132, "#fff", 10, f' stroke="{LINE}" stroke-width="1.5"') + lines(x + 12, 86, body, 11, 500, INK, "start", 15))
        if i < 2:
            p.append(arrow(x + 218, 33, x + 236, 33, SLATE, 3, 9))
    return svg(720, 204, "".join(p), L(lang, "The PAS rule: protect, alert, help", "La regla PAS: proteger, avisar, socorrer"))


# ---------------------------------------------------------------- study figure: protecting yourself and the scene on a moped
def protect_moped(lang):
    top, mid, edge, sh = 40, 100, 160, 196
    p = [rect(0, 0, 720, top, VERGE), rect(0, top, 720, edge - top, ASPHALT), rect(0, edge, 720, sh - edge, "#9ca3af"), rect(0, sh, 720, 64, VERGE)]
    p.append(rect(0, top + 3, 720, 3, WHITE) + rect(0, edge - 3, 720, 3, WHITE))
    for x in range(0, 720, 44):
        p.append(rect(x, mid - 1.5, 24, 3, WHITE))
    p.append(rect(0, sh + 4, 720, 4, "#d1d5db") + "".join(rect(x, sh + 2, 4, 12, "#6b7280") for x in range(10, 720, 60)))
    p.append(car_h(80, 130, "#cbd5e1") + car_h(640, 70, "#cbd5e1", right=False))
    # your moped on the shoulder, engine off, hazard lights if fitted
    p.append(moped_top(170, 178, NAVY, 90, 0.62))
    for hx, hy in ((150, 170), (150, 186), (194, 170), (194, 186)):
        p.append(f'<circle cx="{hx}" cy="{hy}" r="3.5" fill="#f59e0b"/>')
    p.append(f'<g transform="translate(470 178) rotate(-8)">{car_h(0, 0, "#b45309")}</g>')
    p.append(_standing(320, 252))
    for x, y, n in ((170, 158, 1), (320, 178, 2), (470, 156, 3)):
        p.append(badge(x, y - 2, n))
    notes = [
        L(lang, "Moped off the carriageway, engine off; hazard lights if it has them. V-16: not compulsory on a moped.", "Ciclomotor fuera de la calzada y motor parado; luces de emergencia si las tiene. V-16: no obligatoria."),
        L(lang, "Better with a vest (compulsory on a moped only if you ride for work); wait behind the barrier.", "Mejor con chaleco (en ciclomotor solo es obligatorio si circulas por trabajo); espera tras la barrera."),
        L(lang, "Crashed vehicles off the carriageway if they block it: engine off. No smoking.", "Vehículos accidentados fuera de la calzada si obstaculizan: motor parado. No fumar."),
    ]
    for i, n in enumerate(notes):
        y = 284 + i * 22
        p.append(badge(24, y - 4, i + 1, NAVY, 9) + txt(40, y, n, 11.5, 600, INK))
    return svg(720, 346, "".join(p), L(lang, "Protecting yourself and the scene on a moped", "Protegerse y proteger el lugar en ciclomotor"))


# ---------------------------------------------------------------- question pictures: the scene
def q_where_stop(lang):
    inner = [R(0, 0, W, 30, GRASS), R(0, 30, W, 120, ASPH), R(0, 150, W, 32, "#9ca3af"), R(0, 182, W, 38, GRASS),
             R(0, 32, W, 3, "#ffffff"), R(0, 147, W, 3, "#ffffff"), R(0, 186, W, 4, "#d1d5db")]
    inner += [R(x, 88.5, 22, 3, "#ffffff") for x in range(0, W, 40)] + [R(x, 184, 3, 10, "#6b7280") for x in range(12, W, 48)]
    inner.append(car_top(200, 118, "#b45309", 62, 1.0))
    inner.append(moped_top(300, 166, YOU, 90, 0.42) + tag(266, 166, "1"))
    inner.append(moped_top(118, 120, YOU, 90, 0.42) + tag(84, 120, "2"))
    inner.append(moped_top(240, 60, YOU, 90, 0.42) + tag(206, 60, "3"))
    return frame(L(lang, "A crashed car in the lane; three places to stop your moped", "Un turismo accidentado en el carril; tres lugares donde detener tu ciclomotor"), "".join(inner))


def q_112(lang):
    handset = '<path d="M172 156 q-3 10 7 17 l5 -4 -6 -6 q-2 1 -3 -1 l3 -6 -6 -4 z" fill="#ffffff"/>'
    inner = [R(0, 0, W, H, "#f1f5f9"), R(128, 10, 104, 200, DARK, 20), R(136, 30, 88, 160, "#ecfdf5", 6), R(165, 17, 30, 5, "#4b5563", 2),
             txt(180, 92, "112", 34, 900, INK, "middle")]
    inner += [f'<circle cx="{156 + (i % 3) * 24}" cy="{108 + (i // 3) * 14}" r="3.5" fill="#94a3b8"/>' for i in range(6)]
    inner.append(f'<circle cx="180" cy="162" r="16" fill="#16a34a"/>' + handset)
    return frame(L(lang, "A phone dialling 112", "Un móvil marcando el 112"), "".join(inner))


def _helmet_top(cx, cy, r=14):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{SHELL}" stroke="#a16207" stroke-width="2"/><ellipse cx="{cx - 3}" cy="{cy}" rx="{r * 0.45}" ry="{r * 0.7}" fill="{VISOR}"/>'


def q_rider_down(lang):
    inner = [R(0, 0, W, H, ASPH), R(0, 196, W, 3, "#ffffff")] + [R(x, 98, 26, 3, "#ffffff") for x in range(0, W, 46)]
    inner.append('<path d="M250 70 L320 46" stroke="#9ca3af" stroke-width="3" stroke-dasharray="6 5"/>')
    inner.append(moped_top(300, 52, YOU, 115, 0.5))
    # rider on the back, helmet on
    inner.append(limb(160, 132, 196, 104, 9, CLOTH) + limb(160, 156, 196, 182, 9, CLOTH))
    inner.append(R(150, 128, 66, 32, CLOTH, 12) + limb(214, 136, 280, 126, 12, DARK) + limb(214, 152, 280, 166, 12, DARK))
    inner.append(R(276, 118, 12, 14, "#1f2937", 3) + R(276, 160, 12, 14, "#1f2937", 3) + _helmet_top(134, 144, 16))
    return frame(L(lang, "A rider lying on the road, helmet on; the moped further on", "Un motorista tendido en la calzada, con el casco puesto; el ciclomotor más adelante"), "".join(inner))


def q_moped_fire(lang):
    flames = ('<path d="M120 116 C112 92 132 86 126 64 C146 80 150 96 144 112 C152 102 160 98 158 84 C176 100 176 118 164 130 Z" fill="#f97316"/>'
              '<path d="M130 120 C126 104 138 100 136 88 C148 100 150 110 146 122 Z" fill="#fde047"/>')
    smoke = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#9ca3af" opacity="0.55"/>' for x, y, r in ((134, 48, 14), (150, 30, 18), (170, 14, 20)))
    inner = [R(0, 0, W, 150, "#e0f2fe"), R(0, 150, W, 70, ASPH), R(0, 196, W, 3, "#ffffff"), at(scooter(INK, "#64748b"), 180, 122, 1.25), smoke, flames]
    return frame(L(lang, "A moped on fire at the back", "Un ciclomotor ardiendo por la parte trasera"), "".join(inner))


def q_kit(lang):
    inner = [R(0, 0, W, 160, "#f1f5f9"), R(0, 160, W, 60, "#d1d5db"), at(scooter(INK, "#64748b"), 100, 128, 1.05),
             R(206, 86, 120, 76, "#16a34a", 10), R(248, 74, 36, 14, "none", 6, "#15803d", 5),
             R(256, 100, 20, 48, "#ffffff", 2), R(242, 114, 48, 20, "#ffffff", 2)]
    return frame(L(lang, "A moped and a first-aid kit", "Un ciclomotor y un botiquín"), "".join(inner))


# ---------------------------------------------------------------- question pictures: the injured
def q_recovery_pose(lang):
    ARM = "#a5b4c8"
    o = 0
    person = (limb(o + 22, 114, o + 84, 112, 8, ARM) + head(o + 44, 98, 14) + limb(o + 62, 100, o + 146, 96, 26)
              + limb(o + 146, 90, o + 208, 84, 10, DARK) + poly([(o + 146, 104), (o + 172, 132), (o + 204, 124)], 10, DARK)
              + poly([(o + 74, 90), (o + 94, 72), (o + 66, 74)], 8, ARM))
    inner = [R(0, 0, W, H, "#f8fafc"), R(0, 158, W, 62, "#e2e8f0"), at(person, 60, 12, 1.1)]
    return frame(L(lang, "An injured person lying on their side", "Un herido tumbado de lado"), "".join(inner))


def q_chest_points(lang):
    inner = [R(0, 0, W, H, "#f8fafc"), R(160, 54, 40, 14, SKIN, 4), head(180, 36, 20),
             limb(146, 76, 112, 176, 16, CLOTH) + limb(214, 76, 248, 176, 16, CLOTH), head(110, 186, 9) + head(250, 186, 9),
             R(138, 62, 84, 140, CLOTH, 22), limb(162, 198, 158, 226, 22, DARK) + limb(198, 198, 202, 226, 22, DARK),
             tag(180, 104, "1"), tag(212, 86, "3"), tag(180, 160, "2")]
    return frame(L(lang, "A person lying face up, seen from above, with three numbered points", "Una persona boca arriba, vista desde arriba, con tres puntos numerados"), "".join(inner))


def q_child(lang):
    inner = [R(0, 0, W, H, "#f8fafc"), R(0, 152, W, 68, "#e2e8f0"),
             head(108, 128, 22), R(128, 118, 74, 32, "#f472b6", 12), limb(196, 128, 248, 126, 11, "#1e40af") + limb(196, 142, 248, 146, 11, "#1e40af"),
             limb(140, 120, 164, 104, 8, "#f472b6") + limb(140, 148, 164, 162, 8, "#f472b6"),
             '<circle cx="288" cy="132" r="18" fill="#fbbf24"/><path d="M270 132 H306 M288 114 V150" stroke="#ef4444" stroke-width="3"/>']
    return frame(L(lang, "A small child lying unconscious", "Un niño pequeño tendido inconsciente"), "".join(inner))


def _arm(y=120, x1=20, x2=300):
    return limb(x1, y, x2, y, 40, SKIN) + f'<ellipse cx="{x2 + 14}" cy="{y}" rx="24" ry="20" fill="{SKIN}"/>'


def q_gauze_soaked(lang):
    inner = [R(0, 0, W, H, "#f8fafc"), _arm(), R(140, 100, 70, 40, "#ffffff", 3, "#e5e7eb", 1),
             '<ellipse cx="174" cy="120" rx="26" ry="15" fill="#b91c1c" opacity="0.85"/><ellipse cx="166" cy="116" rx="12" ry="7" fill="#7f1d1d" opacity="0.6"/>',
             R(144, 56, 64, 40, GLOVE, 14), R(140, 86, 72, 18, GLOVE, 8), arrow(176, 30, 176, 52, NAVY, 3, 10)]
    return frame(L(lang, "A gloved hand presses on a blood-soaked gauze on an arm", "Una mano con guante presiona una gasa empapada de sangre sobre un brazo"), "".join(inner))


def q_ear_blood(lang):
    drops = "".join(f'<path d="M{x} {y} q-5 8 0 12 q5 -4 0 -12 z" fill="{BLOOD}"/>' for x, y in ((204, 150), (210, 170), (200, 186)))
    inner = [R(0, 0, W, H, "#f8fafc"), R(0, 196, W, 24, "#e2e8f0"),
             f'<circle cx="180" cy="110" r="70" fill="{SKIN}"/>', f'<path d="M112 96 A70 70 0 0 1 248 96 Q240 60 180 42 Q120 60 112 96 Z" fill="#6b4f3a"/>',
             '<ellipse cx="196" cy="118" rx="12" ry="18" fill="#c79a6e"/><ellipse cx="196" cy="120" rx="5" ry="9" fill="#a47148"/>',
             f'<path d="M198 132 Q204 140 204 150" stroke="{BLOOD}" stroke-width="5" fill="none" stroke-linecap="round"/>', drops,
             f'<circle cx="134" cy="106" r="4" fill="{INK}"/><path d="M114 100 L96 124 L116 130 Z" fill="{SKIN}"/><path d="M118 150 q8 4 16 0" stroke="#a47148" stroke-width="3" fill="none"/>']
    return frame(L(lang, "Blood coming from an injured person’s ear", "Sale sangre del oído de un herido"), "".join(inner))


def q_tourniquet(lang):
    inner = [R(0, 0, W, H, "#f8fafc"), _arm(110), R(96, 86, 22, 48, AMBER, 4), R(104, 74, 8, 16, "#92400e", 2),
             '<ellipse cx="236" cy="112" rx="20" ry="11" fill="#b91c1c" opacity="0.9"/>',
             Ln(108, 134, 124, 160, "#64748b", 1.5), R(100, 160, 72, 34, "#ffffff", 4, "#94a3b8", 1.2), txt(136, 183, "14:35", 16, 800, INK, "middle")]
    return frame(L(lang, "A tourniquet on an arm, with a note showing a time", "Un torniquete en un brazo, con una nota que indica una hora"), "".join(inner))


def q_burn(lang):
    stream = "".join(Ln(x, 46, x + 2, 104, "#38bdf8", 3) for x in (168, 176, 184, 192))
    inner = [R(0, 0, W, H, "#f8fafc"), R(140, 14, 80, 20, "#94a3b8", 6), R(172, 30, 16, 18, "#64748b", 3), stream, _arm(126),
             '<ellipse cx="182" cy="126" rx="34" ry="14" fill="#f87171" opacity="0.8"/><ellipse cx="176" cy="124" rx="12" ry="6" fill="#fecaca"/>']
    return frame(L(lang, "A burn on an arm under running water", "Una quemadura en un brazo bajo un chorro de agua"), "".join(inner))


def q_embedded(lang):
    inner = [R(0, 0, W, H, "#f8fafc"), R(0, 170, W, 50, "#e2e8f0"),
             limb(30, 140, 270, 140, 44, SKIN), R(258, 112, 70, 58, DARK, 12),
             '<ellipse cx="164" cy="128" rx="20" ry="10" fill="#b91c1c" opacity="0.85"/>', Ln(164, 128, 204, 50, "#6b7280", 7), Ln(164, 128, 204, 50, "#cbd5e1", 2)]
    return frame(L(lang, "A metal rod stuck in an injured person’s leg", "Una barra metálica clavada en la pierna de un herido"), "".join(inner))


def q_shock_pose(lang):
    g = 176
    sweat = "".join(f'<path d="M{x} {y} q-3 5 0 8 q3 -3 0 -8 z" fill="#38bdf8"/>' for x, y in ((40, g - 44), (70, g - 46), (56, g - 54)))
    inner = [R(0, 0, W, H, "#f8fafc"), Ln(10, g, 350, g, SLATE, 2), R(258, g - 46, 70, 46, "#cbd5e1", 6),
             head(54, g - 16, 16, PALE) + limb(72, g - 16, 186, g - 18, 26) + limb(186, g - 20, 300, g - 56, 12, DARK) + limb(186, g - 12, 300, g - 48, 12, DARK),
             R(90, g - 40, 90, 14, "#93c5fd", 6, None, 1.5, ' opacity="0.9"'), sweat]
    return frame(L(lang, "A pale, sweating injured person lying with the legs raised", "Un herido pálido y sudoroso, tumbado con las piernas elevadas"), "".join(inner))


def q_head_tilt(lang):
    g = 214
    face = (f'<path d="M150 {g - 4} C 112 {g - 4} 98 {g - 40} 108 {g - 66} C 114 {g - 80} 124 {g - 86} 134 {g - 88} L 142 {g - 92} L 150 {g - 106} '
            f'L 158 {g - 94} L 166 {g - 92} L 170 {g - 88} L 184 {g - 86} C 196 {g - 82} 202 {g - 70} 204 {g - 56} L 212 {g - 40} L 204 {g - 8} Z" fill="{SKIN}"/>'
            f'<path d="M150 {g - 4} C 112 {g - 4} 98 {g - 40} 108 {g - 66} C 112 {g - 74} 116 {g - 78} 120 {g - 80} C 112 {g - 50} 124 {g - 22} 150 {g - 12} Z" fill="#6b4f3a"/>'
            f'<ellipse cx="164" cy="{g - 50}" rx="7" ry="10" fill="#c79a6e"/><circle cx="144" cy="{g - 80}" r="3" fill="{INK}"/>')
    hands = (rot(R(104, g - 104, 50, 18, "#c79a6e", 8), -28, 129, g - 95) + arrow(104, g - 112, 82, g - 92, NAVY, 2.5, 9)
             + limb(192, g - 70, 214, g - 96, 7, "#c79a6e") + arrow(226, g - 74, 214, g - 108, NAVY, 2.5, 9))
    person = R(214, g - 50, 178, 50, CLOTH, 16) + R(186, g - 44, 40, 30, SKIN, 8) + face + hands
    inner = [R(0, 0, W, H, "#f8fafc"), Ln(0, 204, W, 204, SLATE, 2), at(person, -40, -10)]
    return frame(L(lang, "One hand on the forehead, fingers under the chin of an unconscious person", "Una mano en la frente y los dedos bajo el mentón de una persona inconsciente"), "".join(inner))
