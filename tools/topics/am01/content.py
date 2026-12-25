# -*- coding: utf-8 -*-
"""Category AM, Topic 1 content (definitions and general concepts), bilingual. Every text is a (EN, ES) pair.

The sections follow the order of Topic 1 in the B and A1/A2 courses, seen from a moped: who is a driver, how the law
sorts vehicles, which vehicles the AM permit covers, where a moped ends and a motorcycle (or a VMP, or a bicycle)
begins, and the masses. The definitions come from the Ley sobre Tráfico (RDL 6/2015, annex I) and the Reglamento
General de Vehículos (RD 2822/1998, annex II, as updated by Orden PJC/780/2025); the permit from the Reglamento General
de Conductores (RD 818/2009, arts. 4, 5 and annexes V–VI). Checked in December 2026.
"""

from blocks import T, H2, H3, P, E, FIG, TABLE, BOX  # noqa: F401
from .diagrams import tree, ladder, masses, who_is_driver, am_family


def blocks():
    B = []

    # ---------------------------------------------------------------- how to use
    B.append(BOX("key", "What this topic is really about", "De qué va realmente este tema", [
        ("The legal words every later topic uses: who is a <b>pedestrian</b> and who a <b>driver</b>, who <b>owns</b> or <b>insures</b> a vehicle, how the law sorts vehicles, "
         "and above all <b>which vehicles your AM permit lets you drive</b>: two- and three-wheeled <b>mopeds</b>, <b>light quadricycles</b> and vehicles for people with <b>reduced mobility</b>.",
         "Las palabras legales que usan todos los temas siguientes: quién es <b>peatón</b> y quién <b>conductor</b>, quién es <b>titular</b> o <b>tomador</b>, cómo clasifica la ley los vehículos "
         "y, sobre todo, <b>qué vehículos te deja conducir el permiso AM</b>: <b>ciclomotores</b> de dos y tres ruedas, <b>cuatriciclos ligeros</b> y vehículos para personas de <b>movilidad reducida</b>."),
        ("The exam asks for <b>numbers and borders</b>: <b>45 km/h</b>, <b>50 cm³</b>, <b>4 kW</b>, <b>425 kg</b>, <b>350 kg</b>, <b>25 km/h</b>, <b>15 years</b>, and which vehicles are <b>not</b> motor vehicles in law.",
         "El examen pregunta <b>cifras y fronteras</b>: <b>45 km/h</b>, <b>50 cm³</b>, <b>4 kW</b>, <b>425 kg</b>, <b>350 kg</b>, <b>25 km/h</b>, <b>15 años</b>, y qué vehículos <b>no</b> son vehículos de motor para la ley."),
    ]))
    B.append(BOX("info", "Your theory exam", "Tu examen teórico", [
        ("The AM theory test is its <b>own test</b>, not the common one that car and motorcycle candidates take: <b>20 questions</b>, about <b>one minute each</b>, and you pass with <b>2 mistakes or fewer</b> "
         "(at most 10 % of the questions). Each question has <b>three answers, one right</b>; many show a <b>picture</b> of a sign or a situation.",
         "La prueba teórica del AM es <b>propia</b>, no la común que hacen los aspirantes a coche y moto: <b>20 preguntas</b>, más o menos <b>un minuto por pregunta</b>, y se aprueba con <b>2 fallos o menos</b> "
         "(como máximo el 10 % de las preguntas). Cada pregunta tiene <b>tres respuestas y solo una es correcta</b>; muchas llevan una <b>imagen</b> de una señal o de una situación."),
        ("It covers the <b>traffic rules and signs</b>, and the <b>safety</b> of the rider, the vehicle and its load. The tests on this site follow that format: 20 questions, 2 mistakes.",
         "Trata las <b>normas y señales de circulación</b> y la <b>seguridad</b> del conductor, del vehículo y de su carga. Los tests de esta web siguen ese formato: 20 preguntas, 2 fallos."),
    ]))

    # ---------------------------------------------------------------- 1. general definitions
    B.append(H2("1", "General definitions", "Definiciones generales"))
    B.append(E(
        "Pedestrian (<i>peatón</i>)", "Peatón",
        "A person who, <b>without being a driver</b>, travels <b>on foot</b> on public roads or on private land in common use. Also pedestrians: people who <b>push or pull</b> a pram, a wheelchair or any other "
        "<b>small vehicle without a motor</b>; people who <b>walk a cycle or a two-wheeled moped</b>; and people with a disability moving <b>at walking pace in a wheelchair</b>, with or without a motor.",
        "Persona que, <b>sin ser conductor</b>, transita <b>a pie</b> por las vías o terrenos públicos o privados de uso común. También son peatones quienes <b>empujan o arrastran</b> un coche de niño, de impedido "
        "o cualquier otro <b>vehículo sin motor de pequeñas dimensiones</b>; quienes <b>conducen a pie un ciclo o un ciclomotor de dos ruedas</b>; y los impedidos que circulan <b>al paso en silla de ruedas</b>, con o sin motor.",
        tip=("Pushing your moped by hand you are a <b>pedestrian</b>; sitting on it and riding you are a <b>driver</b>. The rule names the <b>two-wheeled</b> moped: a three-wheeler or a light quadricycle is not in the list.",
             "Empujando el ciclomotor a pie eres <b>peatón</b>; montado y en marcha eres <b>conductor</b>. La norma habla del ciclomotor <b>de dos ruedas</b>: el de tres ruedas o el cuatriciclo ligero no están en la lista.")))
    B.append(E(
        "Driver (<i>conductor</i>)", "Conductor",
        "A person who handles the <b>steering</b> or is <b>in command of a vehicle</b>, or who is <b>in charge of one or more animals</b>. In a vehicle used for driving lessons, the driver is the person in charge of the "
        "<b>additional controls</b>: the instructor.",
        "Persona que <b>maneja el mecanismo de dirección o va al mando de un vehículo</b>, o <b>a cuyo cargo está un animal o animales</b>. En los vehículos de aprendizaje de la conducción, el conductor es quien está a cargo de los "
        "<b>mandos adicionales</b>: el profesor."))
    B.append(FIG(who_is_driver, "On foot, walking a two-wheeled moped or a bicycle, or in a wheelchair at walking pace: pedestrian. Riding, in charge of an animal, or the instructor of a learner: driver.",
                 "A pie, llevando a pie un ciclomotor de dos ruedas o una bici, o en silla de ruedas al paso: peatón. Montado, a cargo de un animal o el profesor de autoescuela: conductor."))
    B.append(TABLE(
        [T("Term", "Concepto"), T("Who it is", "Quién es")],
        [
            [T("<b>Vehicle owner</b> (<i>titular del vehículo</i>)", "<b>Titular del vehículo</b>"), T("The person in whose name the vehicle is <b>entered in the official register</b>.", "La persona <b>a cuyo nombre figura inscrito el vehículo</b> en el registro oficial.")],
            [T("<b>Policyholder</b> (<i>tomador</i>)", "<b>Tomador</b>"), T("The person who <b>takes out the compulsory insurance</b> with the insurer.", "La persona que <b>contrata el seguro obligatorio</b> del vehículo con la aseguradora.")],
            [T("<b>Habitual driver</b> (<i>conductor habitual</i>)", "<b>Conductor habitual</b>"),
             T("A licence holder who, <b>with their consent</b>, is declared to the vehicle register by the owner (or long-term lessee) because they are the one who <b>drives the vehicle most often</b>. "
               "A moped bought by a parent and ridden by a 15-year-old is a typical case.",
               "Persona con permiso de conducir que, <b>con su consentimiento</b>, es declarada al Registro de Vehículos por el titular (o el arrendatario a largo plazo) por ser quien <b>maneja el vehículo con más frecuencia</b>. "
               "El ciclomotor que compran los padres y conduce un hijo de 15 años es un caso típico.")],
        ],
        widths=["30%", "70%"],
    ))
    B.append(TABLE(
        [T("Term", "Concepto"), T("Definition", "Definición")],
        [
            [T("<b>Vehicle</b>", "<b>Vehículo</b>"), T("A machine able to travel on public roads, or on private land in common use.", "Aparato apto para circular por las vías o terrenos públicos o privados de uso común.")],
            [T("<b>Motor vehicle</b> (<i>vehículo de motor</i>)", "<b>Vehículo de motor</b>"),
             T("A vehicle with a <b>motor for its propulsion</b>. <b>Not</b> motor vehicles: <b>mopeds</b>, trams, vehicles for people with reduced mobility, pedal-assist bicycles and personal mobility vehicles (VMP).",
               "Vehículo provisto de <b>motor para su propulsión</b>. <b>Se excluyen</b>: los <b>ciclomotores</b>, los tranvías, los vehículos para personas de movilidad reducida, las bicicletas de pedaleo asistido y los vehículos de movilidad personal (VMP).")],
            [T("<b>Automóvil</b>", "<b>Automóvil</b>"), T("A motor vehicle normally used to <b>carry people or goods</b>, or both, or to <b>tow</b> other vehicles for that purpose. <b>Special vehicles are excluded</b>.",
                                                       "Vehículo de motor que sirve, normalmente, <b>para el transporte de personas o cosas</b>, o de ambas, o para la <b>tracción</b> de otros vehículos con ese fin. <b>Se excluyen los vehículos especiales</b>.")],
            [T("<b>Special vehicle</b> (<i>vehículo especial</i>)", "<b>Vehículo especial</b>"),
             T("Built for <b>works or services</b>, and <b>farm machinery</b>: it is <b>exempt</b> from some technical rules or <b>permanently exceeds</b> the mass or size limits.",
               "Concebido para <b>obras o servicios</b>, y la <b>maquinaria agrícola</b>: está <b>exento</b> de alguna condición técnica o <b>sobrepasa permanentemente</b> los límites de masas o dimensiones.")],
        ],
        widths=["26%", "74%"],
    ))
    B.append(BOX("trap", "A moped has an engine, yet it is not a “motor vehicle”", "El ciclomotor tiene motor, pero no es «vehículo de motor»", [
        ("The law lists the moped among the vehicles that are <b>not considered motor vehicles</b>. It still needs a <b>permit</b> (AM), a <b>registration</b>, <b>insurance</b> and an <b>ITV</b>: the label only matters where a rule speaks of “motor vehicles”.",
         "La ley pone el ciclomotor entre los vehículos <b>no considerados de motor</b>. Aun así necesita <b>permiso</b> (AM), <b>matrícula</b>, <b>seguro</b> e <b>ITV</b>: la etiqueta solo importa cuando una norma habla de «vehículos de motor»."),
    ]))

    # ---------------------------------------------------------------- 2. users and vehicles
    B.append(H2("2", "Classifying road users and vehicles", "Clasificación de usuarios y vehículos"))
    B.append(P(
        "Road users are <b>pedestrians</b>, <b>animals</b> and <b>vehicles</b>. Vehicles fall into three families: <b>without a motor</b>, <b>not considered motor vehicles</b> (they may have a motor, but the law leaves them out), "
        "and <b>motor vehicles</b>, which split into <b>automóviles</b> and <b>special vehicles</b>. Every vehicle of the AM permit sits in the <b>middle</b> family.",
        "Los usuarios son <b>peatones</b>, <b>animales</b> y <b>vehículos</b>. Los vehículos forman tres familias: <b>sin motor</b>, <b>no considerados de motor</b> (pueden tenerlo, pero la ley los excluye) "
        "y <b>de motor</b>, que se dividen en <b>automóviles</b> y <b>vehículos especiales</b>. Todos los vehículos del permiso AM están en la familia <b>del medio</b>."))
    B.append(FIG(tree, "Who is on the road, and where each vehicle family sits. Mopeds and light quadricycles are in the middle branch: vehicles with a motor that are not motor vehicles.",
                 "Quién circula por la vía y dónde encaja cada familia de vehículos. Ciclomotores y cuatriciclos ligeros están en la rama central: vehículos con motor que no son vehículos de motor."))
    B.append(TABLE(
        [T("Family", "Familia"), T("Vehicles", "Vehículos")],
        [
            [T("<b>Without a motor</b>", "<b>Sin motor</b>"), T("Cycles and bicycles, animal-drawn vehicles, trailers, semi-trailers, caravans.", "Ciclos y bicicletas, vehículos de tracción animal, remolques, semirremolques, caravanas.")],
            [T("<b>Not considered motor vehicles</b>", "<b>No considerados de motor</b>"),
             T("<b>Mopeds of two and three wheels</b>, <b>light quadricycles</b> (four-wheeled mopeds), vehicles for people with <b>reduced mobility</b>, pedal-assist bicycles (EPAC), personal mobility vehicles (VMP), trams.",
               "<b>Ciclomotores de dos y tres ruedas</b>, <b>cuatriciclos ligeros</b> (ciclomotores de cuatro ruedas), vehículos para personas de <b>movilidad reducida</b>, bicicletas de pedaleo asistido (EPAC), vehículos de movilidad personal (VMP), tranvías.")],
            [T("<b>Motor vehicles: automóviles</b>", "<b>De motor: automóviles</b>"),
             T("Motorcycles (with or without sidecar), three-wheeled vehicles, heavy quadricycles, motor cycles (L1e-A), cars, vans, lorries, buses…",
               "Motocicletas (con o sin sidecar), vehículos de tres ruedas, cuatriciclos pesados, ciclos de motor (L1e-A), turismos, furgonetas, camiones, autobuses…")],
            [T("<b>Motor vehicles: special vehicles</b>", "<b>De motor: vehículos especiales</b>"), T("Farm tractors, works machinery, tourist trains, quads approved as special vehicles…", "Tractores agrícolas, maquinaria de obras, trenes turísticos, quads homologados como vehículo especial…")],
        ],
        widths=["30%", "70%"],
    ))

    # ---------------------------------------------------------------- 3. the AM vehicles
    B.append(H2("3", "The vehicles of the AM permit", "Los vehículos del permiso AM"))
    B.append(FIG(am_family, "The four kinds of vehicle the AM permit covers. All of them are limited to 45 km/h by construction.",
                 "Los cuatro tipos de vehículo que cubre el permiso AM. Todos están limitados a 45 km/h por construcción."))
    B.append(E(
        "Moped, two or three wheels (<i>ciclomotor de dos o tres ruedas</i>)", "Ciclomotor de dos o tres ruedas",
        "A two- or three-wheeled vehicle whose <b>maximum speed by construction is no more than 45 km/h</b> and whose engine is <b>no larger than 50 cm³</b> if it burns fuel, "
        "or <b>no more than 4 kW</b> if it is electric. Mopeds are <b>registered</b> and carry a plate, but the law does <b>not</b> count them as motor vehicles.",
        "Vehículo de dos o tres ruedas cuya <b>velocidad máxima por construcción no supera los 45 km/h</b> y cuyo motor es de <b>cilindrada no superior a 50 cm³</b> si es de combustión, "
        "o de <b>potencia no superior a 4 kW</b> si es eléctrico. Los ciclomotores se <b>matriculan</b> y llevan placa, pero la ley <b>no</b> los considera vehículos de motor.",
        pills_=[T("≤ 45 km/h", "≤ 45 km/h"), T("≤ 50 cm³", "≤ 50 cm³"), T("electric: ≤ 4 kW", "eléctrico: ≤ 4 kW")],
        tip=("Both conditions at once. Go over <b>either</b> limit (more than 45 km/h <b>or</b> more than 50 cm³) and it is a <b>motorcycle</b>, which the AM permit does not cover.",
             "Las dos condiciones a la vez. Si supera <b>cualquiera</b> de los dos límites (más de 45 km/h <b>o</b> más de 50 cm³) es una <b>motocicleta</b>, que el permiso AM no cubre.")))
    B.append(E(
        "Light quadricycle, or four-wheeled moped (<i>cuatriciclo ligero</i>)", "Cuatriciclo ligero (ciclomotor de cuatro ruedas)",
        "A four-wheeled vehicle with <b>at most two seats, driver included</b>; <b>mass in running order of 425 kg or less</b> (batteries of electric ones not counted); "
        "maximum speed by construction <b>45 km/h</b>; engine up to <b>50 cm³ if spark-ignition</b> or <b>500 cm³ for other combustion engines</b>; maximum power <b>4 kW or 6 kW</b>, depending on its EU approval category.",
        "Vehículo de cuatro ruedas con <b>un máximo de dos plazas, incluida la del conductor</b>; <b>masa en orden de marcha de 425 kg o menos</b> (sin contar las baterías de los eléctricos); "
        "velocidad máxima por construcción de <b>45 km/h</b>; motor de hasta <b>50 cm³ si es de encendido por chispa</b> o de <b>500 cm³ en los demás motores de combustión</b>; potencia máxima de <b>4 kW o 6 kW</b>, según su categoría de homologación europea.",
        pills_=[T("≤ 2 seats", "≤ 2 plazas"), T("≤ 425 kg running order", "≤ 425 kg en orden de marcha"), T("≤ 45 km/h", "≤ 45 km/h")],
        tip=("Older manuals say “tare under 350 kg and 4 kW”. That changed in <b>July 2025</b> (Orden PJC/780/2025): the figure now is <b>425 kg in running order</b>.",
             "Los manuales antiguos dicen «tara inferior a 350 kg y 4 kW». Cambió en <b>julio de 2025</b> (Orden PJC/780/2025): ahora la cifra es <b>425 kg en orden de marcha</b>.")))
    B.append(E(
        "Vehicle for people with reduced mobility (<i>vehículo para personas de movilidad reducida</i>)", "Vehículo para personas de movilidad reducida",
        "A vehicle <b>designed and built specially</b> (not merely adapted) for people with a physical disability, with a <b>tare of no more than 350 kg</b>, that <b>cannot exceed 45 km/h on level ground</b>. "
        "It is not a motor vehicle in law, it is <b>not a VMP</b>, and the AM permit covers it.",
        "Vehículo <b>proyectado y construido especialmente</b> (no meramente adaptado) para personas con alguna disfunción o incapacidad física, con <b>tara no superior a 350 kg</b> y que <b>no puede superar los 45 km/h en llano</b>. "
        "No es vehículo de motor para la ley, <b>no es un VMP</b>, y el permiso AM lo cubre.",
        pills_=[T("tare ≤ 350 kg", "tara ≤ 350 kg"), T("≤ 45 km/h", "≤ 45 km/h"), T("built for the purpose", "construido a propósito")]))
    B.append(H3("3.1 The AM permit in brief", "3.1 El permiso AM, en resumen"))
    B.append(TABLE(
        [T("Question", "Pregunta"), T("Answer", "Respuesta")],
        [
            [T("What does it let you drive?", "¿Qué permite conducir?"), T("<b>Mopeds</b> of two and three wheels, <b>light quadricycles</b> and vehicles for people with <b>reduced mobility</b>.", "<b>Ciclomotores</b> de dos y tres ruedas, <b>cuatriciclos ligeros</b> y vehículos para personas de <b>movilidad reducida</b>.")],
            [T("From what age?", "¿Desde qué edad?"), T("<b>15</b> years.", "<b>15</b> años cumplidos.")],
            [T("Can it be limited?", "¿Puede estar limitado?"), T("Yes. Passed on a <b>three-wheeled moped or a light quadricycle</b>, it may be limited to those vehicles: code <b>79.02</b> on the licence. Then you may not ride a two-wheeled moped.",
                                                                  "Sí. Si se obtiene con un <b>ciclomotor de tres ruedas o un cuatriciclo ligero</b>, puede quedar limitado a esos vehículos: código <b>79.02</b> en el permiso. Entonces no se puede conducir un ciclomotor de dos ruedas.")],
            [T("Which other licences cover the same vehicles?", "¿Qué otros permisos cubren esos vehículos?"), T("<b>A1</b> includes the AM, and so do <b>A2</b> and <b>A</b>. The <b>B</b> licence also lets you drive mopeds and light quadricycles.",
                                                                                                                  "El <b>A1</b> lleva incluido el AM, y por tanto también el <b>A2</b> y el <b>A</b>. El permiso <b>B</b> también permite conducir ciclomotores y cuatriciclos ligeros.")],
            [T("Can you carry a passenger?", "¿Se puede llevar pasajero?"), T("Yes, <b>from 15</b>, if the vehicle is <b>approved for two</b> and the passenger meets the rules (Topic 6). The 2009 text of the regulation kept passengers off until 18; that limit is gone.",
                                                                               "Sí, <b>desde los 15 años</b>, si el vehículo está <b>homologado para dos</b> y el pasajero cumple las normas (Tema 6). La redacción de 2009 del reglamento no permitía pasajeros hasta los 18; ese límite ya no existe.")],
            [T("Tests", "Pruebas"), T("A <b>theory test</b> of its own (20 questions) and a <b>closed-circuit test</b> with two manoeuvres: slalom between cones at low speed and riding along a narrow strip. There is no test on open roads.",
                                     "Una <b>prueba teórica</b> propia (20 preguntas) y una <b>prueba en circuito cerrado</b> con dos maniobras: zigzag entre jalones a velocidad reducida y circular sobre una franja de anchura limitada. No hay prueba en vías abiertas.")],
        ],
        widths=["32%", "68%"],
    ))

    # ---------------------------------------------------------------- 4. neighbours
    B.append(H2("4", "Where a moped ends", "Dónde termina el ciclomotor"))
    B.append(P(
        "Below the moped there are vehicles that need <b>no permit at all</b> (the pedal-assist bicycle and the VMP); above it, the <b>motorcycle</b> and its relatives, which need an A1, A2 or A licence. "
        "The exam likes to show a vehicle and its numbers and ask what it is.",
        "Por debajo del ciclomotor hay vehículos que <b>no necesitan permiso</b> (la bicicleta de pedaleo asistido y el VMP); por encima, la <b>motocicleta</b> y sus parientes, que exigen permiso A1, A2 o A. "
        "El examen suele mostrar un vehículo con sus cifras y preguntar qué es."))
    B.append(FIG(ladder, "Speed ladder. Up to 25 km/h: VMP, pedal-assist bicycles and motor cycles. Up to 45 km/h: mopeds and light quadricycles. Over 45 km/h, or over 50 cm³: a motorcycle.",
                 "Escalera de velocidades. Hasta 25 km/h: VMP, bicicletas de pedaleo asistido y ciclos de motor. Hasta 45 km/h: ciclomotores y cuatriciclos ligeros. Más de 45 km/h, o más de 50 cm³: motocicleta."))
    B.append(TABLE(
        [T("", ""), T("EPAC", "EPAC"), T("VMP", "VMP"), T("Moped", "Ciclomotor"), T("Motorcycle", "Motocicleta")],
        [
            [T("<b>Motor</b>", "<b>Motor</b>"), T("electric ≤ 250 W, only while pedalling", "eléctrico ≤ 250 W, solo pedaleando"), T("electric only", "solo eléctrico"), T("≤ 50 cm³ or ≤ 4 kW electric", "≤ 50 cm³ o ≤ 4 kW eléctrico"), T("&gt; 50 cm³", "&gt; 50 cm³")],
            [T("<b>Speed</b>", "<b>Velocidad</b>"), T("help cuts off before 25 km/h", "la ayuda se corta antes de 25 km/h"), T("6–25 km/h by design", "6–25 km/h por diseño"), T("≤ 45 km/h", "≤ 45 km/h"), T("&gt; 45 km/h (or &gt; 50 cm³)", "&gt; 45 km/h (o &gt; 50 cm³)")],
            [T("<b>Seats</b>", "<b>Plazas</b>"), T("—", "—"), T("one", "una"), T("as approved (1 or 2)", "las homologadas (1 o 2)"), T("as approved", "las homologadas")],
            [T("<b>Motor vehicle in law?</b>", "<b>¿Vehículo de motor?</b>"), T("No", "No"), T("No", "No"), T("No", "No"), T("Yes", "Sí")],
            [T("<b>Permit</b>", "<b>Permiso</b>"), T("none", "ninguno"), T("none", "ninguno"), T("AM (or A1, A2, A, B)", "AM (o A1, A2, A, B)"), T("A1, A2 or A", "A1, A2 o A")],
        ],
        widths=["20%", "20%", "18%", "22%", "20%"],
        cls="small",
    ))
    B.append(E(
        "Motor cycle (<i>ciclo de motor</i>, EU class L1e-A)", "Ciclo de motor (clase UE L1e-A)",
        "A bicycle-type vehicle made to be pedalled, with a motor <b>stronger than an EPAC’s</b> (up to <b>1,000 W</b>) whose help cuts out at <b>25 km/h or less</b>. It is <b>not</b> on the law’s list of exclusions, "
        "so it is a <b>motor vehicle</b> and has to be registered (code <b>07</b> in the DGT register since 30 May 2026).",
        "Vehículo tipo bicicleta, concebido para pedalear, con un motor <b>más potente que el de una EPAC</b> (hasta <b>1.000 W</b>) cuya ayuda se corta a <b>25 km/h o menos</b>. <b>No</b> está en la lista de exclusiones de la ley, "
        "así que es <b>vehículo de motor</b> y hay que matricularlo (código <b>07</b> en el registro de la DGT desde el 30 de mayo de 2026).",
        pills_=[T("≤ 1,000 W", "≤ 1.000 W"), T("help cuts off at ≤ 25 km/h", "ayuda hasta ≤ 25 km/h")]))
    B.append(TABLE(
        [T("Above the moped (automóviles)", "Por encima del ciclomotor (automóviles)"), T("Definition", "Definición")],
        [
            [T("<b>Two-wheeled motorcycle</b>", "<b>Motocicleta de dos ruedas</b>"), T("Two wheels, <b>no sidecar</b>, engine <b>over 50 cm³</b> <b>and/or</b> a design speed <b>over 45 km/h</b>.", "Dos ruedas, <b>sin sidecar</b>, motor de <b>más de 50 cm³</b> <b>y/o</b> velocidad por construcción <b>superior a 45 km/h</b>.")],
            [T("<b>Motorcycle with sidecar</b>", "<b>Motocicleta con sidecar</b>"), T("<b>Three wheels, not symmetrical</b> about the long axis. Still a <b>motorcycle</b>.", "<b>Tres ruedas asimétricas</b> respecto al eje longitudinal. Sigue siendo <b>motocicleta</b>.")],
            [T("<b>Three-wheeled vehicle</b>", "<b>Vehículo de tres ruedas</b>"), T("<b>Three symmetrical wheels</b> and over 50 cm³ and/or over 45 km/h. With 45 km/h and 50 cm³ or less, the same layout is a <b>three-wheeled moped</b>.",
                                                                                     "<b>Tres ruedas simétricas</b> y más de 50 cm³ y/o más de 45 km/h. Con 45 km/h y 50 cm³ o menos, la misma disposición es un <b>ciclomotor de tres ruedas</b>.")],
            [T("<b>Heavy quadricycle</b> (<i>cuatriciclo</i>, L7e)", "<b>Cuatriciclo</b> (pesado, L7e)"), T("Four wheels that do not meet the light-quadricycle limits: up to <b>15 kW</b> and <b>450 kg</b> in running order (<b>600 kg</b> for goods). The AM permit does <b>not</b> cover it.",
                                                                                                         "Cuatro ruedas que no cumplen los límites del cuatriciclo ligero: hasta <b>15 kW</b> y <b>450 kg</b> en orden de marcha (<b>600 kg</b> si es de mercancías). No basta el AM.")],
        ],
        widths=["30%", "70%"],
    ))

    # ---------------------------------------------------------------- 5. masses
    B.append(H2("5", "Definitions about mass", "Definiciones relativas a la masa"))
    B.append(TABLE(
        [T("Term", "Concepto"), T("Definition", "Definición")],
        [
            [T("<b>Tare</b> (<i>tara</i>, empty mass)", "<b>Tara</b> o masa en vacío"), T("The vehicle with its fixed equipment and full supply of fuel, lubricant, tools and accessories, <b>without people or load</b>.", "Masa del vehículo con su equipo fijo y su dotación completa de combustible, lubricante, herramientas y accesorios, <b>sin personas ni carga</b>.")],
            [T("<b>Mass in running order</b> (<i>masa en orden de marcha</i>)", "<b>Masa en orden de marcha</b>"), T("The tare <b>plus 75 kg</b> for the driver. The light-quadricycle limit (425 kg) uses this mass.", "La tara <b>más 75 kg</b> del conductor. El límite del cuatriciclo ligero (425 kg) se mide con esta masa.")],
            [T("<b>Laden mass</b> (<i>masa en carga</i>)", "<b>Masa en carga</b>"), T("The actual mass of the vehicle <b>with its load and passengers</b>: what it weighs right now.", "Masa efectiva del vehículo <b>con su carga y pasajeros</b>: lo que pesa en ese momento.")],
            [T("<b>Maximum authorised mass</b> (MMA)", "<b>Masa máxima autorizada</b> (MMA)"), T("The <b>most the loaded vehicle may weigh</b> to be used on public roads. It is a ceiling, not the weight now.", "Lo <b>máximo que puede pesar el vehículo cargado</b> para circular por las vías públicas. Es un techo, no el peso actual.")],
        ],
        widths=["30%", "70%"],
    ))
    B.append(FIG(masses, "Tare, mass in running order (tare + 75 kg driver) and laden mass. The MMA is the ceiling the laden mass must never exceed.",
                 "Tara, masa en orden de marcha (tara + 75 kg del conductor) y masa en carga. La MMA es el techo que la masa en carga nunca puede superar."))

    # ---------------------------------------------------------------- 6. traps
    B.append(H2("6", "Classic exam traps", "Trampas clásicas del examen"))
    B.append(BOX("trap", "Read twice", "Lee dos veces", [
        ("Walking a <b>two-wheeled moped</b> = <b>pedestrian</b>. Riding it = <b>driver</b>. In charge of an <b>animal</b> = driver. In a learner vehicle, the driver is the <b>instructor</b>.",
         "Llevar a pie un <b>ciclomotor de dos ruedas</b> = <b>peatón</b>. Montado = <b>conductor</b>. A cargo de un <b>animal</b> = conductor. En autoescuela, el conductor es el <b>profesor</b>."),
        ("<b>Not</b> motor vehicles: mopeds, light quadricycles, trams, reduced-mobility vehicles, EPAC and VMP. The <b>motor cycle</b> (L1e-A) <b>is</b> one.",
         "<b>No</b> son vehículos de motor: ciclomotores, cuatriciclos ligeros, tranvías, vehículos de movilidad reducida, EPAC y VMP. El <b>ciclo de motor</b> (L1e-A) <b>sí</b> lo es."),
        ("Moped: ≤ 45 km/h <b>and</b> ≤ 50 cm³ (≤ 4 kW electric). Motorcycle: &gt; 50 cm³ <b>and/or</b> &gt; 45 km/h.", "Ciclomotor: ≤ 45 km/h <b>y</b> ≤ 50 cm³ (≤ 4 kW eléctrico). Motocicleta: &gt; 50 cm³ <b>y/o</b> &gt; 45 km/h."),
        ("Light quadricycle: <b>425 kg in running order</b>, <b>two seats</b> at most. “350 kg tare” is the old figure.", "Cuatriciclo ligero: <b>425 kg en orden de marcha</b> y <b>dos plazas</b> como máximo. «350 kg de tara» es la cifra antigua."),
        ("<b>350 kg tare</b> is still right for the <b>reduced-mobility vehicle</b>, and it must be <b>built</b> for it, not adapted.", "<b>350 kg de tara</b> sigue siendo la cifra del <b>vehículo de movilidad reducida</b>, que debe estar <b>construido</b> para ello, no adaptado."),
        ("Sidecar = three <b>asymmetric</b> wheels, still a <b>motorcycle</b>. Three <b>symmetric</b> wheels with 45 km/h and 50 cm³ = <b>three-wheeled moped</b>.",
         "Sidecar = tres ruedas <b>asimétricas</b>, sigue siendo <b>motocicleta</b>. Tres ruedas <b>simétricas</b> con 45 km/h y 50 cm³ = <b>ciclomotor de tres ruedas</b>."),
        ("AM: from <b>15</b>; code <b>79.02</b> = only three-wheeled mopeds and light quadricycles; <b>A1</b> includes AM; a passenger is allowed from 15 if the vehicle is approved for two.",
         "AM: desde los <b>15</b>; código <b>79.02</b> = solo ciclomotores de tres ruedas y cuatriciclos ligeros; el <b>A1</b> incluye el AM; se puede llevar pasajero desde los 15 si el vehículo está homologado para dos."),
        ("Tare: <b>no people, no load</b>. Running order: tare + <b>75 kg</b>. Laden mass: <b>with</b> passengers and load. MMA: the legal ceiling.",
         "Tara: <b>sin personas ni carga</b>. Orden de marcha: tara + <b>75 kg</b>. Masa en carga: <b>con</b> pasajeros y carga. MMA: el techo legal."),
    ]))

    # ---------------------------------------------------------------- 7. numbers
    B.append(H2("7", "Key numbers on one page", "Números clave en una página"))
    B.append(TABLE(
        [T("Item", "Concepto"), T("Number", "Cifra")],
        [
            [T("AM permit: minimum age", "Permiso AM: edad mínima"), T("15 years", "15 años")],
            [T("AM theory test", "Prueba teórica AM"), T("20 questions; pass with ≤ 2 mistakes", "20 preguntas; aprobado con ≤ 2 fallos")],
            [T("Moped, 2 or 3 wheels", "Ciclomotor de 2 o 3 ruedas"), T("≤ 45 km/h; ≤ 50 cm³ (≤ 4 kW electric)", "≤ 45 km/h; ≤ 50 cm³ (≤ 4 kW eléctrico)")],
            [T("Light quadricycle", "Cuatriciclo ligero"), T("≤ 45 km/h; ≤ 2 seats; ≤ 425 kg in running order; ≤ 4 or 6 kW", "≤ 45 km/h; ≤ 2 plazas; ≤ 425 kg en orden de marcha; ≤ 4 o 6 kW")],
            [T("Reduced-mobility vehicle", "Vehículo de movilidad reducida"), T("tare ≤ 350 kg; ≤ 45 km/h on the flat", "tara ≤ 350 kg; ≤ 45 km/h en llano")],
            [T("VMP", "VMP"), T("6–25 km/h by design; one seat; electric", "6–25 km/h por diseño; una plaza; eléctrico")],
            [T("Pedal-assist bicycle (EPAC)", "Bicicleta de pedaleo asistido (EPAC)"), T("≤ 250 W; help cuts off before 25 km/h", "≤ 250 W; la ayuda se corta antes de 25 km/h")],
            [T("Motor cycle (L1e-A)", "Ciclo de motor (L1e-A)"), T("≤ 1,000 W; help cuts off at ≤ 25 km/h; a motor vehicle", "≤ 1.000 W; ayuda hasta ≤ 25 km/h; vehículo de motor")],
            [T("Motorcycle", "Motocicleta"), T("&gt; 50 cm³ and/or &gt; 45 km/h", "&gt; 50 cm³ y/o &gt; 45 km/h")],
            [T("Heavy quadricycle (L7e)", "Cuatriciclo pesado (L7e)"), T("≤ 15 kW; ≤ 450 kg in running order (600 kg goods)", "≤ 15 kW; ≤ 450 kg en orden de marcha (600 kg mercancías)")],
            [T("Mass in running order", "Masa en orden de marcha"), T("tare + 75 kg", "tara + 75 kg")],
        ],
        widths=["44%", "56%"],
        cls="small",
    ))
    return B


