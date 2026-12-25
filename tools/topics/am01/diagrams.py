# -*- coding: utf-8 -*-
"""Original SVG drawings for Category AM, Topic 1 (definitions and general concepts), EN/ES. No third-party artwork.

Study figures: the tree, the speed ladder and the masses come from Category B, Topic 1, and "driver or pedestrian?"
from Category A1/A2, Topic 1, so every category shows the same picture; am_family is this topic's own.
Question pictures (q_…) are small drawings for the test, built with tools/qpics.py."""

from svgkit import NAVY, TEAL, AMBER, RED, SLATE, INK, svg, txt, lines  # noqa: F401
from qpics import (L, frame, rect, line, chip, spec_card, at, scooter, walker, microcar, motorbike, ebike, kickscooter,
                   chair_car, top_two, top_sidecar, top_trike_front, top_quad, axis, CARD, LINE, MUTED)
from ..b01.diagrams import tree, ladder, masses  # noqa: F401  (shared with Topic B1)
from ..a01.diagrams import who_is_driver  # noqa: F401  (shared with Topic A1)


# ---------------------------------------------------------------- study figure: what the AM permit covers
def am_family(lang):
    panels = [
        (at(scooter(), 0, 0, 0.9), L(lang, "Two-wheeled moped", "Ciclomotor de dos ruedas"),
         L(lang, ["≤ 45 km/h", "≤ 50 cm³ or ≤ 4 kW electric"], ["≤ 45 km/h", "≤ 50 cm³ o ≤ 4 kW eléctrico"])),
        (at(scooter(twin_front=True), 0, 0, 0.9), L(lang, "Three-wheeled moped", "Ciclomotor de tres ruedas"),
         L(lang, ["≤ 45 km/h", "≤ 50 cm³ or ≤ 4 kW"], ["≤ 45 km/h", "≤ 50 cm³ o ≤ 4 kW"])),
        (at(microcar(), 0, 0, 0.82), L(lang, "Light quadricycle", "Cuatriciclo ligero"),
         L(lang, ["≤ 45 km/h · ≤ 2 seats", "≤ 425 kg in running order"], ["≤ 45 km/h · ≤ 2 plazas", "≤ 425 kg en orden de marcha"])),
        (at(chair_car(), 0, 0, 0.86), L(lang, "Reduced-mobility vehicle", "Vehículo de movilidad reducida"),
         L(lang, ["≤ 45 km/h · tare ≤ 350 kg", "built for the purpose"], ["≤ 45 km/h · tara ≤ 350 kg", "construido para ello"])),
    ]
    p = []
    for i, (art, title, facts) in enumerate(panels):
        cx = 92 + i * 179
        p.append(rect(cx - 84, 8, 168, 232, CARD, 12, LINE))
        p.append(f'<g transform="translate({cx} 84)">{art}</g>')
        words = title.split()
        half = (len(words) + 1) // 2
        p.append(lines(cx, 152, [" ".join(words[:half]), " ".join(words[half:])], 12.5, 800, INK, "middle", 15))
        p.append(lines(cx, 196, facts, 10.5, 600, SLATE, "middle", 14))
    p.append(chip(360, 252, L(lang, "PERMISO AM · from 15", "PERMISO AM · desde los 15 años"), NAVY, 12.5))
    p.append(lines(360, 298, L(lang, ["Also allowed with an A1, A2, A or B licence. An AM taken on a three-wheeled moped or a light quadricycle",
                                       "may be limited to those (code 79.02 on the licence)."],
                                      ["También se pueden conducir con el permiso A1, A2, A o B. El AM obtenido con un ciclomotor de tres ruedas o un",
                                       "cuatriciclo ligero puede quedar limitado a ellos (código 79.02 en el permiso)."]), 10.5, 600, SLATE, "middle", 15))
    return svg(720, 324, "".join(p), L(lang, "What the AM permit lets you drive", "Qué permite conducir el permiso AM"))


# ---------------------------------------------------------------- question pictures
def _ground(y=180):
    return rect(0, y, 360, 220 - y, "#e5e7eb") + line(0, y, 360, y, "#94a3b8", 2)


