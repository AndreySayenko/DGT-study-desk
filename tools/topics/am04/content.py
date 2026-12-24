# -*- coding: utf-8 -*-
"""Category AM, Topic 4 content (priority), bilingual. Every text is a (EN, ES) pair.

Written from the seat of a moped or a light quadricycle. The rules come from the Ley sobre Tráfico (RDL 6/2015, art. 25)
and the Reglamento General de Circulación (RD 1428/2003, arts. 56–69) as amended by RD 465/2025 (police order to stop)
and RD 518/2026 (cyclists, single-platform zones, vulnerable road users), as they stand in December 2026. The rules
are the same as in Category A1/A2 Topic 4; six figures are shared with Category B and one with A1/A2.
"""

from blocks import T, H2, H3, P, E, FIG, TABLE, BOX  # noqa: F401
from .diagrams import (priority_signs, right_rule, blocking_box, vulnerable_turn, narrowing, narrow_order_am,
                       emergency_signals, police_stop)


def rows(pairs):
    return [[T(a, b)] for a, b in pairs]


def blocks():
    B = []

    # ---------------------------------------------------------------- how to use
    B.append(BOX("key", "What this topic is really about", "De qué va realmente este tema", [
        ("Who goes first. At a junction the answer comes from the <b>signs</b> if there are any; if not, from the <b>right-hand rule</b> and its <b>exceptions</b> "
         "(paved road, rails, roundabouts, autopistas and autovías).",
         "Quién pasa primero. En una intersección la respuesta la dan las <b>señales</b> si las hay; si no, la <b>regla de la derecha</b> y sus <b>excepciones</b> "
         "(vía pavimentada, raíles, glorietas, autopistas y autovías)."),
        ("Then <b>pedestrians, cyclists and animals</b>, <b>narrow stretches</b> — where a two-wheeled moped comes <b>last</b> — and <b>emergency vehicles</b>, "
         "including the <b>police order to stop</b>.",
         "Después, <b>peatones, ciclistas y animales</b>, los <b>estrechamientos</b> (donde el ciclomotor de dos ruedas va <b>el último</b>) y los <b>vehículos de urgencia</b>, "
         "con la <b>orden de detención de la policía</b>."),
        ("New since <b>1 October 2026</b>: pedestrians have priority <b>anywhere</b> in single-platform streets, and moped riders and passengers are, by law, <b>vulnerable road users</b>.",
         "Novedad desde el <b>1 de octubre de 2026</b>: el peatón tiene prioridad <b>en cualquier punto</b> de las calles de plataforma única, y los conductores y pasajeros de ciclomotor son, por ley, <b>usuarios vulnerables</b>."),
    ]))

    # ---------------------------------------------------------------- 1. junctions
    B.append(H2("1", "Priority at junctions", "Prioridad en intersecciones"))
    B.append(P(
        "<b>Priority</b> (<i>prioridad</i> or <i>preferencia de paso</i>) is the <b>right to go before</b> another road user where your paths cross. "
        "A <b>junction</b> (<i>intersección</i>) is a point where roads meet and vehicle paths cross <b>at the same level</b>.",
        "La <b>prioridad o preferencia de paso</b> es el <b>derecho a pasar antes</b> que otro usuario cuando se cruzan sus trayectorias. "
        "Una <b>intersección</b> es el punto donde se encuentran las vías y las trayectorias de los vehículos se cruzan <b>a nivel</b>."))
    B.append(H3("1.1 Junctions with signs", "1.1 Intersecciones señalizadas"))
    B.append(FIG(priority_signs, "Simplified drawings. In the P-1 signs the thick line is the road you are on, which has priority; the thin one is the road that gives way to you.",
                 "Dibujos simplificados. En las señales P-1, la línea gruesa es la vía por la que circulas, que tiene prioridad; la fina, la que te cede el paso."))
    B.append(P(
        "Priority always follows the signs that regulate it: <b>agents’ signals, traffic lights, vertical signs or road markings</b>.",
        "La preferencia de paso se rige siempre por la señalización que la regule: <b>señales de los agentes, semáforos, señales verticales o marcas viales</b>."))
    B.append(E(
        "Give way and STOP", "Ceda el paso y stop",
        "You give way to vehicles on the priority road <b>whichever side they come from</b>, stopping when necessary — and at a <b>STOP</b>, <b>always</b>, even if nobody is coming. "
        "Stop <b>at the stop line</b> or, if there is none, <b>immediately before the junction</b>; if you still cannot see, <b>stop again</b> where you can, without putting anyone at risk.",
        "Se cede el paso a los vehículos de la vía preferente <b>vengan por el lado que vengan</b>, deteniéndose si es preciso, y en un <b>stop</b>, <b>siempre</b>, aunque no venga nadie. "
        "La detención se hace <b>ante la línea de detención</b> o, si no la hay, <b>inmediatamente antes de la intersección</b>; si aun así no ves, <b>detente de nuevo</b> donde veas, sin poner a nadie en peligro.",
        pills_=[T("either side", "cualquier lado"), T("STOP = always stop", "STOP = detención siempre")],
        tip=("If signals disagree, the order is: agents → temporary signs → traffic lights → vertical signs → road markings.",
             "Si las señales se contradicen, el orden es: agentes → señalización circunstancial → semáforos → señales verticales → marcas viales.")))

    B.append(H3("1.2 Junctions without signs", "1.2 Intersecciones sin señalizar"))
    B.append(P(
        "Without signs, <b>give way to vehicles coming from your right</b>. The rule has <b>four exceptions</b>:",
        "Sin señales, hay que <b>ceder el paso a los vehículos que se aproximen por la derecha</b>. La norma tiene <b>cuatro excepciones</b>:"))
    B.append(TABLE(
        [T("Exception", "Excepción"), T("Who goes first", "Quién pasa primero")],
        [
            [T("<b>Paved vs unpaved</b>", "<b>Pavimentada frente a sin pavimentar</b>"), T("Vehicles on a <b>paved road</b>, over those coming from an <b>unpaved</b> one.", "Los que circulan por una <b>vía pavimentada</b>, frente a los que vienen de otra <b>sin pavimentar</b>.")],
            [T("<b>Rails</b>", "<b>Raíles</b>"), T("Vehicles on <b>rails</b> (trams), over everyone else.", "Los vehículos que circulan sobre <b>raíles</b> (tranvías), sobre todos los demás.")],
            [T("<b>Roundabouts</b>", "<b>Glorietas</b>"), T("Vehicles <b>already in</b> the ring, over those wanting to <b>enter</b>.", "Los que están <b>dentro</b> de la glorieta, sobre los que quieren <b>entrar</b>.")],
            [T("<b>Autopistas and autovías</b>", "<b>Autopistas y autovías</b>"), T("Vehicles <b>on</b> them, over those joining. (Mopeds never ride there, but the rule is asked.)", "Los que <b>circulan por</b> ellas, sobre los que se incorporan. (El ciclomotor no circula por ellas, pero la norma se pregunta.)")],
        ],
        widths=["32%", "68%"],
    ))
    B.append(FIG(right_rule, "Left: each vehicle gives way to the one on its right, so they go 1, 2, 3. Right: an exception overrides the right-hand rule.",
                 "Izquierda: cada uno cede al que tiene a su derecha, así que pasan 1, 2 y 3. Derecha: una excepción se impone a la regla de la derecha."))

    B.append(H3("1.3 How to act", "1.3 Normas de actuación"))
    B.append(TABLE(
        [T("You…", "Si…"), T("Rule", "Norma")],
        [
            [T("<b>must give way</b>", "<b>debes ceder el paso</b>"),
             T("Do not start or carry on until you are sure you will <b>not force</b> the one with priority to change <b>path or speed</b> abruptly. Show it <b>early</b>, above all by <b>slowing down gradually</b>.",
               "No inicies ni continúes la marcha hasta asegurarte de que <b>no obligas</b> al que tiene prioridad a cambiar bruscamente de <b>trayectoria o velocidad</b>. Demuéstralo <b>con antelación</b>, sobre todo <b>reduciendo la velocidad poco a poco</b>.")],
            [T("<b>have priority</b>", "<b>tienes prioridad</b>"),
             T("Even so, do <b>not enter</b> a junction, a <b>pedestrian crossing</b> or a <b>cycle crossing</b> where you will probably <b>stop inside</b> and block the cross traffic.",
               "Aun así, <b>no entres</b> en una intersección, un <b>paso para peatones</b> o un <b>paso para ciclistas</b> si previsiblemente <b>quedarás detenido dentro</b> obstruyendo la circulación transversal.")],
            [T("are <b>stuck inside</b> a junction with lights", "has quedado <b>detenido dentro</b> de una intersección con semáforo"),
             T("<b>Leave it without waiting</b> for your light to allow your direction, without hindering those moving on green.",
               "<b>Sal sin esperar</b> a que tu semáforo permita tu dirección, sin entorpecer a los que avanzan con verde.")],
        ],
        widths=["26%", "74%"],
    ))
    B.append(FIG(blocking_box, "A yellow criss-cross grid marks a box you must not enter if you might have to stop inside it.",
                 "La cuadrícula amarilla marca una zona en la que no se debe entrar si se puede quedar detenido dentro."))
    B.append(BOX("key", "On a moped at a junction", "En ciclomotor en una intersección", [
        ("You are <b>small and easy to miss</b>: drivers turning across your path often “don’t see” a moped. Having priority does not protect you — look for <b>eye contact</b> and be ready to brake.",
         "Eres <b>pequeño y fácil de pasar por alto</b>: muchos conductores que giran «no ven» el ciclomotor. Tener prioridad no te protege: busca el <b>contacto visual</b> y prepárate para frenar."),
        ("Waiting at a junction, don’t stop <b>beside a lorry or a bus</b> that may turn: its driver cannot see you there. Stay behind it, where its mirrors show you.",
         "Al esperar en un cruce, no te detengas <b>al lado de un camión o un autobús</b> que pueda girar: su conductor no te ve ahí. Quédate detrás, donde sus espejos te muestran."),
    ]))

    # ---------------------------------------------------------------- 2. pedestrians, cyclists and animals
    B.append(H2("2", "Pedestrians, cyclists and animals", "Peatones, ciclistas y animales"))
    B.append(P(
        "As a <b>general rule</b>, drivers have priority <b>on the carriageway and the shoulder</b> when their paths cross. In these cases you <b>let them go first</b>, <b>stopping if necessary</b>:",
        "Como <b>norma general</b>, los conductores tienen prioridad <b>en la calzada y en el arcén</b> cuando sus trayectorias se cortan. En estos casos hay que <b>dejarlos pasar</b>, <b>deteniéndose si es necesario</b>:"))
    B.append(TABLE(
        [T("They go first…", "Pasan primero…")],
        rows([
            ("On signed <b>pedestrian crossings</b>, <b>cycle crossings</b> and <b>cañadas</b> (livestock routes); on <b>pavements</b> and pedestrian zones.",
             "En los <b>pasos para peatones</b>, <b>pasos para ciclistas</b> y <b>cañadas</b> señalizados; en <b>aceras</b> y zonas peatonales."),
            ("When you <b>turn into another road</b> and pedestrians, cyclists or animals are <b>crossing</b> it, <b>even if there is no crossing</b>.",
             "Cuando <b>giras para entrar en otra vía</b> y hay peatones, ciclistas o animales <b>cruzándola</b>, <b>aunque no exista paso</b>."),
            ("When you <b>cross a shoulder</b> used by pedestrians, cyclists or animals that have no pedestrian zone.",
             "Cuando <b>cruzas un arcén</b> por el que circulan peatones, ciclistas o animales que no disponen de zona peatonal."),
            ("When you cross a <b>pedestrian zone</b> through a passage made for it (leaving a garage, for example).",
             "Cuando cruzas una <b>zona peatonal</b> por un paso habilitado (al salir de un garaje, por ejemplo)."),
            ("When people getting <b>on or off a bus</b> at a <b>signed stop</b> are between the bus and the nearest pedestrian zone or refuge.",
             "Cuando quienes <b>suben o bajan de un autobús</b> en una <b>parada señalizada</b> están entre el vehículo y la zona peatonal o refugio más próximo."),
            ("<b>Troops</b> on foot, <b>school rows</b> and <b>organised processions</b>.", "<b>Tropas en formación</b>, <b>filas escolares</b> y <b>comitivas organizadas</b>."),
            ("A <b>group of cyclists</b> once the <b>first</b> has started crossing or entered a roundabout: the group is <b>one moving unit</b>.",
             "Un <b>grupo de ciclistas</b> cuando el <b>primero</b> ya ha iniciado el cruce o entrado en una glorieta: el grupo es <b>una unidad móvil</b>."),
        ]),
    ))
    B.append(FIG(vulnerable_turn, "When you turn into another road, those crossing it on foot, a cyclist close by and animals crossing all go first.",
                 "Cuando giras para entrar en otra vía, pasan primero quienes la cruzan a pie, el ciclista próximo y los animales que la cruzan."))
    B.append(TABLE(
        [T("Cyclists also have priority over vehicles…", "Los ciclistas tienen además prioridad sobre los vehículos…")],
        rows([
            ("When riding on a signed <b>cycle lane</b>, <b>cycle crossing</b> or <b>shoulder</b>.", "Cuando circulan por un <b>carril bici</b>, <b>paso para ciclistas</b> o <b>arcén</b> señalizados."),
            ("When a motor vehicle <b>or a moped</b> turns right or left to enter another road and a cyclist is <b>close by</b>. The rule names mopeds expressly.",
             "Cuando un vehículo de motor <b>o un ciclomotor</b> gira a derecha o izquierda para entrar en otra vía y hay un ciclista <b>en sus proximidades</b>. La norma nombra expresamente al ciclomotor."),
        ]),
    ))
    B.append(BOX("key", "New since 1 October 2026", "Novedad desde el 1 de octubre de 2026", [
        ("In a <b>single-platform</b> zone (road and pavement at the same level) the <b>pedestrian has priority at any point</b> of the carriageway.",
         "En las zonas de <b>plataforma única</b> de calzada y acera, el <b>peatón tiene prioridad de paso en cualquier punto</b> de la calzada."),
        ("The rules define <b>vulnerable road users</b>: pedestrians, cyclists, VMP riders and <b>riders and passengers of mopeds and motorcycles</b>. That is you: others must take extra care with you, and you with those more vulnerable than you.",
         "La norma define a los <b>usuarios vulnerables</b>: peatones, ciclistas, conductores de VMP y <b>conductores y pasajeros de ciclomotores y motocicletas</b>. Eres tú: los demás deben extremar el cuidado contigo, y tú con quienes son más vulnerables que tú."),
    ]))

    # ---------------------------------------------------------------- 3. narrow stretches
    B.append(H2("3", "Narrow stretches", "Estrechamientos"))
    B.append(P(
        "A <b>narrow stretch</b> (<i>estrechamiento</i>) is a part of the road where two vehicles going in <b>opposite directions</b> cannot pass each other, or only with great difficulty.",
        "Son los tramos en los que es <b>imposible o muy difícil el paso simultáneo</b> de dos vehículos que circulan en <b>sentidos opuestos</b>."))
    B.append(FIG(narrowing, "Each end of the narrow stretch has its own sign: the blue square means you go first, the red circle means you give way.",
                 "Cada extremo del estrechamiento tiene su señal: el cuadrado azul indica que pasas primero; el círculo rojo, que cedes el paso."))
    B.append(E(
        "With signs", "Con señalización",
        "Agents, traffic lights or signs decide: <b>R-6 “priority over oncoming traffic”</b> (blue square) or <b>R-5 “give way to oncoming traffic”</b> (red circle). "
        "On a narrow <b>bridge</b>, if two vehicles meet, the one that came in by the end with <b>R-5 or give way</b> reverses.",
        "Lo deciden los agentes, los semáforos o las señales: <b>R-6 «Prioridad respecto al sentido contrario»</b> (cuadrado azul) o <b>R-5 «Prioridad en sentido contrario»</b> (círculo rojo). "
        "En un <b>puente</b> estrecho, si se encuentran dos vehículos, retrocede el que entró por el extremo con <b>R-5 o ceda el paso</b>.",
        tip=("Square and blue = yours. Round and red = theirs.", "Cuadrada y azul = tuya. Redonda y roja = suya.")))
    B.append(E(
        "Without signs", "Sin señalización",
        "The vehicle that <b>entered first</b> goes first. Only if that is <b>unclear</b> does the list below decide: the vehicle <b>harder to manoeuvre</b> goes first. "
        "A <b>two-wheeled moped</b> is on the <b>last step</b>, with motorcycles and bicycles; a three-wheeled moped one step up; a light quadricycle two.",
        "Pasa el vehículo que <b>entró primero</b>. Solo <b>en caso de duda</b> decide la lista: pasa el de <b>mayor dificultad de maniobra</b>. "
        "El <b>ciclomotor de dos ruedas</b> está en el <b>último puesto</b>, con motos y bicicletas; el de tres ruedas, un puesto más arriba; el cuatriciclo ligero, dos."))
    B.append(FIG(narrow_order_am, "Ten steps, from hardest to easiest to manoeuvre. The AM vehicles are marked in amber.",
                 "Diez puestos, de mayor a menor dificultad de maniobra. Los vehículos AM están marcados en ámbar."))
    B.append(BOX("key", "Steep narrow stretch (7 % or more)", "Estrechamiento con gran pendiente (7 % o más)", [
        ("The vehicle going <b>uphill</b> goes first, <b>unless</b> it could reach a <b>lay-by</b> (<i>apartadero</i>) before the other one could.",
         "Pasa el que circula en <b>sentido ascendente</b>, <b>salvo</b> que pudiera llegar antes a un <b>apartadero</b>."),
    ]))

    # ---------------------------------------------------------------- 4. emergency vehicles
    B.append(H2("4", "Vehicles on emergency service", "Vehículos en servicio de urgencia"))
    B.append(P(
        "<b>Police, fire brigade, civil protection and ambulances</b>, public or private, have priority over everyone when on <b>urgent service</b> and signalling it; "
        "so do <b>road maintenance crews</b> and vehicles going to a <b>roadside assistance</b>.",
        "Tienen prioridad sobre todos los <b>vehículos de policía, extinción de incendios, protección civil y asistencia sanitaria</b>, públicos o privados, en <b>servicio urgente</b> y señalizándolo; "
        "también los <b>equipos de mantenimiento de la vía</b> y los vehículos que acuden a un <b>auxilio en carretera</b>."))
    B.append(FIG(emergency_signals, "How each kind of emergency driver makes itself noticed, and what everyone else does.",
                 "Cómo se hace notar cada tipo de conductor en urgencia y qué hacen los demás."))
    B.append(TABLE(
        [T("Point", "Punto"), T("Rule", "Norma")],
        [
            [T("<b>When they are priority vehicles</b>", "<b>Cuándo son prioritarios</b>"),
             T("On urgent service, with the <b>blue light (V-1) and the siren at the same time</b>; the light alone only when leaving out the siren is no danger.",
               "En servicio urgente, con la <b>luz azul (V-1) y la sirena a la vez</b>; solo la luz cuando omitir la sirena no entrañe peligro.")],
            [T("<b>What they may do</b>", "<b>Qué pueden hacer</b>"),
             T("Exceed the limits and skip other rules on their <b>own responsibility</b> — but they must obey <b>agents</b>, and not cross junctions or red lights until others have stopped.",
               "Superar los límites y no cumplir otras normas bajo su <b>exclusiva responsabilidad</b>, pero deben obedecer a los <b>agentes</b> y no cruzar intersecciones ni semáforos hasta que los demás se hayan detenido.")],
            [T("<b>What you do</b>", "<b>Qué haces tú</b>"),
             T("As soon as you notice them, <b>make way</b>: normally <b>move to your right</b>, and <b>stop</b> if necessary. Never brake hard in front of them.",
               "En cuanto los percibas, <b>facilita el paso</b>: normalmente <b>apártate a tu derecha</b> y <b>detente</b> si es preciso. Nunca frenes de golpe delante de ellos.")],
            [T("<b>Ordinary vehicle in an emergency</b>", "<b>Vehículo normal en una urgencia</b>"),
             T("It warns with the <b>horn on and off</b> and the <b>hazard lights</b> (or a handkerchief), but has <b>no priority</b> and must obey every rule.",
               "Avisa con el <b>claxon intermitente</b> y la <b>luz de emergencia</b> (o un pañuelo), pero <b>no tiene prioridad</b> y debe respetar todas las normas.")],
        ],
        widths=["28%", "72%"],
    ))
    B.append(FIG(police_stop, "The forward red light is an order to stop, not a request to let the police through.",
                 "La luz roja hacia delante es una orden de detenerse, no una petición de paso."))
    B.append(E(
        "Police order to stop", "Orden de detención de la policía",
        "If a <b>police vehicle</b> with blue light and siren places itself <b>behind you</b> and switches on a <b>red light flashing forward</b>, you must <b>stop</b> carefully "
        "<b>on the right, in front of the police vehicle</b>, where you create no extra risk, <b>stay there</b> and follow the agent’s instructions (loudspeaker or other clear means).",
        "Si un <b>vehículo policial</b> con luz azul y sirena se sitúa <b>detrás de ti</b> y activa una <b>luz roja intermitente hacia delante</b>, debes <b>detenerte</b> con precaución "
        "<b>a la derecha, delante del vehículo policial</b>, donde no generes más riesgo, <b>permanecer</b> allí y seguir las instrucciones del agente (megafonía u otro medio claro).",
        pills_=[T("red forward = stop", "rojo hacia delante = detente"), T("since July 2025", "desde julio de 2025")]))
    B.append(P(
        "On autopistas and autovías, queues that stop open an <b>emergency corridor</b> for priority vehicles. A moped never rides there, but if you take the exam you may be asked: "
        "with <b>two lanes</b> it is in the <b>centre</b>; with <b>three or more</b>, between the <b>leftmost lane and the next</b>.",
        "En autopistas y autovías, las retenciones detenidas abren un <b>carril de emergencia</b> para los prioritarios. El ciclomotor no circula por ellas, pero puede preguntarse: "
        "con <b>dos carriles</b> va en el <b>centro</b>; con <b>tres o más</b>, entre el <b>carril de más a la izquierda y su contiguo</b>."))

    # ---------------------------------------------------------------- 5. traps
    B.append(H2("5", "Classic exam traps", "Trampas clásicas del examen"))
    B.append(BOX("trap", "Read twice", "Lee dos veces", [
        ("Give way or STOP: give way to vehicles from <b>both sides</b>, not only from the right. STOP: stop <b>even if nobody is coming</b>.",
         "Ceda el paso o stop: se cede a los que vienen por <b>ambos lados</b>, no solo por la derecha. Stop: detenerse <b>aunque no venga nadie</b>."),
        ("Entering a roundabout: those <b>inside</b> go first, whichever side they come from.", "Al entrar en una glorieta: pasan los que están <b>dentro</b>, vengan por donde vengan."),
        ("A paved road beats a dirt track, even if the track is on your right. A tram beats everyone.", "La vía pavimentada pasa antes que el camino de tierra, aunque venga por tu derecha. El tranvía pasa antes que todos."),
        ("Having priority does <b>not</b> let you enter a junction or crossing where you’ll get stuck.", "Tener prioridad <b>no</b> permite entrar en una intersección o paso donde vas a quedar detenido."),
        ("Turning into another road: pedestrians, cyclists and animals crossing go first <b>even without a crossing</b>.", "Al girar hacia otra vía: peatones, ciclistas y animales que cruzan pasan primero <b>aunque no haya paso</b>."),
        ("Turning with a cyclist close by: the <b>cyclist</b> goes first — the rule names mopeds.", "Giras con un ciclista próximo: pasa el <b>ciclista</b>; la norma nombra al ciclomotor."),
        ("Narrow stretch: <b>first in</b> goes first; the list only <b>in doubt</b>. Two-wheeled moped: <b>10th</b>; three-wheeled: 9th; light quadricycle: 8th.",
         "Estrechamiento: pasa <b>quien entró primero</b>; la lista, solo <b>en caso de duda</b>. Ciclomotor de dos ruedas: <b>10.º</b>; de tres: 9.º; cuatriciclo ligero: 8.º."),
        ("Same step (moped and bicycle): the one that would have to <b>reverse further</b> goes first.", "Mismo puesto (ciclomotor y bicicleta): pasa el que tendría que <b>retroceder más</b>."),
        ("Police behind you with a <b>red light flashing forward</b>: stop on the right, <b>in front of</b> the police car — not “let it pass”.", "Policía detrás con <b>luz roja hacia delante</b>: detente a la derecha, <b>delante</b> del coche policial; no es «déjale pasar»."),
    ]))

    # ---------------------------------------------------------------- 6. quick reference
    B.append(H2("6", "Key orders on one page", "Órdenes clave en una página"))
    B.append(TABLE(
        [T("Item", "Concepto"), T("Answer", "Respuesta")],
        [
            [T("Unsigned junction", "Intersección sin señalizar"), T("give way to the right, except: paved road · rails · roundabout · autopista/autovía", "ceder a la derecha, salvo: vía pavimentada · raíles · glorieta · autopista/autovía")],
            [T("Order of precedence of signals", "Orden de prioridad entre señales"), T("agents → temporary → lights → vertical signs → markings", "agentes → circunstanciales → semáforos → verticales → marcas viales")],
            [T("Narrow stretch, no signs", "Estrechamiento sin señales"), T("first in; in doubt, the 10-step list", "el que entró primero; en duda, la lista de 10 puestos")],
            [T("AM vehicles in the list", "Vehículos AM en la lista"), T("light quadricycle 8 · three-wheeled moped 9 · two-wheeled moped 10", "cuatriciclo ligero 8 · ciclomotor de tres ruedas 9 · de dos ruedas 10")],
            [T("Steep narrow stretch", "Estrechamiento con pendiente"), T("7 % or more: uphill first", "7 % o más: pasa el que sube")],
            [T("Priority vehicle", "Vehículo prioritario"), T("blue light V-1 + siren", "luz azul V-1 + sirena")],
            [T("Police order to stop", "Orden de detención policial"), T("red light flashing forward → stop on the right, in front of it", "luz roja intermitente hacia delante → detenerse a la derecha, delante")],
            [T("Emergency corridor (autopistas, autovías)", "Carril de emergencia (autopistas, autovías)"), T("2 lanes: centre · 3+: between the left lane and the next", "2 carriles: centro · 3 o más: entre el izquierdo y su contiguo")],
        ],
        widths=["38%", "62%"],
        cls="small",
    ))
    return B


