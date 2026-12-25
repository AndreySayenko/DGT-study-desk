# -*- coding: utf-8 -*-
"""Original SVG drawings for Category AM, Topic 6 (people, goods and protective equipment), EN/ES. No third-party
artwork is used. The passenger figure is shared with Category B Topic 6 and the load figure with A1/A2 Topic 6; the
gear figure and the question pictures are drawn for mopeds."""

from svgkit import NAVY, TEAL, AMBER, RED, SLATE, INK, svg, txt, lines  # noqa: F401
from qpics import (L, frame, rect, line, chip, at, scooter, microcar, W, H, MUTED, ASPH, GRASS, YOU, GOOD, moped_top, car_top,
                   tag, ok, no, persp_road, car_rear, SKY)
from ..b06.diagrams import moto_passenger  # noqa: F401  (shared with Topic B6)
from ..a06.diagrams import moto_load  # noqa: F401  (shared with Topic A6)
from ..am03.diagrams import q_trailer  # noqa: F401  (shared with Topic AM3)

CARD = "#f8fafc"
EDGE = "#cbd5e1"
SKIN = "#f2c9a0"
LOAD = "#b45309"
PAVE = "#e5e7eb"
HOUSE = "#cbd5e1"
MUST = "#c81e1e"


# ---------------------------------------------------------------- study figure: what you wear
def _rider_front(cx, by):
    """A standing rider seen from the front, feet on y = by."""
    p = [rect(cx - 22, by - 150, 44, 74, NAVY, 14),                                      # jacket
         rect(cx - 20, by - 80, 18, 72, "#334155", 6), rect(cx + 2, by - 80, 18, 72, "#334155", 6),   # legs
         rect(cx - 26, by - 12, 24, 12, "#111827", 5), rect(cx + 2, by - 12, 24, 12, "#111827", 5),   # closed shoes
         rect(cx - 40, by - 146, 16, 62, NAVY, 8), rect(cx + 24, by - 146, 16, 62, NAVY, 8),           # arms
         rect(cx - 43, by - 90, 22, 22, "#111827", 7), rect(cx + 21, by - 90, 22, 22, "#111827", 7),   # gloves
         f'<ellipse cx="{cx}" cy="{by - 172}" rx="25" ry="27" fill="#334155"/>',                        # helmet
         rect(cx - 17, by - 180, 34, 14, "#93c5fd", 6),                                                  # visor
         line(cx - 10, by - 148, cx + 10, by - 148, "#94a3b8", 3)]                                       # strap
    return "".join(p)


def rider_gear(lang):
    cx, by = 360, 300
    p = [rect(6, 6, 708, 334, CARD, 12, EDGE, 1.5), _rider_front(cx, by), line(cx - 120, by + 1, cx + 120, by + 1, "#cbd5e1", 2)]
    left = [  # (y of the item on the rider, label lines, compulsory?)
        (by - 172, L(lang, ["Helmet, UNECE R22,", "fastened · every road"], ["Casco UNECE R22,", "abrochado · todas las vías"]), True),
        (by - 80, L(lang, ["Protective gloves", "interurban roads"], ["Guantes de protección", "vías interurbanas"]), True),
        (by - 6, L(lang, ["Closed shoes covering", "the whole foot · every road"], ["Calzado cerrado que cubra", "todo el pie · todas las vías"]), True),
    ]
    right = [
        (by - 140, L(lang, ["Bright colours,", "reflective parts"], ["Colores vivos,", "elementos reflectantes"]), False),
        (by - 104, L(lang, ["Jacket and trousers", "with protectors"], ["Chaqueta y pantalón", "con protecciones"]), False),
        (by - 92, L(lang, ["Vest: only compulsory", "if you ride for work"], ["Chaleco: obligatorio solo", "si circulas por trabajo"]), False),
    ]
    ys = [96, 184, 272]
    for (yy, lab, must), ty, dx in zip(left, ys, (24, 38, 22)):
        col = MUST if must else TEAL
        p.append(f'<path d="M{cx - dx} {yy} L{cx - 120} {ty}" stroke="{col}" stroke-width="2" fill="none"/>' + f'<circle cx="{cx - dx}" cy="{yy}" r="4" fill="{col}"/>')
        p.append(lines(cx - 128, ty - 4, lab, 12.5, 700, INK, "end", 16))
    for (yy, lab, must), ty in zip(right, ys):
        col = MUST if must else TEAL
        p.append(f'<path d="M{cx + 42} {yy} L{cx + 120} {ty}" stroke="{col}" stroke-width="2" fill="none"/>' + f'<circle cx="{cx + 42}" cy="{yy}" r="4" fill="{col}"/>')
        p.append(lines(cx + 128, ty - 4, lab, 12.5, 700, INK, "start", 16))
    p.append(rect(170, 22, 14, 14, MUST, 3) + txt(190, 34, L(lang, "compulsory (rider and passenger)", "obligatorio (conductor y pasajero)"), 12, 700, INK))
    p.append(rect(450, 22, 14, 14, TEAL, 3) + txt(470, 34, L(lang, "recommended", "recomendable"), 12, 700, INK))
    p.append(txt(360, 330, L(lang, "Since 1-10-2026. Exempt: vehicles with a protective structure and seat belts (wear the belt instead).",
                             "Desde el 1-10-2026. Exentos: vehículos con estructura de autoprotección y cinturones (llevan el cinturón)."), 11, 600, SLATE, "middle"))
    return svg(720, 346, "".join(p), L(lang, "What a moped rider and passenger wear", "Qué llevan el conductor y el pasajero del ciclomotor"))


