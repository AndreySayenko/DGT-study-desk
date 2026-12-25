# -*- coding: utf-8 -*-
"""Category AM, Topic 12 content (riding techniques), bilingual. Every text is a (EN, ES) pair.

The sections follow the DGT's AM syllabus: "técnicas de conducción" (riding a two-wheeler, riding side by side,
riding with a passenger or a load, preventive riding), "equipo de protección" (helmet and belt; clothing, shoes,
gloves; other equipment), "los grupos vulnerables en el tráfico" and "conducción eficiente; contaminación acústica
y ambiental". Most mopeds are automatic scooters, with no clutch and a lever for each brake, so the page is written
for them; the course's riding technique (60–70 % of the braking on the front wheel, the gyroscopic effect from about
30 km/h, groups in subgroups of three or four) is the same as in Category A1/A2, Topic 12, and is presented as the
course's teaching. The bend figure is shared with that topic.

The rules come from the Reglamento General de Circulación (RD 1428/2003: art. 7 noise and the open exhaust, art. 36
riding side by side, art. 110 the horn, art. 118 helmet and protective equipment, as amended by RD 518/2026 in force
1 October 2026) and the Ley sobre Tráfico (RDL 6/2015, annex I.86, vulnerable users), as they stand in December 2026.
What is compulsory to wear is set out in Topic 6 and only recalled here.
"""

from blocks import T, H2, H3, P, E, FIG, TABLE, BOX  # noqa: F401
from .diagrams import braking_moped, curve_moped, group_mopeds, space_cushion, helmet_types


def rows(pairs):
    return [[T(a, b)] for a, b in pairs]


def pairs(items):
    return [[T(a, b), T(c, d)] for (a, b), (c, d) in items]


