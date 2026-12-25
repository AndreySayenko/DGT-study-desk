# -*- coding: utf-8 -*-
"""Category AM, Topic 13 content (the moped: structure, controls, engine, maintenance, safety and equipment),
bilingual. Every text is a (EN, ES) pair.

The sections follow the DGT's AM syllabus: "equipamiento del vehículo" (the structure of mopeds and quadricycles, the
controls, the engine and how it works, spares and accessories), "seguridad vial" (checks before riding, active and
passive safety) and "mantenimiento del vehículo". The mechanics are those of Category A1/A2, Topic 13 — two- and
four-stroke engines, lubrication, cooling, the electrics, the transmission, breakdowns — written here for a 50 cm³ or
electric scooter, a geared moped and a light quadricycle; the engine and exhaust-smoke figures are shared with that
topic.

The rules come from the Reglamento General de Vehículos (RD 2822/1998: annex III mirrors, annex VII tyres, annex XII
accessories and spares, as amended by RD 518/2026 in force 1 October 2026) and the Reglamento General de Circulación
(art. 7, the silencer), as they stand in December 2026. Maintenance intervals are the manufacturer's: follow the
owner's manual.
"""

from blocks import T, H2, H3, P, E, FIG, TABLE, BOX  # noqa: F401
from .diagrams import scooter_parts, scooter_controls, strokes, exhaust_smoke


def rows(pairs):
    return [[T(a, b)] for a, b in pairs]


def pairs(items):
    return [[T(a, b), T(c, d)] for (a, b), (c, d) in items]