def q_pushing(lang):
    """Someone walks beside a moped with the engine off, pushing it."""
    return frame(L(lang, "A person on foot pushing a moped", "Una persona a pie empujando un ciclomotor"),
                 _ground() + at(scooter(), 196, 150, 1.0) + at(walker(), 120, 150, 1.0)
                 + line(136, 134, 160, 122, INK, 5) + txt(250, 40, L(lang, "engine off", "motor apagado"), 13, 700, SLATE, "middle"))


def q_riding(lang):
    """Someone sitting on a moped, riding it."""
    return frame(L(lang, "A person riding a moped", "Una persona montada en un ciclomotor"),
                 _ground() + at(scooter(rider=True), 180, 150, 1.05)
                 + f'<path d="M60 120 L30 120 M60 138 L20 138 M60 156 L40 156" stroke="#94a3b8" stroke-width="3" stroke-linecap="round"/>')


def _plate_scene(lang, art, rows, title):
    return frame(title, rect(0, 0, 360, 220, "#ffffff") + _ground(196) + at(art, 92, 166, 1.0)
                 + spec_card(186, 22, 162, L(lang, "TECHNICAL DATA", "DATOS TÉCNICOS"), rows))


def q_plate_49(lang):
    return _plate_scene(lang, scooter(), [(L(lang, "Wheels", "Ruedas"), "2"), (L(lang, "Engine", "Motor"), "49 cm³"),
                                          (L(lang, "Design speed", "Velocidad máx."), "45 km/h"), (L(lang, "Seats", "Plazas"), "2")],
                        L(lang, "Vehicle data: 2 wheels, 49 cm³, 45 km/h", "Datos del vehículo: 2 ruedas, 49 cm³, 45 km/h"))


def q_plate_electric(lang):
    return _plate_scene(lang, scooter(body="#0f766e"), [(L(lang, "Wheels", "Ruedas"), "2"), (L(lang, "Motor", "Motor"), L(lang, "electric", "eléctrico")),
                                                         (L(lang, "Rated power", "Potencia"), "3 kW"), (L(lang, "Design speed", "Velocidad máx."), "45 km/h")],
                        L(lang, "Vehicle data: 2 wheels, electric, 3 kW, 45 km/h", "Datos del vehículo: 2 ruedas, eléctrico, 3 kW, 45 km/h"))


def q_plate_125(lang):
    return _plate_scene(lang, motorbike(), [(L(lang, "Wheels", "Ruedas"), "2"), (L(lang, "Engine", "Motor"), "125 cm³"),
                                            (L(lang, "Design speed", "Velocidad máx."), "100 km/h"), (L(lang, "Seats", "Plazas"), "2")],
                        L(lang, "Vehicle data: 2 wheels, 125 cm³, 100 km/h", "Datos del vehículo: 2 ruedas, 125 cm³, 100 km/h"))


def q_plate_60kmh(lang):
    return _plate_scene(lang, scooter(body="#7c3aed"), [(L(lang, "Wheels", "Ruedas"), "2"), (L(lang, "Engine", "Motor"), "50 cm³"),
                                                         (L(lang, "Design speed", "Velocidad máx."), "60 km/h"), (L(lang, "Seats", "Plazas"), "2")],
                        L(lang, "Vehicle data: 2 wheels, 50 cm³, 60 km/h", "Datos del vehículo: 2 ruedas, 50 cm³, 60 km/h"))


def q_plate_light_quad(lang):
    return _plate_scene(lang, at(microcar(), 0, 0, 0.9), [(L(lang, "Wheels", "Ruedas"), "4"), (L(lang, "Seats", "Plazas"), "2"),
                                                           (L(lang, "Design speed", "Velocidad máx."), "45 km/h"),
                                                           (L(lang, "Mass in running order", "Masa en orden de marcha"), "410 kg")],
                        L(lang, "Vehicle data: 4 wheels, 2 seats, 45 km/h, 410 kg", "Datos del vehículo: 4 ruedas, 2 plazas, 45 km/h, 410 kg"))


