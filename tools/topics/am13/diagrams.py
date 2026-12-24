# -*- coding: utf-8 -*-
"""Original SVG drawings for Category AM, Topic 13 (the moped: structure, controls, engine, maintenance and
equipment), EN/ES. No third-party artwork.

Study figures: the parts of a scooter and its controls are this topic's own; the two- and four-stroke engine and the
colours of exhaust smoke come from Category A1/A2, Topic 13, so every category shows the same picture.
Question pictures (q_…) are small drawings for the test, built with tools/qpics.py. Positions are numbered, never
lettered (the answer options are A, B, C)."""

from svgkit import NAVY, TEAL, AMBER, RED, SLATE, INK, svg, txt, lines  # noqa: F401
from qpics import L, frame, at, scooter, tag, moped_top, CARD, LINE, W, H
from qpics import rect as R, line as Ln
from ..b10.diagrams import badge
from ..a13.diagrams import strokes, exhaust_smoke  # noqa: F401  (shared with Topic A13)

DARK = "#1e293b"
METAL = "#94a3b8"
OIL = "#b45309"
FLUID = "#fbbf24"
LAMP_OFF = "#334155"


# ---------------------------------------------------------------- study figure: the parts of a scooter
def scooter_parts(lang):
    s, cx, cy = 3.0, 205, 190

    def P(x, y):
        return round(cx + s * x, 1), round(cy + s * y, 1)

    extra = ('<rect x="-42" y="-7" width="30" height="7" rx="2" fill="#fde68a" stroke="#b45309" stroke-width="0.8" stroke-dasharray="2 1.5"/>'   # fuel tank under the seat
             '<rect x="4" y="6" width="12" height="5" rx="1" fill="#334155"/>'                                                                     # battery under the floor
             '<rect x="-44" y="6" width="38" height="12" rx="6" fill="#334155"/>'                                                                  # engine and CVT case
             '<rect x="-66" y="7" width="22" height="7" rx="3" fill="#94a3b8" stroke="#475569" stroke-width="0.8"/>'                              # exhaust
             '<path d="M-44 -6 L-40 10" stroke="#475569" stroke-width="3"/><path d="M-45 -3 L-41 -2 M-44 1 L-40 2 M-43 5 L-39 6" stroke="#cbd5e1" stroke-width="1"/>'  # rear shock
             '<rect x="-56" y="-5" width="6" height="5" rx="1" fill="#ef4444"/><rect x="-55" y="1" width="8" height="5" fill="#fef3c7" stroke="#475569" stroke-width="0.6"/>'  # tail light, plate
             '<circle cx="38" cy="18" r="5" fill="none" stroke="#94a3b8" stroke-width="2"/><circle cx="-36" cy="18" r="6" fill="#cbd5e1" stroke="#475569" stroke-width="1"/>'  # disc, drum
             '<path d="M28 -32 L25 -44" stroke="#1e293b" stroke-width="1.5"/><ellipse cx="24" cy="-46" rx="5" ry="3" fill="#1e293b"/>')              # mirror
    p = [R(8, 8, 410, 312, CARD, 12, LINE, 1.5), Ln(20, cy + 30 * s, 406, cy + 30 * s, "#94a3b8", 2)]
    p.append(at(scooter(INK, "#94a3b8") + extra, cx, cy, s))
    spots = [(1, P(16, -4)), (2, P(-22, 12)), (3, P(-60, 18)), (4, P(-27, -14)), (5, P(10, 3)), (6, P(37, -8)), (7, P(-37, -2)),
             (8, P(38, 18)), (9, P(-36, 18)), (10, P(48, -23)), (11, P(-60, -11)), (12, P(30, -50))]
    for n, (x, y) in spots:
        p.append(badge(x, y, n, TEAL if n in (8, 9) else NAVY, 11))
    names = L(lang, ["Frame and body panels", "Engine and automatic transmission", "Exhaust with silencer", "Fuel tank (under the seat)", "Battery",
                     "Front fork (suspension)", "Rear shock absorber", "Front brake (disc)", "Rear brake (drum or disc)", "Headlight and indicators",
                     "Tail and brake light, number plate", "Mirrors and instruments"],
                    ["Bastidor y carenado", "Motor y transmisión automática", "Escape con silenciador", "Depósito (bajo el asiento)", "Batería",
                     "Horquilla delantera (suspensión)", "Amortiguador trasero", "Freno delantero (de disco)", "Freno trasero (tambor o disco)", "Faro e intermitentes",
                     "Piloto, luz de freno y matrícula", "Espejos e instrumentos"])
    for i, nm in enumerate(names):
        y = 30 + i * 24.5
        p.append(badge(446, y - 4, i + 1, TEAL if i in (7, 8) else NAVY, 10) + txt(464, y, nm, 12, 600, INK))
    return svg(720, 330, "".join(p), L(lang, "The parts of a scooter", "Las partes de un scooter"))


