# -*- coding: utf-8 -*-
"""Category AM, Topic 6 content (people, goods and protective equipment), bilingual. Every text is a (EN, ES) pair.

Written from the seat of a moped or a light quadricycle. The rules come from the Reglamento General de Circulación
(RD 1428/2003, arts. 9, 12, 14, 15, 117 and 118) as amended by RD 518/2026, and from the Reglamento General de
Conductores (RD 818/2009, art. 4, as amended by RD 1055/2015: AM holders under 18 may carry a passenger), as they stand
in December 2026. Two figures are shared with Categories B and A1/A2 and one question picture with AM Topic 3."""

from blocks import T, H2, H3, P, E, FIG, TABLE, BOX  # noqa: F401
from .diagrams import moto_passenger, moto_load, rider_gear


def blocks():
    B = []

    # ---------------------------------------------------------------- how to use
    B.append(BOX("key", "What this topic is really about", "De qué va realmente este tema", [
        ("Who may ride <b>behind you</b> (one passenger, over 12, or over 7 with a parent), who may travel in a <b>light quadricycle</b> (children in child seats), "
         "what you both must <b>wear</b>, and how a <b>load</b> goes on a moped (0.25 m behind, 0.50 m each side of the axis, nothing in front).",
         "Quién puede ir <b>detrás de ti</b> (un pasajero, mayor de 12, o mayor de 7 con su padre o madre), quién puede viajar en un <b>cuatriciclo ligero</b> (niños en sistemas de retención), "
         "qué debéis <b>llevar puesto</b> y cómo va la <b>carga</b> en el ciclomotor (0,25 m detrás, 0,50 m a cada lado del eje, nada delante)."),
        ("New since <b>1 October 2026</b>: besides the helmet, rider and passenger wear <b>protective gloves</b> on interurban roads and <b>closed shoes</b> on every road. "
         "Moped helmets must be <b>approved</b> (UNECE R22); merely <b>certified</b> ones are allowed only until <b>1 October 2027</b>.",
         "Novedad desde el <b>1 de octubre de 2026</b>: además del casco, conductor y pasajero llevan <b>guantes de protección</b> en vías interurbanas y <b>calzado cerrado</b> en todas las vías. "
         "El casco del ciclomotor debe estar <b>homologado</b> (UNECE R22); los solo <b>certificados</b> se admiten hasta el <b>1 de octubre de 2027</b>."),
    ]))

    # ---------------------------------------------------------------- 1. people
    B.append(H2("1", "Carrying people", "Transporte de personas"))
    B.append(P(
        "No vehicle may carry <b>more people than its seats</b>, nor exceed its <b>MMA</b> (people count towards the weight). People travel only in the places <b>meant for them</b>. "
        "The seats are shown in the moped’s papers (<i>licencia</i> or <i>permiso de circulación</i>, certificate of characteristics).",
        "Ningún vehículo puede llevar <b>más personas que plazas</b> ni superar su <b>MMA</b> (las personas cuentan en el peso). Las personas solo viajan en los lugares <b>destinados a ellas</b>. "
        "Las plazas constan en la documentación del ciclomotor (licencia o permiso de circulación, certificado de características)."))
    B.append(H3("1.1 A passenger on your moped", "1.1 Un pasajero en tu ciclomotor"))
    B.append(FIG(moto_passenger, "Besides the rider, at most one passenger, and only on these conditions.",
                 "Además del conductor, como máximo un pasajero, y solo con estas condiciones."))
    B.append(TABLE(
        [T("One passenger, if…", "Un pasajero, si…")],
        [
            [T("The moped’s papers <b>allow a passenger</b> (it is approved for two).", "La documentación del ciclomotor <b>permite el pasajero</b> (está homologado para dos).")],
            [T("The passenger is <b>over 12</b>. <b>Exceptionally</b>, <b>over 7</b> if the rider is their <b>father, mother or guardian</b>, or an <b>adult</b> they have authorised.",
               "El pasajero es <b>mayor de 12 años</b>. <b>Excepcionalmente</b>, <b>mayor de 7</b> si conduce su <b>padre, madre o tutor</b>, o una <b>persona mayor de edad</b> autorizada por ellos.")],
            [T("They sit on the seat <b>behind the rider</b> — <b>never</b> between the rider and the handlebar, <b>not even a small child</b>.", "Ocupa el asiento <b>detrás del conductor</b>; <b>nunca</b> entre el conductor y el manillar, <b>ni siquiera un niño pequeño</b>.")],
            [T("They ride <b>astride</b>, with their <b>feet on the side footrests</b>, and wear the same protective equipment as the rider (section 2).",
               "Va <b>a horcajadas</b>, con los <b>pies en los reposapiés laterales</b>, y lleva el mismo equipo de protección que el conductor (apartado 2).")],
        ],
    ))
    B.append(E(
        "Your own age: 15 is enough", "Tu propia edad: con 15 basta",
        "With the AM permit you may carry a passenger <b>from the age of 15</b>: the old ban on passengers until 18 was lifted on <b>31 December 2015</b>. "
        "But the 7-to-12 exception needs a rider who is the child’s <b>parent or guardian</b> or an <b>adult</b> they authorise — so at 15, 16 or 17 your passenger must be <b>over 12</b>.",
        "Con el permiso AM puedes llevar pasajero <b>desde los 15 años</b>: la antigua prohibición hasta los 18 se suprimió el <b>31 de diciembre de 2015</b>. "
        "Pero la excepción de 7 a 12 años exige que conduzca el <b>padre, madre o tutor</b> o un <b>mayor de edad</b> autorizado por ellos; así que con 15, 16 o 17 años tu pasajero debe ser <b>mayor de 12</b>.",
        pills_=[T("rider 15+", "conductor desde 15"), T("passenger 12+", "pasajero mayor de 12")]))
    B.append(BOX("key", "Riding with a passenger", "Circular con pasajero", [
        ("The moped is <b>heavier and slower</b>: it accelerates less, <b>brakes over a longer distance</b> and is harder to balance at low speed. Leave more room and brake earlier.",
         "El ciclomotor va <b>más cargado y más lento</b>: acelera menos, <b>frena en más metros</b> y cuesta más equilibrarlo a poca velocidad. Deja más margen y frena antes."),
        ("Tell your passenger to get on and off <b>when you say</b>, to hold your waist or the grab handles, to <b>lean with you</b> in bends and to keep still.",
         "Pide a tu pasajero que suba y baje <b>cuando tú lo digas</b>, que se sujete a tu cintura o a las asas, que <b>se incline contigo</b> en las curvas y que no se mueva."),
        ("Adjust <b>tyre pressures</b> (and the suspension, if possible) for the extra weight, as the owner’s manual says.", "Ajusta la <b>presión de los neumáticos</b> (y la suspensión, si se puede) al peso extra, según el manual."),
    ]))

    B.append(H3("1.2 In a light quadricycle", "1.2 En un cuatriciclo ligero"))
    B.append(TABLE(
        [T("Rule", "Norma"), T("Detail", "Detalle")],
        [
            [T("<b>Seats</b>", "<b>Plazas</b>"), T("As many people as <b>seats</b> in its papers (usually two). Carrying 50 % more than the seats (driver not counted) is <b>very serious</b> and the vehicle is immobilised.",
                                                   "Tantas personas como <b>plazas</b> tenga en su documentación (normalmente dos). Superar en un 50 % las plazas (sin contar la del conductor) es <b>muy grave</b> y se inmoviliza el vehículo.")],
            [T("<b>Belts</b>", "<b>Cinturones</b>"), T("If seat belts are fitted, driver and passenger wear them <b>fastened</b>, in and out of town.", "Si tiene cinturones, conductor y pasajero los llevan <b>abrochados</b>, en vías urbanas e interurbanas.")],
            [T("<b>Children up to 135 cm</b>", "<b>Niños de hasta 135 cm</b>"), T("An <b>approved child restraint</b> suited to their size and weight. With <b>no rear seats</b> they may go in front in it; a <b>rear-facing</b> seat in front only if the <b>frontal airbag is switched off</b>.",
                                                                                     "Un <b>sistema de retención infantil homologado</b> adaptado a su talla y peso. Si <b>no hay asientos traseros</b>, pueden ir delante con él; una silla <b>a contramarcha</b> delante, solo con el <b>airbag frontal desactivado</b>.")],
            [T("<b>Helmet?</b>", "<b>¿Casco?</b>"), T("Quadricycles are in the helmet rule too — <b>unless</b> the vehicle has a <b>protective structure and seat belts</b> and its certificate says so: then the occupants wear the <b>belt</b> instead of helmet, gloves and closed shoes.",
                                                       "Los cuatriciclos también están en la norma del casco, <b>salvo</b> que el vehículo tenga <b>estructura de autoprotección y cinturones</b> y así conste en su certificado: entonces sus ocupantes llevan el <b>cinturón</b> en lugar de casco, guantes y calzado cerrado.")],
        ],
        widths=["22%", "78%"],
        cls="small",
    ))

    # ---------------------------------------------------------------- 2. protective equipment
    B.append(H2("2", "Protective equipment", "Equipo de protección"))
    B.append(P(
        "Riders <b>and passengers</b> of mopeds (two- or three-wheeled and light quadricycles), motorcycles, three-wheelers and quads must wear the following. "
        "Not wearing them is a <b>serious offence</b>.",
        "Los conductores <b>y pasajeros</b> de ciclomotores (de dos o tres ruedas y cuatriciclos ligeros), motocicletas, vehículos de tres ruedas y quads deben llevar lo siguiente. "
        "No hacerlo es infracción <b>grave</b>."))
    B.append(FIG(rider_gear, "Red: compulsory for rider and passenger. Green: strongly advised.", "Rojo: obligatorio para conductor y pasajero. Verde: muy recomendable."))
    B.append(TABLE(
        [T("Item", "Elemento"), T("Where", "Dónde"), T("Details", "Detalles")],
        [
            [T("<b>Helmet</b>", "<b>Casco</b>"), T("<b>Every road</b>", "<b>Todas las vías</b>"), T("Approved to <b>UNECE R22</b> and <b>properly fastened</b>. Moped users may keep using <b>certified</b> helmets until <b>1 October 2027</b>. Not wearing it: 200 € and <b>4 points</b>.",
                                                                                                 "Homologado según <b>UNECE R22</b> y <b>bien abrochado</b>. En ciclomotor se pueden seguir usando cascos <b>certificados</b> hasta el <b>1 de octubre de 2027</b>. No llevarlo: 200 € y <b>4 puntos</b>.")],
            [T("<b>Protective gloves</b>", "<b>Guantes de protección</b>"), T("<b>Interurban</b> roads", "Vías <b>interurbanas</b>"), T("Until a ministerial order sets their specifications, gloves like those used today are valid. In town they are advised, not compulsory.",
                                                                                                                                  "Hasta que una orden ministerial fije sus especificaciones, valen guantes como los que se usan hoy. En poblado son recomendables, no obligatorios.")],
            [T("<b>Closed shoes</b>", "<b>Calzado cerrado</b>"), T("<b>Every road</b>", "<b>Todas las vías</b>"), T("Covering <b>the whole foot</b>: no sandals, flip-flops or open shoes.", "Que cubra <b>todo el pie</b>: nada de sandalias, chanclas ni calzado abierto.")],
            [T("<b>High-visibility vest</b>", "<b>Chaleco de alta visibilidad</b>"), T("<b>Every road</b>, if you ride <b>for work</b>", "<b>Todas las vías</b>, si circulas <b>por trabajo</b>"),
             T("Compulsory for delivery and other <b>professional</b> riders. Otherwise not compulsory on a moped (it is compulsory equipment on motorcycles), but wise to carry.",
               "Obligatorio para repartidores y demás conductores <b>profesionales</b>. Si no, en ciclomotor no es obligatorio (sí es dotación de las motocicletas), pero conviene llevarlo.")],
        ],
        widths=["22%", "22%", "56%"],
        cls="small",
    ))
    B.append(E(
        "The helmet: approved, the right size, fastened", "El casco: homologado, de tu talla y abrochado",
        "An unfastened helmet comes off in a fall: the rule says <b>properly fastened</b>. It must <b>fit snugly</b> without pressing, and be replaced after a <b>hard knock</b> even if you see no damage. "
        "A <b>full-face</b> helmet protects the chin and face best; an open (<i>jet</i>) helmet leaves them exposed; a <b>modular</b> one should be ridden <b>closed</b>.",
        "Un casco sin abrochar sale despedido en una caída: la norma exige llevarlo <b>adecuadamente abrochado</b>. Debe <b>ajustarse bien</b> sin apretar y cambiarse tras un <b>golpe fuerte</b> aunque no se vea el daño. "
        "El <b>integral</b> protege mejor la mandíbula y la cara; el abierto (<i>jet</i>) las deja expuestas; el <b>modular</b> debe usarse <b>cerrado</b>.",
        tip=("“Certified” and “approved” are not the same: from 1 October 2027 only approved (UNECE R22) helmets are valid on a moped.",
             "«Certificado» y «homologado» no son lo mismo: desde el 1 de octubre de 2027 solo valen en ciclomotor los cascos homologados (UNECE R22).")))
    B.append(BOX("key", "Other equipment that saves skin and bones", "Otro equipamiento que protege", [
        ("A <b>jacket and trousers</b> made for riding, with <b>protectors</b> at the shoulders, elbows, back and knees; a <b>back protector</b> or an <b>airbag vest</b>.",
         "<b>Chaqueta y pantalón</b> de moto con <b>protecciones</b> en hombros, codos, espalda y rodillas; un <b>protector de espalda</b> o un <b>chaleco airbag</b>."),
        ("<b>Bright colours</b> and <b>reflective</b> parts so others see you, by day and above all at night.", "<b>Colores vivos</b> y elementos <b>reflectantes</b> para que te vean, de día y sobre todo de noche."),
        ("A <b>clear visor</b> or goggles: insects, wind and rain in the eyes make you lose control.", "Una <b>pantalla limpia</b> o gafas: los insectos, el viento o la lluvia en los ojos hacen perder el control."),
    ]))

    # ---------------------------------------------------------------- 3. goods
    B.append(H2("3", "Carrying goods", "Transporte de mercancías"))
    B.append(H3("3.1 How to place the load", "3.1 ¿Cómo se coloca la carga?"))
    B.append(TABLE(
        [T("The load and its fastenings must be placed (and tied down if needed) so that they cannot…", "La carga y sus accesorios deben colocarse (y sujetarse si es necesario) de forma que no puedan…")],
        [
            [T("<b>drag, fall</b> or <b>shift</b> dangerously;", "<b>arrastrar, caer</b> o <b>desplazarse</b> de forma peligrosa;")],
            [T("<b>compromise the stability</b> of the vehicle;", "<b>comprometer la estabilidad</b> del vehículo;")],
            [T("make <b>noise, dust</b> or other avoidable nuisance (a load that makes dust or may fall must be <b>fully covered</b>);", "producir <b>ruido, polvo</b> u otras molestias evitables (si produce polvo o puede caer, debe <b>cubrirse totalmente</b>);")],
            [T("<b>hide</b> the lights, the number plate or the rider’s <b>arm signals</b>.", "<b>ocultar</b> las luces, la placa de matrícula o las <b>señales con el brazo</b> del conductor.")],
        ],
    ))
    B.append(FIG(moto_load, "On a two-wheeler the load goes on the rear rack (top case) or in two side cases fixed to the frame.",
                 "En los vehículos de dos ruedas la carga va en el portaequipajes (baúl) o en dos maletas laterales fijadas al chasis."))
    B.append(H3("3.2 How far the load may stick out", "3.2 ¿Cuánto puede sobresalir la carga?"))
    B.append(TABLE(
        [T("Vehicle", "Vehículo"), T("Limit", "Límite")],
        [
            [T("<b>Less than 1 m wide</b> (two-wheeled mopeds)", "<b>Anchura inferior a 1 m</b> (ciclomotores de dos ruedas)"),
             T("<b>Rear</b>: 0.25 m · <b>each side</b> of the long axis: 0.50 m (1 m in total, load included) · <b>front</b>: nothing. No V-20 panel needed.",
               "<b>Detrás</b>: 0,25 m · a <b>cada lado</b> del eje longitudinal: 0,50 m (1 m en total, con la carga) · <b>delante</b>: nada. No hace falta panel V-20.")],
            [T("Wider, not built only for goods (most light quadricycles)", "Más anchos, no destinados solo a mercancías (casi todos los cuatriciclos ligeros)"),
             T("<b>Rear</b> only: <b>10 %</b> of the vehicle’s length if the load is divisible, <b>15 %</b> if it is indivisible; signalled with a <b>V-20</b> panel (plus a red light at night).",
               "Solo <b>por detrás</b>: <b>10 %</b> de la longitud del vehículo si la carga es divisible, <b>15 %</b> si es indivisible; señalizada con el panel <b>V-20</b> (y una luz roja de noche).")],
        ],
        widths=["34%", "66%"],
        cls="small",
    ))
    B.append(BOX("key", "Riding with a load", "Circular con carga", [
        ("Keep it <b>low, centred and balanced</b>: a heavy top case raises the centre of gravity and makes the front light.", "Llévala <b>baja, centrada y equilibrada</b>: un baúl pesado sube el centro de gravedad y aligera la rueda delantera."),
        ("<b>Never hang bags from the handlebar</b>: they swing, catch the steering and can lock it.", "<b>Nunca cuelgues bolsas del manillar</b>: se balancean, enganchan la dirección y pueden bloquearla."),
        ("Respect the <b>maximum load</b> of the rack or top case and the moped’s <b>MMA</b>.", "Respeta la <b>carga máxima</b> del portaequipajes o del baúl y la <b>MMA</b> del ciclomotor."),
    ]))
    B.append(H3("3.3 Towing a trailer", "3.3 Arrastrar un remolque"))
    B.append(E(
        "Mopeds may tow a small trailer", "El ciclomotor puede arrastrar un pequeño remolque",
        "Its mass may be <b>no more than 50 %</b> of the moped’s <b>unladen mass</b>, and only: <b>by day</b> with good visibility; with your generic speed <b>reduced by 10 %</b> "
        "(45 → <b>40.5 km/h</b>); and with <b>nobody</b> in the trailer. In town, whatever the local bylaws say.",
        "Su masa <b>no puede superar el 50 %</b> de la <b>masa en vacío</b> del ciclomotor, y solo: <b>de día</b> y con buena visibilidad; <b>reduciendo un 10 %</b> la velocidad genérica "
        "(45 → <b>40,5 km/h</b>); y <b>sin personas</b> en el remolque. En poblado, lo que digan las ordenanzas municipales.",
        pills_=[T("≤ 50 % unladen mass", "≤ 50 % de la masa en vacío"), T("−10 % speed", "−10 % de velocidad")]))

    # ---------------------------------------------------------------- 4. traps
    B.append(H2("4", "Classic exam traps", "Trampas clásicas del examen"))
    B.append(BOX("trap", "Read twice", "Lee dos veces", [
        ("Passenger: <b>over 12</b>; <b>over 7</b> only with father, mother, guardian or an authorised <b>adult</b>.", "Pasajero: <b>mayor de 12</b>; <b>mayor de 7</b> solo con padre, madre, tutor o <b>mayor de edad</b> autorizado."),
        ("An AM rider of <b>15</b> may carry a passenger (since 2015), but not a 10-year-old.", "Un conductor AM de <b>15 años</b> puede llevar pasajero (desde 2015), pero no a uno de 10."),
        ("A child may <b>never</b> sit or stand between the rider and the handlebar.", "Un niño <b>nunca</b> puede ir entre el conductor y el manillar."),
        ("Astride, feet on the footrests. <b>One</b> passenger, never two.", "A horcajadas y con los pies en los reposapiés. <b>Un</b> pasajero, nunca dos."),
        ("Helmet everywhere; <b>gloves only on interurban roads</b>; closed shoes everywhere — for the <b>passenger</b> too.", "Casco en todas las vías; <b>guantes solo en interurbanas</b>; calzado cerrado en todas, también para el <b>pasajero</b>."),
        ("A quadricycle with a protective structure and belts in its certificate: <b>belt</b> instead of helmet.", "Cuadriciclo con estructura de autoprotección y cinturones en su certificado: <b>cinturón</b> en lugar de casco."),
        ("Certified moped helmets: valid only <b>until 1 October 2027</b>.", "Cascos certificados en ciclomotor: valen solo <b>hasta el 1 de octubre de 2027</b>."),
        ("Load on a two-wheeled moped: <b>0.25 m</b> behind, <b>0.50 m</b> each side of the axis, <b>0</b> in front, <b>no V-20</b>.", "Carga en ciclomotor de dos ruedas: <b>0,25 m</b> detrás, <b>0,50 m</b> a cada lado del eje, <b>0</b> delante y <b>sin V-20</b>."),
        ("Trailer: ≤ 50 % of the <b>unladen</b> mass, by day, <b>−10 %</b> (40.5 km/h), nobody in it.", "Remolque: ≤ 50 % de la masa <b>en vacío</b>, de día, <b>−10 %</b> (40,5 km/h) y sin personas."),
    ]))

    # ---------------------------------------------------------------- 5. numbers
    B.append(H2("5", "Key numbers on one page", "Números clave en una página"))
    B.append(TABLE(
        [T("Item", "Concepto"), T("Number", "Cifra")],
        [
            [T("Minimum age for the AM permit — and to carry a passenger", "Edad mínima del permiso AM, también para llevar pasajero"), T("15", "15")],
            [T("Passengers on a moped", "Pasajeros en ciclomotor"), T("1", "1")],
            [T("Passenger’s minimum age", "Edad mínima del pasajero"), T("over 12 · over 7 with parent, guardian or authorised adult", "mayor de 12 · mayor de 7 con padre, madre, tutor o adulto autorizado")],
            [T("Child restraint in a quadricycle", "Retención infantil en cuatriciclo"), T("up to 135 cm tall", "hasta 135 cm de estatura")],
            [T("Helmet standard · certified moped helmets until", "Norma del casco · cascos certificados en ciclomotor hasta"), T("UNECE R22 · 1 October 2027", "UNECE R22 · 1 de octubre de 2027")],
            [T("Helmet not worn", "No llevar casco"), T("200 € · 4 points", "200 € · 4 puntos")],
            [T("Load on vehicles under 1 m wide", "Carga en vehículos de menos de 1 m"), T("rear 0.25 m · side 0.50 m from the axis · front 0", "detrás 0,25 m · lateral 0,50 m del eje · delante 0")],
            [T("Rear overhang, wider vehicles", "Voladizo trasero, vehículos más anchos"), T("10 % divisible · 15 % indivisible", "10 % divisible · 15 % indivisible")],
            [T("Trailer", "Remolque"), T("≤ 50 % unladen mass · 40.5 km/h", "≤ 50 % de la masa en vacío · 40,5 km/h")],
        ],
        widths=["56%", "44%"],
        cls="small",
    ))
    return B