# ------------------------------------------------------------------------------------------
QUIZ_IDS = ["sg1", "sg3", "un2", "un4", "cd2", "vu2", "vu5", "nr1", "nr3", "nr6", "em2", "em6"]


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
    ("Reglamento General de Circulación (RD 1428/2003), arts. 56–69 — consolidated text", "https://www.boe.es/buscar/act.php?id=BOE-A-2003-23514"),
    ("Ley sobre Tráfico (RDL 6/2015), art. 25: drivers, pedestrians, cyclists and animals", "https://www.boe.es/buscar/act.php?id=BOE-A-2015-11722"),
    ("Real Decreto 465/2025 (BOE 17-06-2025): police order to stop with a forward red light (art. 69), in force 1 July 2025", "https://www.boe.es/buscar/doc.php?id=BOE-A-2025-12199"),
    ("Real Decreto 518/2026 (BOE 26-06-2026): cyclists (art. 64), single-platform zones and vulnerable road users, in force 1 October 2026",
     "https://www.boe.es/boe/dias/2026/06/26/pdfs/BOE-A-2026-13889.pdf"),
    ("DGT, Fichas de seguimiento de la enseñanza de la conducción, Permiso AM (2023): the AM theory syllabus", "https://www.dgt.es/export/sites/web-DGT/.galleries/downloads/nuestros_servicios/para-colaboradores-y-empresas/autoescuelas/CUADERNILLO-FORMACION-DGT-AM.pdf"),
]