# ---------------------------------------------------------------- study figure: the controls of a scooter
def _beam_icon(x, y, col="#fff", k=1.0):
    return (f'<g transform="translate({x} {y}) scale({k})"><path d="M-2 -7 Q-9 0 -2 7 Z" fill="{col}"/>'
            f'<path d="M2 -6 L10 -6 M2 -2 L10 -2 M2 2 L10 2 M2 6 L10 6" stroke="{col}" stroke-width="1.8"/></g>')


def _horn_icon(x, y, col="#fff", k=1.0):
    return f'<g transform="translate({x} {y}) scale({k})"><path d="M-8 -3 L-3 -3 L5 -9 L5 9 L-3 3 L-8 3 Z" fill="{col}"/></g>'


def _ind_icon(x, y, col="#fff", k=1.0):
    return (f'<g transform="translate({x} {y}) scale({k})"><path d="M-11 0 L-4 -6 L-4 6 Z" fill="{col}"/><path d="M11 0 L4 -6 L4 6 Z" fill="{col}"/></g>')


def _start_icon(x, y, col="#fff", k=1.0):
    return (f'<g transform="translate({x} {y}) scale({k})"><path d="M-5 -4 A7 7 0 1 0 5 -4" fill="none" stroke="{col}" stroke-width="2.2"/>'
            f'<path d="M0 -9 L0 1" stroke="{col}" stroke-width="2.2"/></g>')


def _bars(cx=360, y=170, k=1.0):
    """A scooter handlebar seen from the seat, scaled about (cx, y)."""
    g = (f'<path d="M-250 12 Q-130 -6 0 -6 Q130 -6 250 12" fill="none" stroke="{INK}" stroke-width="12" stroke-linecap="round"/>'
         + R(-300, 0, 84, 30, "#334155", 13) + R(216, 0, 84, 30, "#334155", 13)
         + f'<path d="M-200 -6 Q-250 -30 -300 -22" fill="none" stroke="{METAL}" stroke-width="9" stroke-linecap="round"/>'
         + f'<path d="M200 -6 Q250 -30 300 -22" fill="none" stroke="{METAL}" stroke-width="9" stroke-linecap="round"/>'
         + R(-216, -32, 62, 74, DARK, 10) + R(154, -32, 62, 74, DARK, 10))
    return f'<g transform="translate({cx} {y}) scale({k})">{g}</g>'