# ------------------------------------------------------------------------------------------
QUIZ_IDS = ["pe1", "pe3", "pe5", "pe8", "qd2", "qd4", "gr1", "gr4", "gr7", "ld1", "ld4", "ld8"]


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


SOURCES = [
    ("Reglamento General de Circulación (RD 1428/2003), arts. 9, 12, 14, 15, 117 and 118 — consolidated text", "https://www.boe.es/buscar/act.php?id=BOE-A-2003-23514"),
    ("Real Decreto 518/2026 (BOE 26-06-2026): helmets, gloves, closed shoes and vests (art. 118), transitional rules, in force 1 October 2026",
     "https://www.boe.es/boe/dias/2026/06/26/pdfs/BOE-A-2026-13889.pdf"),
    ("Reglamento General de Conductores (RD 818/2009), art. 4: the AM permit from 15", "https://www.boe.es/buscar/act.php?id=BOE-A-2009-9481"),
    ("Real Decreto 1055/2015 (BOE 21-11-2015): AM holders under 18 may carry a passenger", "https://www.boe.es/buscar/doc.php?id=BOE-A-2015-12572"),
    ("DGT, Fichas de seguimiento de la enseñanza de la conducción, Permiso AM (2023): the AM theory syllabus", "https://www.dgt.es/export/sites/web-DGT/.galleries/downloads/nuestros_servicios/para-colaboradores-y-empresas/autoescuelas/CUADERNILLO-FORMACION-DGT-AM.pdf"),
]

