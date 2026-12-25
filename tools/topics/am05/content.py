# -*- coding: utf-8 -*-
"""Category AM, Topic 5 content (manoeuvres), bilingual. Every text is a (EN, ES) pair.

Written from the seat of a moped or a light quadricycle. The rules come from the Reglamento General de Circulación
(RD 1428/2003, arts. 72–94 and 109–110) as amended by RD 518/2026, as they stand in December 2026. Most of the text is
the same as in Category A1/A2 Topic 5; the moped-specific rules are art. 76.2 (left turns out of town), art. 86 (a
vehicle with its own speed limit lets others overtake) and art. 85.4 (how others overtake you)."""

from blocks import T, H2, H3, P, E, FIG, TABLE, BOX  # noqa: F401
from .diagrams import rider_arm_signals, overtake_cyclist, turn_positions, immobilisations


def blocks():
    B = []

    # ---------------------------------------------------------------- how to use
    B.append(BOX("key", "What this topic is really about", "De qué va realmente este tema", [
        ("Every manoeuvre follows three steps: <b>observe, signal, carry out</b>. The exam checks the <b>signals</b> (indicators, arm, horn, flashes) and the special rules of each manoeuvre.",
         "Toda maniobra sigue tres pasos: <b>observar, señalizar y realizar</b>. El examen comprueba las <b>señales</b> (intermitentes, brazo, claxon, ráfagas) y las normas propias de cada maniobra."),
        ("On a moped you are <b>overtaken far more often than you overtake</b>. So learn both sides: what you must do when you overtake, and what others must do — and what you must do — when they overtake you.",
         "En ciclomotor te <b>adelantan mucho más de lo que adelantas</b>. Aprende las dos caras: qué debes hacer cuando adelantas, y qué deben hacer los demás —y tú— cuando te adelantan."),
        ("Three rules only for mopeds: out of town a <b>two-wheeled moped turns left from the right</b>, off the carriageway; with your own speed limit you must <b>let faster traffic by</b>; and since <b>1 October 2026</b> nobody may overtake you at a <b>level crossing</b>.",
         "Tres normas propias del ciclomotor: fuera de poblado el <b>ciclomotor de dos ruedas gira a la izquierda desde la derecha</b>, fuera de la calzada; con tu límite específico de velocidad debes <b>dejar pasar</b> a los más rápidos; y desde el <b>1 de octubre de 2026</b> nadie puede adelantarte en un <b>paso a nivel</b>."),
    ]))

    # ---------------------------------------------------------------- 1. what manoeuvres are
    B.append(H2("1", "What manoeuvres are", "¿Qué son las maniobras?"))
    B.append(P(
        "<b>Manoeuvres</b> are noticeable <b>changes in the vehicle’s position</b> on the carriageway compared with its normal progress. They must be <b>signalled in good time</b> "
        "and made only when they cause <b>no danger</b>. In short: <b>observe, signal and carry out</b>.",
        "Son las <b>variaciones</b> sensibles de la <b>posición del vehículo en la calzada</b> respecto a su circulación normal. Deben <b>señalizarse con antelación</b> "
        "y solo se realizan cuando no suponen <b>ningún peligro</b>. En resumen: <b>observar, señalizar y realizar</b>."))
    B.append(TABLE(
        [T("Basic manoeuvres", "Maniobras básicas")],
        [
            [T("<b>Joining traffic</b> (<i>incorporación</i>) · <b>moving sideways</b> (<i>desplazamiento lateral</i>) · <b>overtaking</b> (<i>adelantamiento</i>)",
               "<b>Incorporación</b> · <b>desplazamiento lateral</b> · <b>adelantamiento</b>")],
            [T("<b>Turning</b> (<i>cambio de dirección</i>) · <b>turning round</b> (<i>cambio de sentido</i>) · <b>stopping or parking</b> (<i>parada o estacionamiento</i>)",
               "<b>Cambio de dirección</b> · <b>cambio de sentido</b> · <b>parada o estacionamiento</b>")],
            [T("<b>Reversing</b> (<i>marcha atrás</i>) only complements other manoeuvres. Most mopeds have no reverse gear; a <b>light quadricycle</b> usually does.",
               "La <b>marcha atrás</b> solo complementa a otras maniobras. La mayoría de los ciclomotores no la tienen; el <b>cuatriciclo ligero</b>, normalmente sí.")],
        ],
    ))

    # ---------------------------------------------------------------- 2. warnings
    B.append(H2("2", "Riders’ warnings", "Advertencias de los conductores"))
    B.append(P("You must <b>announce every manoeuvre</b>, showing your intention <b>clearly and in good time</b>.",
               "Hay que <b>advertir toda maniobra</b>, indicando la intención <b>de forma clara y con suficiente antelación</b>."))
    B.append(H3("2.1 Light and arm signals", "2.1 Advertencias ópticas"))
    B.append(P(
        "As a rule, use the <b>lights</b> (indicators, brake light), kept on for <b>the whole manoeuvre</b> and switched off as soon as it ends; failing that, the <b>arm</b>. "
        "On a moped your right hand works the throttle and the front brake, so arm signals are made with the <b>left arm</b>.",
        "Como norma se usan las <b>luces</b> (intermitentes, luz de freno), encendidas <b>mientras dura la maniobra</b> y apagadas en cuanto termina; en su defecto, el <b>brazo</b>. "
        "En el ciclomotor la mano derecha lleva el acelerador y el freno delantero, así que las señales con el brazo se hacen con el <b>izquierdo</b>."))
    B.append(FIG(rider_arm_signals, "Arm signals on two wheels are made with the left arm.",
                 "En dos ruedas las señales con el brazo se hacen con el brazo izquierdo."))
    B.append(TABLE(
        [T("Manoeuvre", "Maniobra"), T("Light", "Luminosa"), T("Left arm", "Brazo izquierdo")],
        [
            [T("Move or turn <b>left</b>", "Desplazamiento o giro a la <b>izquierda</b>"), T("Left indicator", "Intermitente izquierdo"), T("<b>Horizontal</b>, palm down", "<b>Horizontal</b>, palma hacia abajo")],
            [T("Move or turn <b>right</b>", "Desplazamiento o giro a la <b>derecha</b>"), T("Right indicator", "Intermitente derecho"), T("<b>Bent upwards</b>, palm extended", "<b>Doblado hacia arriba</b>, palma extendida")],
            [T("<b>Slow down</b> a lot or stop", "<b>Frenar</b> considerablemente o detenerse"), T("Brake light, used repeatedly", "Luz de freno, de forma reiterada"), T("Moved <b>up and down</b>, short quick movements", "De <b>arriba abajo</b>, movimientos cortos y rápidos")],
            [T("<b>Reverse</b> (quadricycle)", "<b>Marcha atrás</b> (cuatriciclo)"), T("Reversing light", "Luz de marcha atrás"), T("<b>Horizontal</b>, palm <b>backwards</b>", "<b>Horizontal</b>, palma <b>hacia atrás</b>")],
            [T("<b>Let the one behind overtake</b> you", "<b>Indicar al de detrás que puede adelantarte</b>"), T("Right indicator", "Intermitente derecho"),
             T("Horizontal, moved <b>back to front</b> several times, back of the hand facing backwards", "Horizontal, moviéndolo <b>de atrás adelante</b> varias veces, con el dorso de la mano hacia atrás")],
        ],
        widths=["32%", "26%", "42%"],
        cls="small",
    ))
    B.append(BOX("key", "Details that come up in the exam", "Detalles que salen en el examen", [
        ("In a lateral move you signal <b>only the move</b>: switch the indicator off as soon as you are on your new line.",
         "En un desplazamiento lateral se avisa <b>solo el desplazamiento</b>: el intermitente se apaga en cuanto se adopta la nueva trayectoria."),
        ("To <b>stop or park</b>, add the indicator of the side you pull over to. Stopped where visibility is poor: <b>hazard lights</b> (if your vehicle has them) and position lights.",
         "Para <b>parar o estacionar</b>, además, el intermitente del lado hacia el que te apartas. Detenido con poca visibilidad: <b>luz de emergencia</b> (si la tienes) y luces de posición."),
        ("According to your course, when the lights and the arm say different things, the <b>arm signal prevails</b>.",
         "Según tu curso, si las luces y el brazo se contradicen, <b>prevalece el brazo</b>."),
    ]))

    B.append(H3("2.2 Horn and headlight flashes", "2.2 Advertencias acústicas y ráfagas"))
    B.append(P(
        "The horn is <b>exceptional</b>. You may use it <b>in and out of town</b> to <b>avoid a possible accident</b> (above all on <b>narrow, winding roads</b>) and on an <b>emergency trip</b>; "
        "and <b>only out of town</b> to <b>announce that you are going to overtake</b>. Headlight flashes may be used in the same cases, or <b>instead of the horn</b>, even in town.",
        "El claxon es <b>excepcional</b>. Se puede usar <b>dentro y fuera de poblado</b> para <b>evitar un posible accidente</b> (sobre todo en <b>vías estrechas con muchas curvas</b>) y en un <b>servicio de urgencia</b>; "
        "y <b>solo fuera de poblado</b> para <b>advertir que vas a adelantar</b>. Las ráfagas sirven para los mismos casos o <b>para sustituir al claxon</b>, incluso en poblado."))
    B.append(TABLE(
        [T("Use", "Uso"), T("In town", "En poblado"), T("Out of town", "Fuera de poblado")],
        [
            [T("Avoid a possible accident", "Evitar un posible accidente"), T("horn · flashes", "claxon · ráfagas"), T("horn · flashes", "claxon · ráfagas")],
            [T("Emergency trip (non-priority vehicle)", "Servicio de urgencia (no prioritario)"), T("horn · flashes", "claxon · ráfagas"), T("horn · flashes", "claxon · ráfagas")],
            [T("Announce that you are going to overtake", "Advertir que vas a adelantar"), T("<b>flashes only</b>", "<b>solo ráfagas</b>"), T("horn · flashes", "claxon · ráfagas")],
        ],
        widths=["50%", "25%", "25%"],
    ))
    B.append(E(
        "Never for greeting or complaining", "Nunca para saludar ni para protestar",
        "The horn must be <b>steady and not shrill</b>. Using it <b>for no reason</b> or for anything other than traffic (greeting, telling someone off, warning of police) is forbidden; "
        "the same goes for flashes, which must be <b>very short</b> so they do not dazzle.",
        "El claxon debe ser <b>uniforme y no estridente</b>. Está prohibido su uso <b>inmotivado</b> o con fines ajenos al tráfico (saludar, recriminar, avisar de agentes); "
        "lo mismo vale para las ráfagas, que deben ser <b>muy cortas</b> para no deslumbrar.",
        tip=("In town you announce an overtaking with flashes, never with the horn.", "En poblado el adelantamiento se avisa con ráfagas, nunca con el claxon.")))

    # ---------------------------------------------------------------- 3. joining traffic
    B.append(H2("3", "Joining traffic", "Incorporación a la circulación"))
    B.append(P(
        "<b>Joining traffic</b> is starting to ride from stopped or parked, or entering a road from a garage, a private road, a slip road or a service area. "
        "Moving off again after a <b>detention</b> (a red light, an agent, a queue) is <b>not</b> joining. "
        "<b>Observe</b> (look over your shoulder as well as in the mirrors), <b>signal</b> and <b>join</b> without forcing anyone to brake or swerve, <b>giving way</b> to those already on the road.",
        "La <b>incorporación</b> es empezar a circular desde parado o estacionado, o entrar en una vía desde un garaje, un camino privado, una vía de acceso o una zona de servicio. "
        "Reanudar la marcha tras una <b>detención</b> (semáforo, agente, cola) <b>no</b> es incorporación. "
        "Hay que <b>observar</b> (girando la cabeza, además de mirar por los espejos), <b>señalizar</b> e <b>incorporarse</b> sin obligar a nadie a frenar o a desviarse, <b>cediendo el paso</b> a los que ya circulan."))
    B.append(TABLE(
        [T("From…", "Desde…"), T("How", "Cómo")],
        [
            [T("A building or private road", "Un inmueble o camino privado"), T("At a speed that lets you <b>stop at once</b> for <b>vehicles and pedestrians</b> coming from <b>either side</b>.",
                                                                            "A una velocidad que permita <b>detenerse en el acto</b> ante <b>vehículos y peatones</b> que lleguen <b>por cualquier lado</b>.")],
            [T("An acceleration lane", "Un carril de aceleración"), T("At its <b>start</b>, check you can join, giving way (stop there if necessary); then speed up along it and join by its <b>end</b>.",
                                                                    "Al <b>principio</b>, comprobar que puedes incorporarte, cediendo el paso (deteniéndote allí si hace falta); después acelerar por él e incorporarte antes de su <b>final</b>.")],
        ],
        widths=["30%", "70%"],
    ))
    B.append(H3("3.1 Helping others join", "3.1 Facilitar la incorporación"))
    B.append(P(
        "Help anyone trying to join <b>as far as you can</b>, above all a <b>bus leaving a signed stop</b>. In town you <b>move sideways</b> if possible or <b>slow down</b>, "
        "<b>stopping if necessary</b>. The bus driver must still take every precaution after signalling.",
        "Hay que facilitar la incorporación de los demás <b>en la medida de lo posible</b>, sobre todo la de un <b>autobús que sale de una parada señalizada</b>. En poblado, <b>desplazándote lateralmente</b> si se puede o <b>reduciendo la velocidad</b>, "
        "<b>llegando a detenerte si fuera preciso</b>. El conductor del autobús sigue obligado a tomar precauciones tras señalizar."))

    # ---------------------------------------------------------------- 4. moving sideways
    B.append(H2("4", "Moving sideways", "Desplazamiento lateral"))
    B.append(P(
        "Any change of position that moves you <b>partly or fully into a lane you were not using</b> (a lane change). A <b>small correction within your own lane</b> is not one. "
        "<b>Observe</b>, <b>signal</b> until the move is finished, move <b>early and gradually</b>, and respect the <b>priority</b> of whoever is already in the lane you move into.",
        "Todo cambio de posición que suponga <b>invadir parcial o totalmente un carril</b> por el que no se circulaba (cambio de carril). <b>No</b> lo es la <b>corrección de trayectoria dentro del propio carril</b>. "
        "Hay que <b>observar</b>, <b>señalizar</b> hasta terminar, desplazarse con <b>antelación y de forma progresiva</b> y respetar la <b>prioridad</b> del que ya circula por el carril que se quiere ocupar."))
    B.append(BOX("key", "On a moped", "En ciclomotor", [
        ("Your mirrors leave a <b>blind spot</b> beside and behind you: a quick <b>look over your shoulder</b> before every lane change.",
         "Los espejos dejan un <b>ángulo muerto</b> al lado y detrás: un <b>vistazo por encima del hombro</b> antes de cada cambio de carril."),
        ("Every lane change is a manoeuvre: weaving from lane to lane means signalling, checking and giving way <b>each time</b>.",
         "Cada cambio de carril es una maniobra: ir zigzagueando entre carriles obliga a observar, señalizar y ceder el paso <b>cada vez</b>."),
    ]))

    # ---------------------------------------------------------------- 5. overtaking
    B.append(H2("5", "Overtaking", "Adelantamiento"))
    B.append(P("<b>Overtaking</b> is passing a vehicle ahead of you that is going <b>more slowly</b>. <b>If it is not 100 % safe, do not overtake.</b>",
               "El <b>adelantamiento</b> es sobrepasar a otro vehículo que circula delante a <b>menor velocidad</b>. <b>Si no hay seguridad al 100 %, no se adelanta.</b>"))
    B.append(H3("5.1 When you overtake", "5.1 Cuando adelantas tú"))
    B.append(TABLE(
        [T("Step", "Paso"), T("What to do", "Qué hacer")],
        [
            [T("<b>Before</b>", "<b>Antes</b>"), T("Keep a gap that lets you see there is <b>room to overtake</b> and to <b>get back</b>; check the one ahead has <b>not signalled</b> a move to the same side "
                                                   "(if so, it goes first) and that nobody behind has <b>started overtaking you</b>; signal; warn the one ahead if useful (horn out of town, flashes anywhere).",
                                                   "Mantener una separación que permita ver que hay <b>espacio para adelantar</b> y para <b>volver</b>; comprobar que el de delante <b>no ha señalizado</b> desplazarse al mismo lado "
                                                   "(si lo ha hecho, tiene preferencia) y que nadie de detrás <b>ha empezado a adelantarte</b>; señalizar; avisar al de delante si conviene (claxon fuera de poblado, ráfagas en cualquier vía).")],
            [T("<b>During</b>", "<b>Durante</b>"), T("A speed <b>clearly higher</b> than the other’s and a <b>safe side gap</b>. If it gets difficult, <b>slow down quickly and return</b> to your lane, signalling it.",
                                                     "Velocidad <b>notoriamente superior</b> a la del adelantado y <b>separación lateral</b> suficiente. Si se complica, <b>reducir rápidamente y volver</b> al carril, señalizándolo.")],
            [T("<b>After</b>", "<b>Después</b>"), T("Back to your lane <b>as soon as possible and gradually</b>, without making the overtaken vehicle brake or swerve, signalling it.",
                                                    "Volver al carril <b>cuanto antes y de forma gradual</b>, sin obligar al adelantado a frenar o desviarse, señalizándolo.")],
        ],
        widths=["16%", "84%"],
        cls="small",
    ))
    B.append(TABLE(
        [T("Overtake on the…", "Se adelanta por…"), T("When", "Cuándo")],
        [
            [T("<b>Left</b>", "<b>La izquierda</b>"), T("As a <b>general rule</b>.", "Como <b>norma general</b>.")],
            [T("<b>Right</b> (with room and maximum care)", "<b>La derecha</b> (con espacio y máxima precaución)"),
             T("A vehicle clearly signalling a <b>left turn</b> or a stop on its left · <b>trams</b> in the centre of a two-way road · <b>in town</b>, with at least <b>two marked lanes</b> in your direction.",
               "Al que indica claramente que va a <b>girar a la izquierda</b> o a parar en ese lado · a los <b>tranvías</b> que van por el centro de una vía de doble sentido · <b>en poblado</b>, con al menos <b>dos carriles delimitados</b> en tu sentido.")],
        ],
        widths=["32%", "68%"],
    ))
    B.append(H3("5.2 The side gap", "5.2 La separación lateral"))
    B.append(TABLE(
        [T("Overtaking…", "Al adelantar…"), T("Side gap", "Separación lateral")],
        [
            [T("<b>Pedestrians, animals, cyclists, VMP, other mopeds</b>, animal-drawn vehicles (in and out of town)", "<b>Peatones, animales, ciclistas, VMP, otros ciclomotores</b>, vehículos de tracción animal (dentro y fuera de poblado)"),
             T("At least <b>1.5 m</b>, moving partly or fully into the next lane; with more than one lane your way, a <b>full lane change</b>.", "Al menos <b>1,5 m</b>, ocupando parte o todo el carril contiguo; con más de un carril por sentido, <b>cambio completo de carril</b>.")],
            [T("Anything, on a <b>two-wheeled</b> moped <b>out of town</b>", "Cualquier vehículo, en ciclomotor <b>de dos ruedas</b> y <b>fuera de poblado</b>"),
             T("At least <b>1.5 m</b> from its most protruding part.", "Al menos <b>1,5 m</b> con su parte más saliente.")],
            [T("Any other vehicle", "Cualquier otro vehículo"), T("A gap that is <b>enough to do it safely</b>.", "Una separación <b>suficiente para hacerlo con seguridad</b>.")],
        ],
        widths=["50%", "50%"],
        cls="small",
    ))
    B.append(FIG(overtake_cyclist, "How anyone overtakes a cyclist — or you on your moped: at least 1.5 m to the side and, out of town, at least 20 km/h below the road’s limit.",
                 "Cómo se adelanta a un ciclista —o a ti en tu ciclomotor—: al menos 1,5 m de separación y, fuera de poblado, al menos 20 km/h por debajo del límite de la vía."))
    B.append(BOX("key", "When others overtake your moped", "Cuando adelantan a tu ciclomotor", [
        ("They must take <b>special care</b>, keep at least <b>1.5 m</b> (a full lane change where there are two lanes your way) and, <b>out of town</b>, slow to at least <b>20 km/h below the road’s limit</b> before and during the overtaking.",
         "Deben extremar la <b>precaución</b>, dejar al menos <b>1,5 m</b> (cambio completo de carril si hay dos por sentido) y, <b>fuera de poblado</b>, reducir al menos <b>20 km/h respecto al límite de la vía</b> antes y durante el adelantamiento."),
        ("Where overtaking is forbidden by signs or a continuous line, they <b>may still pass you</b> using the other half of the road if your speed lets them do it <b>without risk</b>.",
         "Donde el adelantamiento está prohibido por señales o línea continua, <b>pueden adelantarte</b> ocupando el sentido contrario si tu velocidad permite hacerlo <b>sin riesgo</b>."),
        ("They may not overtake if that endangers <b>oncoming</b> traffic — including cyclists riding on the shoulder.",
         "No pueden adelantar si ponen en peligro a los que vienen <b>de frente</b>, incluidos los ciclistas que van por el arcén."),
    ]))

    B.append(H3("5.3 When you are overtaken", "5.3 Cuando te adelantan"))
    B.append(TABLE(
        [T("Duty", "Obligación"), T("Detail", "Detalle")],
        [
            [T("<b>Position</b>", "<b>Posición</b>"), T("Keep to the <b>right edge</b> of the carriageway. If you are about to turn or stop on the left, keep as far left as possible without getting in the way of oncoming traffic.",
                                                        "<b>Ceñirse al borde derecho</b> de la calzada. Si vas a girar o parar a la izquierda, ceñirse a la izquierda todo lo posible sin estorbar a los que vienen de frente.")],
            [T("<b>Speed</b>", "<b>Velocidad</b>"), T("<b>Never speed up</b> or make it harder. <b>Slow down</b> if a danger arises once it has started; if the overtaker gives up, <b>let them back in</b>.",
                                                      "<b>Prohibido aumentar la velocidad</b> o dificultar el adelantamiento. <b>Reducir</b> si surge un peligro una vez iniciado; si el que adelanta desiste, <b>facilitarle la vuelta</b> al carril.")],
            [T("<b>Let them by</b>", "<b>Dejar pasar</b>"), T("A moped has its <b>own speed limit</b>. When the road is too narrow or busy for others to overtake you easily, <b>slow down or move onto the shoulder</b> if it is usable.",
                                                              "El ciclomotor tiene un <b>límite específico de velocidad</b>. Cuando la vía es estrecha o hay tráfico de frente y no pueden adelantarte con facilidad, <b>reduce o apártate al arcén</b> si es practicable.")],
            [T("<b>Tell them</b>", "<b>Indicarlo</b>"), T("If you cannot keep fully to the right but they can overtake safely: <b>left arm horizontal, moved back to front</b>, or the <b>right indicator</b>.",
                                                          "Si no puedes ceñirte del todo a la derecha pero pueden adelantarte con seguridad: <b>brazo horizontal moviéndolo de atrás adelante</b>, o el <b>intermitente derecho</b>.")],
        ],
        widths=["20%", "80%"],
        cls="small",
    ))

    B.append(H3("5.4 Where overtaking is forbidden", "5.4 Dónde está prohibido adelantar"))
    B.append(TABLE(
        [T("Where", "Dónde"), T("Rule", "Norma")],
        [
            [T("<b>Signs</b>", "<b>Señalización</b>"), T("A no-overtaking sign; a continuous line you would have to cross.", "Señal de adelantamiento prohibido; línea continua que habría que atravesar.")],
            [T("<b>Poor visibility</b>", "<b>Poca visibilidad</b>"), T("Bends and brows with reduced visibility, fog, heavy rain… · behind a vehicle that is overtaking and hides the road. "
                                                                        "<b>Exception:</b> the two directions are clearly separated and you stay on your side.",
                                                                        "Curvas y cambios de rasante de visibilidad reducida, niebla, lluvia intensa… · detrás de otro que adelanta y tapa la vía. "
                                                                        "<b>Excepción:</b> los dos sentidos están claramente delimitados y no invades el contrario.")],
            [T("<b>Pedestrian crossings, level crossings</b>, junctions with <b>cycle routes</b>, and near them", "<b>Pasos para peatones, pasos a nivel</b>, intersecciones con <b>vías ciclistas</b>, y sus proximidades"),
             T("<b>Always forbidden</b>, with no exceptions since 1 October 2026.", "<b>Siempre prohibido</b>, sin excepciones desde el 1 de octubre de 2026.")],
            [T("<b>Junctions</b> and near them", "<b>Intersecciones</b> y sus proximidades"),
             T("Forbidden, <b>except</b>: roundabouts · overtaking on the right one turning left · you are on the road with <b>signed priority</b> · the vehicle overtaken is a <b>two-wheeler</b>.",
               "Prohibido, <b>salvo</b>: glorietas · adelantar por la derecha al que gira a la izquierda · vas por la vía con <b>prioridad señalizada</b> · el adelantado es un <b>vehículo de dos ruedas</b>.")],
            [T("<b>Tunnels</b>", "<b>Túneles</b>"), T("Tunnels, underpasses and “Tunnel” stretches with <b>one lane</b> your way.", "Túneles, pasos inferiores y tramos con señal «Túnel» con <b>un solo carril</b> en tu sentido.")],
        ],
        widths=["30%", "70%"],
        cls="small",
    ))
    B.append(E(
        "Junction yes, level crossing no", "Intersección sí, paso a nivel no",
        "At a junction others <b>may overtake</b> your two-wheeled moped — and you may overtake another two-wheeler. Until September 2026 the same exception existed at <b>level crossings</b>; "
        "RD 518/2026 deleted it: today nobody may overtake <b>anybody</b> at a level crossing or a pedestrian crossing, or near them.",
        "En una intersección <b>pueden adelantar</b> a tu ciclomotor de dos ruedas, y tú a otro de dos ruedas. Hasta septiembre de 2026 existía la misma excepción en los <b>pasos a nivel</b>; "
        "el RD 518/2026 la suprimió: hoy no se puede adelantar a <b>nadie</b> en un paso a nivel ni en un paso para peatones, ni en sus proximidades.",
        pills_=[T("since 1-10-2026", "desde el 1-10-2026")]))
    B.append(P(
        "<b>Obstacles and stopped vehicles.</b> You may use the other half of the road, even where overtaking is forbidden, to pass an <b>obstacle</b> or a vehicle <b>immobilised</b> by a breakdown or accident, after making sure it is safe — "
        "but not one stopped <b>because of the traffic</b> (a queue, a red light): stay behind it. Passing broken-down vehicles or assistance vehicles at work: at least <b>1.5 m</b> and <b>20 km/h below</b> the limit, in and out of town.",
        "<b>Obstáculos y vehículos inmovilizados.</b> Se puede ocupar el sentido contrario, incluso donde está prohibido adelantar, para rebasar un <b>obstáculo</b> o un vehículo <b>inmovilizado</b> por avería o accidente, tras asegurarse de que no hay peligro; "
        "pero no al detenido <b>por necesidades del tráfico</b> (una cola, un semáforo): hay que quedarse detrás. Al rebasar averiados o vehículos de auxilio trabajando: al menos <b>1,5 m</b> y <b>20 km/h menos</b> que el límite, dentro y fuera de poblado."))

    # ---------------------------------------------------------------- 6. turning
    B.append(H2("6", "Turning", "Cambio de dirección"))
    B.append(P(
        "Turning left or right to <b>use another road</b>, take <b>another carriageway</b> or <b>leave</b> the road. Following a <b>bend</b> is not a manoeuvre. "
        "<b>1 Observe</b> the speed and distance of those coming (and do not turn left without enough visibility). <b>2 Signal</b> in good time. <b>3 Turn</b> from the right position, early, in the shortest space and time.",
        "Girar a izquierda o derecha para <b>utilizar otra vía</b>, tomar <b>otra calzada</b> o <b>salir</b> de la vía. Seguir una <b>curva</b> no es maniobra. "
        "<b>1.º Observar</b> la velocidad y distancia de los que se acercan (y no girar a la izquierda sin visibilidad suficiente). <b>2.º Señalizar</b> con antelación. <b>3.º Girar</b> desde la posición correcta, con antelación y en el menor espacio y tiempo."))
    B.append(FIG(turn_positions, "Before turning, position yourself on the side you are turning to, as far as the road allows.",
                 "Antes de girar, colócate en el lado hacia el que giras, todo lo que permita la vía."))
    B.append(TABLE(
        [T("Turn", "Giro"), T("Position", "Posición")],
        [
            [T("<b>Right</b>", "<b>A la derecha</b>"), T("As close as possible to the <b>right edge</b>.", "Ceñirse todo lo posible al <b>borde derecho</b>.")],
            [T("<b>Left</b>, one-way road", "<b>A la izquierda</b>, sentido único"), T("As close as possible to the <b>left edge</b>.", "Ceñirse todo lo posible al <b>borde izquierdo</b>.")],
            [T("<b>Left</b>, two-way road", "<b>A la izquierda</b>, doble sentido"),
             T("Next to the centre line (or the centre of the road) <b>without crossing it</b>; with <b>three lanes</b> separated by broken lines, the <b>centre lane</b>. In a junction, leave its <b>centre on your left</b>.",
               "Junto a la línea de separación (o el eje de la calzada) <b>sin rebasarla</b>; con <b>tres carriles</b> separados por discontinuas, el <b>carril central</b>. En la intersección, dejar su <b>centro a la izquierda</b>.")],
            [T("Leaving by a <b>deceleration lane</b>", "Salir por un <b>carril de deceleración</b>"), T("Move early to the lane next to it, <b>enter it as soon as possible</b> and slow down <b>inside it</b>.",
                                                                                              "Situarse con antelación en el carril más próximo, <b>entrar en él lo antes posible</b> y reducir <b>ya dentro</b>.")],
        ],
        widths=["30%", "70%"],
    ))
    B.append(BOX("trap", "Left turns out of town: the moped rule", "Giro a la izquierda fuera de poblado: la norma del ciclomotor", [
        ("On <b>interurban roads</b> with no special left-turn lane, <b>cycles and two-wheeled mopeds</b> pull over to the <b>right</b>, <b>off the carriageway</b> whenever possible (on the shoulder), and start the turn from there, crossing when the road is clear.",
         "En <b>vías interurbanas</b> sin carril especial para girar a la izquierda, los <b>ciclos y ciclomotores de dos ruedas</b> se sitúan a la <b>derecha</b>, <b>fuera de la calzada</b> siempre que sea posible (en el arcén), e inician el giro desde ahí, cruzando cuando la vía está libre."),
        ("The rule names only <b>two-wheeled</b> mopeds. A <b>three-wheeled moped</b> or a <b>light quadricycle</b> turns from the centre line like a car. In <b>town</b>, every moped turns from the centre too.",
         "La norma solo nombra al ciclomotor <b>de dos ruedas</b>. El <b>de tres ruedas</b> y el <b>cuatriciclo ligero</b> giran desde el eje como un turismo. En <b>poblado</b>, todos los ciclomotores giran también desde el eje."),
    ]))

    # ---------------------------------------------------------------- 7. turning round
    B.append(H2("7", "Turning round", "Cambio de sentido"))
    B.append(P(
        "Turning to ride back the way you came. Choose a <b>suitable place</b> where you block the road for the <b>shortest time</b>, signal it, and make sure you endanger and hinder nobody. "
        "If waiting on the carriageway holds up those behind, <b>pull off to the right</b> and wait there until you can turn.",
        "Invertir el sentido de la marcha. Hay que elegir un <b>lugar adecuado</b> donde se intercepte la vía el <b>menor tiempo posible</b>, señalizarlo y asegurarse de no poner en peligro ni entorpecer a nadie. "
        "Si esperar en la calzada impide seguir a los de detrás, <b>salir por la derecha</b> y esperar allí hasta poder hacerlo."))
    B.append(TABLE(
        [T("Turning round is forbidden…", "Prohibido cambiar de sentido…")],
        [
            [T("Wherever you cannot check that it is safe (poor visibility) · <b>level crossings</b> · <b>tunnels</b>, underpasses and “Tunnel” stretches.",
               "Donde no se puedan comprobar las condiciones de seguridad (poca visibilidad) · <b>pasos a nivel</b> · <b>túneles</b>, pasos inferiores y tramos con señal «Túnel».")],
            [T("Wherever <b>overtaking is forbidden</b> (signs, a <b>continuous line</b>…), unless turning round is expressly allowed.",
               "Donde esté <b>prohibido adelantar</b> (señales, <b>línea continua</b>…), salvo que el cambio de sentido esté expresamente autorizado.")],
            [T("On <b>autopistas and autovías</b>, except at the places built for it — a rule for other drivers, since mopeds may not use those roads.",
               "En <b>autopistas y autovías</b>, salvo en los lugares habilitados; norma para los demás, porque el ciclomotor no puede circular por ellas.")],
        ],
    ))

    # ---------------------------------------------------------------- 8. reversing
    B.append(H2("8", "Reversing", "Marcha atrás"))
    B.append(P(
        "Reversing is <b>forbidden</b> as a rule. It is allowed only when you <b>cannot go forward, turn or turn round</b>, or to complete another manoeuvre, always over the <b>shortest distance</b> needed. "
        "It matters mainly to <b>light quadricycles</b>: a two-wheeled moped has no reverse gear, and when you get off and <b>push it</b> you count as a <b>pedestrian</b>.",
        "La marcha atrás está <b>prohibida</b> como norma. Solo se permite cuando <b>no sea posible ir hacia delante, girar o cambiar de sentido</b>, o para completar otra maniobra, siempre con el <b>recorrido mínimo</b> indispensable. "
        "Afecta sobre todo al <b>cuatriciclo ligero</b>: el ciclomotor de dos ruedas no tiene marcha atrás y, si bajas y lo <b>empujas</b>, eres <b>peatón</b>."))
    B.append(TABLE(
        [T("Rule", "Norma"), T("Detail", "Detalle")],
        [
            [T("<b>Distance</b>", "<b>Recorrido</b>"), T("To complete <b>stopping, parking or joining</b>: <b>no more than 15 m</b>, and <b>never into a junction</b>.",
                                                         "Para completar la <b>parada, el estacionamiento o la incorporación</b>: <b>15 m como máximo</b> y <b>sin invadir un cruce</b>.")],
            [T("<b>How</b>", "<b>Cómo</b>"), T("<b>Slowly</b>, after signalling (reversing light, or arm horizontal with the palm backwards) and checking — <b>getting out</b> or asking someone to guide you if needed. Stop at once if you hear a warning or see someone close.",
                                               "<b>Lentamente</b>, tras señalizar (luz de marcha atrás o brazo horizontal con la palma hacia atrás) y comprobar, <b>incluso bajándose</b> o con las indicaciones de otra persona. Detenerse en el acto si se oyen avisos o se percibe a alguien cerca.")],
            [T("<b>Never</b>", "<b>Nunca</b>"), T("On <b>autopistas and autovías</b>. Reversing <b>against the direction</b> of traffic counts as riding the wrong way: a <b>very serious</b> offence.",
                                                  "En <b>autopistas y autovías</b>. Recorrer marcha atrás un tramo <b>en sentido contrario</b> al estipulado es circular en sentido contrario: infracción <b>muy grave</b>.")],
        ],
        widths=["18%", "82%"],
        cls="small",
    ))

    # ---------------------------------------------------------------- 9. immobilisations
    B.append(H2("9", "Stopping and parking", "Parada y estacionamiento"))
    B.append(FIG(immobilisations, "Three ways of standing still. Only the stop and the parking are manoeuvres.",
                 "Tres formas de estar inmovilizado. Solo la parada y el estacionamiento son maniobras."))
    B.append(TABLE(
        [T("Type", "Tipo"), T("What it is", "Qué es")],
        [
            [T("<b>Detention</b> (<i>detención</i>)", "<b>Detención</b>"), T("<b>Not voluntary</b>, not a manoeuvre: imposed by an <b>emergency</b>, the <b>traffic</b> or a <b>rule</b> (agents, signs, lights).",
                                                                            "<b>No voluntaria</b> ni maniobra: impuesta por una <b>emergencia</b>, la <b>circulación</b> o una <b>norma</b> (agentes, señales, semáforos).")],
            [T("<b>Stop</b> (<i>parada</i>)", "<b>Parada</b>"), T("<b>Voluntary</b>, <b>under two minutes</b>, without the rider <b>leaving</b> the vehicle.", "<b>Voluntaria</b>, <b>menos de dos minutos</b>, sin que el conductor <b>abandone</b> el vehículo.")],
            [T("<b>Parking</b> (<i>estacionamiento</i>)", "<b>Estacionamiento</b>"), T("Any <b>voluntary</b> immobilisation that is neither a detention nor a stop.", "Inmovilización <b>voluntaria</b> que no es detención ni parada.")],
        ],
        widths=["26%", "74%"],
    ))
    B.append(H3("9.1 Where and how", "9.1 Dónde y cómo"))
    B.append(TABLE(
        [T("Where", "Dónde"), T("Rule", "Norma")],
        [
            [T("<b>Out of town</b>", "<b>Fuera de poblado</b>"), T("<b>Always off the carriageway</b>, on the <b>right</b>, leaving the usable part of the <b>shoulder free</b>.", "<b>Siempre fuera de la calzada</b>, en el lado <b>derecho</b>, dejando libre la parte transitable del <b>arcén</b>.")],
            [T("<b>In town</b>", "<b>En poblado</b>"), T("On the carriageway or shoulder, as close as possible to the <b>right edge</b>; on <b>one-way</b> streets, also on the left. Plus the town’s <b>bylaws</b>.",
                                                        "En la calzada o el arcén, lo más cerca posible del <b>borde derecho</b>; en vías de <b>sentido único</b>, también a la izquierda. Más las <b>ordenanzas</b> municipales.")],
            [T("<b>Placement</b>", "<b>Colocación</b>"), T("<b>Parallel</b> to the edge as a rule; another placement where the road or circumstances advise it. Use the space well: <b>never take up two spaces</b>.",
                                                           "<b>En paralelo</b> al borde como norma; otra colocación si la vía o las circunstancias lo aconsejan. Aprovechar el espacio: <b>no ocupar dos plazas</b>.")],
            [T("<b>Leaving it</b>", "<b>Al dejarlo</b>"), T("<b>Engine off</b>, <b>key out</b> and, if you walk away, <b>steering lock</b> or another anti-theft precaution; the parking brake on a quadricycle. It must not be able to move.",
                                                            "<b>Motor parado</b>, <b>sin la llave</b> y, si te alejas, <b>bloqueo de dirección</b> u otra medida contra el uso sin permiso; freno de estacionamiento en el cuatriciclo. No debe poder moverse.")],
        ],
        widths=["22%", "78%"],
        cls="small",
    ))
    B.append(E(
        "Mopeds on pavements: only if the town allows it", "Ciclomotores en las aceras: solo si lo permite el ayuntamiento",
        "Parking on <b>pavements</b>, promenades and pedestrian areas is forbidden. A town may, by <b>bylaw</b>, let <b>two-wheelers</b> stop and park there as long as pedestrians — above all people with reduced mobility — are "
        "<b>not hindered</b>. Riding along the pavement to get there is still forbidden: walk the moped, engine off.",
        "Está prohibido estacionar en <b>aceras</b>, paseos y zonas peatonales. Un ayuntamiento puede, por <b>ordenanza</b>, permitir que los <b>vehículos de dos ruedas</b> paren y estacionen en ellas siempre que "
        "<b>no se perjudique</b> a los peatones, sobre todo a las personas con movilidad reducida. Circular por la acera para llegar sigue prohibido: llévalo a pie, con el motor parado.",
        pills_=[T("municipal bylaw", "ordenanza municipal"), T("pedestrians first", "el peatón primero")]))

    B.append(H3("9.2 Where you may not stop or park", "9.2 Prohibiciones"))
    B.append(TABLE(
        [T("No stopping (and so no parking)", "Prohibido parar (y por tanto estacionar)"), T("No parking (a stop is allowed)", "Prohibido estacionar (la parada sí)")],
        [
            [T("Bends and brows with poor visibility and near them · <b>tunnels</b> and underpasses · <b>level crossings</b>, <b>pedestrian</b> and <b>cycle crossings</b> · reserved lanes (<b>bus</b>, <b>bike</b>) and public-transport stops · "
               "<b>junctions</b> if you hinder turning (out of town, if you create danger) · on or next to <b>tram rails</b> · where you <b>hide signs</b> · <b>autopistas and autovías</b> · spaces for <b>disabled</b> people · a <b>continuous yellow line</b>",
               "Curvas y cambios de rasante de poca visibilidad y sus proximidades · <b>túneles</b> y pasos inferiores · <b>pasos a nivel</b>, <b>para peatones</b> y <b>para ciclistas</b> · carriles reservados (<b>bus</b>, <b>bici</b>) y paradas del transporte público · "
               "<b>intersecciones</b> si dificultas el giro (en interurbanas, si generas peligro) · sobre o junto a <b>raíles del tranvía</b> · donde <b>tapes señales</b> · <b>autopistas y autovías</b> · zonas para <b>minusválidos</b> · <b>línea amarilla continua</b>"),
             T("Time-limited zones without a ticket or over the time · <b>loading and unloading</b> zones · <b>pavements</b> and pedestrian areas · in front of a signed <b>dropped kerb</b> (<i>vado</i>) · <b>double parking</b> · "
               "a <b>broken yellow line</b> or a yellow <b>zig-zag</b>",
               "Zonas de estacionamiento limitado sin ticket o pasado el tiempo · zonas de <b>carga y descarga</b> · <b>aceras</b> y zonas peatonales · delante de un <b>vado</b> señalizado · <b>doble fila</b> · "
               "<b>línea amarilla discontinua</b> o <b>zig-zag</b> amarillo")],
        ],
        widths=["56%", "44%"],
        cls="small",
    ))
    B.append(BOX("key", "When it becomes a serious offence", "Cuándo es infracción grave", [
        ("Leaving <b>less than 3 m</b> to the opposite edge or a continuous line · blocking a parked vehicle, a <b>vado</b>, a building entrance or a <b>dropped kerb</b> for disabled people · on <b>medians and islands</b> · blocking a turn.",
         "Dejar <b>menos de 3 m</b> hasta el borde opuesto o una línea continua · impedir salir a un vehículo, obstaculizar un <b>vado</b>, la entrada de un inmueble o un <b>paso rebajado</b> · en <b>medianas e isletas</b> · impedir un giro."),
        ("Parking in a loading zone <b>during its hours</b> · <b>double parking with nobody in it</b> · at a <b>bus stop</b> · in spaces for <b>emergency services</b> · in the <b>middle of the carriageway</b>.",
         "Estacionar en carga y descarga <b>en horas de uso</b> · en <b>doble fila sin conductor</b> · en una <b>parada de bus</b> · en espacios para <b>servicios de urgencia</b> · en <b>medio de la calzada</b>."),
    ]))
    B.append(BOX("key", "If your moped breaks down out of town", "Si tu ciclomotor se avería fuera de poblado", [
        ("Get it <b>off the carriageway</b> — onto the shoulder or, better, beyond it — and yourself to a <b>safe place</b> away from the traffic. Push it rather than leave it in a lane.",
         "Sácalo <b>de la calzada</b> —al arcén o, mejor, fuera de él— y ponte tú en un <b>lugar seguro</b>, lejos del tráfico. Empújalo antes que dejarlo en un carril."),
        ("The high-visibility <b>vest</b> is compulsory equipment for <b>motorcycles</b>, not for mopeds; carrying one and wearing it on the shoulder is still wise. Riders who <b>work</b> on a moped (deliveries) must wear one on every road.",
         "El <b>chaleco</b> de alta visibilidad es dotación obligatoria de las <b>motocicletas</b>, no de los ciclomotores; llevarlo y ponértelo en el arcén sigue siendo prudente. Quien <b>trabaja</b> en ciclomotor (reparto) debe llevarlo en todas las vías."),
        ("Stopped in a <b>tunnel</b> for <b>more than two minutes</b>: engine off, <b>position lights on</b>.",
         "Detenido en un <b>túnel</b> <b>más de dos minutos</b>: motor parado y <b>luces de posición encendidas</b>."),
    ]))

    # ---------------------------------------------------------------- 10. traps
    B.append(H2("10", "Classic exam traps", "Trampas clásicas del examen"))
    B.append(BOX("trap", "Read twice", "Lee dos veces", [
        ("Moving off after a red light or an agent’s order is <b>not</b> joining traffic.", "Reanudar la marcha tras un semáforo o un agente <b>no</b> es incorporación."),
        ("Arm for <b>right</b>: <b>left arm bent upwards</b>. To let someone overtake: arm moved <b>back to front</b> or right indicator.", "Brazo para la <b>derecha</b>: <b>izquierdo doblado hacia arriba</b>. Para dejarse adelantar: brazo <b>de atrás adelante</b> o intermitente derecho."),
        ("Horn to announce overtaking: <b>only out of town</b>. In town, flashes.", "Claxon para avisar del adelantamiento: <b>solo fuera de poblado</b>. En poblado, ráfagas."),
        ("Overtaking anything out of town on a two-wheeled moped: <b>≥ 1.5 m</b>.", "Adelantar fuera de poblado en ciclomotor de dos ruedas: <b>≥ 1,5 m</b> con cualquier vehículo."),
        ("Others overtaking you out of town: ≥ 1.5 m <b>and 20 km/h below the road’s limit</b>; they may cross a continuous line if your speed lets them do it safely.", "Quien te adelanta fuera de poblado: ≥ 1,5 m <b>y 20 km/h menos que el límite</b>; puede pisar la continua si tu velocidad lo permite sin riesgo."),
        ("At a junction you may be overtaken (two-wheeler); at a <b>level crossing</b> or <b>pedestrian crossing</b>, never.", "En una intersección te pueden adelantar (dos ruedas); en un <b>paso a nivel</b> o <b>paso de peatones</b>, nunca."),
        ("Being overtaken: <b>never speed up</b>; on a narrow road, slow down or pull onto the shoulder.", "Cuando te adelantan: <b>nunca acelerar</b>; en vía estrecha, reducir o apartarse al arcén."),
        ("Left turn out of town on a two-wheeled moped: from the <b>right</b>, off the carriageway. On a light quadricycle: from the centre.", "Giro a la izquierda fuera de poblado en ciclomotor de dos ruedas: desde la <b>derecha</b>, fuera de la calzada. En cuatriciclo ligero: desde el eje."),
        ("Reversing to park: <b>≤ 15 m</b>, never into a junction.", "Marcha atrás para estacionar: <b>≤ 15 m</b>, sin invadir un cruce."),
        ("A stop is <b>under 2 minutes</b> without leaving the vehicle. Broken yellow line: no parking. Continuous: no stopping.", "La parada dura <b>menos de 2 minutos</b> sin abandonar el vehículo. Amarilla discontinua: prohibido estacionar. Continua: prohibido parar."),
        ("Out of town you park <b>off the carriageway</b>, leaving the shoulder free.", "Fuera de poblado se estaciona <b>fuera de la calzada</b>, dejando libre el arcén."),
    ]))

    # ---------------------------------------------------------------- 11. numbers
    B.append(H2("11", "Key numbers on one page", "Números clave en una página"))
    B.append(TABLE(
        [T("Item", "Concepto"), T("Number", "Cifra")],
        [
            [T("Side gap overtaking cyclists, pedestrians, mopeds… (anyone overtaking them)", "Separación al adelantar a ciclistas, peatones, ciclomotores… (quien los adelante)"), T("≥ 1.5 m", "≥ 1,5 m")],
            [T("Side gap of a two-wheeler overtaking anything out of town", "Separación de un vehículo de dos ruedas que adelanta fuera de poblado"), T("≥ 1.5 m", "≥ 1,5 m")],
            [T("Speed of those overtaking you out of town", "Velocidad de quien te adelanta fuera de poblado"), T("≥ 20 km/h below the road’s limit", "≥ 20 km/h por debajo del límite de la vía")],
            [T("Reversing to complete a stop, parking or joining", "Marcha atrás para completar parada, estacionamiento o incorporación"), T("≤ 15 m", "≤ 15 m")],
            [T("Stop (parada)", "Parada"), T("&lt; 2 minutes", "&lt; 2 minutos")],
            [T("Detention in a tunnel: engine off", "Detención en túnel: motor parado"), T("&gt; 2 minutes", "&gt; 2 minutos")],
            [T("Serious offence: gap to the opposite edge or continuous line", "Infracción grave: distancia al borde opuesto o línea continua"), T("&lt; 3 m", "&lt; 3 m")],
        ],
        widths=["64%", "36%"],
        cls="small",
    ))
    return B