# ---------------------------------------------------------------- question pictures: people on the moped (side view)
GROUND = 186


def _ground():
    return rect(0, 0, W, GROUND, SKY) + rect(0, GROUND, W, H - GROUND, ASPH)


def _child(hx, seat_y, c=INK):
    """A small seated child with a helmet, hips at (hx, seat_y)."""
    top = seat_y - 26
    return (f'<path d="M{hx} {seat_y} L{hx + 3} {top + 8}" stroke="{TEAL}" stroke-width="8" stroke-linecap="round"/>'
            f'<circle cx="{hx + 4}" cy="{top}" r="7" fill="{c}"/>'
            f'<path d="M{hx} {seat_y} L{hx + 9} {seat_y + 3} L{hx + 10} {seat_y + 14}" fill="none" stroke="{TEAL}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>')


def q_child_front(lang):
    inner = scooter(rider=True) + _child(4, -4)
    return frame(L(lang, "A moped rider carrying a child standing on the floorboard in front of them", "Un ciclomotorista lleva a un niño de pie en la plataforma, delante de él"),
                 _ground() + at(inner, 180, GROUND - 54, 1.8))


def q_passenger(lang):
    return frame(L(lang, "A moped with a rider and a passenger behind, both wearing helmets", "Un ciclomotor con conductor y pasajero detrás, ambos con casco"),
                 _ground() + at(scooter(rider=True, passenger=True), 180, GROUND - 54, 1.8))


def q_two_passengers(lang):
    extra = (f'<path d="M-56 -12 L-52 -48" stroke="{INK}" stroke-width="10" stroke-linecap="round"/><circle cx="-50" cy="-58" r="9" fill="{INK}"/>'
             f'<path d="M-56 -12 L-44 -8 L-44 8" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>')
    return frame(L(lang, "A moped carrying a rider and two passengers", "Un ciclomotor con el conductor y dos pasajeros"),
                 _ground() + at(scooter(rider=True, passenger=True) + extra, 186, GROUND - 54, 1.8))


