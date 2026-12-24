# -*- coding: utf-8 -*-
"""Category AM, Topic 10 content (accidents and risk factors), bilingual. Every text is a (EN, ES) pair.

The sections follow the risk-factor list of the DGT's AM syllabus ("factores de riesgo": inexperience on two wheels,
decision-making, visibility and blind spots, bad weather, unsuitable speed, alcohol and drugs, illness and medicines,
sleep and fatigue, distractions, the state of the road) and its "accidentalidad de los ciclomotores", told from the seat
of a moped. What is about mopeds — who is vulnerable, blind spots, a moped's reaction metres, the alcohol limit of a
rider under 18, earphones and intercoms in the helmet, slippery surfaces — is written here. The texts that are the same
for every driver (how speed, fatigue, sleep, medicines, phones, alcohol and drugs act on you, the testing procedure and
its fines, grip, fog, wind and sun) are taken from Category B, Topic 10 and Category A1/A2, Topic 10, so one correction
reaches every page.

The rules come from the Ley sobre Tráfico (RDL 6/2015: art. 14 alcohol and drugs, art. 80 fines, art. 82 liability,
annex I.86 vulnerable users, annex II points), the Reglamento General de Circulación (RD 1428/2003: art. 18 as amended
by RD 518/2026 in force 1 October 2026, arts. 20–28 alcohol and drug tests, art. 48 speed) and the Penal Code
(arts. 379 and 383), as they stand in December 2026. Accident figures are the DGT's 2025 balance, quoted as published.
"""

from blocks import T, H2, H3, P, E, FIG, TABLE, BOX  # noqa: F401
from ..b10 import content as B10
from ..a10 import content as A10
from ..a10.content import _pick
from .diagrams import risk_factors, blind_spots, reaction_metres, drowsy_clock, bac_curve, upright_low_grip

MOP = ("On a moped", "En ciclomotor")


def rows(pairs):
    return [[T(a, b)] for a, b in pairs]