def blocks():
    B = []

    # ---------------------------------------------------------------- how to use
    B.append(BOX("key", "What this topic is really about", "De qué va realmente este tema", [
        ("How to <b>ride</b> a moped well: moving off, balance, <b>braking</b> and <b>bends</b>; riding <b>with others</b>, with a <b>passenger</b> or a <b>load</b>; <b>preventive riding</b>; "
         "<b>vulnerable road users</b>; <b>efficient and quiet</b> riding; and the <b>protective gear</b> that saves you when it goes wrong.",
         "Cómo <b>conducir</b> bien un ciclomotor: iniciar la marcha, el equilibrio, el <b>frenado</b> y las <b>curvas</b>; circular <b>con otros</b>, con <b>pasajero</b> o con <b>carga</b>; la <b>conducción preventiva</b>; "
         "los <b>usuarios vulnerables</b>; la conducción <b>eficiente y silenciosa</b>; y el <b>equipo de protección</b> que te salva cuando algo sale mal."),
        ("The exam loves: <b>front brake 60–70 %</b>, brake <b>upright and before the bend</b>, a locked wheel means <b>release and brake again</b>, <b>look at the exit</b> of the bend, "
         "mopeds <b>never side by side</b>, raise the <b>rear tyre pressure</b> with a passenger, and the <b>full-face helmet</b> as the one that protects most.",
         "El examen pregunta sobre todo: <b>freno delantero 60–70 %</b>, frenar <b>recto y antes de la curva</b>, rueda bloqueada = <b>soltar y volver a frenar</b>, <b>mirar a la salida</b> de la curva, "
         "ciclomotores <b>nunca en paralelo</b>, más <b>presión en el neumático trasero</b> con pasajero y el <b>casco integral</b> como el que más protege."),
        ("Most mopeds are <b>automatic scooters</b>: no clutch, no gears, a lever for each brake. Where a moped with gears differs, it is said. Spanish exam terms are in <i>italics</i>, and a glossary closes the topic.",
         "La mayoría de los ciclomotores son <b>scooters automáticos</b>: sin embrague ni marchas y con una maneta para cada freno. Donde un ciclomotor con marchas es distinto, se indica. "
         "Al final hay un glosario español–inglés."),
    ]))

    # ---------------------------------------------------------------- 1. riding a moped
    B.append(H2("1", "Riding a moped", "La conducción del ciclomotor"))
    B.append(P(
        "A two-wheeler is not driven like a car: you must <b>keep it balanced</b>, it reacts to every movement of your body, it brakes differently, and it has <b>no bodywork</b> to protect you. "
        "It is also <b>small</b>: others see it late and misjudge its speed. Good technique is what keeps a small mistake — yours or someone else’s — from becoming a fall.",
        "Un vehículo de dos ruedas no se conduce como un coche: hay que <b>mantener el equilibrio</b>, reacciona a cada movimiento del cuerpo, frena de otra manera y <b>no tiene carrocería</b> que te proteja. "
        "Además es <b>pequeño</b>: los demás lo ven tarde y calculan mal su velocidad. La buena técnica es lo que impide que un pequeño error, tuyo o ajeno, acabe en caída."))

    B.append(H3("1.1 Moving off", "1.1 Iniciar la marcha"))
    B.append(TABLE(
        [T("Step by step", "Paso a paso")],
        rows([
            ("<b>Before you get on</b>: a quick look at the tyres, lights, brakes and mirrors (Topic 13). Adjust the mirrors <b>sitting on the moped</b>, stopped.",
             "<b>Antes de subir</b>: un vistazo a neumáticos, luces, frenos y espejos (Tema 13). Los espejos se regulan <b>sentado en el ciclomotor</b> y parado."),
            ("Take it off the <b>stand</b> while holding the handlebar, with a <b>brake on</b> so it does not roll. Most scooters only start with a <b>brake lever pulled</b>.",
             "Bájalo del <b>caballete</b> sujetando el manillar y con un <b>freno accionado</b> para que no ruede. La mayoría de los scooters solo arrancan con una <b>maneta de freno apretada</b>."),
            ("<b>Signal</b>, check the mirror and <b>turn your head</b> to see the blind spot before you pull out.", "<b>Señaliza</b>, mira el espejo y <b>gira la cabeza</b> para ver el ángulo muerto antes de incorporarte."),
            ("Open the throttle <b>gently</b>: a scooter pulls as soon as you twist it. On a moped with gears: first gear (left foot), then <b>let the clutch out progressively</b> as you accelerate.",
             "Acelera <b>con suavidad</b>: el scooter tira en cuanto giras el puño. En uno con marchas: primera (pie izquierdo) y <b>suelta el embrague progresivamente</b> mientras aceleras."),
        ]),
    ))

    B.append(H3("1.2 Position and balance", "1.2 Postura y equilibrio"))
    B.append(P(
        "Sit <b>relaxed</b>, back straight, <b>arms slightly bent</b>, hands holding the grips <b>firmly but without tension</b>, and <b>look well ahead</b> — where you want to go, not at the front wheel. "
        "Keep your <b>feet on the floorboard</b> (or on the footrests) even at low speed; on a moped with a tank, your <b>knees</b> against it steady you in bends and when braking.",
        "Siéntate <b>relajado</b>, con la espalda recta, los <b>brazos ligeramente flexionados</b> y las manos sujetando los puños con <b>firmeza pero sin tensión</b>, y <b>mira lejos</b>: hacia donde quieres ir, no a la rueda delantera. "
        "Lleva los <b>pies en la plataforma</b> (o en los reposapiés) aunque vayas despacio; en un ciclomotor con depósito, las <b>rodillas</b> contra él te dan estabilidad en curvas y frenadas."))
    B.append(TABLE(
        [T("Balance", "El equilibrio")],
        rows([
            ("Balance is hardest at <b>low speed</b>: you correct with the handlebar and your body. From about <b>30 km/h</b> the <b>gyroscopic effect</b> of the spinning wheels helps keep you upright (your course).",
             "El equilibrio es más difícil a <b>baja velocidad</b>: hay que corregir con el manillar y el cuerpo. A partir de unos <b>30 km/h</b> el <b>efecto giroscópico</b> de las ruedas ayuda a mantenerte derecho (tu curso)."),
            ("At <b>walking pace</b> (a queue, a turn in a narrow street) a light touch of the <b>rear brake</b> and a steady throttle keep the moped stable. Look ahead, not down.",
             "<b>Al paso</b> (en una cola, un giro en una calle estrecha) un ligero toque de <b>freno trasero</b> y un gas constante mantienen el ciclomotor estable. Mira lejos, no al suelo."),
            ("<b>Wind</b>, ruts, tram rails and painted lines push a light moped off line: hold the handlebar firmly and keep your speed down (Topic 10).",
             "El <b>viento</b>, las roderas, los raíles del tranvía y las marcas pintadas desvían a un ciclomotor ligero: sujeta firme el manillar y modera la velocidad (Tema 10)."),
        ]),
    ))

    B.append(H3("1.3 Braking", "1.3 El frenado"))
    B.append(P(
        "On an automatic scooter the <b>right lever</b> brakes the <b>front</b> wheel and the <b>left lever</b> the <b>rear</b>; on a moped with gears the rear brake is the <b>right foot pedal</b> and the left lever is the clutch. "
        "The <b>front brake</b> stops you most, because braking throws the weight forward onto the front wheel — but grabbed too hard it <b>locks</b> that wheel, and a locked front wheel throws you off. "
        "Braking must therefore be <b>progressive</b>, with <b>both brakes</b>, and with the moped <b>upright</b>.",
        "En un scooter automático la <b>maneta derecha</b> frena la rueda <b>delantera</b> y la <b>izquierda</b>, la <b>trasera</b>; en un ciclomotor con marchas, el freno trasero es el <b>pedal derecho</b> y la maneta izquierda, el embrague. "
        "El <b>freno delantero</b> es el que más detiene, porque al frenar el peso se va hacia la rueda delantera; pero accionado de golpe <b>bloquea</b> esa rueda, y una rueda delantera bloqueada te tira al suelo. "
        "Por eso la frenada debe ser <b>progresiva</b>, con <b>los dos frenos</b> y con el ciclomotor <b>recto</b>."))
    B.append(FIG(braking_moped, "In an emergency, brake upright and share the braking: 60–70 % on the front wheel, 30–40 % on the rear (your course).",
                 "En una emergencia, frena recto y reparte la frenada: 60–70 % en la rueda delantera y 30–40 % en la trasera (tu curso)."))
    B.append(TABLE(
        [T("Emergency braking", "Frenada de emergencia")],
        rows([
            ("Brake with the moped <b>upright</b> — before the bend, or once you have straightened up.", "Frena con el ciclomotor <b>recto</b>: antes de la curva o después de enderezarlo."),
            ("<b>Both brakes</b>, squeezed <b>progressively</b> but firmly: about <b>60–70 % front</b> and <b>30–40 % rear</b>.", "<b>Los dos frenos</b>, apretados <b>de forma progresiva</b> pero con firmeza: un <b>60–70 % delante</b> y un <b>30–40 % detrás</b>."),
            ("The weight moves <b>forward</b>: the rear wheel goes light and can <b>lock and skid</b>. With a passenger it locks less easily.", "El peso se desplaza <b>hacia delante</b>: la rueda trasera se descarga y puede <b>bloquearse y derrapar</b>. Con pasajero se bloquea menos."),
            ("If a wheel locks, <b>release that brake at once</b> and apply it again as soon as the wheel turns.", "Si se bloquea una rueda, <b>suelta ese freno enseguida</b> y vuelve a accionarlo en cuanto la rueda gire."),
            ("Body <b>firm</b>: arms straight, feet on the floorboard or footrests, eyes <b>ahead</b> — towards where you want to stop or escape.", "Cuerpo <b>firme</b>: brazos estirados, pies en la plataforma o los reposapiés y la vista <b>al frente</b>, hacia donde quieres detenerte o escapar."),
        ]),
    ))
    B.append(BOX("key", "Engine brake and long descents", "Freno motor y descensos largos", [
        ("An automatic scooter has <b>little engine braking</b>: when you close the throttle it hardly slows. Close it <b>earlier</b> and brake <b>in time</b>.",
         "Un scooter automático tiene <b>poco freno motor</b>: al cerrar el gas apenas retiene. Ciérralo <b>antes</b> y frena <b>a tiempo</b>."),
        ("On a <b>long descent</b>, keep your speed down from the top and brake <b>in turns</b>, front and rear, so the brakes <b>don’t overheat</b> and fade. With gears, use a <b>lower gear</b> (engine brake).",
         "En un <b>descenso largo</b>, controla la velocidad desde arriba y frena <b>a intervalos</b>, delante y detrás, para que los frenos <b>no se calienten</b> y pierdan eficacia. Con marchas, usa una <b>marcha corta</b> (freno motor)."),
        ("Many scooters link the two brakes (<b>CBS</b>) and some have <b>ABS</b>: they help, but you still brake <b>progressively</b> and <b>upright</b>.", "Muchos scooters combinan los dos frenos (<b>CBS</b>) y algunos llevan <b>ABS</b>: ayudan, pero sigues frenando <b>progresivo</b> y <b>recto</b>."),
    ]))
    B.append(BOX("trap", "On a wet road", "Con el suelo mojado", [
        ("Brake <b>earlier and more gently</b>, more on the <b>rear</b> than when dry, and never on painted lines, manhole covers or tram rails. The braking distance is about <b>twice as long</b> (Topic 10).",
         "Frena <b>antes y con más suavidad</b>, con algo más de <b>trasero</b> que en seco, y nunca sobre marcas pintadas, tapas de alcantarilla o raíles. La distancia de frenado se <b>duplica</b> (Tema 10)."),
    ]))

    B.append(H3("1.4 Bends", "1.4 Las curvas"))
    B.append(FIG(curve_moped, "Brake on the straight, before the bend; inside it, a gentle, steady throttle and your eyes on the exit; a leaning moped takes up more width, so keep away from the centre line.",
                 "Frena en la recta, antes de la curva; dentro, acelera suave y progresivamente y mira a la salida; inclinado, el ciclomotor ocupa más anchura: aléjate del eje."))
    B.append(TABLE(
        [T("In a bend", "En curva"), T("What to do", "Qué hacer")],
        pairs([
            (("<b>Before</b>", "<b>Antes</b>"), ("Judge the bend, choose your <b>line</b> and <b>brake on the straight</b>, upright, down to the speed you will keep in the bend.",
                                               "Valora la curva, elige la <b>trayectoria</b> y <b>frena en la recta</b>, con el ciclomotor derecho, hasta la velocidad que mantendrás en la curva.")),
            (("<b>Inside</b>", "<b>Dentro</b>"), ("<b>Look at the exit</b>, lean with the moped and keep a <b>gentle, steady throttle</b>. A leaning moped <b>takes up more width</b>: keep off the centre line.",
                                                "<b>Mira a la salida</b>, inclínate con el ciclomotor y mantén un <b>gas suave y constante</b>. Inclinado, <b>ocupa más anchura</b>: no te acerques al eje.")),
            (("<b>Exit</b>", "<b>Salida</b>"), ("Accelerate <b>progressively</b> as you bring the moped <b>upright</b>.", "Acelera <b>progresivamente</b> a la vez que <b>enderezas</b> el ciclomotor.")),
        ]),
        widths=["18%", "82%"],
    ))
    B.append(BOX("key", "Enter in full control", "Entrar con el ciclomotor dominado", [
        ("Enter the bend at a speed that <b>needs no braking inside it</b>. If you must brake, do it <b>very gently</b>; in an emergency use <b>both brakes</b> and keep <b>looking at the exit</b> — "
         "if you stare at the obstacle, you steer towards it.",
         "Entra en la curva a una velocidad que <b>no obligue a frenar dentro</b>. Si tienes que frenar, hazlo <b>muy suavemente</b>; en una emergencia, usa <b>los dos frenos</b> y sigue <b>mirando a la salida</b>: "
         "si miras el obstáculo, te diriges hacia él."),
    ]))
    B.append(BOX("trap", "Centrifugal force", "La fuerza centrífuga", [
        ("In a bend the <b>centrifugal force</b> pushes you <b>outwards</b>. It grows with <b>more weight</b> (a passenger, a load), <b>more speed</b> and a <b>tighter</b> bend.",
         "En una curva la <b>fuerza centrífuga</b> te empuja <b>hacia el exterior</b>. Crece con <b>más peso</b> (pasajero, carga), <b>más velocidad</b> y una curva <b>más cerrada</b>."),
    ]))

    B.append(H3("1.5 In town", "1.5 En ciudad"))
    B.append(TABLE(
        [T("Riding in town", "En ciudad")],
        rows([
            ("<b>More attention</b>: pedestrians, junctions, doors, buses and delivery vans all come close to you. Expect the unexpected (section 3).",
             "<b>Más atención</b>: peatones, cruces, puertas, autobuses y furgonetas de reparto pasan muy cerca de ti. Espera lo inesperado (apartado 3)."),
            ("<b>No weaving</b> between vehicles or between the lanes of a jam: it is prohibited, and drivers changing lane don’t expect you (Topic 2).",
             "<b>Nada de zigzag</b> entre vehículos ni entre los carriles de un atasco: está prohibido y quien cambia de carril no te espera (Tema 2)."),
            ("Watch the <b>surface</b>: painted lines, manholes, rails, oil at junctions and petrol stations are slippery, above all when wet.", "Vigila el <b>firme</b>: marcas pintadas, alcantarillas, raíles y aceite en cruces y gasolineras resbalan, sobre todo mojados."),
        ]),
    ))

    B.append(BOX("key", "In a light quadricycle", "En un cuatriciclo ligero", [
        ("There is no balance to keep, but it is <b>light and narrow</b>: take bends and swerves gently, it can tip over. It is still a <b>moped</b> (45 km/h): the same roads and the same rules.",
         "No hay equilibrio que mantener, pero es <b>ligero y estrecho</b>: toma las curvas y los esquives con suavidad, puede volcar. Sigue siendo un <b>ciclomotor</b> (45 km/h): las mismas vías y las mismas normas."),
        ("<b>Belts fastened</b> if it has them; without a self-protection structure and belts, the helmet rule applies (Topic 6).", "<b>Cinturones abrochados</b> si los tiene; sin estructura de autoprotección y cinturones, se aplica la norma del casco (Tema 6)."),
    ]))

    # ---------------------------------------------------------------- 2. with others, a passenger, a load
    B.append(H2("2", "Riding with others, a passenger or a load", "Conducir con otros, con pasajero o con carga"))
    B.append(H3("2.1 Never side by side; riding in a group", "2.1 Nunca en paralelo; conducir en grupo"))
    B.append(P(
        "Mopeds use the <b>shoulder</b> on their right when it is usable and wide enough, and the law <b>forbids them to ride side by side</b> (<i>en posición paralela</i>, RGC art. 36): only <b>bicycles</b> may ride two abreast. "
        "In a group, each rider is <b>influenced by the others</b> — rushing to keep up, competing, following without looking — and yet <b>each one answers for their own riding</b>.",
        "Los ciclomotores circulan por el <b>arcén</b> de su derecha si es transitable y suficiente, y la ley les <b>prohíbe circular en posición paralela</b> (art. 36 del RGC): solo las <b>bicicletas</b> pueden ir en columna de a dos. "
        "En grupo, cada conductor se ve <b>influido por los demás</b> (prisa por no quedarse atrás, competir, seguir sin mirar), pero <b>cada uno responde de su propia conducción</b>."))
    B.append(FIG(group_mopeds, "One behind the other, never side by side; a big group splits into subgroups of three or four, with the least experienced riders in front.",
                 "Uno detrás de otro, nunca en paralelo; un grupo grande se divide en subgrupos de tres o cuatro, con los menos experimentados delante."))
    B.append(TABLE(
        [T("In a group", "En grupo")],
        rows([
            ("<b>Single file</b>, with a <b>safe gap</b> between mopeds: each rider needs room to brake.", "<b>En hilera</b>, con una <b>distancia de seguridad</b> entre ciclomotores: cada uno necesita espacio para frenar."),
            ("A large group splits into <b>subgroups of three or four</b>, with a gap between them so others can overtake (your course).", "Un grupo numeroso se divide en <b>subgrupos de tres o cuatro</b>, separados para que los demás puedan adelantar (tu curso)."),
            ("The <b>least experienced</b> riders go in the <b>front</b> subgroup, so the group goes at their pace.", "Los <b>menos experimentados</b> van en el subgrupo de <b>cabeza</b>, para que el grupo vaya a su ritmo."),
            ("Every manoeuvre is <b>your own decision</b>: don’t overtake or cross a junction just because the rider in front did.", "Cada maniobra es <b>decisión tuya</b>: no adelantes ni cruces una intersección solo porque lo haya hecho el de delante."),
        ]),
    ))

    B.append(H3("2.2 With a passenger", "2.2 Con pasajero"))
    B.append(P("Who may ride as a passenger, where they sit and what they wear is in <b>Topic 6</b>. Here: how a passenger changes the way the moped behaves.",
               "Quién puede ir de pasajero, dónde se sienta y qué debe llevar está en el <b>Tema 6</b>. Aquí: cómo cambia el comportamiento del ciclomotor con pasajero."))
    B.append(TABLE(
        [T("With a passenger", "Con pasajero")],
        rows([
            ("The <b>centre of gravity</b> moves back and up: the moped is <b>less stable</b> and <b>accelerates less</b>.", "El <b>centro de gravedad</b> se desplaza atrás y arriba: el ciclomotor es <b>menos estable</b> y <b>acelera menos</b>."),
            ("<b>Braking takes longer</b>: keep a bigger gap. The rear wheel <b>locks less easily</b>, so the rear brake can work <b>harder</b>.", "Las <b>frenadas son más largas</b>: deja más distancia. La rueda trasera <b>se bloquea menos</b>, así que el freno trasero puede trabajar <b>más</b>."),
            ("Raise the <b>rear tyre pressure</b> as the manufacturer says, to avoid <b>wobble</b> (<i>fluctuación</i>), a swaying that ruins grip and stability.", "Sube la <b>presión del neumático trasero</b> según el fabricante, para evitar la <b>fluctuación</b>: un vaivén que perjudica la adherencia y la estabilidad."),
        ]),
    ))
    B.append(BOX("key", "Tell your passenger", "Explícale a tu pasajero", [
        ("Sit <b>astride</b>, behind you, <b>feet on the footrests</b> all the time, and <b>hold on to you</b> (or the grab rail).", "Que vaya <b>a horcajadas</b>, detrás de ti, con <b>los pies en los reposapiés</b> todo el tiempo, y <b>sujeto a ti</b> (o al asidero)."),
        ("<b>Lean with you</b> in bends — never against the lean — and <b>keep still</b>: no sudden movements, no putting a foot down at stops.", "Que se <b>incline contigo</b> en las curvas, nunca al contrario, y que <b>no se mueva</b>: nada de movimientos bruscos ni de poner el pie en las paradas."),
    ]))

    B.append(H3("2.3 With a load", "2.3 Con carga"))
    B.append(TABLE(
        [T("Carrying things", "Llevar objetos")],
        rows([
            ("<b>Low and close to the centre</b> of the moped: under the seat or on the floorboard if it doesn’t get in the way of your feet. The weight high and at the back makes the moped wobble.",
             "<b>Bajo y cerca del centro</b> del ciclomotor: bajo el asiento o en la plataforma si no estorba a los pies. El peso alto y atrás hace que el ciclomotor oscile."),
            ("The <b>top case</b> is for <b>light</b> things; side bags with the <b>same weight on each side</b>.", "El <b>baúl</b>, para cosas <b>ligeras</b>; las bolsas laterales, con el <b>mismo peso a cada lado</b>."),
            ("<b>Nothing hanging from the handlebar</b>: it swings, turns the steering and catches the wheel. Secure everything: a load that shifts in a bend can throw you off.",
             "<b>Nada colgado del manillar</b>: se balancea, mueve la dirección y puede engancharse en la rueda. Sujétalo todo: una carga que se desplaza en una curva te puede tirar."),
            ("With a load you <b>brake longer</b> and the moped is <b>slower to react</b>. How far a load may stick out is in <b>Topic 6</b>.", "Con carga <b>frenas en más metros</b> y el ciclomotor <b>reacciona más despacio</b>. Cuánto puede sobresalir la carga está en el <b>Tema 6</b>."),
        ]),
    ))

    # ---------------------------------------------------------------- 3. preventive riding
    B.append(H2("3", "Preventive riding", "La conducción preventiva"))
    B.append(P(
        "Preventive (or defensive) riding means riding so that <b>other people’s mistakes don’t hurt you</b>: you <b>see</b> early, you <b>are seen</b>, you keep <b>space</b> around you and you <b>predict</b> what others may do. "
        "On a moped it is not optional: in a collision you always lose, even when you were in the right.",
        "La conducción preventiva (o defensiva) consiste en conducir de forma que <b>los errores de los demás no te hagan daño</b>: <b>ver</b> a tiempo, <b>ser visto</b>, mantener <b>espacio</b> a tu alrededor y <b>prever</b> lo que harán los demás. "
        "En ciclomotor no es opcional: en un choque siempre pierdes, aunque tuvieras razón."))
    B.append(H3("3.1 Seeing", "3.1 Ver"))
    B.append(TABLE(
        [T("Look", "Mirar")],
        rows([
            ("<b>Look far ahead</b>, not just at the vehicle in front, and keep your eyes <b>moving</b>: junctions, pavements, mirrors.", "<b>Mira lejos</b>, no solo al vehículo de delante, y mantén la vista <b>en movimiento</b>: cruces, aceras, espejos."),
            ("Check the <b>mirrors</b> often, and always before you slow down or change position.", "Mira los <b>espejos</b> a menudo, y siempre antes de frenar o cambiar de posición."),
            ("A mirror doesn’t show everything: before moving sideways, <b>turn your head</b> to check the <b>blind spot</b> (<i>ángulo muerto</i>).", "El espejo no lo muestra todo: antes de desplazarte, <b>gira la cabeza</b> para comprobar el <b>ángulo muerto</b>."),
        ]),
    ))
    B.append(H3("3.2 Being seen", "3.2 Ser visto"))
    B.append(TABLE(
        [T("Be seen", "Hacerse ver")],
        rows([
            ("<b>Dipped beam on</b>, by day too: on a moped it is <b>recommended</b>, not compulsory (Topic 7).", "<b>Luz de cruce encendida</b>, también de día: en ciclomotor es <b>recomendable</b>, no obligatoria (Tema 7)."),
            ("<b>Bright clothing</b> and <b>reflective</b> parts, above all at night and in rain.", "<b>Ropa de colores vivos</b> y elementos <b>reflectantes</b>, sobre todo de noche y con lluvia."),
            ("Ride where drivers <b>can see you</b> — in the mirrors of the car ahead — and <b>never stay in a blind spot</b>, above all beside a lorry or a bus (Topic 10).", "Circula donde los conductores <b>puedan verte</b> (en los espejos del coche de delante) y <b>no te quedes en un ángulo muerto</b>, sobre todo junto a un camión o un autobús (Tema 10)."),
            ("<b>Signal early</b> and clearly, and keep signalling until the manoeuvre is over.", "<b>Señaliza con antelación</b> y con claridad, y mantén la señal hasta terminar la maniobra."),
        ]),
    ))
    B.append(H3("3.3 Your space", "3.3 Tu espacio"))
    B.append(FIG(space_cushion, "Keep space all around you: a gap in front, a metre from parked cars, a place where the driver ahead sees you, an eye on the mirror and always a way out.",
                 "Mantén espacio alrededor: distancia delante, un metro con los coches aparcados, un sitio donde el conductor de delante te vea, un ojo en el espejo y siempre una salida."))
    B.append(P(
        "When traffic stops, leave room to the vehicle in front — you should see its <b>rear tyres</b> on the road — so you can get round it if it breaks down or rolls back. "
        "If you are the <b>last</b> in a queue, watch the mirror: a driver coming up behind may not have seen you.",
        "Cuando el tráfico se detiene, deja espacio con el vehículo de delante (debes ver sus <b>neumáticos traseros</b> sobre la calzada) para poder rodearlo si se avería o va hacia atrás. "
        "Si eres el <b>último</b> de una cola, vigila el espejo: quien llega por detrás puede no haberte visto."))
    B.append(H3("3.4 Predicting other people’s mistakes", "3.4 Prever los errores de los demás"))
    B.append(TABLE(
        [T("You see…", "Ves…"), T("…so you expect, and you…", "…así que esperas, y…")],
        pairs([
            (("A car waiting to <b>pull out</b> of a side road", "Un coche esperando para <b>salir</b> de una vía lateral"),
             ("that the driver <b>hasn’t seen you</b>: ease off, cover the brakes, be ready to stop or swerve.", "que el conductor <b>no te ha visto</b>: levanta el gas, prepara los frenos y estate listo para detenerte o esquivar.")),
            (("An oncoming car waiting to <b>turn left</b>", "Un coche de frente esperando para <b>girar a la izquierda</b>"),
             ("that it <b>turns across</b> your path: slow down and make sure it has seen you.", "que <b>gire cruzándose</b> en tu camino: reduce y asegúrate de que te ha visto.")),
            (("<b>Parked cars</b> with people inside", "<b>Coches aparcados</b> con gente dentro"), ("a <b>door</b> opening: keep about a metre away.", "que se abra una <b>puerta</b>: mantén un metro de separación.")),
            (("A <b>stopped bus</b>", "Un <b>autobús detenido</b>"), ("people <b>walking out in front</b> of it, or the bus <b>pulling out</b>: slow down and give way.", "gente que <b>sale por delante</b> de él, o que el autobús <b>se incorpore</b>: reduce y cede el paso.")),
            (("A <b>ball</b> or a child near the road", "Un <b>balón</b> o un niño junto a la calzada"), ("a <b>child</b> running after it: slow down and be ready to stop.", "un <b>niño</b> que sale detrás: reduce y prepárate para detenerte.")),
        ]),
        widths=["38%", "62%"],
    ))
    B.append(BOX("trap", "Having priority doesn’t protect you", "Tener prioridad no te protege", [
        ("Being in the right does not stop a car that hasn’t seen you. <b>Ease off and be ready</b>: never assume the others will do what they should.",
         "Tener razón no detiene a un coche que no te ha visto. <b>Levanta el gas y estate preparado</b>: no des por hecho que los demás harán lo que deben."),
    ]))

    # ---------------------------------------------------------------- 4. vulnerable users
    B.append(H2("4", "Vulnerable road users", "Los usuarios vulnerables"))
    B.append(P(
        "The law calls <b>vulnerable</b> (<i>usuarios vulnerables</i>) those who, because of how they travel or their age or physical condition, are <b>more likely to be hurt</b> in an accident: "
        "<b>pedestrians</b> — above all <b>children</b>, <b>older people</b> and people with a <b>disability</b> or reduced mobility — <b>cyclists</b>, <b>VMP</b> users, and <b>moped and motorcycle riders and their passengers</b>. "
        "You are one of them, and next to a pedestrian or a cyclist you are also the stronger one.",
        "La ley llama <b>usuarios vulnerables</b> a quienes, por cómo se desplazan o por su edad o condición física, tienen <b>más riesgo de sufrir lesiones</b> en un accidente: "
        "los <b>peatones</b> (sobre todo <b>menores</b>, <b>personas mayores</b> y personas con <b>discapacidad</b> o movilidad reducida), los <b>ciclistas</b>, los usuarios de <b>VMP</b> y los <b>conductores y pasajeros de motocicletas y ciclomotores</b>. "
        "Tú eres uno de ellos y, junto a un peatón o un ciclista, eres además el más fuerte."))
    B.append(TABLE(
        [T("Who", "Quién"), T("What to do", "Qué hacer")],
        pairs([
            (("<b>Children</b>", "<b>Niños</b>"), ("Unpredictable and hard to see between cars: slow down near <b>schools, parks</b> and bus stops; a ball means a child.",
                                                  "Imprevisibles y difíciles de ver entre coches: reduce cerca de <b>colegios, parques</b> y paradas; un balón anuncia un niño.")),
            (("<b>Older people</b>, people with reduced mobility", "<b>Personas mayores</b>, con movilidad reducida"),
             ("They cross <b>slowly</b> and may misjudge your speed or not hear you: let them <b>finish crossing</b>, even if your light has turned green.",
              "Cruzan <b>despacio</b> y pueden calcular mal tu velocidad o no oírte: déjales <b>terminar de cruzar</b>, aunque tu semáforo se haya puesto en verde.")),
            (("<b>Pedestrians</b> in general", "<b>Peatones</b> en general"), ("Give way at <b>crossings</b> and when you turn into a street they are crossing (Topic 4).", "Cede el paso en los <b>pasos de peatones</b> y al girar hacia una calle que estén cruzando (Tema 4).")),
            (("<b>Cyclists</b> and <b>VMP</b> users", "<b>Ciclistas</b> y usuarios de <b>VMP</b>"),
             ("They wobble and turn suddenly: overtake leaving at least <b>1.5 m</b> to the side, and in town keep at least <b>5 m</b> behind a cyclist in your lane (Topics 3 and 5).",
              "Se desvían y giran de repente: adelanta dejando al menos <b>1,5 m</b> de separación lateral y, en poblado, mantén al menos <b>5 m</b> con el ciclista que va delante en tu carril (Temas 3 y 5).")),
        ]),
        widths=["26%", "74%"],
    ))
    B.append(BOX("key", "Sharing the road", "Convivencia vial", [
        ("<b>Respect</b>, <b>patience</b> and <b>responsibility</b>: give way when you must, forgive other people’s mistakes, never answer aggression, and don’t use a pavement or a bike lane as a shortcut.",
         "<b>Respeto</b>, <b>paciencia</b> y <b>responsabilidad</b>: cede cuando debas, perdona los errores ajenos, no respondas a la agresividad y no uses la acera ni el carril bici como atajo."),
    ]))

    # ---------------------------------------------------------------- 5. efficient and quiet riding
    B.append(H2("5", "Efficient and quiet riding", "Conducción eficiente y silenciosa"))
    B.append(TABLE(
        [T("To use less fuel or battery and pollute less", "Para gastar menos combustible o batería y contaminar menos")],
        rows([
            ("<b>Smooth throttle</b> and a <b>steady speed</b>: no sharp acceleration or late braking. <b>Anticipate</b> — ease off early when you see a red light or a queue.",
             "<b>Gas suave</b> y <b>velocidad constante</b>: sin acelerones ni frenazos. <b>Anticípate</b>: levanta el gas pronto cuando veas un semáforo en rojo o una cola."),
            ("For stops of <b>more than about a minute</b>, switch the engine off (your course); not for stops of a few seconds.", "En paradas de <b>más de un minuto</b>, apaga el motor (tu curso); no en paradas de pocos segundos."),
            ("The right <b>tyre pressure</b> and the <b>maintenance</b> the manufacturer sets: under-inflated tyres use more and wear sooner.", "La <b>presión de neumáticos</b> correcta y el <b>mantenimiento</b> que marca el fabricante: con poca presión se gasta más y se desgastan antes."),
            ("<b>No needless weight</b> or drag: an empty top case or a big screen you don’t need cost fuel. Don’t alter the bodywork or the exhaust.", "<b>Sin peso</b> ni resistencias inútiles: un baúl vacío o una cúpula grande que no necesitas gastan. No modifiques la carrocería ni el escape."),
        ]),
    ))
    B.append(BOX("trap", "Noise is pollution too", "El ruido también contamina", [
        ("Riding with an <b>open exhaust</b> (<i>escape libre</i>), without its silencer, is <b>prohibited</b> on every road (RGC art. 7). Noise or fumes over the limits: the agents can fine you and <b>immobilise</b> the moped (Topic 9).",
         "Circular con <b>escape libre</b>, sin silenciador, está <b>prohibido</b> en todas las vías (art. 7 del RGC). Ruido o humos por encima de los límites: los agentes pueden denunciar e <b>inmovilizar</b> el ciclomotor (Tema 9)."),
        ("<b>Revving</b> the engine while stopped, or a resonator exhaust, is <b>needless noise</b> — a nuisance above all at night — and can be fined.", "<b>Acelerar en vacío</b> estando parado, o un escape resonador, es <b>ruido innecesario</b> (una molestia, sobre todo de noche) y se puede sancionar."),
        ("The <b>horn</b>: only to avoid an accident or, out of town, to warn that you are about to overtake; never needlessly or for long (RGC art. 110).", "El <b>claxon</b>: solo para evitar un accidente o, fuera de poblado, para avisar de que vas a adelantar; nunca sin motivo ni de forma prolongada (art. 110 del RGC)."),
    ]))
    B.append(P("An <b>electric moped</b> gives off no fumes where you ride and makes almost no noise — which means pedestrians may not hear you coming: watch out for them.",
               "Un <b>ciclomotor eléctrico</b> no echa humos donde circula y apenas hace ruido, lo que significa que los peatones pueden no oírte llegar: tenlo en cuenta."))

    # ---------------------------------------------------------------- 6. protective gear
    B.append(H2("6", "Protective gear", "El equipo de protección"))
    B.append(P("What you <b>must</b> wear is in <b>Topic 6</b>; in short:", "Lo que es <b>obligatorio</b> llevar está en el <b>Tema 6</b>; en resumen:"))
    B.append(TABLE(
        [T("Item", "Elemento"), T("Rule on a moped", "Norma en ciclomotor")],
        pairs([
            (("<b>Helmet</b>", "<b>Casco</b>"), ("Every road, rider and passenger: <b>approved</b> (UNECE R22) and <b>fastened</b>.", "En todas las vías, conductor y pasajero: <b>homologado</b> (UNECE R22) y <b>abrochado</b>.")),
            (("<b>Gloves</b>", "<b>Guantes</b>"), ("<b>Interurban roads</b>, since 1 October 2026; advised in town.", "En <b>vías interurbanas</b>, desde el 1 de octubre de 2026; recomendables en ciudad.")),
            (("<b>Closed shoes</b>", "<b>Calzado cerrado</b>"), ("Every road: covering the whole foot.", "En todas las vías: que cubra todo el pie.")),
            (("<b>Belts</b>", "<b>Cinturones</b>"), ("In a light quadricycle that has them.", "En el cuatriciclo ligero que los tenga.")),
        ]),
        widths=["24%", "76%"],
    ))
    B.append(FIG(helmet_types, "The full-face helmet protects the face and chin best; a modular is ridden with the chin bar closed; an open-face helmet leaves the face bare.",
                 "El casco integral es el que mejor protege cara y barbilla; el modular se lleva con la mentonera cerrada; el abierto deja la cara al aire."))
    B.append(TABLE(
        [T("The helmet", "El casco")],
        rows([
            ("<b>Approved</b>: look for the <b>UNECE R22</b> label. The right <b>size</b>: snug, it must not move when you shake your head.", "<b>Homologado</b>: busca la etiqueta <b>UNECE R22</b>. De tu <b>talla</b>: ajustado, no debe moverse al sacudir la cabeza."),
            ("The <b>strap fastened</b> and tight — an unfastened helmet comes off in a fall.", "La <b>correa abrochada</b> y ajustada: un casco sin abrochar sale despedido en una caída."),
            ("<b>Replace it after a hard knock</b> or a fall, even if you see no damage: the inside may be crushed. Don’t paint it or use solvents on it.", "<b>Cámbialo tras un golpe fuerte</b> o una caída, aunque no veas daños: el interior puede estar aplastado. No lo pintes ni uses disolventes."),
            ("A <b>clean, unscratched visor</b>; a <b>dark</b> visor only by day.", "La <b>pantalla limpia y sin arañazos</b>; una pantalla <b>oscura</b>, solo de día."),
        ]),
    ))
    B.append(BOX("key", "The rest of the gear", "El resto del equipo", [
        ("A <b>jacket and trousers</b> made for riding, with <b>protectors</b> at shoulders, elbows, back and knees; a <b>back protector</b> or an <b>airbag vest</b>.", "<b>Chaqueta y pantalón</b> de moto, con <b>protecciones</b> en hombros, codos, espalda y rodillas; un <b>protector de espalda</b> o un <b>chaleco airbag</b>."),
        ("<b>Boots</b> that cover the ankle, and <b>gloves</b> also in town: in a fall the hands go down first.", "<b>Botas</b> que cubran el tobillo, y <b>guantes</b> también en ciudad: en una caída, las manos son lo primero que toca el suelo."),
        ("<b>Bright</b> and <b>reflective</b> clothing, and <b>rain gear</b> that lets you keep moving freely.", "Ropa de colores <b>vivos</b> y <b>reflectante</b>, y un <b>traje de lluvia</b> que te deje moverte con libertad."),
    ]))

    # ---------------------------------------------------------------- 7. traps
    B.append(H2("7", "Classic exam traps", "Trampas clásicas del examen"))
    B.append(BOX("trap", "Read twice", "Lee dos veces", [
        ("Automatic scooter: <b>right lever front</b>, <b>left lever rear</b>. With gears: rear brake = <b>right foot</b>, left lever = clutch.", "Scooter automático: <b>maneta derecha, delantero</b>; <b>izquierda, trasero</b>. Con marchas: freno trasero = <b>pie derecho</b>; maneta izquierda = embrague."),
        ("Emergency: <b>both brakes</b>, <b>60–70 % front</b>, upright. Locked wheel: <b>release and brake again</b>.", "Emergencia: <b>los dos frenos</b>, <b>60–70 % delante</b>, recto. Rueda bloqueada: <b>soltar y volver a frenar</b>."),
        ("Brake <b>before</b> the bend, on the straight; inside, gentle throttle and <b>eyes on the exit</b>.", "Frenar <b>antes</b> de la curva, en la recta; dentro, gas suave y <b>vista en la salida</b>."),
        ("Balance is hardest at <b>low speed</b>; the gyroscopic effect helps from about <b>30 km/h</b>. Very slow: a touch of the <b>rear</b> brake.", "El equilibrio es más difícil <b>despacio</b>; el efecto giroscópico ayuda desde unos <b>30 km/h</b>. Muy despacio: un toque de freno <b>trasero</b>."),
        ("Mopeds <b>never side by side</b>; only bicycles ride two abreast. Groups: subgroups of <b>3–4</b>, the <b>least experienced in front</b>.", "Ciclomotores <b>nunca en paralelo</b>; solo las bicicletas van de a dos. Grupos: subgrupos de <b>3–4</b>, los <b>menos experimentados delante</b>."),
        ("Passenger: braking <b>longer</b>, acceleration <b>weaker</b>, rear locks <b>less</b>, <b>more pressure</b> in the rear tyre; they lean <b>with</b> you.", "Pasajero: frenada <b>más larga</b>, aceleración <b>menor</b>, la trasera se bloquea <b>menos</b>, <b>más presión</b> atrás; se inclina <b>contigo</b>."),
        ("Load <b>low and central</b>; the top case for light things; <b>nothing on the handlebar</b>.", "Carga <b>baja y centrada</b>; el baúl para lo ligero; <b>nada en el manillar</b>."),
        ("Mirror, then <b>turn your head</b>: the blind spot isn’t in the mirror.", "Espejo y después <b>girar la cabeza</b>: el ángulo muerto no sale en el espejo."),
        ("Moped riders are <b>vulnerable users</b>, like pedestrians and cyclists. Let a pedestrian <b>finish crossing</b>.", "Los conductores de ciclomotor son <b>usuarios vulnerables</b>, como peatones y ciclistas. Deja que el peatón <b>termine de cruzar</b>."),
        ("<b>Open exhaust</b>: prohibited. Revving while stopped: needless noise.", "<b>Escape libre</b>: prohibido. Acelerar en vacío: ruido innecesario."),
        ("<b>Full-face</b> protects most. <b>Replace</b> the helmet after a hard knock, even without visible damage.", "El <b>integral</b> es el que más protege. <b>Cambia</b> el casco tras un golpe fuerte, aunque no se vean daños."),
    ]))

    # ---------------------------------------------------------------- 8. numbers
    B.append(H2("8", "Key numbers on one page", "Números clave en una página"))
    B.append(TABLE(
        [T("Item", "Concepto"), T("Number", "Cifra")],
        [
            [T("Emergency braking: front / rear", "Frenada de emergencia: delantera / trasera"), T("60–70 % / 30–40 %", "60–70 % / 30–40 %")],
            [T("Speed from which the gyroscopic effect helps balance", "Velocidad a partir de la cual el efecto giroscópico ayuda al equilibrio"), T("about 30 km/h", "unos 30 km/h")],
            [T("Riders in each subgroup", "Conductores por subgrupo"), T("3 or 4", "3 o 4")],
            [T("Gap in front: town / open road", "Distancia delante: ciudad / carretera"), T("2 s / 3 s, +1 s in bad conditions", "2 s / 3 s, +1 s con malas condiciones")],
            [T("Distance from parked cars (doors)", "Separación con coches aparcados (puertas)"), T("about 1 m", "un metro")],
            [T("Side gap when overtaking a cyclist", "Separación lateral al adelantar a un ciclista"), T("at least 1.5 m", "al menos 1,5 m")],
            [T("Gap behind a cyclist in your lane, in town", "Distancia tras un ciclista en tu carril, en poblado"), T("at least 5 m", "al menos 5 m")],
            [T("Switch the engine off when stopped for more than", "Apagar el motor en paradas de más de"), T("about 1 minute", "un minuto")],
            [T("Gloves compulsory on interurban roads since", "Guantes obligatorios en vías interurbanas desde"), T("1 October 2026", "1 de octubre de 2026")],
        ],
        widths=["62%", "38%"],
        cls="small",
    ))
    return B