# ------------------------------------------------------------------------------------------
QUIZ_IDS = ["wn1", "wn5", "hn2", "jn2", "ov2", "ov6", "ob2", "ob5", "nf2", "tr1", "rv2", "pk11"]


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
    ("Reglamento General de Circulación (RD 1428/2003), arts. 72–94 and 109–110 — consolidated text", "https://www.boe.es/buscar/act.php?id=BOE-A-2003-23514"),
    ("Real Decreto 518/2026 (BOE 26-06-2026): overtaking (arts. 85, 87, 88), parking and bylaws, rider equipment, in force 1 October 2026",
     "https://www.boe.es/boe/dias/2026/06/26/pdfs/BOE-A-2026-13889.pdf"),
    ("Ley sobre Tráfico (RDL 6/2015), arts. 26–40: manoeuvres", "https://www.boe.es/buscar/act.php?id=BOE-A-2015-11722"),
    ("DGT, Fichas de seguimiento de la enseñanza de la conducción, Permiso AM (2023): the AM theory syllabus", "https://www.dgt.es/export/sites/web-DGT/.galleries/downloads/nuestros_servicios/para-colaboradores-y-empresas/autoescuelas/CUADERNILLO-FORMACION-DGT-AM.pdf"),
]

GLOSSARY = [
    ("maniobra", "manoeuvre"),
    ("incorporación a la circulación", "joining traffic"),
    ("desplazamiento lateral · cambio de carril", "moving sideways · lane change"),
    ("adelantamiento · adelantar", "overtaking · to overtake"),
    ("vehículo adelantado", "the vehicle being overtaken"),
    ("separación lateral", "side gap"),
    ("cambio de dirección · giro", "turning · turn"),
    ("cambio de sentido", "turning round (U-turn)"),
    ("marcha atrás", "reversing"),
    ("detención · parada · estacionamiento", "detention · stop · parking"),
    ("intermitente · luz de freno", "indicator · brake light"),
    ("señal con el brazo", "arm signal"),
    ("claxon · señal acústica", "horn · audible warning"),
    ("ráfagas · destellos", "headlight flashes"),
    ("carril de aceleración / deceleración", "acceleration / deceleration lane"),
    ("arcén", "shoulder"),
    ("paso a nivel", "level crossing"),
    ("línea continua · línea discontinua", "continuous line · broken line"),
    ("vado", "dropped kerb (vehicle entrance)"),
    ("doble fila", "double parking"),
    ("carga y descarga", "loading and unloading"),
    ("ordenanza municipal", "town bylaw"),
    ("bloqueo de dirección", "steering lock"),
    ("chaleco de alta visibilidad", "high-visibility vest"),
]