def blocks():
    b10 = B10.blocks()
    a10 = A10.blocks()
    B = []

    # ---------------------------------------------------------------- how to use
    B.append(BOX("key", "What this topic is really about", "De qué va realmente este tema", [
        ("Why moped riders get hurt and how to avoid it: <b>inexperience</b> and how you <b>decide</b>, <b>being seen</b> (blind spots), <b>speed</b>, <b>fatigue</b>, <b>illness and medicines</b>, "
         "<b>distractions</b>, <b>alcohol and drugs</b>, and the <b>road surface and the weather</b>.",
         "Por qué se lesionan los conductores de ciclomotor y cómo evitarlo: la <b>inexperiencia</b> y la <b>toma de decisiones</b>, <b>ver y ser visto</b> (ángulos muertos), la <b>velocidad</b>, la <b>fatiga</b>, "
         "las <b>enfermedades y los medicamentos</b>, las <b>distracciones</b>, el <b>alcohol y las drogas</b>, y el <b>estado de la vía y la meteorología</b>."),
        ("The exam loves: the <b>human factor 70–90 %</b>, the <b>reaction time 0.75 s</b> and stopping distance (rain <b>×2</b>, ice <b>×10</b>), breaks <b>every 2 hours or 200 km</b>, "
         "<b>0.0 alcohol under 18</b> (then 0.15 mg/l in the first two years), the <b>phone</b> (6 points) and <b>earphones</b> (3 points), and <b>crossing slippery spots upright</b>.",
         "El examen pregunta sobre todo: el <b>factor humano 70–90 %</b>, el <b>tiempo de reacción de 0,75 s</b> y la distancia de detención (lluvia <b>×2</b>, hielo <b>×10</b>), los descansos <b>cada 2 horas o 200 km</b>, "
         "la <b>tasa 0,0 para menores</b> (después 0,15 mg/l los dos primeros años), el <b>móvil</b> (6 puntos) y los <b>auriculares</b> (3 puntos), y <b>pasar enderezado</b> por las zonas deslizantes."),
        ("The texts that are the same for every driver come from <b>Category B, Topic 10</b> and <b>Category A1/A2, Topic 10</b>. What is special about a moped is flagged <b>“On a moped”</b>. "
         "Spanish exam terms are in <i>italics</i>, and a glossary closes the topic.",
         "Los textos comunes a todos los conductores proceden del <b>Tema 10 del permiso B</b> y del <b>Tema 10 de los permisos A1/A2</b>. Lo propio del ciclomotor va marcado <b>«En ciclomotor»</b>. "
         "Al final hay un glosario español–inglés."),
    ]))

    # ---------------------------------------------------------------- 1. moped accidents
    B.append(H2("1", "Moped accidents: causes and consequences", "La accidentalidad de los ciclomotores"))
    B.append(P(
        "The law counts moped riders and their passengers among the <b>vulnerable road users</b> (<i>usuarios vulnerables</i>), together with pedestrians, cyclists, VMP users and motorcyclists: "
        "because of how they travel, they are <b>more likely to be injured</b> in an accident, and their injuries are <b>more serious</b>. A moped has <b>no bodywork</b>: in a crash your body takes the blow, "
        "and the <b>head</b> is what kills — which is why the <b>helmet</b>, fastened, is the single most important piece of safety equipment.",
        "La ley incluye a los conductores y pasajeros de ciclomotor entre los <b>usuarios vulnerables</b> de la vía, junto con peatones, ciclistas, usuarios de VMP y motoristas: "
        "por cómo se desplazan, tienen <b>más riesgo de sufrir lesiones</b> en un accidente, y estas son <b>más graves</b>. El ciclomotor <b>no tiene carrocería</b>: en un choque el golpe lo recibe el cuerpo, "
        "y lo que mata es la lesión en la <b>cabeza</b>; por eso el <b>casco</b>, bien abrochado, es el elemento de seguridad más importante."))
    B.append(P(
        "In <b>2025</b>, <b>1,775</b> people died on Spanish roads and <b>9,888</b> were hospitalised (DGT annual balance). <b>28 %</b> of the deaths happened in <b>towns</b>, and there <b>81 %</b> of those who died were "
        "vulnerable users. Mopeds are mostly an urban vehicle, so the town is where a moped rider is most at risk.",
        "En <b>2025</b> murieron <b>1.775</b> personas en las vías españolas y <b>9.888</b> fueron hospitalizadas (balance anual de la DGT). El <b>28 %</b> de los fallecidos lo fue en <b>vías urbanas</b>, y allí el <b>81 %</b> "
        "de los fallecidos eran usuarios vulnerables. El ciclomotor es sobre todo un vehículo urbano: la ciudad es donde más riesgo corre quien lo conduce."))
    B.append(_pick(b10, "3.1.4", "table", "What to know"))
    B.append(TABLE(
        [T("Where and when", "Dónde y cuándo"), T("Most dangerous", "Más peligrosos")],
        [
            [T("<b>Places</b>", "<b>Lugares</b>"),
             T("More accidents with victims happen in <b>towns</b> (intersections, vehicles turning across you, doors, pedestrians); more people <b>die</b> on <b>interurban roads</b>, where speeds are higher.",
               "Hay <b>más accidentes con víctimas en vías urbanas</b> (intersecciones, vehículos que giran y te cortan el paso, puertas, peatones); hay <b>más fallecidos en vías interurbanas</b>, donde se circula más deprisa.")],
            [T("<b>Times</b>", "<b>Momentos</b>"),
             T("<b>Going to and coming back from school or work</b>; <b>weekends and holidays</b>; <b>at night and in the early hours</b> (<i>madrugada</i>), often after going out with friends.",
               "<b>Ida y vuelta del centro de estudios o del trabajo</b>; <b>fines de semana y vacaciones</b>; <b>de noche y de madrugada</b>, muchas veces después de salir con amigos.")],
        ],
        widths=["16%", "84%"],
    ))
    B.append(FIG(risk_factors, "Accidents rarely have a single cause. The human factor is behind 70–90 % of them; the road and its surroundings 10–35 %; the vehicle 4–13 %.",
                 "Los accidentes casi nunca tienen una sola causa. El factor humano está detrás del 70–90 %; la vía y su entorno, del 10–35 %; el vehículo, del 4–13 %."))
    B.append(_pick(b10, "4.1 The human", "box", "The driver’s most frequent"))

    # ---------------------------------------------------------------- 2. inexperience and decisions
    B.append(H2("2", "Inexperience and decision-making", "La inexperiencia y la toma de decisiones"))
    B.append(_pick(b10, "3.2 ", "p", "Young drivers are"))
    B.append(_pick(b10, "3.2 ", "table", "Question"))
    B.append(BOX("key", f"{MOP[0]}: what a new rider still has to learn", f"{MOP[1]}: lo que un conductor novel aún tiene que aprender", [
        ("<b>Balance and control</b> at low speed, in bends and when braking — using <b>both brakes</b> together, smoothly.", "El <b>equilibrio y el control</b> a baja velocidad, en curva y al frenar, usando <b>los dos frenos</b> a la vez y con suavidad."),
        ("<b>Reading traffic</b>: judging the speed and the gap of other vehicles, and guessing what they are about to do.", "<b>Leer el tráfico</b>: calcular la velocidad y la distancia de los demás y prever lo que van a hacer."),
        ("<b>Reading the surface</b>: spotting gravel, paint, metal covers or oil before you are on them.", "<b>Leer el firme</b>: ver la gravilla, la pintura, las tapas metálicas o el aceite antes de pisarlos."),
        ("Experience comes with time and practice. Until it does, <b>ride within your limits</b>, keep a <b>margin</b>, and don’t let friends set your speed.", "La experiencia llega con tiempo y práctica. Mientras tanto, <b>conduce dentro de tus límites</b>, guarda <b>margen</b> y no dejes que los amigos marquen tu velocidad."),
    ]))
    B.append(H3("2.1 How you decide", "2.1 Cómo se toma una decisión"))
    B.append(P(
        "Every move in traffic is a small chain: you <b>perceive</b> what is happening, you <b>predict</b> what it may lead to, you <b>decide</b> what to do, and you <b>act</b>. The time from perceiving to acting is your "
        "<b>reaction time</b>. Most accidents begin with a mistake in the first links — <b>not seeing</b> something, or <b>misjudging</b> it — rather than with a lack of riding skill.",
        "Cada maniobra es una pequeña cadena: <b>percibes</b> lo que ocurre, <b>prevés</b> a qué puede llevar, <b>decides</b> qué hacer y <b>actúas</b>. El tiempo que va de percibir a actuar es el "
        "<b>tiempo de reacción</b>. La mayoría de los accidentes empiezan con un fallo en los primeros pasos (<b>no ver</b> algo o <b>valorarlo mal</b>), no por falta de habilidad."))
    B.append(TABLE(
        [T("Step", "Paso"), T("What it means on a moped", "Qué significa en ciclomotor")],
        [
            [T("<b>Perceive</b>", "<b>Percibir</b>"),
             T("About <b>90 %</b> of the information comes through the <b>eyes</b>. Look <b>far ahead</b>, check the <b>mirrors</b> often, and <b>turn your head</b> before any sideways move: the mirrors leave gaps.",
               "Cerca del <b>90 %</b> de la información llega por la <b>vista</b>. Mira <b>a lo lejos</b>, revisa los <b>retrovisores</b> con frecuencia y <b>gira la cabeza</b> antes de cualquier desplazamiento lateral: los espejos dejan huecos.")],
            [T("<b>Predict</b>", "<b>Prever</b>"),
             T("Ask “what could happen?”: the car at the junction may pull out; a door may open; a pedestrian may step out between parked cars; the bus may leave the stop.",
               "Pregúntate «¿qué puede pasar?»: el coche del cruce puede salir; una puerta puede abrirse; un peatón puede salir entre coches aparcados; el autobús puede arrancar de la parada.")],
            [T("<b>Decide</b>", "<b>Decidir</b>"),
             T("Choose your <b>speed, position and gap</b> in time. When in doubt, <b>don’t</b>: wait, slow down, let the other go.",
               "Elige a tiempo la <b>velocidad, la posición y la distancia</b>. Ante la duda, <b>abstente</b>: espera, reduce, deja pasar al otro.")],
            [T("<b>Act</b>", "<b>Actuar</b>"),
             T("<b>Signal in advance</b>, then move <b>smoothly</b>: no sudden swerves, no weaving between vehicles.", "<b>Señaliza con antelación</b> y maniobra con <b>suavidad</b>: sin bandazos ni zigzags entre vehículos.")],
        ],
        widths=["16%", "84%"],
    ))

    # ---------------------------------------------------------------- 3. seeing and being seen
    B.append(H2("3", "Seeing and being seen", "Ver y ser visto"))
    B.append(P(
        "A moped is <b>narrow and small</b>: other drivers see it late, and they often <b>misjudge its speed and distance</b>. The classic moped crash is a car that <b>turns across your path</b> or <b>pulls out</b> of a side road "
        "because its driver “looked but didn’t see”. Every large vehicle, and every car, also has <b>blind spots</b> (<i>ángulos muertos</i>): zones its mirrors don’t show.",
        "El ciclomotor es <b>estrecho y pequeño</b>: los demás lo ven tarde y suelen <b>calcular mal su velocidad y su distancia</b>. El accidente típico es un coche que <b>gira y te corta el paso</b> o que <b>sale</b> de una vía lateral "
        "porque su conductor «miró pero no vio». Además, cualquier vehículo grande, y cualquier turismo, tiene <b>ángulos muertos</b>: zonas que sus espejos no muestran."))
    B.append(FIG(blind_spots, "A car hides you just behind and beside it; a lorry or bus hides you all along its right side and right in front of or behind it.",
                 "Un turismo no te ve justo detrás y a su lado; un camión o un autobús no te ve a lo largo de todo su lado derecho ni justo delante o detrás de él."))
    B.append(TABLE(
        [T("Where you are hard to see", "Dónde cuesta verte"), T("What to do", "Qué hacer")],
        [
            [T("<b>Beside or just behind a car</b>", "<b>Al lado o justo detrás de un turismo</b>"),
             T("Don’t stay there: drop back, or pass <b>decisively</b>.", "No te quedes ahí: retrásate o adelanta <b>con decisión</b>.")],
            [T("<b>Beside a lorry or bus</b>, above all on its <b>right</b>", "<b>Junto a un camión o autobús</b>, sobre todo a su <b>derecha</b>"),
             T("Never squeeze along its right side at a junction — it may <b>turn right</b> across you. Stay behind it, far enough to see its mirrors.",
               "Nunca te metas por su derecha en un cruce: puede <b>girar a la derecha</b> y cortarte el paso. Quédate detrás, a una distancia desde la que veas sus espejos.")],
            [T("<b>At junctions</b>", "<b>En las intersecciones</b>"),
             T("Expect the car waiting to turn or to pull out <b>not to have seen you</b>: slow down and keep your fingers <b>ready on the brakes</b>.",
               "Cuenta con que el coche que espera para girar o salir <b>no te ha visto</b>: reduce y lleva los dedos <b>preparados sobre los frenos</b>.")],
            [T("<b>Past parked cars</b>", "<b>Junto a coches aparcados</b>"),
             T("Leave about a <b>door’s width</b> (about 1 m): a door may open, a pedestrian may step out, a car may pull out.", "Deja cerca de <b>una puerta de separación</b> (alrededor de 1 m): puede abrirse una puerta, salir un peatón o arrancar un coche.")],
        ],
        widths=["30%", "70%"],
    ))
    B.append(BOX("key", f"{MOP[0]}: how to be seen", f"{MOP[1]}: cómo hacerte ver", [
        ("Ride with the <b>dipped beam on by day</b>. For a moped it is <b>recommended, not compulsory</b> (Topic 7) — but it makes you visible much sooner.",
         "Circula con la <b>luz de cruce encendida de día</b>. En ciclomotor es <b>recomendable, no obligatoria</b> (Tema 7), pero hace que te vean mucho antes."),
        ("Wear <b>bright or reflective</b> clothing and helmet; at night, reflective elements make the difference.", "Lleva ropa y casco de colores <b>vivos o reflectantes</b>; de noche, los elementos reflectantes marcan la diferencia."),
        ("Choose a <b>position in the lane</b> where drivers can see you in their mirrors, not hidden behind a van or in a blind spot. <b>Signal early</b>.",
         "Elige una <b>posición en el carril</b> en la que los demás te vean por sus espejos, no oculto detrás de una furgoneta ni en un ángulo muerto. <b>Señaliza con antelación</b>."),
        ("A mirror rule: if you can’t see the <b>driver’s face</b> in their mirror, they can’t see you.", "Una regla de espejo: si no ves la <b>cara del conductor</b> en su retrovisor, él no te ve a ti."),
    ]))
    B.append(_pick(b10, "3.1.4", "box", "If you ride a moped"))

    # ---------------------------------------------------------------- 4. speed
    B.append(H2("4", "Unsuitable speed", "La velocidad inadecuada"))
    B.append(_pick(b10, "4.1.1", "table", "Speed and the driver"))
    B.append(_pick(b10, "4.1.1", "box", "Remember"))
    B.append(TABLE(
        [T("Term", "Concepto"), T("Meaning", "Significado")],
        [
            [T("<b>Reaction time</b>", "<b>Tiempo de reacción</b>"),
             T("From <b>perceiving</b> something to <b>responding</b>: normally half a second to a second, <b>typically 0.75 s</b>. It grows with <b>fatigue</b> and sleepiness, <b>alcohol, drugs</b> and some <b>medicines</b>, "
               "<b>distractions</b>, illness, stress and <b>heat</b>.",
               "Desde que se <b>percibe</b> algo hasta que se <b>responde</b>: normalmente entre medio y un segundo, <b>habitual 0,75 s</b>. Aumenta con la <b>fatiga</b> y la somnolencia, el <b>alcohol, las drogas</b> y algunos <b>medicamentos</b>, "
               "las <b>distracciones</b>, la enfermedad, el estrés y el <b>calor</b>.")],
            [T("<b>Reaction distance</b>", "<b>Distancia de reacción</b>"), T("What you cover <b>during the reaction time</b>, before you even touch the brake.", "Lo que se recorre <b>durante el tiempo de reacción</b>, antes incluso de tocar el freno.")],
            [T("<b>Braking distance</b>", "<b>Distancia de frenado</b>"),
             T("From <b>applying the brakes</b> to <b>stopping</b>. It depends on the <b>speed</b>, the <b>mass</b> (a passenger or a load make it longer), your <b>technique</b> (both brakes), the moped’s <b>condition</b> (tyres, brakes, suspension), "
               "the <b>surface</b> and the <b>weather</b> (rain <b>×2</b>, snow or ice <b>×10</b>).",
               "Desde que se <b>accionan los frenos</b> hasta que el vehículo <b>se detiene</b>. Depende de la <b>velocidad</b>, la <b>masa</b> (un pasajero o una carga la alargan), la <b>técnica</b> (los dos frenos), el <b>estado</b> del ciclomotor (neumáticos, frenos, suspensión), "
               "el <b>firme</b> y la <b>meteorología</b> (lluvia <b>×2</b>, nieve o hielo <b>×10</b>).")],
            [T("<b>Stopping distance</b>", "<b>Distancia de detención</b>"), T("From <b>seeing the obstacle</b> to stopping: <b>reaction distance + braking distance</b>.", "Desde que se <b>ve el obstáculo</b> hasta detenerse: <b>distancia de reacción + distancia de frenado</b>.")],
        ],
        widths=["24%", "76%"],
    ))
    B.append(FIG(reaction_metres, "At 45 km/h you cover 12.5 m every second: about 9 m before you even touch the brake if you are alert, about 19 m if tiredness, alcohol or the phone double your reaction time.",
                 "A 45 km/h recorres 12,5 m cada segundo: unos 9 m antes de tocar el freno si vas atento, unos 19 m si el cansancio, el alcohol o el móvil duplican tu tiempo de reacción."))
    B.append(BOX("key", f"{MOP[0]}: 45 km/h is a ceiling, not a target", f"{MOP[1]}: 45 km/h es un techo, no un objetivo", [
        ("A moped may never go faster than <b>45 km/h</b>, on any road. Lower limits come first: in town, <b>30 km/h</b> on streets with <b>one lane in each direction</b>, and <b>20 km/h</b> where road and pavement are at the same level (Topic 4).",
         "Un ciclomotor nunca puede superar los <b>45 km/h</b>, en ninguna vía. Antes mandan los límites más bajos: en poblado, <b>30 km/h</b> en las vías con <b>un único carril por sentido</b>, y <b>20 km/h</b> en las de plataforma única de calzada y acera (Tema 4)."),
        ("<b>Unsuitable</b> speed is not only speeding: going at the limit in rain, at night, in heavy traffic, near a school or on gravel is too fast.",
         "La velocidad <b>inadecuada</b> no es solo superar el límite: ir al máximo con lluvia, de noche, con mucho tráfico, junto a un colegio o sobre gravilla también es ir demasiado rápido."),
        ("Ride at a speed at which you can <b>stop within the distance you can see to be clear</b>.", "Circula a una velocidad que te permita <b>detenerte dentro del espacio que ves libre</b>."),
    ]))

    # ---------------------------------------------------------------- 5. fatigue, sleep, heat and cold
    B.append(H2("5", "Sleep and fatigue", "El sueño y la fatiga"))
    B.append(_pick(b10, "4.1.2", "p", "<b>Fatigue</b>, together with sleep"))
    B.append(_pick(b10, "4.1.2", "table", "Main effects of fatigue"))
    B.append(TABLE(
        [T("Fatigue comes from…", "La fatiga aparece o aumenta debido…"), T("Circumstances", "Circunstancias")],
        [
            [T("<b>The rider</b>", "<b>Al conductor</b>"),
             T("Little experience; <b>riding for long periods without proper breaks</b> (the main cause); having slept little or badly; bad posture; riding ill (even with a cold) or after alcohol; stress.",
               "Poca experiencia; <b>conducir mucho tiempo sin descansar</b> o descansando mal (principal causa); haber dormido poco o mal; posturas inadecuadas; conducir enfermo (incluso resfriado) o tras beber alcohol; el estrés.")],
            [T("<b>The road</b>", "<b>A la vía y entorno</b>"), T("Heavy traffic and hold-ups; a poor surface; unfamiliar roads; bad weather.", "Mucho tráfico y retenciones; firme en mal estado; vías poco conocidas; climatología adversa.")],
            [T("<b>The moped</b>", "<b>Al vehículo</b>"), T("Poor condition (suspension, steering, lights); wind, noise and vibration.", "Mal estado (suspensión, dirección, alumbrado); el viento, el ruido y las vibraciones.")],
        ],
        widths=["22%", "78%"],
    ))
    B.append(_pick(b10, "4.1.2", "table", "Why drowsiness raises the risk"))
    B.append(FIG(drowsy_clock, "Drowsiness strikes hardest in the early hours (3–5 h) and early afternoon (14–16 h). Stop at least every 2 hours or 200 km, for 20–30 minutes.",
                 "La somnolencia aprieta de madrugada (3–5 h) y a primera hora de la tarde (14–16 h). Para como mínimo cada 2 horas o 200 km, de 20 a 30 minutos."))
    B.append(BOX("key", f"{MOP[0]}: against fatigue and drowsiness", f"{MOP[1]}: contra la fatiga y el sueño", [
        ("Watch for the first <b>signs</b> (yawning, heavy eyes, stiff neck). If they appear, <b>stop somewhere safe and rest</b>: nothing else works.",
         "Atento a los primeros <b>síntomas</b> (bostezos, párpados pesados, cuello rígido). Si aparecen, <b>para en un lugar seguro y descansa</b>: es lo único que funciona."),
        ("Rest <b>at least every 2 hours or 200 km</b>, for <b>20–30 minutes</b>. At moped speeds you reach the <b>2 hours</b> long before the 200 km.",
         "Descansa <b>como máximo cada 2 horas o 200 km</b>, de <b>20 a 30 minutos</b>. A la velocidad de un ciclomotor llegas a las <b>2 horas</b> mucho antes que a los 200 km."),
        ("On two wheels the <b>wind, noise, vibration, cold and heat</b> tire you sooner than in a car.", "Sobre dos ruedas, el <b>viento, el ruido, las vibraciones, el frío y el calor</b> cansan antes que en un coche."),
    ]))
    B.append(TABLE(
        [T("Heat and cold", "Calor y frío"), T("What they do", "Qué provocan"), T("On a moped", "En ciclomotor")],
        [
            [T("<b>Heat</b>", "<b>Calor</b>"),
             T("Longer reaction time, more mistakes, more fatigue, sleepiness and irritability.", "Más tiempo de reacción, más errores, más fatiga, sueño e irritabilidad."),
             T("Drink <b>water</b> often, avoid heavy meals, and wear light, ventilated gear <b>with its protections</b> — never ride in shorts and sandals.",
               "Bebe <b>agua</b> a menudo, evita comidas copiosas y lleva equipación ligera y ventilada <b>con sus protecciones</b>: nunca en pantalón corto y sandalias.")],
            [T("<b>Cold</b>", "<b>Frío</b>"),
             T("Numb hands and feet, slower reactions, rougher use of the controls.", "Manos y pies entumecidos, reacciones más lentas, manejo más brusco de los mandos."),
             T("<b>Gloves</b>, warm and windproof clothing; stop to warm up.", "<b>Guantes</b>, ropa de abrigo y cortavientos; para a calentarte.")],
        ],
        widths=["14%", "40%", "46%"],
    ))

    # ---------------------------------------------------------------- 6. illness, medicines, distractions
    B.append(H2("6", "Illness, medicines and distractions", "Enfermedades, medicamentos y distracciones"))
    B.append(_pick(a10, "2.4", "p", "Illnesses and medicines"))
    B.append(_pick(b10, "4.1.3", "table", "Medicines: not everyone"))
    B.append(_pick(b10, "4.1.3", "table", "Pictogram"))
    B.append(H3("6.1 Distractions", "6.1 Las distracciones"))
    B.append(_pick(b10, "4.1.5", "p", "Distractions are"))
    B.append(_pick(b10, "4.1.5", "table", "Using the mobile phone"))
    B.append(TABLE(
        [T(f"{MOP[0]}: devices", f"{MOP[1]}: dispositivos"), T("Rule", "Norma"), T("Points", "Puntos")],
        [
            [T("<b>Phone held in the hand</b> while riding", "<b>Móvil sujeto con la mano</b> mientras conduces"), T("Prohibited, also when stopped at a red light. 200 €.", "Prohibido, también detenido en un semáforo. 200 €."), T("<b>6</b>", "<b>6</b>")],
            [T("<b>Earphones or headphones</b>, or a <b>phone wedged inside the helmet</b>", "<b>Auriculares o cascos de audio</b>, o el <b>móvil metido dentro del casco</b>"),
             T("Prohibited: they take your attention and your hearing. 200 €.", "Prohibido: restan atención y oído. 200 €."), T("<b>3</b>", "<b>3</b>")],
            [T("<b>Working the sat-nav by hand</b> while riding", "<b>Manipular el navegador</b> mientras conduces"), T("Prohibited. Set the route <b>before</b> moving off, or stop to change it. 200 €.", "Prohibido. Programa la ruta <b>antes</b> de salir o detente para cambiarla. 200 €."), T("<b>3</b>", "<b>3</b>")],
            [T("<b>Wireless intercom built into the helmet</b>", "<b>Intercomunicador inalámbrico integrado en el casco</b>"),
             T("Allowed if <b>certified or approved</b> and used <b>only to talk to others or to navigate</b>, without affecting your safety.",
               "Permitido si está <b>certificado u homologado</b> y se usa <b>solo para intercomunicarse o navegar</b>, sin afectar a la seguridad."), T("—", "—")],
        ],
        widths=["34%", "54%", "12%"],
    ))
    B.append(BOX("trap", "Earphones are not an intercom", "Los auriculares no son un intercomunicador", [
        ("Music in earphones under the helmet is an offence (3 points), even at low volume. The only thing allowed in the helmet is a <b>certified wireless device built in</b>, for <b>intercom or navigation</b>.",
         "Llevar música con auriculares bajo el casco es infracción (3 puntos), aunque sea a poco volumen. Lo único permitido en el casco es un <b>dispositivo inalámbrico certificado integrado</b>, para <b>intercomunicación o navegación</b>."),
        ("A sat-nav or a phone used as one may be <b>mounted</b> on the handlebar and <b>looked at</b>, but not <b>handled</b> while you ride.", "El navegador, o el móvil usado como navegador, puede ir <b>sujeto</b> al manillar y <b>mirarse</b>, pero no <b>manipularse</b> mientras conduces."),
    ]))

    # ---------------------------------------------------------------- 7. alcohol and drugs
    B.append(H2("7", "Alcohol and drugs", "Alcohol y drogas"))
    B.append(_pick(b10, "4.1.6 Alcohol", "p", "Alcohol makes an accident"))
    B.append(_pick(b10, "4.1.6 Alcohol", "table", "What alcohol changes"))
    B.append(_pick(b10, "4.1.6 Alcohol", "p", "The <b>blood alcohol level</b>"))
    B.append(_pick(b10, "4.1.6 Alcohol", "table", "Driver"))
    B.append(BOX("trap", f"{MOP[0]}: which limit is yours?", f"{MOP[1]}: ¿qué tasa es la tuya?", [
        ("<b>Under 18</b>: <b>0.0</b> — no alcohol at all, on any vehicle. A 16-year-old with 0.05 mg/l is over the limit.",
         "<b>Menor de 18 años</b>: <b>0,0</b>, nada de alcohol, en cualquier vehículo. Un chico de 16 años con 0,05 mg/l supera la tasa."),
        ("<b>From 18</b>, during the <b>first two years</b> after getting your licence: <b>0.15 mg/l</b> in air (0.3 g/l in blood).", "<b>Desde los 18</b>, durante los <b>dos primeros años</b> desde que obtuviste el permiso: <b>0,15 mg/l</b> en aire (0,3 g/l en sangre)."),
        ("After that: <b>0.25 mg/l</b> in air (0.5 g/l in blood). Being under a limit does not make you safe: the only safe level is <b>0</b>.", "Después: <b>0,25 mg/l</b> en aire (0,5 g/l en sangre). Estar por debajo no te hace seguro: la única tasa segura es <b>0</b>."),
    ]))
    B.append(_pick(b10, "4.1.6 Alcohol", "box", "You can’t fool"))
    B.append(_pick(b10, "4.1.6 Alcohol", "fig", bac_curve))
    B.append(_pick(b10, "4.1.6 Alcohol", "table", "Effects depend on"))
    B.append(_pick(b10, "4.1.7 Drugs", "p", "Driving on public roads is <b>prohibited</b>"))
    B.append(_pick(b10, "4.1.7 Drugs", "table", "Drug"))
    B.append(H3("7.1 Alcohol, drugs and the law", "7.1 Tratamiento legal del alcohol y las drogas"))
    B.append(_pick(b10, "4.1.8", "table", "Step"))
    B.append(_pick(b10, "4.1.8", "table", "Result"))
    B.append(P(
        "The 1,000 € fine also applies to anyone fined for alcohol in the <b>previous year</b>. In <b>serious cases</b> it is a <b>crime</b> and can mean prison: over <b>0.60 mg/l</b> in air (1.2 g/l in blood), riding under the influence "
        "of alcohol or drugs, or <b>refusing the tests</b>. If the rider is <b>under 18</b>, the <b>parents or guardians</b> answer jointly for the fine (Topic 9).",
        "La multa de 1.000 € se aplica también a quien ya fue sancionado por alcohol en el <b>año anterior</b>. En los <b>casos graves</b> es <b>delito</b> y puede acarrear prisión: más de <b>0,60 mg/l</b> en aire (1,2 g/l en sangre), conducir bajo la influencia "
        "del alcohol o de las drogas, o <b>negarse a las pruebas</b>. Si el conductor es <b>menor de 18</b>, sus <b>padres o tutores</b> responden solidariamente de la multa (Tema 9)."))

    # ---------------------------------------------------------------- 8. road and weather
    B.append(H2("8", "The state of the road and the weather", "El estado de la vía y la meteorología"))
    B.append(_pick(b10, "4.3 ", "p", "So that driving"))
    B.append(_pick(b10, "4.3 ", "table", "Grip"))
    B.append(TABLE(
        [T(f"{MOP[0]}: slippery spots", f"{MOP[1]}: zonas deslizantes"), T("What to do", "Qué hacer")],
        [
            [T("<b>Painted markings</b> and <b>zebra crossings</b>, <b>metal covers</b> and <b>manholes</b>", "<b>Marcas viales</b> y <b>pasos de peatones</b>, <b>tapas metálicas</b> y <b>alcantarillas</b>"),
             T("Very slippery when <b>wet</b>. Slow down <b>before</b> them, cross them <b>upright</b>, and don’t brake, accelerate or lean on them.",
               "Muy deslizantes con el suelo <b>mojado</b>. Reduce <b>antes</b>, pasa <b>enderezado</b> y no frenes, aceleres ni inclines encima de ellas.")],
            [T("<b>Tram or train rails</b>", "<b>Raíles de tranvía o de tren</b>"),
             T("Cross them as close to a <b>right angle</b> as you can, upright; never ride <b>along</b> them — the wheel can drop into the groove.",
               "Crúzalos lo más <b>perpendicular</b> posible, enderezado; nunca circules <b>a lo largo</b> de ellos: la rueda puede meterse en la ranura.")],
            [T("<b>Gravel, sand, mud or wet leaves</b>", "<b>Gravilla, arena, barro u hojas mojadas</b>"),
             T("Common at bend exits, near building works and in autumn. Slow down before them and cross them upright, with no sudden moves.",
               "Frecuentes a la salida de las curvas, junto a obras y en otoño. Reduce antes y pásalas enderezado, sin movimientos bruscos.")],
            [T("<b>Oil or diesel stains</b>", "<b>Manchas de aceite o gasoil</b>"),
             T("Typical at <b>roundabouts</b>, <b>bus stops</b>, <b>petrol stations</b> and junctions; a rainbow sheen on a wet road gives them away.",
               "Típicas en <b>glorietas</b>, <b>paradas de autobús</b>, <b>gasolineras</b> e intersecciones; con el suelo mojado las delatan los reflejos de colores.")],
            [T("<b>Cobbles, potholes and ruts</b>", "<b>Adoquines, baches y roderas</b>"), T("Less grip and sudden jolts: slow down and hold the handlebar firmly.", "Menos agarre y golpes bruscos: reduce y sujeta el manillar con firmeza.")],
        ],
        widths=["34%", "66%"],
    ))
    B.append(FIG(upright_low_grip, "Where grip is low, slow down before you reach it and cross it with the moped as upright as possible, at a right angle to the road surface.",
                 "Donde hay baja adherencia, reduce antes de llegar y pasa con el ciclomotor lo más enderezado posible, formando un ángulo recto con el pavimento."))
    B.append(H3("8.1 Bad weather", "8.1 Condiciones climatológicas adversas"))
    B.append(TABLE(
        [T("Weather", "Meteorología"), T(f"{MOP[0]}: what to do", f"{MOP[1]}: qué hacer")],
        [
            [T("<b>Rain</b> — most dangerous with the <b>first drops</b>", "<b>Lluvia</b>: más peligrosa con las <b>primeras gotas</b>"),
             T("The first drops mix with dust and oil into a very slippery film. <b>Slow down</b>, <b>brake earlier and more gently</b> (braking distance can <b>double</b>), keep more distance, <b>lean less</b> in bends "
               "and stay off markings, covers and cobbles. Drops and mist on the <b>visor</b> blur your view; don’t use <b>main beam</b> — the wet road reflects it back.",
               "Las primeras gotas forman con el polvo y el aceite una película muy deslizante. <b>Reduce</b>, <b>frena antes y con más suavidad</b> (la distancia de frenado puede <b>duplicarse</b>), aumenta la distancia, <b>inclina menos</b> en las curvas "
               "y evita marcas, tapas y adoquines. Las gotas y el vaho en la <b>visera</b> empeoran la visión; no uses la <b>luz de carretera</b>: la calzada mojada la refleja.")],
            [T("<b>Puddles and aquaplaning</b>", "<b>Charcos y aquaplaning</b>"),
             T("At too high a speed the tyre <b>floats on the water</b> and stops obeying steering and brakes — worst with <b>worn tyres</b> and on <b>two wheels</b>. Avoid puddles: they hide potholes. "
               "After riding through water, <b>dry the brakes</b> with gentle presses.",
               "A velocidad excesiva el neumático <b>flota sobre el agua</b> y deja de obedecer a la dirección y a los frenos; peor con <b>neumáticos gastados</b> y en <b>dos ruedas</b>. Evita los charcos: esconden baches. "
               "Tras pasar por agua, <b>seca los frenos</b> con pequeñas frenadas.")],
            [T("<b>Snow and ice</b>", "<b>Nieve y hielo</b>"),
             T("<b>Ice</b> is the most dangerous: grip almost nil, stopping distance <b>×10</b>. It forms near 0 °C, at night and at dawn, on <b>bridges</b>, in <b>shade</b> and in dips. On a moped, the best advice is <b>not to ride</b>.",
               "El <b>hielo</b> es lo más peligroso: adherencia casi nula, distancia de detención <b>×10</b>. Se forma cerca de 0 °C, de noche y al amanecer, en <b>puentes</b>, <b>zonas de sombra</b> y hondonadas. En ciclomotor, lo recomendable es <b>no circular</b>.")],
        ],
        widths=["24%", "76%"],
    ))
    B.append(_pick(a10, "4.3 Fog", "table", "Weather"))
    B.append(_pick(a10, "4.3 Fog", "p", "Where strong crosswinds"))

    # ---------------------------------------------------------------- 9. traps
    B.append(H2("9", "Classic exam traps", "Trampas clásicas del examen"))
    B.append(BOX("trap", "Read twice", "Lee dos veces", [
        ("Moped riders and passengers are <b>vulnerable users</b>. The human factor causes <b>70–90 %</b> of accidents.", "Los conductores y pasajeros de ciclomotor son <b>usuarios vulnerables</b>. El factor humano causa el <b>70–90 %</b> de los accidentes."),
        ("More <b>accidents</b> in town, more <b>deaths</b> out of town.", "Más <b>accidentes</b> en ciudad, más <b>muertos</b> en carretera."),
        ("Beside a lorry, above all on its <b>right</b>, the driver cannot see you. No face in the mirror = they don’t see you.", "Junto a un camión, sobre todo a su <b>derecha</b>, el conductor no te ve. Sin cara en el espejo, no te ve."),
        ("Dipped beam by day on a moped: <b>recommended</b>, not compulsory.", "Luz de cruce de día en ciclomotor: <b>recomendable</b>, no obligatoria."),
        ("Stopping distance = <b>reaction + braking</b>. Reaction time <b>≈ 0.75 s</b>. Braking: rain <b>×2</b>, snow or ice <b>×10</b>.", "Distancia de detención = <b>reacción + frenado</b>. Tiempo de reacción <b>≈ 0,75 s</b>. Frenado: lluvia <b>×2</b>, nieve o hielo <b>×10</b>."),
        ("Breaks: <b>every 2 hours or 200 km</b>, <b>20–30 minutes</b>. Coffee doesn’t replace sleep.", "Descansos: <b>cada 2 horas o 200 km</b>, <b>20–30 minutos</b>. El café no sustituye al sueño."),
        ("The medicine pictogram <b>warns</b>, it doesn’t <b>forbid</b>: read the leaflet.", "El pictograma del medicamento <b>advierte</b>, no <b>prohíbe</b>: lee el prospecto."),
        ("Phone in the hand: <b>6</b> points. Earphones, phone in the helmet or handling the sat-nav: <b>3</b>. A certified helmet intercom: <b>allowed</b>.", "Móvil en la mano: <b>6</b> puntos. Auriculares, móvil en el casco o manipular el navegador: <b>3</b>. Intercomunicador certificado en el casco: <b>permitido</b>."),
        ("Alcohol: <b>under 18: 0</b>; first <b>2 years</b>: <b>0.15</b> mg/l; then <b>0.25</b>. Nothing fools the breathalyser.", "Alcohol: <b>menores: 0</b>; <b>2 primeros años</b>: <b>0,15</b> mg/l; después <b>0,25</b>. Nada engaña al etilómetro."),
        ("Second breath test: at least <b>10 minutes</b> after the first. Contrast analysis: <b>paid in advance</b>, refunded if negative.", "Segunda prueba: al menos <b>10 minutos</b> después de la primera. Análisis de contraste: <b>se paga antes</b> y se devuelve si es negativo."),
        ("Paint, covers, rails, gravel: slow down <b>before</b>, cross <b>upright</b>; rails at a <b>right angle</b>.", "Pintura, tapas, raíles, gravilla: reduce <b>antes</b> y pasa <b>enderezado</b>; los raíles, <b>perpendiculares</b>."),
        ("Rain: most dangerous with the <b>first drops</b>. Ice: the most dangerous of all, <b>×10</b>.", "Lluvia: más peligrosa con las <b>primeras gotas</b>. Hielo: lo más peligroso, <b>×10</b>."),
    ]))

    # ---------------------------------------------------------------- 10. numbers
    B.append(H2("10", "Key numbers on one page", "Números clave en una página"))
    B.append(TABLE(
        [T("Item", "Concepto"), T("Number", "Cifra")],
        [
            [T("Human / road / vehicle factor in accidents", "Factor humano / vía / vehículo en los accidentes"), T("70–90 % / 10–35 % / 4–13 %", "70–90 % / 10–35 % / 4–13 %")],
            [T("Information that comes through the eyes", "Información que llega por la vista"), T("about 90 %", "cerca del 90 %")],
            [T("Typical reaction time", "Tiempo de reacción habitual"), T("0.75 s (0.5–1 s)", "0,75 s (0,5–1 s)")],
            [T("Metres per second at 45 km/h", "Metros por segundo a 45 km/h"), T("12.5 m (km/h ÷ 3.6)", "12,5 m (km/h ÷ 3,6)")],
            [T("Braking distance: rain / snow or ice", "Distancia de frenado: lluvia / nieve o hielo"), T("×2 / ×10", "×2 / ×10")],
            [T("Moped maximum speed", "Velocidad máxima del ciclomotor"), T("45 km/h", "45 km/h")],
            [T("Breaks", "Descansos"), T("every 2 h or 200 km, 20–30 min", "cada 2 h o 200 km, 20–30 min")],
            [T("Drowsiness peaks", "Horas de más somnolencia"), T("3–5 h and 14–16 h", "3–5 h y 14–16 h")],
            [T("Alcohol in air: under 18 / first 2 years / general", "Alcohol en aire: menores / 2 primeros años / general"), T("0 / 0.15 / 0.25 mg/l", "0 / 0,15 / 0,25 mg/l")],
            [T("Alcohol in blood: under 18 / first 2 years / general", "Alcohol en sangre: menores / 2 primeros años / general"), T("0 / 0.3 / 0.5 g/l", "0 / 0,3 / 0,5 g/l")],
            [T("Alcohol peak after drinking", "Pico de alcoholemia tras beber"), T("30–90 minutes", "30–90 minutos")],
            [T("Between the two breath tests", "Entre las dos pruebas de alcohol"), T("at least 10 minutes", "al menos 10 minutos")],
            [T("Alcohol fines: up to twice the limit / more", "Multas por alcohol: hasta el doble / más"), T("500 €, 4 points / 1,000 €, 6 points", "500 €, 4 puntos / 1.000 €, 6 puntos")],
            [T("Alcohol crime", "Delito de alcohol"), T("over 0.60 mg/l in air (1.2 g/l in blood)", "más de 0,60 mg/l en aire (1,2 g/l en sangre)")],
            [T("Phone in the hand / earphones or handling the sat-nav", "Móvil en la mano / auriculares o manipular el navegador"), T("6 points / 3 points (200 €)", "6 puntos / 3 puntos (200 €)")],
            [T("Space to leave past parked cars", "Separación de los coches aparcados"), T("about a door’s width (≈ 1 m)", "cerca de una puerta (≈ 1 m)")],
        ],
        widths=["56%", "44%"],
        cls="small",
    ))
    return B


