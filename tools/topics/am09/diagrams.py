# -*- coding: utf-8 -*-
"""Original SVG drawings for Category AM, Topic 9 (documentation), EN/ES. No third-party artwork.

Study figures: who_rides (which licences cover which vehicles) and moped_papers / moped_plate are this topic's own;
the ITV calendar comes from Category A1/A2, Topic 9, and the insurance grid and the points path from Category B,
Topic 9, so every category shows the same picture.
Question pictures (q_…) are small drawings for the test, built with tools/qpics.py. Positions are numbered, never
lettered (the answer options are A, B, C)."""

from svgkit import NAVY, TEAL, AMBER, RED, SLATE, INK, svg, txt, lines  # noqa: F401
from qpics import L, frame, rect, line, chip, spec_card, at, scooter, microcar, motorbike, tag, post, CARD, LINE, MUTED
from ..b02.diagrams import tick, cross
from ..a09.diagrams import itv_timeline, points_path, insurance_grid  # noqa: F401  (shared with Topics A9 and B9)

YEL = "#facc15"
SKIN = "#f1c27d"


# ------------------------------------------------------------------------------------------ helpers
def _ground(y=196):
    return rect(0, y, 360, 220 - y, "#e5e7eb") + line(0, y, 360, y, "#94a3b8", 2)


def _mplate(cx, cy, s=1.0):
    """A moped number plate: retroreflective yellow, black characters, C + four digits + three letters."""
    w, h = 70 * s, 56 * s
    return (rect(cx - w / 2, cy - h / 2, w, h, YEL, 4 * s, "#1f2937", 1.6 * s)
            + txt(cx, cy - 3 * s, "C 1234", 17 * s, 900, INK, "middle") + txt(cx, cy + 19 * s, "BCD", 17 * s, 900, INK, "middle"))


def _rear(case=False, bag=False):
    """A scooter-type moped seen from behind, centred on x = 0, wheel on the ground at y = 0."""
    out = [line(-62, -122, 62, -122, "#334155", 5), line(-56, -122, -62, -138, "#334155", 3), line(56, -122, 62, -138, "#334155", 3),
           f'<circle cx="-62" cy="-144" r="8" fill="#cbd5e1" stroke="#334155" stroke-width="2"/>',
           f'<circle cx="62" cy="-144" r="8" fill="#cbd5e1" stroke="#334155" stroke-width="2"/>',
           rect(-10, -56, 20, 56, "#1f2937", 8), rect(-40, -104, 80, 52, "#64748b", 14), rect(-34, -114, 68, 14, INK, 6),
           rect(-12, -96, 24, 10, "#ef4444", 3), rect(-38, -92, 10, 8, "#f59e0b", 2), rect(28, -92, 10, 8, "#f59e0b", 2), _mplate(0, -68, 0.55)]
    if case:
        out.append(rect(-34, -154, 68, 40, "#334155", 8) + rect(-12, -160, 24, 8, "#1f2937", 3))
    if bag:
        out.append('<path d="M6 -90 Q12 -116 20 -90 M24 -90 Q30 -116 38 -90" stroke="#0f766e" stroke-width="3" fill="none"/>'
                   + rect(-2, -90, 44, 46, "#0f766e", 6))
    return "".join(out)


def _bare(hx, seat_y, c=INK, lean=-4):
    """A seated passenger with NO helmet (skin-coloured head, hair); hips at (hx, seat_y)."""
    top = seat_y - 40
    return (f'<path d="M{hx} {seat_y} L{hx + lean + 4} {top + 12}" stroke="{c}" stroke-width="10" stroke-linecap="round"/>'
            f'<circle cx="{hx + lean + 6}" cy="{top}" r="8" fill="{SKIN}"/>'
            f'<path d="M{hx + lean - 2} {top - 1} Q{hx + lean + 4} {top - 13} {hx + lean + 14} {top - 4}" fill="none" stroke="#78350f" stroke-width="4" stroke-linecap="round"/>'
            f'<path d="M{hx} {seat_y} L{hx + 14} {seat_y + 4} L{hx + 16} {seat_y + 20}" fill="none" stroke="{c}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M{hx + lean + 5} {top + 16} L{hx + lean + 18} {top + 30}" stroke="{c}" stroke-width="5.5" stroke-linecap="round"/>')