def scooter_controls(lang):
    p = [R(8, 8, 704, 250, CARD, 12, LINE, 1.5), _bars(360, 170)]
    # left switches: lights, indicators, horn
    p.append(_beam_icon(174, 152, "#fff", 1.0) + _ind_icon(175, 176, "#fff", 0.85) + _horn_icon(175, 200, "#fff", 1.0))
    # right switches: engine stop, starter
    p.append(R(531, 146, 28, 18, RED, 4) + '<circle cx="545" cy="191" r="12" fill="#475569"/>' + _start_icon(545, 192, "#fff", 0.9))
    # instruments and key
    p.append(R(290, 52, 140, 86, DARK, 16) + '<circle cx="335" cy="95" r="32" fill="#f8fafc"/>' + Ln(335, 95, 318, 82, RED, 3))
    p.append('<circle cx="392" cy="72" r="6" fill="#22c55e"/><circle cx="410" cy="72" r="6" fill="#3b82f6"/><circle cx="392" cy="92" r="6" fill="#ef4444"/><circle cx="410" cy="92" r="6" fill="#f59e0b"/>')
    p.append(R(392, 108, 26, 16, "#64748b", 3))
    p.append('<circle cx="360" cy="226" r="14" fill="#475569"/>' + R(355, 214, 10, 24, "#cbd5e1", 2))
    marks = [(1, 70, 140), (2, 216, 150), (3, 216, 176), (4, 216, 202), (5, 650, 140), (6, 690, 186), (7, 504, 155), (8, 504, 191), (9, 290, 50), (10, 436, 82), (11, 384, 228)]
    for n, x, y in marks:
        p.append(badge(x, y, n, TEAL if n in (1, 5) else NAVY, 10))
    left = L(lang, ["Left lever: rear brake (on a geared moped, the clutch)", "Lights: dipped or main beam, and flash", "Indicators: slide to signal, press to cancel",
                    "Horn button", "Right lever: front brake", "Throttle grip"],
                   ["Maneta izquierda: freno trasero (con marchas, el embrague)", "Luces: cruce o carretera, y ráfagas", "Intermitentes: desliza para señalizar, pulsa para anular",
                    "Botón del claxon", "Maneta derecha: freno delantero", "Puño del acelerador"])
    right = L(lang, ["Engine stop switch (red)", "Starter button (with a brake lever pulled)", "Speedometer and odometer", "Warning and indicator lamps, fuel gauge",
                     "Ignition key: steering lock, off, on"],
                    ["Interruptor de paro del motor (rojo)", "Botón de arranque (con una maneta apretada)", "Velocímetro y cuentakilómetros", "Testigos y chivatos, nivel de combustible",
                     "Llave: bloqueo de dirección, apagado, contacto"])
    for i, t in enumerate(left):
        y = 286 + i * 21
        p.append(badge(24, y - 4, i + 1, TEAL if i in (0, 4) else NAVY, 9) + txt(40, y, t, 11.5, 600, INK))
    for i, t in enumerate(right):
        y = 286 + i * 21
        p.append(badge(384, y - 4, i + 7, NAVY, 9) + txt(400, y, t, 11.5, 600, INK))
    p.append(txt(360, 28, L(lang, "Seen from the seat (an automatic scooter; the layout can vary by make)", "Visto desde el asiento (scooter automático; la disposición puede variar según la marca)"), 11.5, 700, SLATE, "middle"))
    return svg(720, 412, "".join(p), L(lang, "The controls of a scooter", "Los mandos de un scooter"))