# ------------------------------------------------------------------------------------------
# The PDF self-test reuses twelve questions from the page's question bank. The correct option is placed in
# turn at A, B and C so the answer key is not always the same letter.
QUIZ_IDS = ["ba2", "bk1", "bk4", "bn2", "bn3", "gr1", "ca3", "pv2", "pv6", "vu2", "ec2", "eq1"]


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
    ("Reglamento General de Circulación (RD 1428/2003): art. 7 (noise, open exhaust), art. 36 (shoulder; riding side by side), art. 110 (horn), art. 118 (helmet and protective equipment) — consolidated text",
     "https://www.boe.es/buscar/act.php?id=BOE-A-2003-23514"),
    ("Real Decreto 518/2026 (reform in force 1 October 2026: art. 118 on helmets, gloves and closed shoes; art. 36)", "https://www.boe.es/buscar/doc.php?id=BOE-A-2026-13889"),
    ("Ley sobre Tráfico, Circulación de Vehículos a Motor y Seguridad Vial (RDL 6/2015), annex I.86 (vulnerable road users)", "https://www.boe.es/buscar/act.php?id=BOE-A-2015-11722"),
    ("DGT, Fichas de seguimiento de la enseñanza de la conducción, Permiso AM (2023): the AM theory syllabus", "https://www.dgt.es/export/sites/web-DGT/.galleries/downloads/nuestros_servicios/para-colaboradores-y-empresas/autoescuelas/CUADERNILLO-FORMACION-DGT-AM.pdf"),
]