def _licence(lang, x, y, issued, valid, code=None):
    """A stylised licence card (specimen): issue date, expiry date, category AM and, optionally, a code."""
    out = [rect(x, y, 250, 150, "#fbcfe8", 12, "#db2777", 1.5), rect(x, y, 250, 30, "#f9a8d4", 12), rect(x, y + 18, 250, 12, "#f9a8d4"),
           txt(x + 14, y + 21, L(lang, "DRIVING LICENCE · SPECIMEN", "PERMISO DE CONDUCCIÓN · MODELO"), 11, 800, "#831843"),
           rect(x + 14, y + 42, 54, 66, "#f8fafc", 6, "#db2777", 1), txt(x + 41, y + 82, "?", 26, 800, "#cbd5e1", "middle")]
    for i, (k, v) in enumerate([(L(lang, "4a. Issued", "4a. Expedición"), issued), (L(lang, "4b. Valid until", "4b. Válido hasta"), valid)]):
        out.append(txt(x + 80, y + 52 + i * 19, k, 10, 600, "#831843") + txt(x + 238, y + 52 + i * 19, v, 11, 800, INK, "end"))
    out.append(rect(x + 80, y + 86, 76, 26, "#ffffff", 6, "#db2777", 1) + txt(x + 88, y + 104, "9.", 10, 600, "#831843") + txt(x + 104, y + 105, "AM", 15, 900, INK))
    if code:
        out.append(rect(x + 162, y + 86, 76, 26, "#ffffff", 6, RED, 2) + txt(x + 168, y + 104, "12.", 10, 600, "#831843") + txt(x + 208, y + 105, code, 13, 900, RED, "middle"))
    out.append(txt(x + 14, y + 134, L(lang, "Categories and codes on the back", "Categorías y códigos al dorso"), 10, 500, "#9d174d"))
    return "".join(out)


def _sheet(cx, cy, s=1.0, mark=None, color="#ffffff"):
    """A paper document icon: a sheet with a folded corner and a few lines; mark 'tick' adds a green tick."""
    w, h = 46 * s, 58 * s
    x, y = cx - w / 2, cy - h / 2
    out = [f'<path d="M{x} {y} L{x + w - 12 * s} {y} L{x + w} {y + 12 * s} L{x + w} {y + h} L{x} {y + h} Z" fill="{color}" stroke="#475569" stroke-width="{1.6 * s}"/>',
           f'<path d="M{x + w - 12 * s} {y} L{x + w - 12 * s} {y + 12 * s} L{x + w} {y + 12 * s}" fill="none" stroke="#475569" stroke-width="{1.4 * s}"/>']
    for i in range(4):
        out.append(line(x + 7 * s, y + (18 + i * 9) * s, x + w - 8 * s, y + (18 + i * 9) * s, "#94a3b8", 2 * s))
    if mark == "tick":
        out.append(tick(x + w - 8 * s, y + h - 8 * s, 9 * s))
    return "".join(out)


def _card_icon(cx, cy, s=1.0):
    return (rect(cx - 30 * s, cy - 19 * s, 60 * s, 38 * s, "#fbcfe8", 5 * s, "#db2777", 1.4 * s) + rect(cx - 25 * s, cy - 12 * s, 16 * s, 20 * s, "#f8fafc", 2 * s)
            + line(cx - 4 * s, cy - 8 * s, cx + 24 * s, cy - 8 * s, "#db2777", 2.4 * s) + line(cx - 4 * s, cy, cx + 20 * s, cy, "#db2777", 2.4 * s)
            + line(cx - 4 * s, cy + 8 * s, cx + 14 * s, cy + 8 * s, "#db2777", 2.4 * s))


def _shield(cx, cy, s=1.0):
    return (f'<path d="M{cx} {cy - 28 * s} L{cx + 24 * s} {cy - 18 * s} L{cx + 22 * s} {cy + 6 * s} Q{cx + 16 * s} {cy + 22 * s} {cx} {cy + 30 * s} '
            f'Q{cx - 16 * s} {cy + 22 * s} {cx - 22 * s} {cy + 6 * s} L{cx - 24 * s} {cy - 18 * s} Z" fill="#dbeafe" stroke="{NAVY}" stroke-width="{2 * s}"/>'
            + tick(cx, cy, 11 * s))