def q_feet(lang):
    # a seated passenger whose lower legs hang down instead of resting on the footrests
    hx, sy, top = -36, -12, -52
    pas = (f'<path d="M{hx} {sy} L{hx - 2} {top + 12}" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>'
           f'<circle cx="{hx}" cy="{top}" r="9" fill="{INK}"/>'
           f'<path d="M{hx} {top - 9} A9 9 0 0 1 {hx + 9} {top}" fill="none" stroke="#94a3b8" stroke-width="3"/>'
           f'<path d="M{hx - 1} {top + 16} L{hx + 12} {top + 30}" stroke="{INK}" stroke-width="5.5" stroke-linecap="round"/>'
           f'<path d="M{hx} {sy} L{hx + 8} {sy + 2} L{hx + 2} {sy + 36}" fill="none" stroke="{LOAD}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>')
    return frame(L(lang, "A moped passenger whose feet hang down instead of resting on the footrests", "Un pasajero de ciclomotor con los pies colgando en lugar de apoyados en los reposapiés"),
                 _ground() + at(scooter(rider=True) + pas, 180, GROUND - 54, 1.8))


# ---------------------------------------------------------------- question pictures: helmet and gear
def q_strap_open(lang):
    cx, cy = 180, 96
    p = [rect(0, 0, W, H, "#f1f5f9"), rect(cx - 22, cy + 70, 44, 60, SKIN, 10),
         f'<ellipse cx="{cx}" cy="{cy}" rx="66" ry="74" fill="#334155"/>',
         f'<ellipse cx="{cx}" cy="{cy + 22}" rx="40" ry="44" fill="{SKIN}"/>',
         rect(cx - 46, cy - 16, 92, 30, "#93c5fd", 10),
         f'<path d="M{cx - 52} {cy + 44} Q{cx - 60} {cy + 88} {cx - 50} {cy + 116}" fill="none" stroke="#111827" stroke-width="6" stroke-linecap="round"/>',
         f'<path d="M{cx + 52} {cy + 44} Q{cx + 62} {cy + 84} {cx + 58} {cy + 110}" fill="none" stroke="#111827" stroke-width="6" stroke-linecap="round"/>',
         rect(cx - 58, cy + 110, 16, 10, "#94a3b8", 2), rect(cx + 50, cy + 104, 14, 10, "#94a3b8", 2)]
    return frame(L(lang, "A rider wearing a helmet with the chin strap undone, hanging loose", "Un conductor con el casco puesto y la correa sin abrochar, colgando"), "".join(p))


def q_helmet_label(lang):
    p = [rect(0, 0, W, H, "#f1f5f9"), rect(40, 70, 280, 80, "#111827", 8)]
    p.append(rect(110, 78, 140, 64, "#ffffff", 4, "#94a3b8", 1.5))
    p.append(txt(180, 100, "E9", 16, 800, INK, "middle") + txt(180, 118, "22·06 · 123456", 11, 700, INK, "middle") + txt(180, 134, "P/J", 10, 700, SLATE, "middle"))
    p.append(txt(180, 40, "UNECE R22", 16, 800, NAVY, "middle"))
    return frame(L(lang, "The approval label sewn on a helmet’s chin strap, marked UNECE R22", "La etiqueta de homologación cosida en la correa del casco, con la marca UNECE R22"), "".join(p))


def _sandal(cx, cy):
    return (f'<ellipse cx="{cx}" cy="{cy + 22}" rx="40" ry="10" fill="#a16207"/>' + f'<ellipse cx="{cx}" cy="{cy + 8}" rx="34" ry="14" fill="{SKIN}"/>'
            + rect(cx - 30, cy + 2, 10, 18, "#a16207", 3) + rect(cx + 6, cy + 2, 10, 18, "#a16207", 3))


def _flipflop(cx, cy):
    return (f'<ellipse cx="{cx}" cy="{cy + 22}" rx="40" ry="10" fill="#0ea5e9"/>' + f'<ellipse cx="{cx}" cy="{cy + 8}" rx="34" ry="14" fill="{SKIN}"/>'
            + f'<path d="M{cx + 18} {cy + 20} L{cx + 8} {cy - 2} M{cx + 18} {cy + 20} L{cx + 26} {cy - 2}" stroke="#0ea5e9" stroke-width="4"/>')