# ------------------------------------------------------------------------------------------
# The PDF self-test reuses twelve questions from the page's question bank, four of them with their picture. The correct
# option is placed in turn at A, B and C so the answer key is not always the same letter.
QUIZ_IDS = ["pe2", "vd3", "us2", "am1", "am6", "am8", "mp1", "mp4", "mp10", "nb2", "nb7", "ms2"]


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
    ("Ley sobre Tráfico, Circulación de Vehículos a Motor y Seguridad Vial (RDL 6/2015), annex I: definitions — consolidated text", "https://www.boe.es/buscar/act.php?id=BOE-A-2015-11722"),
    ("Reglamento General de Vehículos (RD 2822/1998), annex II — consolidated text", "https://www.boe.es/eli/es/rd/1998/12/23/2822/con"),
    ("Orden PJC/780/2025 (BOE 23-07-2025): updates annexes II and IX of the Reglamento General de Vehículos (light quadricycle)", "https://www.boe.es/boe/dias/2025/07/23/pdfs/BOE-A-2025-15231.pdf"),
    ("Orden PJC/528/2026 (BOE 29-05-2026): code 07 for the “ciclo de motor”", "https://www.boe.es/boe/dias/2026/05/29/pdfs/BOE-A-2026-11580.pdf"),
    ("Reglamento General de Conductores (RD 818/2009), arts. 4, 5 and 12, annexes I, V and VI — consolidated text", "https://www.boe.es/buscar/act.php?id=BOE-A-2009-9481"),
    ("DGT, Fichas de seguimiento de la enseñanza de la conducción, Permiso AM (2023)", "https://www.dgt.es/export/sites/web-DGT/.galleries/downloads/nuestros_servicios/para-colaboradores-y-empresas/autoescuelas/CUADERNILLO-FORMACION-DGT-AM.pdf"),
    ("DGT, Maniobras para permisos AM", "https://www.dgt.es/nuestros-servicios/permisos-de-conducir/maniobras-am/index.html"),
    ("DGT, Viaja seguro en ciclomotor", "https://www.dgt.es/muevete-con-seguridad/viaja-seguro/en-ciclomotor/index.html"),
    ("Reglamento (UE) 168/2013 (L-category vehicles: L1e, L2e, L6e, L7e)", "https://eur-lex.europa.eu/eli/reg/2013/168/oj"),
]