def blocks():
    B = []

    # ---------------------------------------------------------------- how to use
    B.append(BOX("key", "What this topic is really about", "De qué va realmente este tema", [
        ("How a moped is <b>built</b> and <b>controlled</b>, how its <b>engine</b> works (two-stroke, four-stroke or electric), what <b>active and passive safety</b> it has, "
         "what to <b>check</b> before riding and how to <b>maintain</b> it, how to read the common <b>breakdowns</b>, and what it must <b>carry</b>.",
         "Cómo está <b>construido</b> un ciclomotor y cuáles son sus <b>mandos</b>, cómo funciona su <b>motor</b> (de dos tiempos, de cuatro o eléctrico), qué <b>seguridad activa y pasiva</b> tiene, "
         "qué <b>comprobar</b> antes de circular y cómo <b>mantenerlo</b>, cómo interpretar las <b>averías</b> frecuentes y qué debe <b>llevar</b>."),
        ("The exam loves: <b>two-stroke</b> (oil with the petrol) vs <b>four-stroke</b> (oil in the crankcase), the <b>oil level</b> checked cold and level, <b>tyre pressure</b> checked cold, "
         "the <b>colour of the smoke</b>, the <b>chain</b> after rain, the <b>left mirror</b>, approved <b>accessories</b>, and <b>no compulsory spares</b> on a moped.",
         "El examen pregunta sobre todo: <b>dos tiempos</b> (aceite con la gasolina) frente a <b>cuatro tiempos</b> (aceite en el cárter), el <b>nivel de aceite</b> en frío y en llano, la <b>presión</b> en frío, "
         "el <b>color del humo</b>, la <b>cadena</b> tras la lluvia, el <b>espejo izquierdo</b>, los <b>accesorios</b> homologados y que el ciclomotor <b>no tiene repuestos obligatorios</b>."),
        ("Most mopeds are <b>automatic scooters</b>; where a <b>geared moped</b> or a <b>light quadricycle</b> differs, it is said. Spanish exam terms are in <i>italics</i>, and a glossary closes the topic.",
         "La mayoría de los ciclomotores son <b>scooters automáticos</b>; donde un ciclomotor <b>con marchas</b> o un <b>cuatriciclo ligero</b> es distinto, se indica. Al final hay un glosario español–inglés."),
    ]))

    # ---------------------------------------------------------------- 1. structure
    B.append(H2("1", "How a moped is built", "Estructura del ciclomotor"))
    B.append(P(
        "A moped is made of a <b>frame</b> (<i>bastidor</i>) that carries everything, an <b>engine</b>, a <b>transmission</b> that takes its force to the driving wheel, and the systems that "
        "<b>feed</b>, <b>lubricate</b>, <b>cool</b> and <b>power</b> it, plus the <b>wheels</b>, <b>brakes</b>, <b>suspension</b>, <b>steering</b> and <b>lights</b>.",
        "Un ciclomotor se compone de un <b>bastidor</b> que lo sostiene todo, un <b>motor</b>, una <b>transmisión</b> que lleva su fuerza a la rueda motriz y los sistemas que lo "
        "<b>alimentan</b>, <b>lubrican</b>, <b>refrigeran</b> y le dan <b>electricidad</b>, además de las <b>ruedas</b>, los <b>frenos</b>, la <b>suspensión</b>, la <b>dirección</b> y el <b>alumbrado</b>."))
    B.append(FIG(scooter_parts, "On a scooter the engine and the automatic transmission form one unit that swings with the rear wheel; the fuel tank and the storage space are under the seat.",
                 "En un scooter, el motor y la transmisión automática forman un solo conjunto que oscila con la rueda trasera; el depósito y el hueco del casco van bajo el asiento."))
    B.append(TABLE(
        [T("Type", "Tipo"), T("How it is built", "Cómo es")],
        pairs([
            (("<b>Scooter</b> (automatic)", "<b>Scooter</b> (automático)"),
             ("Small wheels, a <b>floorboard</b> for your feet, body panels that protect your legs. <b>No clutch and no gears</b>: an automatic transmission with a belt. Two brake levers.",
              "Ruedas pequeñas, <b>plataforma</b> para los pies y carenado que protege las piernas. <b>Sin embrague ni marchas</b>: transmisión automática por correa. Dos manetas de freno.")),
            (("<b>Geared moped</b>", "<b>Ciclomotor con marchas</b>"),
             ("Like a small motorcycle: a <b>tank</b> between your knees, a <b>clutch</b> lever, a <b>gear pedal</b> (left foot), a <b>rear-brake pedal</b> (right foot) and usually a <b>chain</b>.",
              "Como una moto pequeña: <b>depósito</b> entre las rodillas, maneta de <b>embrague</b>, <b>pedal de cambio</b> (pie izquierdo), <b>pedal de freno trasero</b> (pie derecho) y normalmente <b>cadena</b>.")),
            (("<b>Light quadricycle</b>", "<b>Cuatriciclo ligero</b>"),
             ("Four wheels and usually a <b>closed body</b> with seat belts; a <b>steering wheel</b>, an automatic gearbox and <b>two pedals</b> (accelerator and brake). Still a moped: 45 km/h (Topic 1).",
              "Cuatro ruedas y normalmente <b>carrocería cerrada</b> con cinturones; <b>volante</b>, cambio automático y <b>dos pedales</b> (acelerador y freno). Sigue siendo un ciclomotor: 45 km/h (Tema 1).")),
        ]),
        widths=["26%", "74%"],
    ))

    # ---------------------------------------------------------------- 2. controls
    B.append(H2("2", "The controls", "Los mandos"))
    B.append(FIG(scooter_controls, "On a scooter both brakes are levers: the right one for the front wheel, the left one for the rear. The switches for lights, indicators and horn are on the left.",
                 "En un scooter los dos frenos son manetas: la derecha para la rueda delantera y la izquierda para la trasera. Los mandos de luces, intermitentes y claxon están a la izquierda."))
    B.append(TABLE(
        [T("Vehicle", "Vehículo"), T("Main controls", "Mandos principales")],
        pairs([
            (("<b>Scooter</b>", "<b>Scooter</b>"), ("Right hand: <b>throttle</b> and <b>front brake</b>. Left hand: <b>rear brake</b> (or both, if the brakes are linked). Feet: on the floorboard, they work nothing.",
                                                    "Mano derecha: <b>acelerador</b> y <b>freno delantero</b>. Mano izquierda: <b>freno trasero</b> (o los dos, si están combinados). Los pies, en la plataforma, no accionan nada.")),
            (("<b>Geared moped</b>", "<b>Con marchas</b>"), ("Right hand: <b>throttle</b> and <b>front brake</b>. Left hand: <b>clutch</b>. Right foot: <b>rear brake</b>. Left foot: <b>gears</b>.",
                                                            "Mano derecha: <b>acelerador</b> y <b>freno delantero</b>. Mano izquierda: <b>embrague</b>. Pie derecho: <b>freno trasero</b>. Pie izquierdo: <b>marchas</b>.")),
            (("<b>Light quadricycle</b>", "<b>Cuatriciclo ligero</b>"), ("<b>Steering wheel</b>; right foot on the <b>accelerator</b> (narrow, on the right) or the <b>brake</b> (wide, on the left); <b>parking brake</b>; gear selector (forward, neutral, reverse).",
                                                                       "<b>Volante</b>; pie derecho en el <b>acelerador</b> (estrecho, a la derecha) o en el <b>freno</b> (ancho, a la izquierda); <b>freno de estacionamiento</b>; selector (adelante, punto muerto, marcha atrás).")),
        ]),
        widths=["24%", "76%"],
    ))
    B.append(TABLE(
        [T("Instrument or lamp", "Indicador o testigo"), T("What it tells you", "Qué te indica")],
        pairs([
            (("<b>Speedometer</b>, odometer, fuel gauge", "<b>Velocímetro</b>, cuentakilómetros, nivel de combustible"), ("Your speed, the distance covered (for the maintenance schedule) and the fuel or battery left.", "Tu velocidad, los kilómetros recorridos (para el plan de mantenimiento) y el combustible o la batería que queda.")),
            (("<b>Blue</b> lamp", "Testigo <b>azul</b>"), ("Main beam on: dip it when you meet or follow others.", "Luz de carretera encendida: cámbiala a cruce al cruzarte o seguir a otros.")),
            (("<b>Green</b> flashing lamp", "Testigo <b>verde</b> intermitente"), ("Indicator on: cancel it when the manoeuvre is over.", "Intermitente activado: anúlalo al terminar la maniobra.")),
            (("<b>Oil-can</b> lamp (red)", "Testigo de la <b>aceitera</b> (rojo)"), ("Two-stroke with an oil tank: <b>oil low</b>, top it up. Four-stroke: <b>oil pressure</b> low — stop and check.", "Dos tiempos con depósito de aceite: <b>queda poco aceite</b>, rellénalo. Cuatro tiempos: falta <b>presión de aceite</b>; para y revisa.")),
            (("<b>Battery</b> lamp (red)", "Testigo de la <b>batería</b> (rojo)"), ("On while riding: the <b>charging</b> circuit fails — the battery will run flat. Have it checked.", "Encendido en marcha: falla la <b>carga</b> y la batería se agotará. Hazlo revisar.")),
        ]),
        widths=["34%", "66%"],
    ))
    B.append(BOX("key", "Mirrors", "Espejos retrovisores", [
        ("A two-wheeled moped must have at least the <b>left</b> mirror; the right one is optional (but very useful). A light quadricycle with a closed body: one <b>inside</b> and one on the <b>left</b>.",
         "Un ciclomotor de dos ruedas debe llevar al menos el espejo <b>izquierdo</b>; el derecho es opcional (pero muy útil). Un cuatriciclo ligero con carrocería cerrada: uno <b>interior</b> y otro a la <b>izquierda</b>."),
        ("Adjust them <b>sitting on the moped</b>, stopped, before you set off.", "Regúlalos <b>sentado en el ciclomotor</b>, parado, antes de salir."),
    ]))

    # ---------------------------------------------------------------- 3. engine and systems
    B.append(H2("3", "The engine and its systems", "El motor y sus sistemas"))
    B.append(H3("3.1 Two-stroke and four-stroke", "3.1 Dos tiempos y cuatro tiempos"))
    B.append(P(
        "A petrol moped engine (up to <b>50 cm³</b>) burns a mixture of <b>air and petrol</b> lit by the <b>spark plug</b>. Every cycle has four phases — <b>intake, compression, explosion and exhaust</b> — "
        "done in two piston movements in a <b>two-stroke</b> and in four in a <b>four-stroke</b>. Most new mopeds are four-stroke or electric; many older ones are two-stroke.",
        "El motor de gasolina de un ciclomotor (hasta <b>50 cm³</b>) quema una mezcla de <b>aire y gasolina</b> que enciende la <b>bujía</b>. Cada ciclo tiene cuatro fases —<b>admisión, compresión, explosión y escape</b>— "
        "que se hacen en dos movimientos del pistón en un motor de <b>dos tiempos</b> y en cuatro en uno de <b>cuatro tiempos</b>. La mayoría de los ciclomotores nuevos son de cuatro tiempos o eléctricos; muchos antiguos son de dos tiempos."))
    B.append(FIG(strokes, "A two-stroke does the four phases in two piston strokes and burns oil mixed with the petrol; a four-stroke needs four strokes and keeps its oil in the crankcase.",
                 "Un dos tiempos hace las cuatro fases en dos carreras del pistón y quema aceite mezclado con la gasolina; un cuatro tiempos necesita cuatro carreras y guarda su aceite en el cárter."))
    B.append(TABLE(
        [T("Engine", "Motor"), T("Lubrication", "Engrase")],
        pairs([
            (("<b>Two-stroke</b>", "<b>Dos tiempos</b>"), ("The oil goes <b>with the petrol</b>: mixed in the tank in the proportion the maker gives, or from a separate <b>oil tank</b> whose pump doses it (top it up regularly). It burns with the fuel. "
                                                       "Use <b>two-stroke oil</b> (2T). Without oil the engine <b>seizes</b> (<i>gripa</i>).",
                                                       "El aceite va <b>con la gasolina</b>: mezclado en el depósito en la proporción que indica el fabricante, o desde un <b>depósito de aceite</b> aparte cuya bomba lo dosifica (rellénalo con regularidad). Se quema con el combustible. "
                                                       "Usa <b>aceite de dos tiempos</b> (2T). Sin aceite, el motor se <b>gripa</b>.")),
            (("<b>Four-stroke</b>", "<b>Cuatro tiempos</b>"), ("The oil is kept in the <b>crankcase</b> (<i>cárter</i>) and pumped round the engine; the tank holds only petrol. Check its level and change it as the maker says (section 3.3).",
                                                             "El aceite está en el <b>cárter</b> y una bomba lo reparte por el motor; el depósito lleva solo gasolina. Comprueba su nivel y cámbialo según el fabricante (apartado 3.3).")),
        ]),
        widths=["22%", "78%"],
    ))

    B.append(H3("3.2 Fuel, air and exhaust", "3.2 Alimentación y escape"))
    B.append(TABLE(
        [T("Part", "Elemento"), T("What it does — and what to look after", "Qué hace y qué cuidar")],
        pairs([
            (("<b>Air filter</b>", "<b>Filtro de aire</b>"), ("Lets only clean air into the engine. <b>Clean or change it</b> as the maker says — more often with dust. Dirty: <b>more fuel</b>, less power, more pollution.",
                                                            "Solo deja entrar aire limpio al motor. <b>Límpialo o cámbialo</b> según el fabricante, más a menudo con polvo. Sucio: <b>más consumo</b>, menos potencia y más contaminación.")),
            (("<b>Carburettor</b> or <b>injection</b>", "<b>Carburador</b> o <b>inyección</b>"), ("Mixes air and petrol in the right proportion. Injection doses it electronically and pollutes less.", "Mezcla aire y gasolina en la proporción adecuada. La inyección la dosifica electrónicamente y contamina menos.")),
            (("<b>Exhaust</b>, <b>silencer</b> and <b>catalytic converter</b>", "<b>Escape</b>, <b>silenciador</b> y <b>catalizador</b>"),
             ("Take the gases out, cut the noise and clean the gases. The silencer is <b>compulsory</b>: riding with an open exhaust is prohibited (Topic 12). Never fit an exhaust that is not <b>approved</b> or raises the speed (Topic 9).",
              "Evacuan los gases, reducen el ruido y depuran los gases. El silenciador es <b>obligatorio</b>: circular con escape libre está prohibido (Tema 12). Nunca montes un escape no <b>homologado</b> o que aumente la velocidad (Tema 9).")),
        ]),
        widths=["26%", "74%"],
    ))

    B.append(H3("3.3 Lubrication and cooling", "3.3 Engrase y refrigeración"))
    B.append(TABLE(
        [T("Task", "Tarea"), T("How", "Cómo")],
        pairs([
            (("<b>Check the oil</b> (four-stroke)", "<b>Comprobar el aceite</b> (cuatro tiempos)"), ("Regularly, with the engine <b>stopped and cold</b> and the moped <b>upright and level</b> (on the centre stand); the level between <b>MIN and MAX</b> on the dipstick or sight glass. Top up with the oil the maker says.",
                                                                                       "Periódicamente, con el motor <b>parado y frío</b> y el ciclomotor <b>derecho y en llano</b> (sobre el caballete); el nivel entre <b>MIN y MAX</b> en la varilla o la mirilla. Añade el aceite que indique el fabricante.")),
            (("<b>Change the oil</b>", "<b>Cambiar el aceite</b>"), ("With the engine <b>warm</b> (it flows out better), and the filter as the maker says. <b>Used oil</b> is highly polluting: never on the ground or down the drain — take it to a collection point.",
                                                                    "Con el motor <b>caliente</b> (sale mejor), y el filtro según el fabricante. El <b>aceite usado</b> es muy contaminante: nunca al suelo ni al desagüe; llévalo a un punto de recogida.")),
            (("<b>Air cooling</b>", "<b>Refrigeración por aire</b>"), ("The air flowing past the <b>fins</b> of the cylinder — on scooters helped by a fan. Keep the fins and the fan’s grille <b>clean</b>: mud or dirt make the engine overheat.",
                                                                      "El aire que pasa por las <b>aletas</b> del cilindro, ayudado en los scooters por un ventilador. Mantén <b>limpias</b> las aletas y la rejilla del ventilador: el barro o la suciedad recalientan el motor.")),
            (("<b>Liquid cooling</b>", "<b>Refrigeración por líquido</b>"), ("A pump sends <b>coolant</b> through the engine to a radiator. Check the level <b>cold</b>, between MIN and MAX in the expansion tank; change it as the maker says.",
                                                                             "Una bomba hace circular <b>líquido refrigerante</b> por el motor hasta un radiador. Comprueba el nivel <b>en frío</b>, entre MIN y MAX en el vaso de expansión; cámbialo según el fabricante.")),
        ]),
        widths=["28%", "72%"],
    ))
    B.append(BOX("trap", "Never open it hot", "Nunca lo abras en caliente", [
        ("<b>Never open</b> the coolant tank or the radiator with the engine <b>hot</b>: the liquid is under pressure and can scald you. Wait until it has cooled.",
         "<b>Nunca abras</b> el vaso de expansión ni el radiador con el motor <b>caliente</b>: el líquido está a presión y puede quemarte. Espera a que se enfríe."),
    ]))

    B.append(H3("3.4 The electrics", "3.4 El sistema eléctrico"))
    B.append(TABLE(
        [T("Part", "Elemento"), T("What it does — and what to look after", "Qué hace y qué cuidar")],
        pairs([
            (("<b>Battery</b>", "<b>Batería</b>"), ("Gives electricity with the engine stopped (starting, lights). Most are <b>maintenance-free</b>; in those that are not, top up only with <b>distilled water</b>. Keep the terminals clean and tight.",
                                                   "Da electricidad con el motor parado (arranque, luces). La mayoría son <b>sin mantenimiento</b>; en las que no lo son, rellena solo con <b>agua destilada</b>. Mantén los bornes limpios y apretados.")),
            (("<b>Charging</b>", "<b>Carga</b>"), ("With the engine running a generator recharges the battery. Battery lamp on while riding: the charging fails.", "Con el motor en marcha, un generador recarga la batería. Testigo de batería encendido en marcha: falla la carga.")),
            (("<b>Starting and ignition</b>", "<b>Arranque y encendido</b>"), ("The starter turns the engine; the <b>spark plug</b> lights the mixture. A worn plug: hard starting, poor running, more fuel.", "El motor de arranque hace girar el motor; la <b>bujía</b> enciende la mezcla. Una bujía gastada: arranque difícil, mal funcionamiento y más consumo.")),
            (("<b>Lights and fuses</b>", "<b>Luces y fusibles</b>"), ("Check that every light works. A light that fails with others: a <b>fuse</b> may have blown — replace it with one of the <b>same rating</b>.", "Comprueba que funcionan todas las luces. Si fallan varias a la vez, puede haberse fundido un <b>fusible</b>: cámbialo por otro del <b>mismo amperaje</b>.")),
        ]),
        widths=["24%", "76%"],
    ))

    B.append(H3("3.5 Electric mopeds", "3.5 Ciclomotores eléctricos"))
    B.append(P(
        "An electric moped has a <b>battery</b> (often removable) and an <b>electric motor</b>, usually in the rear wheel hub, of up to <b>4 kW</b> (Topic 1). There is no oil to change, no exhaust and almost no noise — "
        "but the <b>tyres, brakes, lights and steering</b> need the same checks as any moped.",
        "Un ciclomotor eléctrico tiene una <b>batería</b> (a menudo extraíble) y un <b>motor eléctrico</b>, normalmente en el buje de la rueda trasera, de hasta <b>4 kW</b> (Tema 1). No hay aceite que cambiar, ni escape, y apenas hace ruido, "
        "pero los <b>neumáticos, frenos, luces y dirección</b> necesitan las mismas comprobaciones que cualquier ciclomotor."))
    B.append(TABLE(
        [T("The battery", "La batería")],
        rows([
            ("Charge it with the <b>manufacturer’s charger</b>, in a <b>dry, ventilated</b> place, away from heat and from anything that burns.", "Cárgala con el <b>cargador del fabricante</b>, en un lugar <b>seco y ventilado</b>, lejos del calor y de materiales que ardan."),
            ("Don’t leave it in strong <b>heat or frost</b>, and don’t use it if it is <b>damaged</b>, swollen or has been in water: have it checked.", "No la dejes con mucho <b>calor o heladas</b>, y no la uses si está <b>dañada</b>, hinchada o se ha mojado: hazla revisar."),
            ("The <b>range</b> falls with cold, speed, weight and hills: plan your trips with margin.", "La <b>autonomía</b> baja con el frío, la velocidad, el peso y las cuestas: planifica los trayectos con margen."),
        ]),
    ))

    B.append(H3("3.6 The transmission", "3.6 La transmisión"))
    B.append(TABLE(
        [T("Moped", "Ciclomotor"), T("How it works — and its care", "Cómo funciona y su cuidado")],
        pairs([
            (("<b>Scooter</b>", "<b>Scooter</b>"), ("An <b>automatic transmission</b> (<i>variador</i>): a <b>belt</b> between two pulleys changes the ratio by itself, and a <b>centrifugal clutch</b> engages as the revs rise. "
                                                   "Have the belt and rollers changed when the maker says: a worn belt slips or breaks.",
                                                   "Una <b>transmisión automática</b> (<b>variador</b>): una <b>correa</b> entre dos poleas cambia sola la relación y un <b>embrague centrífugo</b> conecta al subir las vueltas. "
                                                   "Haz cambiar la correa y los rodillos cuando diga el fabricante: una correa gastada patina o se rompe.")),
            (("<b>Geared moped</b>", "<b>Con marchas</b>"), ("A <b>clutch</b>, a <b>gearbox</b> and a <b>chain</b> to the rear wheel. Keep the chain <b>greased and tensioned</b> as the manual says — and always after riding in the <b>rain</b>. "
                                                           "Too slack, it can jump off; too tight, it wears the chain, sprockets and bearings.",
                                                           "Un <b>embrague</b>, una <b>caja de cambios</b> y una <b>cadena</b> hasta la rueda trasera. Mantén la cadena <b>engrasada y tensada</b> según el manual, y siempre después de circular con <b>lluvia</b>. "
                                                           "Muy floja se puede salir; muy tensa desgasta la cadena, los piñones y los rodamientos.")),
        ]),
        widths=["20%", "80%"],
    ))

    # ---------------------------------------------------------------- 4. safety of the moped
    B.append(H2("4", "Active and passive safety", "Seguridad activa y pasiva"))
    B.append(P(
        "<b>Active safety</b> helps <b>avoid the accident</b>: tyres, brakes, suspension, steering and lights. <b>Passive safety</b> <b>reduces the harm</b> when it happens. "
        "None of it works if it is badly <b>maintained</b> — poor maintenance can itself cause the accident.",
        "La <b>seguridad activa</b> ayuda a <b>evitar el accidente</b>: neumáticos, frenos, suspensión, dirección y alumbrado. La <b>seguridad pasiva</b> <b>reduce sus consecuencias</b> cuando se produce. "
        "Nada de ello sirve si está mal <b>mantenido</b>: un mantenimiento deficiente puede causar el accidente."))
    B.append(H3("4.1 Active safety", "4.1 Seguridad activa"))
    B.append(TABLE(
        [T("Element", "Elemento"), T("What to know and check", "Qué saber y comprobar")],
        pairs([
            (("<b>Tyres</b>", "<b>Neumáticos</b>"), ("The only contact with the road. Pressure as the <b>maker</b> says, checked with the tyres <b>cold</b>. The size the maker gives. "
                                                    "Change them when the tread reaches the <b>wear indicators</b>; never ride on a tyre with <b>bulges, cracks, cuts or cords showing</b> (RGV annex VII).",
                                                    "El único contacto con la calzada. Presión la que indica el <b>fabricante</b>, comprobada con los neumáticos <b>fríos</b>. La medida que indica el fabricante. "
                                                    "Cámbialos cuando la banda llegue a los <b>indicadores de desgaste</b>; nunca circules con <b>bultos, grietas, cortes o cables a la vista</b> (anexo VII del RGV).")),
            (("<b>Brakes</b>", "<b>Frenos</b>"), ("One on each wheel: usually a <b>disc</b> in front and a disc or <b>drum</b> behind; often <b>linked</b> (CBS), some with <b>ABS</b>. "
                                                 "Check the <b>pads</b> and the <b>brake fluid</b> (between MIN and MAX): a falling level means worn pads or a leak.",
                                                 "Uno en cada rueda: normalmente <b>disco</b> delante y disco o <b>tambor</b> detrás; a menudo <b>combinados</b> (CBS), algunos con <b>ABS</b>. "
                                                 "Revisa las <b>pastillas</b> y el <b>líquido de frenos</b> (entre MIN y MAX): si el nivel baja, pastillas gastadas o una fuga.")),
            (("<b>Suspension and steering</b>", "<b>Suspensión y dirección</b>"), ("Keep the wheels on the ground and the moped stable. Look for oil leaks on the fork and for play or stiffness in the steering.",
                                                                                  "Mantienen las ruedas en el suelo y el ciclomotor estable. Busca fugas de aceite en la horquilla y holguras o durezas en la dirección.")),
            (("<b>Lights</b>", "<b>Alumbrado</b>"), ("To see and be seen: every light working, clean, and the headlight <b>aimed</b> right (it dazzles if aimed too high, above all with a passenger).",
                                                    "Para ver y ser visto: todas las luces funcionando, limpias y el faro bien <b>reglado</b> (deslumbra si apunta alto, sobre todo con pasajero).")),
        ]),
        widths=["22%", "78%"],
    ))
    B.append(H3("4.2 Passive safety", "4.2 Seguridad pasiva"))
    B.append(P(
        "A moped has almost no passive safety of its own — <b>your gear is your bodywork</b>: the <b>helmet</b> above all, plus gloves, closed shoes and riding clothes (Topics 6 and 12). "
        "A <b>light quadricycle</b> with a closed body protects more: its <b>structure</b> and <b>seat belts</b>, which must be fastened.",
        "Un ciclomotor apenas tiene seguridad pasiva propia: <b>tu equipo es tu carrocería</b>; sobre todo el <b>casco</b>, además de guantes, calzado cerrado y ropa de moto (Temas 6 y 12). "
        "Un <b>cuatriciclo ligero</b> con carrocería cerrada protege más: su <b>estructura</b> y los <b>cinturones</b>, que hay que abrocharse."))

    # ---------------------------------------------------------------- 5. checks and maintenance
    B.append(H2("5", "Checks and maintenance", "Comprobaciones y mantenimiento"))
    B.append(H3("5.1 Before you ride", "5.1 Antes de circular"))
    B.append(TABLE(
        [T("Look at", "Revisa"), T("What", "Qué")],
        pairs([
            (("<b>Tyres</b>", "<b>Neumáticos</b>"), ("Pressure (cold), cuts, bulges, wear.", "Presión (en frío), cortes, bultos, desgaste.")),
            (("<b>Brakes</b>", "<b>Frenos</b>"), ("The levers feel firm and both brakes hold; no leaks.", "Las manetas tienen tacto firme y los dos frenos retienen; sin fugas.")),
            (("<b>Lights and horn</b>", "<b>Luces y claxon</b>"), ("Headlight, tail and brake light, indicators, number-plate light, horn.", "Faro, piloto y luz de freno, intermitentes, luz de matrícula y claxon.")),
            (("<b>Mirrors</b>", "<b>Espejos</b>"), ("Clean, tight and adjusted.", "Limpios, firmes y regulados.")),
            (("<b>Fuel, oil or charge</b>", "<b>Combustible, aceite o carga</b>"), ("Enough fuel or battery; the two-stroke oil tank topped up; no oil leaks under the moped.", "Combustible o batería suficientes; el depósito de aceite de dos tiempos lleno; sin manchas de aceite debajo.")),
            (("<b>Steering, chain, anti-theft</b>", "<b>Dirección, cadena, antirrobo</b>"), ("The steering turns freely; the chain greased and tensioned; the <b>disc lock removed</b>.", "La dirección gira libre; la cadena engrasada y tensada; el <b>antirrobo de disco quitado</b>.")),
        ]),
        widths=["30%", "70%"],
    ))
    B.append(H3("5.2 Regular maintenance", "5.2 Mantenimiento periódico"))
    B.append(P(
        "Follow the <b>maintenance schedule</b> in the owner’s manual (by kilometres or time): oil and filters, spark plug, belt or chain, brake pads and fluid, tyres. "
        "Keep the receipts. The moped must also pass the <b>ITV</b> when due (Topic 9). After a fall, have it checked before riding on.",
        "Sigue el <b>plan de mantenimiento</b> del manual (por kilómetros o por tiempo): aceite y filtros, bujía, correa o cadena, pastillas y líquido de frenos, neumáticos. "
        "Guarda las facturas. Además, el ciclomotor debe pasar la <b>ITV</b> cuando corresponda (Tema 9). Tras una caída, hazlo revisar antes de seguir."))
    B.append(H3("5.3 Breakdowns", "5.3 Averías"))
    B.append(FIG(exhaust_smoke, "Black smoke: too much fuel or too little air. Bluish white: the engine burns oil. White on a cold start: water vapour.",
                 "Humo negro: exceso de combustible o falta de aire. Blanco azulado: el motor quema aceite. Blanco al arrancar en frío: vapor de agua."))
    B.append(TABLE(
        [T("Symptom", "Síntoma"), T("Likely causes", "Causas probables")],
        pairs([
            (("Won’t start", "No arranca"), ("Flat battery or loose terminals; worn spark plug; no fuel; brake lever not pulled or side stand down (on many scooters).", "Batería descargada o bornes flojos; bujía gastada; sin combustible; maneta de freno sin apretar o pata de cabra bajada (en muchos scooters).")),
            (("Black smoke", "Humo negro"), ("Too much fuel or too little air: a dirty air filter, a badly tuned carburettor.", "Exceso de combustible o falta de aire: filtro de aire sucio, carburador mal reglado.")),
            (("Bluish-white smoke, warm engine", "Humo blanco azulado, motor caliente"), ("The engine burns too much oil (in a two-stroke, too much oil in the mixture).", "El motor quema demasiado aceite (en un dos tiempos, demasiado aceite en la mezcla).")),
            (("Overheating", "Se calienta en exceso"), ("Dirty fins or fan; low coolant; lack of oil; wrong spark plug.", "Aletas o ventilador sucios; poco refrigerante; falta de aceite; bujía inadecuada.")),
            (("Unstable handling", "Inestable"), ("Low or uneven tyre pressure, worn tyres, a bent rim, worn steering bearings or shock absorbers.", "Presión baja o desigual, neumáticos gastados, una llanta torcida, dirección o amortiguadores en mal estado.")),
            (("The engine revs but the scooter barely moves", "El motor sube de vueltas pero el scooter apenas avanza"), ("The transmission belt or the clutch slips: have them checked.", "Patina la correa de transmisión o el embrague: hazlos revisar.")),
        ]),
        widths=["32%", "68%"],
    ))

    # ---------------------------------------------------------------- 6. accessories and equipment
    B.append(H2("6", "Accessories, spares and equipment", "Accesorios, repuestos y equipamiento"))
    B.append(TABLE(
        [T("Rule", "Norma")],
        rows([
            ("Any <b>accessory</b> you fit — top case, screen, exhaust, mirrors, lights — must be <b>approved</b> (<i>homologado</i>). A major change needs the <b>ITV</b> before you ride again (Topic 9).",
             "Cualquier <b>accesorio</b> que montes (baúl, cúpula, escape, espejos, luces) debe estar <b>homologado</b>. Una reforma importante necesita pasar la <b>ITV</b> antes de volver a circular (Tema 9)."),
            ("Changing the moped so it goes <b>faster than 45 km/h</b> (“tuning”, <i>trucar</i>) is an illegal modification: it no longer matches its certificate.", "Modificar el ciclomotor para que supere los <b>45 km/h</b> (<b>trucarlo</b>) es una reforma ilegal: deja de coincidir con su certificado."),
            ("<b>No spare parts or equipment are compulsory</b> on a moped or a light quadricycle: the RGV’s list (annex XII) covers cars, vans and lorries (V-16, vest, spare wheel) and, since 1 October 2026, motorcycles (a vest).",
             "En un ciclomotor o un cuatriciclo ligero <b>no es obligatorio llevar repuestos ni equipamiento</b>: la lista del RGV (anexo XII) es para turismos, furgonetas y camiones (V-16, chaleco, rueda de repuesto) y, desde el 1 de octubre de 2026, motocicletas (un chaleco)."),
            ("Recommended: a <b>vest</b> (compulsory to wear if you ride for work), a few <b>tools</b>, <b>fuses</b> and <b>bulbs</b>, a <b>puncture kit</b> and a <b>first-aid kit</b>.",
             "Recomendable: un <b>chaleco</b> (obligatorio llevarlo puesto si circulas por trabajo), unas <b>herramientas</b>, <b>fusibles</b> y <b>lámparas</b>, un <b>kit antipinchazos</b> y un <b>botiquín</b>."),
        ]),
    ))
    B.append(BOX("key", "Against theft", "Contra el robo", [
        ("Lock the <b>steering</b> with the key, use a <b>disc lock</b> or a <b>chain</b> to something fixed, and park in lit, busy places.", "Bloquea la <b>dirección</b> con la llave, usa un <b>antirrobo de disco</b> o una <b>cadena</b> a algo fijo y aparca en sitios iluminados y concurridos."),
        ("A disc lock left on and forgotten throws you off when you set off: use the <b>reminder cable</b> to the handlebar.", "Un antirrobo de disco olvidado te tira al arrancar: usa el <b>cable recordatorio</b> hasta el manillar."),
    ]))

    # ---------------------------------------------------------------- 7. traps
    B.append(H2("7", "Classic exam traps", "Trampas clásicas del examen"))
    B.append(BOX("trap", "Read twice", "Lee dos veces", [
        ("Two-stroke: four phases in <b>two</b> piston movements, oil <b>with the petrol</b> (2T). Four-stroke: <b>four</b> movements, oil in the <b>crankcase</b>.", "Dos tiempos: cuatro fases en <b>dos</b> movimientos, aceite <b>con la gasolina</b> (2T). Cuatro tiempos: <b>cuatro</b> movimientos, aceite en el <b>cárter</b>."),
        ("Oil level: engine <b>stopped and cold</b>, moped <b>upright and level</b>, between MIN and MAX. Oil change: engine <b>warm</b>. Used oil: never down the drain.", "Nivel de aceite: motor <b>parado y frío</b>, ciclomotor <b>derecho y en llano</b>, entre MIN y MAX. Cambio: motor <b>caliente</b>. Aceite usado: nunca al desagüe."),
        ("Tyre pressure: with the tyres <b>cold</b>. A bulge or crack: <b>don’t ride</b>.", "Presión de los neumáticos: <b>en frío</b>. Un bulto o una grieta: <b>no circules</b>."),
        ("Smoke: <b>black</b> = fuel (dirty air filter), <b>bluish white</b> = oil, white on a cold start = water vapour.", "Humo: <b>negro</b> = combustible (filtro sucio), <b>blanco azulado</b> = aceite, blanco al arrancar en frío = vapor de agua."),
        ("Air cooling: <b>clean fins</b>. Liquid cooling: check the level <b>cold</b>; <b>never open it hot</b>.", "Refrigeración por aire: <b>aletas limpias</b>. Por líquido: nivel <b>en frío</b>; <b>nunca abrir en caliente</b>."),
        ("Chain: grease and tension it <b>after rain</b>. Scooter: a <b>belt</b> and a centrifugal clutch, no gears.", "Cadena: engrasar y tensar <b>tras la lluvia</b>. Scooter: <b>correa</b> y embrague centrífugo, sin marchas."),
        ("Battery: distilled water only. Battery lamp on while riding: the <b>charging</b> fails.", "Batería: solo agua destilada. Testigo de batería en marcha: falla la <b>carga</b>."),
        ("Two-wheeled moped: the <b>left</b> mirror is compulsory.", "Ciclomotor de dos ruedas: es obligatorio el espejo <b>izquierdo</b>."),
        ("Accessories: always <b>approved</b>. Spares on a moped: <b>none compulsory</b>. Tuned beyond 45 km/h: <b>illegal</b>.", "Accesorios: siempre <b>homologados</b>. Repuestos en ciclomotor: <b>ninguno obligatorio</b>. Trucado por encima de 45 km/h: <b>ilegal</b>."),
    ]))

    # ---------------------------------------------------------------- 8. numbers
    B.append(H2("8", "Key numbers on one page", "Números clave en una página"))
    B.append(TABLE(
        [T("Item", "Concepto"), T("Number", "Cifra")],
        [
            [T("Piston movements per cycle: two-stroke / four-stroke", "Movimientos del pistón por ciclo: dos / cuatro tiempos"), T("2 / 4", "2 / 4")],
            [T("Maximum engine size of a petrol moped", "Cilindrada máxima de un ciclomotor de gasolina"), T("50 cm³", "50 cm³")],
            [T("Maximum power of an electric moped", "Potencia máxima de un ciclomotor eléctrico"), T("4 kW", "4 kW")],
            [T("Maximum design speed", "Velocidad máxima por construcción"), T("45 km/h", "45 km/h")],
            [T("Compulsory mirrors on a two-wheeled moped", "Espejos obligatorios en un ciclomotor de dos ruedas"), T("1, the left", "1, el izquierdo")],
            [T("Compulsory spare parts or equipment on a moped", "Repuestos o equipamiento obligatorios en un ciclomotor"), T("none", "ninguno")],
        ],
        widths=["66%", "34%"],
        cls="small",
    ))
    return B