# ------------------------------------------------------------------------------------------
# The PDF self-test reuses twelve questions from the page's question bank. The correct option is placed in
# turn at A, B and C so the answer key is not always the same letter. Six of them have a picture.
QUIZ_IDS = ["ac1", "vs2", "vs5", "sp3", "fa2", "md4", "ds2", "al3", "al6", "lw1", "rd2", "wt2"]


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
    ("Ley sobre Tráfico, Circulación de Vehículos a Motor y Seguridad Vial (RDL 6/2015): art. 14 (alcohol and drugs; 0.0 for under-18s), art. 80 (fines), art. 82 (liability), annex I.86 (vulnerable users), annex II (points)",
     "https://www.boe.es/buscar/act.php?id=BOE-A-2015-11722"),
    ("Reglamento General de Circulación (RD 1428/2003): art. 18 (phones, earphones, helmet intercoms), arts. 20–28 (alcohol and drug tests), art. 48 (speed) — consolidated text",
     "https://www.boe.es/buscar/act.php?id=BOE-A-2003-23514"),
    ("Real Decreto 518/2026 (reform in force 1 October 2026, including RGC art. 18)", "https://www.boe.es/buscar/doc.php?id=BOE-A-2026-13889"),
    ("DGT, Balance de seguridad vial 2025 (press release, 15 October 2026)", "https://www.dgt.es/comunicacion/notas-de-prensa/20261015-balance-de-seguridad-vial-2025/"),
    ("DGT, Fichas de seguimiento de la enseñanza de la conducción, Permiso AM (2023): the AM theory syllabus", "https://www.dgt.es/export/sites/web-DGT/.galleries/downloads/nuestros_servicios/para-colaboradores-y-empresas/autoescuelas/CUADERNILLO-FORMACION-DGT-AM.pdf"),
]