# ================================================================ question pictures
def _dash(lamps):
    """An instrument panel: a speedometer and a row of warning lamps; lamps is a list of (svg, lit)."""
    out = [R(0, 0, W, H, CARD), R(40, 30, 280, 160, DARK, 26), '<circle cx="120" cy="110" r="56" fill="#f8fafc"/>', Ln(120, 110, 90, 82, RED, 4), '<circle cx="120" cy="110" r="5" fill="#1e293b"/>']
    for k in range(9):
        import math
        a = math.radians(220 - k * 32.5)
        out.append(Ln(round(120 + 44 * math.cos(a), 1), round(110 - 44 * math.sin(a), 1), round(120 + 52 * math.cos(a), 1), round(110 - 52 * math.sin(a), 1), INK, 2))
    for i, icon in enumerate(lamps):
        x, y = 228 + (i % 2) * 54, 72 + (i // 2) * 50
        out.append(R(x - 22, y - 18, 44, 36, "#0f172a", 8) + icon(x, y))
    return out


def _oil_can(col):
    def f(x, y):
        return (f'<g transform="translate({x} {y})"><path d="M-14 4 L-14 -4 L-4 -4 L-2 -8 L6 -8 L8 -4 L12 -4 L18 -10 L18 -7 L12 4 Z" fill="{col}"/>'
                f'<circle cx="19" cy="2" r="1.8" fill="{col}"/></g>')
    return f


def _battery(col):
    def f(x, y):
        return (f'<g transform="translate({x} {y})">' + R(-13, -8, 26, 16, "none", 2, col, 2.2) + R(-9, -11, 5, 3, col) + R(4, -11, 5, 3, col)
                + f'<path d="M-8 0 L-3 0 M4 0 L9 0 M6.5 -2.5 L6.5 2.5" stroke="{col}" stroke-width="2"/></g>')
    return f


def _beam(col):
    def f(x, y):
        return _beam_icon(x, y, col, 1.1)
    return f


def _ind(col):
    def f(x, y):
        return _ind_icon(x, y, col, 0.9)
    return f


def q_oil_light(lang):
    inner = _dash([_oil_can("#ef4444"), _battery(LAMP_OFF), _beam(LAMP_OFF), _ind(LAMP_OFF)])
    return frame(L(lang, "Your scooter’s dashboard: the oil-can warning lamp is lit", "El cuadro de tu scooter: está encendido el testigo de la aceitera"), "".join(inner))


def q_battery_light(lang):
    inner = _dash([_oil_can(LAMP_OFF), _battery("#ef4444"), _beam(LAMP_OFF), _ind(LAMP_OFF)])
    return frame(L(lang, "While you ride, the battery warning lamp comes on", "Mientras circulas se enciende el testigo de la batería"), "".join(inner))


def q_main_beam(lang):
    inner = _dash([_oil_can(LAMP_OFF), _battery(LAMP_OFF), _beam("#3b82f6"), _ind(LAMP_OFF)])
    return frame(L(lang, "A blue lamp with this symbol is lit on your dashboard", "En tu cuadro está encendido un testigo azul con este símbolo"), "".join(inner))


def q_dipstick(lang):
    inner = [R(0, 0, W, H, CARD)]
    inner.append(R(150, 20, 60, 30, DARK, 8) + R(172, 50, 16, 150, METAL, 4))
    inner.append(R(172, 160, 16, 40, OIL, 4))
    for y, t in ((100, "MAX"), (140, "MIN")):
        inner.append(Ln(160, y, 200, y, INK, 2.5) + txt(208, y + 5, t, 14, 800, INK))
    inner.append(R(172, 100, 16, 40, "none", 0, INK, 1.2, ' stroke-dasharray="3 3"'))
    return frame(L(lang, "The oil dipstick of a four-stroke engine, checked cold: the oil mark is below MIN", "La varilla del aceite de un motor de cuatro tiempos, en frío: la marca de aceite queda por debajo del MIN"), "".join(inner))


def q_two_stroke_mix(lang):
    inner = [R(0, 0, W, H, CARD)]
    # fuel can
    inner.append(f'<path d="M40 70 L120 70 L130 84 L130 190 L40 190 Z" fill="#dc2626"/>' + R(56, 54, 22, 18, "#991b1b", 3) + R(52, 100, 66, 60, "#ef4444", 6))
    inner.append(f'<path d="M58 112 L104 112 M58 128 L104 128 M58 144 L104 144" stroke="#fecaca" stroke-width="3"/>')
    # oil bottle
    inner.append(f'<path d="M160 100 L200 100 L208 116 L208 190 L152 190 L152 116 Z" fill="#1d4ed8"/>' + R(170, 82, 20, 18, "#1e3a8a", 3) + R(160, 134, 40, 30, "#fff", 4)
                 + txt(180, 155, "2T", 16, 800, "#1d4ed8", "middle"))
    inner.append(txt(141, 134, "+", 28, 800, INK, "middle"))
    # moped tank filler
    inner.append(R(240, 120, 100, 70, "#64748b", 14) + '<circle cx="290" cy="128" r="18" fill="#334155"/><circle cx="290" cy="128" r="11" fill="#0f172a"/>')
    inner.append(f'<path d="M216 140 L236 140" stroke="{INK}" stroke-width="3"/><path d="M236 134 L246 140 L236 146 Z" fill="{INK}"/>')
    return frame(L(lang, "A can of petrol, a bottle of two-stroke oil and your moped’s fuel tank", "Una lata de gasolina, una botella de aceite de dos tiempos y el depósito de tu ciclomotor"), "".join(inner))


def _smoke_scene(color, opacity):
    s, gy = 1.45, 186
    inner = [R(0, 0, W, gy, "#e0f2fe"), R(0, gy, W, H - gy, "#9ca3af")]
    inner.append(at(scooter(NAVY, "#64748b", rider=True), 220, gy - 30 * s, s))
    for x, y, r in ((128, 158, 14), (104, 150, 20), (76, 138, 26), (44, 122, 30), (24, 100, 24)):
        inner.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}" opacity="{opacity}"/>')
    return inner


