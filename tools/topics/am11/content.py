# -*- coding: utf-8 -*-
"""Category AM, Topic 11 content (first aid), bilingual. Every text is a (EN, ES) pair.

The DGT's AM syllabus puts "Proteger, Avisar y Socorrer" and "Primeros auxilios" under "Los siniestros de tráfico".
First aid is the same whatever you ride, so this page takes the rider's version of it — Category A1/A2, Topic 11,
itself the text of Category B, Topic 11 with the injured rider's helmet added — and changes what is different on a
moped: protecting yourself and the scene (a moped need not carry a vest or a V-16; the vest is compulsory only for
riders who work on the moped), the PAS drawing, the scene drawing and the first exam trap.

The duties come from the Ley sobre Tráfico (art. 51), the Reglamento General de Circulación (arts. 118 and 129) and the
Código Penal (arts. 195 and 382 bis), as they stand in December 2026; the first-aid technique from the courses,
compared with the European Resuscitation Council guidelines 2025.
"""

from blocks import T, H2, H3, P, E, FIG, TABLE, BOX  # noqa: F401
from ..a11 import content as A11
from ..a11.diagrams import pas_moto, protect_moto
from .diagrams import pas_moped, protect_moped

MOP = ("On a moped", "En ciclomotor")


def _index(B, test, what):
    for i, b in enumerate(B):
        if test(b):
            return i
    raise KeyError(f"Topic A11 has no {what}")