# ---------------------------------------------------------------- study figure: which licence covers which vehicle
def who_rides(lang):
    cols = L(lang, [["Two-wheel moped"], ["Three-wheel moped,", "light quadricycle"], ["Motorcycle", "up to 125 cc"]],
             [["Ciclomotor de dos ruedas"], ["Ciclomotor de tres ruedas,", "cuatriciclo ligero"], ["Motocicleta", "hasta 125 c.c."]])
    icons = [at(scooter(), 0, 0, 0.62), at(microcar(), 0, -4, 0.5), at(motorbike(), 0, 0, 0.58)]
    rows = [("AM", L(lang, "from 15", "desde 15")), (L(lang, "AM, code 79.02", "AM, código 79.02"), L(lang, "from 15", "desde 15")),
            ("A1", L(lang, "from 16", "desde 16")), ("B", L(lang, "from 18", "desde 18"))]
    marks = [["y", "y", "n"], ["n", "y", "n"], ["y", "y", "y"], ["y", "y", "b3"]]
    x0, cw, y0, rh = 190, 176, 112, 50
    p = []
    for i, c in enumerate(cols):
        cx = x0 + i * cw + (cw - 6) / 2
        p.append(rect(x0 + i * cw, 8, cw - 6, 96, "#e0f2fe", 8) + at(icons[i], cx, 44))
        p.append(lines(cx, 88 - (len(c) - 1) * 7, c, 12, 700, INK, "middle", 14))
    for r, (name, sub) in enumerate(rows):
        y = y0 + r * rh
        p.append(rect(10, y, 172, rh - 6, "#f1f5f9", 8) + txt(96, y + 19, name, 13, 800, INK, "middle") + txt(96, y + 35, sub, 11, 600, SLATE, "middle"))
        for c in range(3):
            p.append(rect(x0 + c * cw, y, cw - 6, rh - 6, "#fff", 8, LINE, 1.2))
            cx, cy = x0 + c * cw + (cw - 6) / 2, y + (rh - 6) / 2
            m = marks[r][c]
            if m == "y":
                p.append(tick(cx - 24, cy, 12) + txt(cx - 6, cy + 4.5, L(lang, "yes", "sí"), 12.5, 700, "#0b7548"))
            elif m == "n":
                p.append(cross(cx - 24, cy, 12) + txt(cx - 6, cy + 4.5, "no", 12.5, 700, RED))
            else:
                p.append(f'<circle cx="{cx - 58}" cy="{cy}" r="12" fill="{AMBER}"/>' + txt(cx - 58, cy + 5, "!", 15, 900, "#fff", "middle")
                         + lines(cx - 40, cy - 3, L(lang, ["after 3 years,", "in Spain only"], ["tras 3 años,", "solo en España"]), 11.5, 700, "#92400e", "start", 13))
    p.append(txt(360, y0 + 4 * rh + 14, L(lang, "A2 and A include everything A1 allows. An old moped licence (licencia de ciclomotores) now counts as an AM.",
                                       "El A2 y el A incluyen todo lo del A1. La antigua licencia de ciclomotores equivale hoy al AM."), 11, 500, MUTED, "middle"))
    return svg(720, y0 + 4 * rh + 24, "".join(p), L(lang, "Which licences let you ride which vehicles", "Qué permisos autorizan a conducir cada vehículo"))