def q_smoke_blue(lang):
    return frame(L(lang, "A moped leaves a bluish-white smoke from the exhaust once the engine is warm", "Un ciclomotor echa humo blanco azulado por el escape con el motor ya caliente"),
                 "".join(_smoke_scene("#93a8d6", 0.75)))


def q_smoke_black(lang):
    return frame(L(lang, "A moped leaves black smoke from the exhaust when it accelerates", "Un ciclomotor echa humo negro por el escape al acelerar"), "".join(_smoke_scene("#111827", 0.8)))


def q_fins(lang):
    inner = [R(0, 0, W, H, CARD)]
    for i in range(7):
        y = 40 + i * 20
        inner.append(R(110, y, 140, 10, "#94a3b8", 4))
    inner.append(R(150, 30, 60, 160, "#64748b", 8))
    for x, y, r in ((128, 62, 12), (226, 84, 14), (120, 126, 15), (232, 150, 12), (136, 168, 10), (206, 46, 9)):
        inner.append(f'<ellipse cx="{x}" cy="{y}" rx="{r + 6}" ry="{r}" fill="#78350f" opacity="0.85"/>')
    return frame(L(lang, "The cylinder of an air-cooled engine, with its fins clogged with mud", "El cilindro de un motor refrigerado por aire, con las aletas tapadas de barro"), "".join(inner))


def q_radiator_hot(lang):
    inner = [R(0, 0, W, H, CARD)]
    inner.append(R(120, 70, 110, 120, "#e2e8f0", 10, "#64748b", 2) + R(150, 48, 50, 24, DARK, 6))
    inner.append(R(122, 120, 106, 68, "#22c55e", 8, None, 1, ' opacity="0.45"'))
    for x in (150, 175, 200):
        inner.append(f'<path d="M{x} 40 Q{x - 10} 28 {x} 16 Q{x + 10} 4 {x} -8" fill="none" stroke="#94a3b8" stroke-width="4" stroke-linecap="round"/>')
    inner.append(R(280, 50, 20, 110, "#fff", 10, INK, 2) + '<circle cx="290" cy="170" r="17" fill="#ef4444" stroke="#1e293b" stroke-width="2"/>' + R(285, 70, 10, 92, "#ef4444", 4))
    return frame(L(lang, "The coolant tank of a hot engine, steaming; the temperature is high", "El depósito de refrigerante de un motor caliente, echando vapor; la temperatura es alta"), "".join(inner))


def q_chain_dry(lang):
    inner = [R(0, 0, W, H, "#e2e8f0")]
    for x in range(20, 360, 34):
        for y in (14, 40):
            inner.append(Ln(x, y, x - 6, y + 14, "#60a5fa", 2.5))
    inner.append('<circle cx="70" cy="140" r="34" fill="#64748b"/><circle cx="290" cy="140" r="56" fill="#64748b"/><circle cx="70" cy="140" r="10" fill="#334155"/><circle cx="290" cy="140" r="14" fill="#334155"/>')
    for (y1, y2) in ((106, 84), (174, 196)):
        for k in range(14):
            x = 70 + k * 16
            yy = y1 + (y2 - y1) * (x - 70) / 220
            inner.append(R(x - 6, yy - 5, 14, 10, "#b45309", 4, "#78350f", 1.2))
    return frame(L(lang, "The chain of a geared moped after riding in the rain: dry and rusty", "La cadena de un ciclomotor con marchas tras circular con lluvia: seca y oxidada"), "".join(inner))


def _tyre_side(cx, cy, r, bulge=False):
    out = [f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#1f2937"/>', f'<circle cx="{cx}" cy="{cy}" r="{r * 0.62:.1f}" fill="#cbd5e1" stroke="#64748b" stroke-width="3"/>',
           f'<circle cx="{cx}" cy="{cy}" r="{r * 0.18:.1f}" fill="#64748b"/>']
    if bulge:
        out.append(f'<ellipse cx="{cx + r * 0.8:.1f}" cy="{cy - r * 0.15:.1f}" rx="{r * 0.2:.1f}" ry="{r * 0.28:.1f}" fill="#374151" stroke="#111827" stroke-width="2"/>')
        out.append(f'<path d="M{cx + r * 0.72:.1f} {cy - r * 0.32:.1f} L{cx + r * 0.86:.1f} {cy - r * 0.18:.1f} L{cx + r * 0.74:.1f} {cy - r * 0.02:.1f}" fill="none" stroke="#9ca3af" stroke-width="2"/>')
    return "".join(out)