GLOSSARY = [
    ("peatón", "pedestrian"),
    ("conductor", "driver"),
    ("titular del vehículo", "registered owner"),
    ("tomador del seguro", "policyholder"),
    ("conductor habitual", "habitual driver"),
    ("vehículo de motor", "motor vehicle"),
    ("automóvil", "motor vehicle for people or goods (special vehicles excluded)"),
    ("vehículo especial", "special vehicle (works, services, farm machinery)"),
    ("ciclomotor", "moped"),
    ("cuatriciclo ligero", "light quadricycle (four-wheeled moped)"),
    ("vehículo para personas de movilidad reducida", "vehicle for people with reduced mobility"),
    ("vehículo de movilidad personal (VMP)", "personal mobility vehicle (e-scooter, etc.)"),
    ("bicicleta de pedaleo asistido (EPAC)", "pedal-assist bicycle"),
    ("ciclo de motor", "motor cycle (bicycle-type, up to 1,000 W)"),
    ("motocicleta", "motorcycle"),
    ("sidecar", "sidecar"),
    ("velocidad máxima por construcción", "maximum speed by construction (design speed)"),
    ("cilindrada", "engine capacity"),
    ("tara", "tare, empty mass"),
    ("masa en orden de marcha", "mass in running order"),
    ("masa en carga", "laden mass"),
    ("masa máxima autorizada (MMA)", "maximum authorised mass"),
    ("homologado", "type-approved"),
    ("prueba de control de conocimientos", "theory test"),
    ("circuito cerrado", "closed circuit (off-road test area)"),
]