GLOSSARY = [
    ("pasajero · acompañante", "passenger · pillion"),
    ("plaza", "seat (place)"),
    ("a horcajadas", "astride"),
    ("reposapiés", "footrest"),
    ("manillar", "handlebar"),
    ("padre, madre o tutor", "father, mother or guardian"),
    ("mayor de edad", "adult (18 or over)"),
    ("sistema de retención infantil", "child restraint (child seat)"),
    ("a contramarcha", "rear-facing"),
    ("cinturón de seguridad", "seat belt"),
    ("estructura de autoprotección", "protective structure (closed body)"),
    ("casco homologado · certificado", "approved · certified helmet"),
    ("casco integral · jet · modular", "full-face · open-face · modular helmet"),
    ("abrochado", "fastened"),
    ("guantes de protección", "protective gloves"),
    ("calzado cerrado", "closed shoes"),
    ("chaleco de alta visibilidad", "high-visibility vest"),
    ("carga · mercancía", "load · goods"),
    ("portaequipajes · baúl · maletas", "rack · top case · side cases"),
    ("sobresalir", "to stick out (overhang)"),
    ("eje longitudinal", "long axis"),
    ("carga divisible / indivisible", "divisible / indivisible load"),
    ("remolque", "trailer"),
    ("masa en vacío", "unladen mass"),
]