def q_tyre_bulge(lang):
    inner = [R(0, 0, W, H, CARD), _tyre_side(180, 110, 92, bulge=True)]
    inner.append(f'<circle cx="{180 + 92 * 0.8:.1f}" cy="{110 - 92 * 0.15:.1f}" r="30" fill="none" stroke="{RED}" stroke-width="3"/>')
    return frame(L(lang, "Your moped’s tyre has a bulge and a crack on its sidewall", "El neumático de tu ciclomotor tiene un bulto y una grieta en el flanco"), "".join(inner))


def q_tyre_worn(lang):
    inner = [R(0, 0, W, H, CARD), R(70, 20, 220, 180, "#1f2937", 18)]
    for i, x in enumerate(range(96, 280, 36)):
        inner.append(R(x, 30, 6, 160, "#374151", 3))
    inner.append(f'<path d="M180 120 L196 104 L212 120 Z" fill="#9ca3af"/>' + R(170, 126, 52, 6, "#9ca3af", 2))
    inner.append(f'<circle cx="196" cy="116" r="28" fill="none" stroke="{RED}" stroke-width="3"/>')
    return frame(L(lang, "The tread of your moped’s tyre: the grooves are worn down to the wear indicator", "La banda de rodadura de tu ciclomotor: las ranuras se han gastado hasta el indicador de desgaste"), "".join(inner))


def q_brake_fluid(lang):
    inner = [R(0, 0, W, H, CARD)]
    inner.append(f'<path d="M20 170 Q180 140 340 170" fill="none" stroke="{INK}" stroke-width="12" stroke-linecap="round"/>')
    inner.append(R(110, 40, 140, 100, "#475569", 12) + R(140, 60, 80, 60, "#f8fafc", 6) + R(140, 106, 80, 14, FLUID, 0))
    for y, t in ((70, "MAX"), (96, "MIN")):
        inner.append(Ln(134, y, 262, y, INK, 2) + txt(268, y + 5, t, 13, 800, INK))
    inner.append(R(126, 24, 108, 20, DARK, 6))
    return frame(L(lang, "The front brake fluid reservoir on the handlebar: the level is below MIN", "El depósito del líquido de frenos en el manillar: el nivel está por debajo del MIN"), "".join(inner))


def q_switches(lang):
    inner = [R(0, 0, W, H, CARD), R(0, 120, 120, 48, "#334155", 20), f'<path d="M120 140 L360 130" stroke="{INK}" stroke-width="16" stroke-linecap="round"/>']
    inner.append(R(110, 70, 150, 120, DARK, 14))
    inner.append(_beam_icon(150, 102, "#fff", 1.3) + _horn_icon(150, 156, "#fff", 1.3) + _ind_icon(222, 130, "#fff", 1.1))
    inner.append(tag(124, 102, "1") + tag(124, 156, "2") + tag(222, 102, "3"))
    return frame(L(lang, "The left-hand switches of a scooter: 1 the light symbol, 2 the horn symbol, 3 the indicator arrows",
                   "Los mandos de la izquierda de un scooter: 1 el símbolo de luces, 2 el del claxon, 3 las flechas de los intermitentes"), "".join(inner))


def q_kill_switch(lang):
    inner = [R(0, 0, W, H, CARD), R(240, 120, 120, 48, "#334155", 20), f'<path d="M0 130 L240 140" stroke="{INK}" stroke-width="16" stroke-linecap="round"/>']
    inner.append(R(100, 70, 150, 120, DARK, 14) + R(130, 88, 44, 30, RED, 6) + '<circle cx="152" cy="156" r="18" fill="#475569"/>' + _start_icon(152, 157, "#fff", 1.1))
    inner.append(tag(196, 103, "1"))
    return frame(L(lang, "The right-hand switches of a moped: a red switch (1) and a round button", "Los mandos de la derecha de un ciclomotor: un interruptor rojo (1) y un botón redondo"), "".join(inner))