# ---------------------------------------------------------------- study figure: the papers that go with you
def moped_papers(lang):
    cards = [
        (_card_icon(0, 0, 1.2), L(lang, "rider", "conductor"), NAVY, L(lang, ["Driving licence"], ["Permiso de conducción"]),
         L(lang, ["AM, or a licence that", "includes it (A1, A2, A, B)"], ["AM, o un permiso que", "lo incluya (A1, A2, A, B)"])),
        (_sheet(0, 0, 1.1), L(lang, "moped", "ciclomotor"), TEAL, L(lang, ["Registration", "certificate"], ["Licencia o permiso", "de circulación"]),
         L(lang, ["Plate number, owner,", "make and model"], ["Matrícula, titular,", "marca y modelo"])),
        (_sheet(0, 0, 1.1, "tick", "#f0fdf4"), L(lang, "moped", "ciclomotor"), TEAL, L(lang, ["Certificate of", "characteristics"], ["Certificado de", "características"]),
         L(lang, ["or ITV card, plus the", "last ITV report"], ["o tarjeta ITV, y el", "último informe de ITV"])),
        (_shield(0, 0, 1.15), L(lang, "moped", "ciclomotor"), TEAL, L(lang, ["Compulsory", "insurance"], ["Seguro", "obligatorio"]),
         L(lang, ["Agents check it in the", "FIVA database"], ["Los agentes lo consultan", "en el fichero FIVA"])),
    ]
    p = []
    for i, (icon, who, col, title, body) in enumerate(cards):
        x = 8 + i * 178
        cx = x + 85
        p.append(rect(x, 8, 170, 204, CARD, 12, LINE, 1.5) + chip(cx, 18, who.upper(), col, 10.5))
        p.append(at(icon, cx, 82))
        p.append(lines(cx, 140, title, 13, 800, INK, "middle", 16))
        p.append(lines(cx, 140 + len(title) * 16 + 6, body, 11.5, 500, SLATE, "middle", 14))
    p.append(txt(360, 232, L(lang, "Show the originals, certified copies, or the DGT’s miDGT app (the app is valid in Spain only).",
                             "Se muestran los originales, fotocopias cotejadas o la app miDGT de la DGT (la app solo vale en España)."), 11.5, 600, MUTED, "middle"))
    return svg(720, 242, "".join(p), L(lang, "The papers that ride with you", "Los documentos que van contigo"))


def moped_plate(lang):
    pts = L(lang, ["Reflective <b>yellow</b> background, <b>black</b> characters.", "The letter <b>C</b>, four digits and three letters.",
                   "<b>One</b> plate, at the <b>rear</b> (vertical or almost).", "A light quadricycle <b>may</b> also carry one in front.",
                   "The rider keeps it <b>clean and readable</b>."],
             ["Fondo <b>amarillo</b> reflectante, caracteres <b>negros</b>.", "La letra <b>C</b>, cuatro cifras y tres letras.",
              "<b>Una</b> placa, en la parte <b>trasera</b> (vertical o casi).", "El cuatriciclo ligero <b>puede</b> llevar otra delante.",
              "El conductor la mantiene <b>limpia y legible</b>."])
    p = [rect(8, 8, 704, 200, CARD, 12, LINE, 1.5), at(_rear(), 110, 196, 1.08), _mplate(290, 106, 1.5)]
    for i, t in enumerate(pts):
        y = 48 + i * 30
        t = t.replace("<b>", '<tspan font-weight="800">').replace("</b>", "</tspan>")
        p.append(f'<circle cx="400" cy="{y - 4}" r="4" fill="{NAVY}"/>' + txt(414, y, t, 13, 500, INK))
    return svg(720, 216, "".join(p), L(lang, "The moped’s number plate", "La placa de matrícula del ciclomotor"))


# ---------------------------------------------------------------- question pictures
def q_plate_yellow(lang):
    return frame(L(lang, "A yellow number plate with black characters", "Una placa amarilla con caracteres negros"),
                 rect(0, 0, 360, 220, "#f1f5f9") + _mplate(180, 110, 2.0))


def q_plate_hidden(lang):
    return frame(L(lang, "A bag hangs over the moped’s number plate", "Una bolsa tapa la placa de matrícula del ciclomotor"),
                 _ground(206) + at(_rear(case=True, bag=True), 180, 206, 1.15))