GLOSSARY = [
    ("prioridad · preferencia de paso", "priority · right of way"),
    ("ceder el paso", "to give way"),
    ("intersección", "junction"),
    ("vía preferente", "priority road"),
    ("línea de detención", "stop line"),
    ("vía pavimentada / sin pavimentar", "paved / unpaved road"),
    ("glorieta", "roundabout"),
    ("tranvía · raíles", "tram · rails"),
    ("cuadrícula amarilla", "yellow box junction (criss-cross grid)"),
    ("paso para peatones · paso para ciclistas", "pedestrian crossing · cycle crossing"),
    ("cañada", "livestock route (drove road)"),
    ("filas escolares · comitivas", "school rows · processions"),
    ("unidad móvil", "one moving unit (group of cyclists)"),
    ("plataforma única", "single-level street (road and pavement at one level)"),
    ("usuario vulnerable", "vulnerable road user"),
    ("estrechamiento", "narrow stretch"),
    ("dificultad de maniobra", "difficulty of manoeuvring"),
    ("retroceder · dar marcha atrás", "to back up · to reverse"),
    ("apartadero", "lay-by (passing place)"),
    ("vehículo prioritario · servicio de urgencia", "priority vehicle · emergency service"),
    ("señal luminosa V-1 · sirena", "V-1 blue light · siren"),
    ("carril de emergencia", "emergency corridor"),
    ("orden de detención", "order to stop"),
]