def q_quad_pedals(lang):
    inner = [R(0, 0, W, H, "#1f2937"), R(0, 180, W, 40, "#111827")]
    inner.append(R(110, 60, 70, 100, "#4b5563", 10, "#9ca3af", 2) + R(220, 70, 36, 100, "#4b5563", 8, "#9ca3af", 2))
    for y in range(74, 150, 14):
        inner.append(Ln(122, y, 168, y, "#6b7280", 3))
    for y in range(84, 160, 14):
        inner.append(Ln(228, y, 248, y, "#6b7280", 3))
    inner.append(tag(145, 40, "1") + tag(238, 50, "2"))
    return frame(L(lang, "The two pedals of a light quadricycle with automatic transmission: 1 wide, on the left; 2 narrow, on the right",
                   "Los dos pedales de un cuatriciclo ligero automático: 1 ancho, a la izquierda; 2 estrecho, a la derecha"), "".join(inner))


def q_ev_charge(lang):
    s, gy = 1.3, 190
    inner = [R(0, 0, W, gy, "#f1f5f9"), R(0, gy, W, H - gy, "#cbd5e1"), R(300, 20, 60, gy - 20, "#e2e8f0")]
    inner.append(at(scooter(NAVY, "#64748b"), 120, gy - 30 * s, s))
    inner.append(R(220, 150, 46, 30, "#334155", 6) + '<circle cx="232" cy="165" r="3" fill="#22c55e"/>')
    inner.append(R(316, 100, 22, 30, "#fff", 4, "#64748b", 1.5) + '<circle cx="323" cy="112" r="2.5" fill="#1e293b"/><circle cx="331" cy="112" r="2.5" fill="#1e293b"/>')
    inner.append(f'<path d="M266 165 Q300 170 320 124" fill="none" stroke="#1e293b" stroke-width="3"/><path d="M220 165 Q170 186 120 150" fill="none" stroke="#1e293b" stroke-width="3"/>')
    inner.append(f'<path d="M232 128 L224 142 L232 142 L226 156" fill="none" stroke="{AMBER}" stroke-width="3"/>')
    return frame(L(lang, "An electric moped charging from a wall socket through a charger", "Un ciclomotor eléctrico cargándose en un enchufe a través de un cargador"), "".join(inner))


def q_disc_lock(lang):
    inner = [R(0, 0, W, H, CARD), '<circle cx="150" cy="120" r="84" fill="#1f2937"/><circle cx="150" cy="120" r="56" fill="#e2e8f0"/>',
             '<circle cx="150" cy="120" r="40" fill="#cbd5e1" stroke="#94a3b8" stroke-width="3"/><circle cx="150" cy="120" r="10" fill="#64748b"/>']
    for k in range(8):
        import math
        a = math.radians(k * 45)
        inner.append(f'<circle cx="{150 + 28 * math.cos(a):.1f}" cy="{120 + 28 * math.sin(a):.1f}" r="3.5" fill="#94a3b8"/>')
    inner.append(R(172, 108, 40, 24, "#facc15", 6, "#a16207", 2))
    inner.append(f'<path d="M212 120 C260 120 250 70 280 60 C320 48 300 20 330 14" fill="none" stroke="#ef4444" stroke-width="4"/>')
    inner.append(f'<path d="M300 0 L360 0 L360 24 L310 24 Z" fill="{INK}"/>')
    return frame(L(lang, "A disc lock on the front brake disc, with a red cable running up to the handlebar", "Un antirrobo de disco en el freno delantero, con un cable rojo que sube hasta el manillar"), "".join(inner))


def q_mirrors(lang):
    inner = [R(0, 0, W, H, CARD), moped_top(180, 120, "#64748b", 0, 1.4)]
    for sx, n in ((-1, "1"), (1, "2")):
        x = 180 + sx * 40
        inner.append(Ln(180 + sx * 30, 74, x, 50, INK, 3) + f'<ellipse cx="{x}" cy="46" rx="14" ry="8" fill="#334155"/>' + tag(x + sx * 30, 40, n))
    return frame(L(lang, "A two-wheeled moped seen from above; 1 its left mirror, 2 its right mirror", "Un ciclomotor de dos ruedas visto desde arriba; 1 su espejo izquierdo, 2 su espejo derecho"), "".join(inner))