def q_v19_windscreen(lang):
    inner = [rect(0, 0, 360, 220, "#e2e8f0"),
             '<path d="M44 150 L316 150 L288 28 L72 28 Z" fill="#dbeafe" stroke="#475569" stroke-width="9" stroke-linejoin="round"/>',
             rect(0, 156, 360, 64, "#334155"), f'<circle cx="104" cy="214" r="46" fill="none" stroke="#1f2937" stroke-width="12"/>',
             rect(170, 34, 20, 14, "#475569", 3)]
    for n, (x, y) in enumerate([(266, 54), (94, 54), (180, 128)], start=1):
        inner.append(rect(x - 13, y - 13, 26, 26, "#ffffff", 4, "#475569", 1.5, ' stroke-dasharray="4 3"') + tag(x, y - 24 if n < 3 else y + 2, str(n)))
    return frame(L(lang, "A light quadricycle’s windscreen, seen from the driver’s seat", "El parabrisas de un cuatriciclo ligero, visto desde el asiento del conductor"),
                 "".join(inner))


def _data_scene(lang, art, rows, title):
    return frame(title, rect(0, 0, 360, 220, "#ffffff") + _ground(196) + at(art, 92, 166, 1.0)
                 + spec_card(186, 22, 162, L(lang, "VEHICLE DATA", "DATOS DEL VEHÍCULO"), rows))


def q_itv_2w(lang):
    return _data_scene(lang, scooter(), [(L(lang, "Wheels", "Ruedas"), "2"), (L(lang, "Registered", "Matriculado"), "03-2023"),
                                         (L(lang, "ITV passed", "ITV pasadas"), L(lang, "none", "ninguna"))],
                       L(lang, "Two-wheel moped registered in March 2023, no ITV yet", "Ciclomotor de dos ruedas matriculado en marzo de 2023, sin ITV"))


def q_itv_quad(lang):
    return _data_scene(lang, at(microcar(), 0, 0, 0.9), [(L(lang, "Type", "Tipo"), L(lang, "light quadricycle", "cuatriciclo ligero")),
                                                          (L(lang, "Registered", "Matriculado"), "05-2023"), (L(lang, "ITV passed", "ITV pasadas"), L(lang, "none", "ninguna"))],
                       L(lang, "Light quadricycle registered in May 2023, no ITV yet", "Cuatriciclo ligero matriculado en mayo de 2023, sin ITV"))


def q_insured_people(lang):
    return frame(L(lang, "A moped with its rider (1) and a passenger (2)", "Un ciclomotor con su conductor (1) y un pasajero (2)"),
                 _ground() + at(scooter(rider=True, passenger=True), 186, 152, 1.5) + tag(171, 34, "1") + tag(135, 34, "2"))


def q_parked(lang):
    return frame(L(lang, "A moped parked in the street, unused for months", "Un ciclomotor aparcado en la calle, sin usar desde hace meses"),
                 rect(0, 172, 360, 48, "#4b5563") + rect(0, 160, 360, 14, "#cbd5e1") + line(0, 160, 360, 160, "#94a3b8", 2)
                 + at(scooter(), 168, 142, 1.3) + line(150, 168, 142, 182, INK, 4)
                 + post(300, 70, 172) + rect(284, 40, 32, 32, "#1d4ed8", 4) + txt(300, 64, "P", 22, 900, "#fff", "middle"))


def q_card_new(lang):
    return frame(L(lang, "Your first licence: AM, issued 10 July 2026", "Tu primer permiso: AM, expedido el 10 de julio de 2026"),
                 rect(0, 0, 360, 220, "#f1f5f9") + _licence(lang, 55, 34, "10-07-2026", "10-07-2036"))


def q_card_expired(lang):
    return frame(L(lang, "An AM licence valid until 15 March 2026", "Un permiso AM válido hasta el 15 de marzo de 2026"),
                 rect(0, 0, 360, 220, "#f1f5f9") + _licence(lang, 55, 34, "15-03-2016", "15-03-2026"))


def q_card_7902(lang):
    return frame(L(lang, "An AM licence with code 79.02", "Un permiso AM con el código 79.02"),
                 rect(0, 0, 360, 220, "#f1f5f9") + _licence(lang, 55, 34, "02-02-2026", "02-02-2036", "79.02"))