def blocks():
    B = A11.blocks()

    # ---------------------------------------------------------------- how to use (replaces A11's)
    assert B[0][0] == "box"
    B[0] = BOX("key", "What this topic is really about", "De qué va realmente este tema", [
        ("What the law asks of you at an accident (help, or call for help, and don’t leave the scene) and what to do, in order: the <b>PAS</b> rule — <b>protect, alert, help</b> — "
         "then <b>assess</b> the injured (conscious? breathing?) and treat them.",
         "Lo que te exige la ley en un accidente (auxiliar o pedir auxilio, y no marcharte) y qué hacer, en orden: la regla <b>PAS</b> —<b>proteger, avisar, socorrer</b>— "
         "y después <b>valorar</b> a los heridos (¿consciente?, ¿respira?) y actuar."),
        ("First aid is the same whatever you ride, so this page shares its text with <b>Category B, Topic 11</b> and <b>Category A1/A2, Topic 11</b>. What changes on a moped is flagged <b>“On a moped”</b>: "
         "protecting the scene without a car (no compulsory <b>V-16</b> or <b>vest</b>, though a vest helps), and the injured rider’s <b>helmet</b> (section 3.2).",
         "Los primeros auxilios son iguales conduzcas lo que conduzcas, así que esta página comparte su texto con el <b>Tema 11 del permiso B</b> y el de los <b>permisos A1/A2</b>. Lo que cambia en ciclomotor va marcado <b>«En ciclomotor»</b>: "
         "proteger el lugar sin coche (sin <b>V-16</b> ni <b>chaleco</b> obligatorios, aunque el chaleco ayuda) y el <b>casco</b> del motorista herido (apartado 3.2)."),
        ("The exam loves <b>numbers and orders</b>: 112, <b>10–15 seconds</b> per injured person, breathing every <b>2–3 minutes</b>, CPR <b>30 : 2</b>, children <b>5</b> breaths first, the <b>golden hour</b>, "
         "<b>two people</b> to take off a helmet, <b>30 minutes</b> before taking someone in a private vehicle. The courses’ CPR depth and bleeding advice are older than the current European guidelines; "
         "the page keeps the course’s answer for the exam and notes the difference.",
         "El examen pregunta sobre todo <b>cifras y órdenes</b>: 112, <b>10–15 segundos</b> por herido, respiración cada <b>2–3 minutos</b>, RCP <b>30 : 2</b>, niños <b>5</b> ventilaciones iniciales, la <b>hora de oro</b>, "
         "<b>dos personas</b> para quitar un casco, <b>30 minutos</b> antes de llevar a alguien en un vehículo particular. La profundidad de la RCP y los consejos sobre hemorragias de los cursos son anteriores a las guías europeas actuales; "
         "la página mantiene la respuesta del curso para el examen e indica la diferencia."),
    ])

    # ---------------------------------------------------------------- 2.1 protect: the moped version
    i = _index(B, lambda b: b[0] == "table" and b[1][0]["en"] == "In this order", "‘In this order’ table")
    B[i] = TABLE(
        [T("In this order", "En este orden"), T("What to do on a moped", "Qué hacer en ciclomotor")],
        [
            [T("<b>1. Protect yourself</b>", "<b>1. Autoprotegerse</b>"),
             T("<b>Stop somewhere safe</b> without blocking traffic (off the carriageway if possible), following the rules, and <b>switch the engine off</b>. Use the <b>hazard lights</b> if your moped has them; "
               "a <b>V-16</b> light is <b>not compulsory</b> on a moped, but if you carry one, switch it on and place it on the moped. A <b>reflective vest</b> makes you visible: put it on before you step onto the road. "
               "<b>Avoid walking on the carriageway</b>.",
               "<b>Detener el ciclomotor en un lugar seguro</b>, sin obstaculizar (preferiblemente fuera de la calzada) y cumpliendo las normas, y <b>parar el motor</b>. Usa las <b>luces de emergencia</b> si tu ciclomotor las tiene; "
               "la luz <b>V-16</b> <b>no es obligatoria</b> en ciclomotor, pero si la llevas, enciéndela y colócala sobre él. Un <b>chaleco reflectante</b> te hace visible: póntelo antes de pisar la vía. "
               "<b>Evitar circular por la calzada</b>.")],
            [T("<b>2. Protect the scene</b>", "<b>2. Proteger el lugar del accidente</b>"),
             T("Move vehicles or load <b>off the carriageway</b> (shoulder or central reservation) if they block traffic, and <b>switch the engines off</b>. Look for other risks: <b>no smoking</b>; "
               "in a fire, use an <b>extinguisher at the base of the flames</b> or, failing that, sand or blankets — <b>never water</b>.",
               "Colocar los vehículos o la carga <b>fuera de la calzada</b> (arcén o mediana) si son un obstáculo, e <b>inmovilizarlos con el motor parado</b>. Evaluar otros riesgos: <b>no fumar</b>; "
               "en caso de incendio, <b>extintor directamente sobre la base de las llamas</b> o, en su defecto, arena o mantas, <b>nunca agua</b>.")],
            [T("<b>3. Protect the victims</b>", "<b>3. Proteger a las víctimas</b>"),
             T("<b>Don’t move the injured</b> unless it is essential because of a danger — and then keep the <b>head–neck–trunk line</b> still first. <b>Don’t remove a rider’s helmet</b> unless it is essential and you know how (at least <b>two people</b>, section 3.2).",
               "<b>No mover a los heridos</b> salvo que sea imprescindible por existir un peligro, e inmovilizando antes el <b>eje cuello-cabeza-tronco</b>. <b>No quitar el casco</b> al motorista salvo que sea imprescindible y se sepa hacerlo (mínimo <b>dos personas</b>, apartado 3.2).")],
        ],
        widths=["24%", "76%"],
    )
    assert B[i + 1][0] == "box" and B[i + 1][1] == "trap"
    B[i + 1] = BOX("trap", f"{MOP[0]}: vest and V-16", f"{MOP[1]}: chaleco y V-16", [
        ("The vest is compulsory for <b>motorcycle</b> riders who get off on an interurban road, and must be carried on every motorcycle since 1 October 2026. A <b>moped</b> rider must wear one only when riding <b>for work</b> "
         "(deliveries, for example) — but carrying one costs nothing, and at night on an interurban road it can save your life.",
         "El chaleco es obligatorio para los <b>motoristas</b> que se bajan en una vía interurbana, y toda motocicleta debe llevarlo desde el 1 de octubre de 2026. Quien conduce un <b>ciclomotor</b> solo debe usarlo cuando circula <b>por trabajo</b> "
         "(repartos, por ejemplo); pero llevarlo no cuesta nada y, de noche en una interurbana, puede salvarte la vida."),
        ("The connected <b>V-16</b> light is compulsory for cars, vans, buses and lorries — <b>not for mopeds</b>. Hazard lights are <b>optional</b> on a moped (Topic 7).",
         "La luz <b>V-16</b> conectada es obligatoria en turismos, furgonetas, autobuses y camiones, <b>no en ciclomotores</b>. La luz de emergencia es <b>opcional</b> en ciclomotor (Tema 7)."),
    ])
    f = _index(B, lambda b: b[0] == "fig" and b[1] is pas_moto, "pas_moto figure")
    B[f] = FIG(pas_moped, B[f][2]["en"], B[f][2]["es"])
    j = _index(B, lambda b: b[0] == "fig" and b[1] is protect_moto, "protect_moto figure")
    B[j] = FIG(protect_moped, "Moped off the carriageway with the engine off; you, better with a vest, off the road; the damaged vehicles off the carriageway too.",
               "El ciclomotor fuera de la calzada y con el motor parado; tú, mejor con chaleco, fuera de la calzada; los vehículos accidentados, también fuera.")

    # ---------------------------------------------------------------- 3.2 the helmet: same text, moped flag
    h = _index(B, lambda b: b[0] == "h3" and b[1]["en"].startswith("3.2 On two wheels"), "3.2 helmet heading")
    B[h] = H3(f"3.2 {MOP[0]}: an injured rider’s helmet", f"3.2 {MOP[1]}: el casco del motorista herido")

    # ---------------------------------------------------------------- exam traps: the first rider item, moped version
    t = _index(B, lambda b: b[0] == "box" and b[1] == "trap" and b[2]["en"] == "Read twice", "‘Read twice’ box")
    items = list(B[t][3])
    assert items[0]["en"].startswith("The order is")
    items[0] = T("The order is <b>Protect → Alert → Help</b>. On a moped: off the carriageway, engine off; <b>V-16 and vest not compulsory</b> (the vest only if you ride for work), but a vest helps.",
                 "El orden es <b>Proteger → Avisar → Socorrer</b>. En ciclomotor: fuera de la calzada y motor parado; <b>V-16 y chaleco no obligatorios</b> (el chaleco, solo si circulas por trabajo), aunque el chaleco ayuda.")
    B[t] = ("box", "trap", T("Read twice", "Lee dos veces"), items)
    return B