def _trainer(cx, cy):
    return (f'<path d="M{cx - 40} {cy + 22} L{cx - 40} {cy - 6} Q{cx - 36} {cy - 18} {cx - 20} {cy - 18} L{cx - 4} {cy - 18} '
            f'Q{cx + 8} {cy - 2} {cx + 30} {cy + 2} Q{cx + 42} {cy + 6} {cx + 42} {cy + 22} Z" fill="#334155"/>'
            + rect(cx - 42, cy + 20, 86, 8, "#e5e7eb", 3) + line(cx - 14, cy - 10, cx + 4, cy - 2, "#e5e7eb", 2.5) + line(cx - 18, cy - 4, cx, cy + 4, "#e5e7eb", 2.5))


def q_shoes(lang):
    p = [rect(0, 0, W, H, "#f8fafc")]
    for i, (fn, n) in enumerate(((_sandal, "1"), (_trainer, "2"), (_flipflop, "3"))):
        cx = 66 + i * 114
        p.append(fn(cx, 100) + tag(cx, 168, n))
    return frame(L(lang, "Three kinds of footwear: 1 sandals with straps, 2 closed trainers, 3 flip-flops", "Tres tipos de calzado: 1 sandalias de tiras, 2 zapatillas cerradas, 3 chanclas"), "".join(p))


def q_gloves_where(lang):
    p = [rect(0, 0, 178, H, PAVE), rect(0, 0, 178, 70, HOUSE), rect(20, 20, 34, 40, "#94a3b8", 3), rect(70, 14, 40, 46, "#94a3b8", 3), rect(124, 24, 34, 36, "#94a3b8", 3),
         rect(0, 120, 178, 60, ASPH), "".join(rect(x, 148.5, 14, 3, "#fff") for x in range(6, 176, 26)), moped_top(80, 162, YOU, 90, 0.42), tag(24, 96, "1")]
    p += [rect(182, 0, 178, H, GRASS), rect(182, 120, 178, 60, ASPH), rect(182, 124, 178, 3, "#fff"), rect(182, 173, 178, 3, "#fff"),
          "".join(rect(x, 148.5, 14, 3, "#fff") for x in range(186, 358, 26)), moped_top(270, 162, YOU, 90, 0.42), tag(206, 96, "2"),
          f'<circle cx="300" cy="50" r="22" fill="#86efac"/><circle cx="330" cy="62" r="16" fill="#86efac"/>']
    p.append(rect(178, 0, 4, H, "#ffffff"))
    return frame(L(lang, "Two places to ride: 1 a town street, 2 an interurban road through the countryside", "Dos lugares por donde circular: 1 una calle de poblado, 2 una carretera interurbana en el campo"), "".join(p))


# ---------------------------------------------------------------- question pictures: load
def _dim(x1, x2, y, label="?"):
    return (line(x1, y, x2, y, NAVY, 2.5) + line(x1, y - 6, x1, y + 6, NAVY, 2.5) + line(x2, y - 6, x2, y + 6, NAVY, 2.5)
            + txt((x1 + x2) / 2, y - 8, label, 16, 800, NAVY, "middle"))


def q_load_rear(lang):
    inner = scooter(rider=True) + rect(-104, -30, 60, 18, LOAD, 3)
    p = [_ground(), at(inner, 190, GROUND - 54, 1.8)]
    p.append(line(190 - 52 * 1.8, 40, 190 - 52 * 1.8, 150, "#94a3b8", 1.5, "4 4"))
    p.append(_dim(190 - 104 * 1.8, 190 - 52 * 1.8, 60))
    return frame(L(lang, "A moped with a long box on its rear rack that sticks out behind the vehicle", "Un ciclomotor con una caja larga en el portaequipajes que sobresale por detrás"), "".join(p))


def q_load_wide(lang):
    p = [rect(0, 0, W, H, GRASS), rect(90, 0, 180, H, ASPH), line(180, 10, 180, 210, "#94a3b8", 1.5, "6 4")]
    p.append(moped_top(180, 110, YOU, 0, 0.6))
    p.append(rect(126, 118, 108, 34, LOAD, 4))
    p.append(_dim(180, 234, 176))
    return frame(L(lang, "A moped seen from above carrying a wide box across its rear rack", "Un ciclomotor visto desde arriba con una caja ancha atravesada en el portaequipajes"), "".join(p))