def q_plate_heavy_quad(lang):
    return _plate_scene(lang, at(microcar(body="#475569"), 0, 0, 0.9), [(L(lang, "Wheels", "Ruedas"), "4"), (L(lang, "Power", "Potencia"), "15 kW"),
                                                                         (L(lang, "Design speed", "Velocidad máx."), "80 km/h"),
                                                                         (L(lang, "Mass in running order", "Masa en orden de marcha"), "450 kg")],
                        L(lang, "Vehicle data: 4 wheels, 15 kW, 80 km/h, 450 kg", "Datos del vehículo: 4 ruedas, 15 kW, 80 km/h, 450 kg"))


def _top_scene(lang, art, note, title):
    return frame(title, rect(20, 14, 320, 192, CARD, 12, LINE) + axis(180, 30, 190) + at(art, 180, 104, 1.25)
                 + txt(180, 200, note, 11.5, 700, SLATE, "middle"))


def q_top_sidecar(lang):
    return _top_scene(lang, at(top_sidecar(), -20, 0), L(lang, "seen from above · dashed: long axis", "vista desde arriba · discontinua: eje longitudinal"),
                      L(lang, "A two-wheeler with a sidecar, seen from above", "Un vehículo de dos ruedas con sidecar, visto desde arriba"))


def q_top_trike(lang):
    return frame(L(lang, "A three-wheeler with symmetric wheels, 45 km/h, 50 cm³, seen from above",
                   "Un vehículo de tres ruedas simétricas, 45 km/h, 50 cm³, visto desde arriba"),
                 rect(14, 14, 150, 192, CARD, 12, LINE) + axis(89, 26, 194) + at(top_trike_front(), 89, 108, 1.2)
                 + spec_card(180, 40, 166, L(lang, "TECHNICAL DATA", "DATOS TÉCNICOS"),
                             [(L(lang, "Wheels", "Ruedas"), L(lang, "3, symmetric", "3, simétricas")), (L(lang, "Engine", "Motor"), "50 cm³"),
                              (L(lang, "Design speed", "Velocidad máx."), "45 km/h")]))


def q_ebike(lang):
    return frame(L(lang, "A bicycle with a 250 W motor that stops helping before 25 km/h", "Una bicicleta con motor de 250 W que deja de ayudar antes de 25 km/h"),
                 _ground(196) + at(ebike(), 96, 166, 1.15)
                 + spec_card(186, 30, 162, L(lang, "TECHNICAL DATA", "DATOS TÉCNICOS"),
                             [(L(lang, "Motor", "Motor"), "250 W"), (L(lang, "Assistance", "Asistencia"), L(lang, "pedalling only", "solo pedaleando")),
                              (L(lang, "Assist cuts off", "Ayuda hasta"), "&lt; 25 km/h")]))


def q_vmp(lang):
    return frame(L(lang, "An electric kick scooter limited to 25 km/h", "Un patinete eléctrico limitado a 25 km/h"),
                 _ground(196) + at(kickscooter(), 96, 168, 1.2)
                 + spec_card(186, 30, 162, L(lang, "TECHNICAL DATA", "DATOS TÉCNICOS"),
                             [(L(lang, "Wheels", "Ruedas"), "2"), (L(lang, "Seats", "Plazas"), "1"), (L(lang, "Motor", "Motor"), L(lang, "electric", "eléctrico")),
                              (L(lang, "Design speed", "Velocidad máx."), "25 km/h")]))


def q_chair_car(lang):
    return frame(L(lang, "A vehicle built for a person with reduced mobility, 45 km/h, tare 300 kg",
                   "Un vehículo construido para una persona con movilidad reducida, 45 km/h, tara 300 kg"),
                 _ground(196) + at(chair_car(), 94, 168, 1.15)
                 + spec_card(186, 30, 162, L(lang, "TECHNICAL DATA", "DATOS TÉCNICOS"),
                             [(L(lang, "Built for", "Construido para"), L(lang, "reduced mobility", "movilidad reducida")),
                              (L(lang, "Tare", "Tara"), "300 kg"), (L(lang, "Design speed", "Velocidad máx."), "45 km/h")]))