def q_points(lang):
    return frame(L(lang, "Your points balance: 8", "Tu saldo de puntos: 8"),
                 rect(0, 0, 360, 220, "#f1f5f9") + rect(70, 24, 220, 172, "#ffffff", 16, LINE, 1.5) + rect(70, 24, 220, 34, NAVY, 16) + rect(70, 44, 220, 14, NAVY)
                 + txt(180, 47, L(lang, "POINTS BALANCE", "SALDO DE PUNTOS"), 13, 800, "#fff", "middle")
                 + txt(180, 128, "8", 64, 900, NAVY, "middle")
                 + lines(180, 156, L(lang, ["AM licence, held for 14 months", "No offences so far"], ["Permiso AM desde hace 14 meses", "Sin infracciones"]), 12, 600, SLATE, "middle", 16))


def q_phone_helmet(lang):
    waves = "".join(f'<path d="M{122 - i * 12} {96 - i * 8} Q{110 - i * 14} {122} {122 - i * 12} {148 + i * 8}" fill="none" stroke="{AMBER}" stroke-width="3.5" stroke-linecap="round"/>' for i in range(3))
    return frame(L(lang, "A phone tucked inside the helmet while riding", "Un móvil metido dentro del casco mientras se conduce"),
                 rect(0, 0, 360, 220, "#f1f5f9") + rect(146, 168, 96, 52, "#475569", 18)
                 + f'<circle cx="190" cy="112" r="62" fill="#1f2937"/>'
                 + '<path d="M212 72 Q252 84 250 124 L214 126 Q206 98 212 72 Z" fill="#93c5fd" stroke="#0f172a" stroke-width="3"/>'
                 + rect(232, 132, 26, 30, "#1f2937", 8)
                 + f'<g transform="rotate(-12 166 122)">' + rect(156, 98, 22, 42, "#0f172a", 4, "#e2e8f0", 2) + rect(159, 103, 16, 30, "#38bdf8", 2) + "</g>"
                 + waves)


def q_passenger_nohelmet(lang):
    return frame(L(lang, "The rider wears a helmet; the passenger does not", "El conductor lleva casco; el pasajero, no"),
                 _ground() + at(scooter(rider=True) + _bare(-36, -12), 186, 152, 1.5))


def q_noisy(lang):
    waves = "".join(f'<path d="M{86 - i * 16} {128 - i * 10} Q{74 - i * 18} {150} {86 - i * 16} {172 + i * 10}" fill="none" stroke="{RED}" stroke-width="3.5" stroke-linecap="round"/>' for i in range(3))
    return frame(L(lang, "A moped with a very loud exhaust", "Un ciclomotor con un escape muy ruidoso"),
                 _ground() + at(scooter(rider=True), 200, 150, 1.4) + rect(112, 158, 44, 10, "#94a3b8", 4, INK, 1.5) + waves
                 + chip(70, 34, "dB !", RED, 14))


def q_for_sale(lang):
    return frame(L(lang, "A second-hand moped for sale", "Un ciclomotor de segunda mano en venta"),
                 _ground() + at(scooter(), 170, 150, 1.4) + rect(118, 112, 76, 34, "#ffffff", 4, "#dc2626", 2.5)
                 + txt(156, 134, L(lang, "FOR SALE", "SE VENDE"), 13, 900, "#dc2626", "middle"))


def q_docs(lang):
    icons = [_card_icon(0, 0, 1.0), _sheet(0, 0, 0.95), _sheet(0, 0, 0.95, "tick", "#f0fdf4"), _shield(0, 0, 1.0)]
    names = L(lang, [["Driving", "licence"], ["Registration", "certificate"], ["Certificate of", "characteristics"], ["Insurance", "receipt"]],
              [["Permiso de", "conducción"], ["Licencia de", "circulación"], ["Certificado de", "características"], ["Recibo del", "seguro"]])
    p = [rect(0, 0, 360, 220, "#f1f5f9")]
    for i in range(4):
        cx = 47 + i * 89
        p.append(rect(cx - 41, 26, 82, 170, "#ffffff", 10, LINE, 1.5) + tag(cx, 26, str(i + 1)) + at(icons[i], cx, 90)
                 + lines(cx, 150, names[i], 11, 700, INK, "middle", 14))
    return frame(L(lang, "Four documents, numbered 1 to 4", "Cuatro documentos, numerados del 1 al 4"), "".join(p))