GLOSSARY = [
    ("scooter automático · ciclomotor con marchas", "automatic scooter · geared moped"),
    ("maneta · puño del acelerador · embrague", "lever · throttle grip · clutch"),
    ("caballete · pata de cabra", "centre stand · side stand"),
    ("plataforma · reposapiés", "floorboard · footrests"),
    ("frenada de emergencia · bloqueo de rueda", "emergency braking · wheel lock"),
    ("freno combinado (CBS) · ABS", "linked brakes (CBS) · ABS"),
    ("freno motor", "engine brake"),
    ("efecto giroscópico", "gyroscopic effect"),
    ("trayectoria · fuerza centrífuga", "line · centrifugal force"),
    ("en posición paralela · en hilera · en columna de a dos", "side by side · in single file · two abreast"),
    ("a horcajadas · asidero", "astride · grab rail"),
    ("fluctuación", "wobble"),
    ("baúl · portaequipajes", "top case · luggage rack"),
    ("conducción preventiva (defensiva)", "preventive (defensive) riding"),
    ("ángulo muerto", "blind spot"),
    ("usuarios vulnerables · convivencia vial", "vulnerable road users · sharing the road"),
    ("conducción eficiente", "efficient riding"),
    ("escape libre · acelerar en vacío", "open exhaust · revving while stopped"),
    ("casco integral · modular · abierto (jet)", "full-face · modular · open-face (jet) helmet"),
    ("mentonera · pantalla · correa", "chin bar · visor · strap"),
    ("chaleco airbag · protector de espalda", "airbag vest · back protector"),
]