# ------------------------------------------------------------------------------------------
# The PDF self-test reuses twelve questions from the page's question bank. The correct option is placed in
# turn at A, B and C so the answer key is not always the same letter.
QUIZ_IDS = ["sr1", "ct1", "ct2", "en1", "en3", "lu1", "lu2", "el2", "sa1", "sa5", "ck3", "eq2"]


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
    ("Reglamento General de Vehículos (RD 2822/1998): annex III (mirrors), annex VII (tyres), annex XII (accessories, spares and tools, as amended by RD 518/2026) — consolidated text",
     "https://www.boe.es/buscar/act.php?id=BOE-A-1999-1826"),
    ("Reglamento General de Circulación (RD 1428/2003), art. 7 (noise, open exhaust) — consolidated text", "https://www.boe.es/buscar/act.php?id=BOE-A-2003-23514"),
    ("Real Decreto 518/2026 (reform in force 1 October 2026, including RGV annex XII.3)", "https://www.boe.es/buscar/doc.php?id=BOE-A-2026-13889"),
    ("DGT, Fichas de seguimiento de la enseñanza de la conducción, Permiso AM (2023): the AM theory syllabus", "https://www.dgt.es/export/sites/web-DGT/.galleries/downloads/nuestros_servicios/para-colaboradores-y-empresas/autoescuelas/CUADERNILLO-FORMACION-DGT-AM.pdf"),
]