def _card(lang, x, y, code):
    """A stylised licence card (specimen) with an AM row and, optionally, a restriction code."""
    out = [rect(x, y, 250, 150, "#fbcfe8", 12, "#db2777", 1.5), rect(x, y, 250, 30, "#f9a8d4", 12), rect(x, y + 18, 250, 12, "#f9a8d4"),
           txt(x + 14, y + 21, L(lang, "DRIVING LICENCE · SPECIMEN", "PERMISO DE CONDUCCIÓN · MODELO"), 11, 800, "#831843"),
           rect(x + 14, y + 42, 54, 66, "#f8fafc", 6, "#db2777", 1)]
    out.append(txt(x + 41, y + 82, "?", 26, 800, "#cbd5e1", "middle"))
    out.append(txt(x + 82, y + 54, L(lang, "9. Categories", "9. Categorías"), 10.5, 600, "#831843"))
    out.append(rect(x + 82, y + 62, 154, 28, "#ffffff", 6, "#db2777", 1))
    out.append(txt(x + 96, y + 81, "AM", 15, 900, INK))
    out.append(txt(x + 226, y + 81, L(lang, "valid", "vigente"), 11, 700, TEAL, "end"))
    if code:
        out.append(txt(x + 82, y + 110, L(lang, "12. Codes", "12. Códigos"), 10.5, 600, "#831843"))
        out.append(rect(x + 82, y + 116, 70, 24, "#ffffff", 6, RED, 2))
        out.append(txt(x + 117, y + 133, code, 14, 900, RED, "middle"))
    return "".join(out)


def q_licence_7902(lang):
    return frame(L(lang, "A licence: category AM with code 79.02", "Un permiso: clase AM con el código 79.02"),
                 _card(lang, 55, 34, "79.02"))


def q_licence_am(lang):
    return frame(L(lang, "A licence with category AM only", "Un permiso solo con la clase AM"), _card(lang, 55, 34, None))


def _scale(x, y, w, reading):
    return (rect(x, y, w, 16, "#94a3b8", 4) + rect(x + w / 2 - 34, y + 18, 68, 26, "#111827", 5)
            + txt(x + w / 2, y + 37, reading, 15, 800, "#4ade80", "middle"))


def q_scale_empty(lang):
    return frame(L(lang, "A moped weighed with fuel and tools, with nobody on it", "Un ciclomotor pesado con combustible y herramientas, sin nadie encima"),
                 rect(0, 196, 360, 24, "#e5e7eb") + _scale(70, 152, 220, "? kg") + at(scooter(), 180, 122, 1.0)
                 + chip(180, 8, L(lang, "full tank · tools · nobody on it", "depósito lleno · herramientas · sin nadie"), SLATE, 11.5))


def q_scale_loaded(lang):
    return frame(L(lang, "A moped weighed with rider, passenger and luggage", "Un ciclomotor pesado con conductor, pasajero y equipaje"),
                 rect(0, 196, 360, 24, "#e5e7eb") + _scale(70, 160, 220, "? kg") + at(scooter(rider=True, passenger=True), 180, 130, 0.92)
                 + rect(120, 92, 22, 18, AMBER, 3, INK, 1.2))


def q_passenger_15(lang):
    """A rider aged 15 with an AM permit carrying a passenger, on a moped approved for two."""
    return frame(L(lang, "A 15-year-old rider with an AM permit carrying a passenger on a moped approved for two",
                   "Un conductor de 15 años con permiso AM lleva un pasajero en un ciclomotor homologado para dos"),
                 _ground() + at(scooter(rider=True, passenger=True), 170, 150, 1.0)
                 + chip(84, 14, L(lang, "rider: 15 · AM", "conductor: 15 · AM"), NAVY, 12)
                 + chip(268, 14, L(lang, "approved: 2 seats", "homologado: 2 plazas"), TEAL, 12)
                 + chip(150, 192, L(lang, "passenger: 16, helmet", "pasajero: 16 años, casco"), SLATE, 11))