def q_load_front(lang):
    p = [rect(0, 0, W, H, GRASS), rect(90, 0, 180, H, ASPH), moped_top(180, 124, YOU, 0, 0.6), rect(160, 54, 40, 30, LOAD, 4)]
    return frame(L(lang, "A moped seen from above with a box tied in front of the handlebar", "Un ciclomotor visto desde arriba con una caja atada delante del manillar"), "".join(p))


def q_bags_bar(lang):
    bags = (f'<path d="M20 -30 Q12 -6 22 4 L34 4 Q40 -10 32 -30 Z" fill="#16a34a"/><path d="M24 -32 Q28 -40 32 -32" fill="none" stroke="#16a34a" stroke-width="2.5"/>')
    return frame(L(lang, "A moped with heavy shopping bags hanging from the handlebar", "Un ciclomotor con bolsas de la compra pesadas colgando del manillar"),
                 _ground() + at(scooter(rider=True) + bags, 180, GROUND - 54, 1.8))


# ---------------------------------------------------------------- question pictures: light quadricycle
def q_quad_belts(lang):
    clip = '<clipPath id="am06win"><path d="M165.6 56.4 L216 56.4 Q223 56.4 226.8 63.6 L244.8 103.2 L136.8 103.2 Z"/></clipPath>'
    person = (f'<g clip-path="url(#am06win)"><circle cx="208" cy="76" r="10" fill="#334155"/><ellipse cx="206" cy="104" rx="16" ry="16" fill="#334155"/>'
              f'<path d="M196 90 L218 108" stroke="{AMBER}" stroke-width="4"/></g>')
    return frame(L(lang, "A light quadricycle with a closed body; the driver wears a seat belt and no helmet", "Un cuatriciclo ligero de carrocería cerrada; el conductor lleva cinturón y no lleva casco"),
                 _ground() + at(microcar(), 180, GROUND - 54, 1.8) + clip + person)


def q_quad_child(lang):
    p = [rect(0, 0, W, H, "#f1f5f9"), rect(100, 14, 160, 192, "#64748b", 34), rect(112, 26, 136, 168, "#e2e8f0", 26),
         rect(122, 30, 116, 20, "#93c5fd", 6)]
    p += [rect(126, 80, 46, 52, "#334155", 8), rect(188, 80, 46, 52, "#334155", 8),            # two seats
          rect(192, 76, 38, 52, TEAL, 10), f'<circle cx="211" cy="92" r="9" fill="{SKIN}"/>',    # child seat with child
          f'<circle cx="149" cy="96" r="11" fill="#1e293b"/>',                                    # driver
          rect(124, 150, 112, 34, "#cbd5e1", 6), txt(180, 171, L(lang, "luggage", "maletero"), 11, 700, SLATE, "middle")]
    return frame(L(lang, "A two-seat light quadricycle seen from above, with a child in a child seat next to the driver", "Un cuatriciclo ligero de dos plazas visto desde arriba, con un niño en una silla infantil junto al conductor"), "".join(p))


# ---------------------------------------------------------------- question picture: the vest
def q_vest(lang):
    p = [rect(0, 0, W, 110, SKY), rect(0, 110, W, 110, GRASS), rect(0, 150, W, 70, ASPH), rect(0, 150, W, 3, "#fff")]
    p.append(at(scooter(), 110, 126, 1.2))
    p.append(f'<g transform="translate(250 118)"><circle cx="0" cy="-42" r="9" fill="#334155"/>'
             f'<path d="M0 -33 L0 0" stroke="#facc15" stroke-width="14" stroke-linecap="round"/>'
             f'<path d="M-6 -22 L6 -22 M-6 -12 L6 -12" stroke="#e5e7eb" stroke-width="2.5"/>'
             f'<path d="M0 0 L-6 30 M0 0 L7 30" stroke="#334155" stroke-width="6.5" stroke-linecap="round"/></g>')
    return frame(L(lang, "A moped broken down off an interurban road; the rider stands beside it wearing a high-visibility vest", "Un ciclomotor averiado junto a una vía interurbana; el conductor está a su lado con un chaleco de alta visibilidad"), "".join(p))