# ------------------------------------------------------------------------------------------
# The PDF self-test reuses twelve questions from the page's question bank. The correct option is placed in
# turn at A, B and C so the answer key is not always the same letter. Six of them have a picture.
QUIZ_IDS = ["du2", "pr2", "al1", "hp2", "as2", "hm1", "rp2", "cp3", "bl2", "bl6", "in2", "tr2"]


def quiz():
    from .bank import BANK
    by_id = {q["id"]: q for q in BANK}
    out = []
    for i, qid in enumerate(QUIZ_IDS):
        q = by_id[qid]
        opts = [T(o["en"], o["es"]) for o in q["o"]]
        k = i % 3
        order = opts[1:]
        order.insert(k, opts[0])
        out.append((T(q["q"]["en"], q["q"]["es"]), order, k, T(q["why"]["en"], q["why"]["es"]), q.get("fig")))
    return out


SOURCES = [s for s in A11.SOURCES if "518/2026" not in s[0]] + [
    ("Reglamento General de Circulación (RD 1428/2003), art. 118.4: who must wear the high-visibility vest (motorcycles, cars and other vehicles; moped riders only when working) — consolidated text",
     "https://www.boe.es/buscar/act.php?id=BOE-A-2003-23514"),
    ("DGT, Fichas de seguimiento de la enseñanza de la conducción, Permiso AM (2023): the AM theory syllabus", "https://www.dgt.es/export/sites/web-DGT/.galleries/downloads/nuestros_servicios/para-colaboradores-y-empresas/autoescuelas/CUADERNILLO-FORMACION-DGT-AM.pdf"),
]

GLOSSARY = list(A11.GLOSSARY)