GLOSSARY = [
    ("siniestralidad · accidentalidad · víctima mortal", "accident rate · fatality"),
    ("usuario vulnerable", "vulnerable road user"),
    ("factor humano · vehículo · vía", "human · vehicle · road factor"),
    ("inexperiencia · conductor novel", "inexperience · new rider"),
    ("toma de decisiones · percibir · prever", "decision-making · perceive · predict"),
    ("ángulo muerto", "blind spot"),
    ("efecto túnel", "tunnel effect (narrowed vision at speed)"),
    ("tiempo / distancia de reacción", "reaction time / distance"),
    ("distancia de frenado · de detención", "braking · stopping distance"),
    ("fatiga · somnolencia · microsueño", "fatigue · drowsiness · microsleep"),
    ("prospecto · pictograma", "patient leaflet · pictogram"),
    ("auriculares · intercomunicador", "earphones · intercom"),
    ("navegador (GPS)", "sat-nav"),
    ("tasa de alcoholemia · etilómetro", "blood alcohol level · breathalyser"),
    ("aire espirado · prueba salival", "exhaled air · saliva test"),
    ("análisis de contraste", "contrast (confirmatory) analysis"),
    ("inmovilización", "immobilisation (the vehicle may not move)"),
    ("adherencia · aquaplaning", "grip · aquaplaning"),
    ("marca vial · tapa de alcantarilla", "road marking · manhole cover"),
    ("raíles de tranvía · gravilla", "tram rails · loose gravel"),
    ("efecto pantalla · manga de viento", "screen effect · windsock"),
]