GLOSSARY = [
    ("bastidor · carenado", "frame · body panels"),
    ("horquilla · amortiguador", "fork · shock absorber"),
    ("maneta · puño del acelerador", "lever · throttle grip"),
    ("interruptor de paro · botón de arranque", "engine stop switch · starter button"),
    ("testigo (chivato)", "warning lamp"),
    ("motor de dos / cuatro tiempos", "two- / four-stroke engine"),
    ("admisión · compresión · explosión · escape", "intake · compression · explosion · exhaust"),
    ("cárter · varilla · mirilla", "crankcase · dipstick · sight glass"),
    ("aceite 2T · mezcla", "two-stroke oil · mixture"),
    ("gripar (el motor)", "(the engine) seizes"),
    ("filtro de aire · carburador · inyección", "air filter · carburettor · injection"),
    ("silenciador · catalizador · escape libre", "silencer · catalytic converter · open exhaust"),
    ("aletas · líquido refrigerante · vaso de expansión", "fins · coolant · expansion tank"),
    ("batería · bornes · agua destilada", "battery · terminals · distilled water"),
    ("bujía · fusible", "spark plug · fuse"),
    ("variador · correa · embrague centrífugo", "automatic transmission (CVT) · belt · centrifugal clutch"),
    ("cadena · piñón · corona", "chain · front sprocket · rear sprocket"),
    ("banda de rodadura · indicador de desgaste", "tread · wear indicator"),
    ("pastillas · disco · tambor · líquido de frenos", "pads · disc · drum · brake fluid"),
    ("homologado · reforma · trucar", "approved · modification · tune (illegally)"),
    ("antirrobo de disco", "disc lock"),
]
