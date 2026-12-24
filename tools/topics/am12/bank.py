# -*- coding: utf-8 -*-
"""Question bank for Category AM, Topic 12 (riding techniques). In every question the FIRST option is the correct one
(the page shuffles options when it shows them). Ids must be unique and must not start with "ai".
fig= gives a question its picture (a drawing from diagrams.py), shown above the question as in the real exam."""

from . import diagrams as D

BANK = []


def Q(qid, tag, en, es, opts, why_en, why_es, fig=None):
    q = {
        "id": qid, "tag": tag,
        "q": {"en": en, "es": es},
        "o": [{"en": a, "es": b} for a, b in opts],
        "why": {"en": why_en, "es": why_es},
    }
    if fig:
        q["fig"] = fig
    BANK.append(q)


# tag -> section number, names, recap bullets, typical confusion
TAGS = {
    "balance": dict(sec=1, en="Moving off, position and balance", es="Iniciar la marcha, postura y equilibrio",
        recap=[("Off the stand holding the handlebar, a brake on; mirror and a head check before pulling out.", "Bajar del caballete sujetando el manillar y con un freno; espejo y mirar por encima del hombro antes de incorporarse."),
               ("Relaxed, arms slightly bent, firm grip without tension, eyes far ahead.", "Relajado, brazos algo flexionados, agarre firme sin tensión, vista lejos."),
               ("Balance is hardest at low speed; the gyroscopic effect helps from about 30 km/h.", "El equilibrio es más difícil a baja velocidad; el efecto giroscópico ayuda desde unos 30 km/h."),
               ("Very slow: a touch of rear brake, steady throttle, feet on the floorboard.", "Muy despacio: un toque de freno trasero, gas constante y pies en la plataforma.")],
        trap=("Looking down at the front wheel to keep your balance.", "Mirar la rueda delantera para mantener el equilibrio.")),
    "brake": dict(sec=1, en="Braking", es="El frenado",
        recap=[("Scooter: right lever front, left lever rear. Geared: rear brake = right foot.", "Scooter: maneta derecha delantero, izquierda trasero. Con marchas: freno trasero = pie derecho."),
               ("Emergency: both brakes, progressively, upright; 60–70 % front, 30–40 % rear.", "Emergencia: los dos frenos, progresivos, recto; 60–70 % delante, 30–40 % detrás."),
               ("A wheel locks: release that brake at once and brake again.", "Se bloquea una rueda: soltar ese freno enseguida y volver a frenar."),
               ("Automatic: little engine braking; long descents, brake in turns. Wet: earlier and gentler.", "Automático: poco freno motor; descensos largos, frenar a intervalos. Mojado: antes y más suave.")],
        trap=("Thinking the rear brake stops a moped best.", "Creer que el freno trasero es el que más detiene.")),
    "bend": dict(sec=1, en="Bends", es="Las curvas",
        recap=[("Brake before the bend, on the straight, upright.", "Frenar antes de la curva, en la recta, con el ciclomotor recto."),
               ("Inside: gentle steady throttle, eyes on the exit.", "Dentro: gas suave y constante, vista en la salida."),
               ("Leaning takes more width: keep off the centre line.", "Inclinado ocupa más anchura: lejos del eje."),
               ("Centrifugal force grows with weight, speed and a tighter bend.", "La fuerza centrífuga crece con el peso, la velocidad y una curva más cerrada.")],
        trap=("Looking at the obstacle in a bend — you steer towards it.", "Mirar el obstáculo en una curva: te diriges hacia él.")),
    "group": dict(sec=2, en="Side by side and in a group", es="En paralelo y en grupo",
        recap=[("Mopeds never side by side; only bicycles ride two abreast.", "Ciclomotores nunca en paralelo; solo las bicicletas van de a dos."),
               ("Single file with a safe gap; on the shoulder if usable.", "En hilera con distancia de seguridad; por el arcén si es transitable."),
               ("Big groups: subgroups of 3–4, gaps between them.", "Grupos grandes: subgrupos de 3–4, separados."),
               ("Least experienced in front; each rider answers for their own riding.", "Los menos experimentados delante; cada uno responde de su conducción.")],
        trap=("Following the rider in front through a manoeuvre without checking yourself.", "Seguir al de delante en una maniobra sin comprobarla tú.")),
    "carry": dict(sec=2, en="Passenger and load", es="Pasajero y carga",
        recap=[("Passenger: centre of gravity back, less acceleration, longer braking.", "Pasajero: centro de gravedad atrás, menos aceleración, frenada más larga."),
               ("The rear locks less: the rear brake can work harder; raise the rear tyre pressure.", "La trasera se bloquea menos: más freno trasero; más presión en el neumático trasero."),
               ("The passenger holds on, keeps feet on the footrests and leans with you.", "El pasajero se sujeta, lleva los pies en los reposapiés y se inclina contigo."),
               ("Load low and central; light things in the top case; nothing on the handlebar.", "Carga baja y centrada; lo ligero en el baúl; nada en el manillar.")],
        trap=("A passenger leaning against the bend “to balance”.", "El pasajero que se inclina al contrario «para equilibrar».")),
    "prevent": dict(sec=3, en="Preventive riding", es="Conducción preventiva",
        recap=[("Ride so that other people’s mistakes don’t hurt you.", "Conducir de forma que los errores ajenos no te hagan daño."),
               ("See: far ahead, mirrors often, head check for the blind spot.", "Ver: lejos, espejos a menudo, girar la cabeza por el ángulo muerto."),
               ("Be seen: dipped beam by day too, bright clothing, out of blind spots.", "Ser visto: luz de cruce también de día, ropa viva, fuera de ángulos muertos."),
               ("Space: a gap in front, a metre from parked cars, always a way out.", "Espacio: distancia delante, un metro con los aparcados, siempre una salida.")],
        trap=("Keeping your speed because you have priority.", "Mantener la velocidad porque tienes prioridad.")),
    "vulner": dict(sec=4, en="Vulnerable road users", es="Usuarios vulnerables",
        recap=[("Pedestrians (children, older people, disability), cyclists, VMP users, moped and motorcycle riders.", "Peatones (menores, mayores, discapacidad), ciclistas, usuarios de VMP, motoristas y ciclomotoristas."),
               ("Let pedestrians finish crossing, even if your light turns green.", "Deja que los peatones terminen de cruzar aunque tu semáforo se ponga verde."),
               ("A ball, a school, a bus stop: expect children.", "Un balón, un colegio, una parada: espera niños."),
               ("Cyclists: 1.5 m to the side when overtaking; in town at least 5 m behind.", "Ciclistas: 1,5 m al adelantar; en poblado, al menos 5 m detrás.")],
        trap=("Moving off as soon as your light is green while someone is still crossing.", "Arrancar en cuanto tu semáforo se pone verde con alguien aún cruzando.")),
    "eco": dict(sec=5, en="Efficient and quiet riding", es="Conducción eficiente y silenciosa",
        recap=[("Smooth throttle, steady speed, anticipate.", "Gas suave, velocidad constante, anticipación."),
               ("Engine off for stops over about a minute; right tyre pressure; no needless weight.", "Motor parado en paradas de más de un minuto; presión correcta; sin peso inútil."),
               ("Open exhaust prohibited; noise over the limits: fine and immobilisation.", "Escape libre prohibido; ruido por encima de los límites: denuncia e inmovilización."),
               ("No revving while stopped; horn only to avoid an accident (or, out of town, to warn you’re overtaking).", "No acelerar en vacío; claxon solo para evitar un accidente (o, fuera de poblado, avisar de que adelantas).")],
        trap=("Leaving the engine idling during a long wait.", "Dejar el motor al ralentí en una espera larga.")),
    "gear": dict(sec=6, en="Protective gear", es="Equipo de protección",
        recap=[("Helmet: approved (UNECE R22), your size, fastened; full-face protects most.", "Casco: homologado (UNECE R22), de tu talla, abrochado; el integral es el que más protege."),
               ("Replace it after a hard knock, even without visible damage.", "Cambiarlo tras un golpe fuerte, aunque no se vean daños."),
               ("Gloves on interurban roads since 1 October 2026; closed shoes on every road.", "Guantes en vías interurbanas desde el 1 de octubre de 2026; calzado cerrado en todas."),
               ("Riding clothes with protectors, bright and reflective; dark visor only by day.", "Ropa de moto con protecciones, viva y reflectante; pantalla oscura solo de día.")],
        trap=("Riding a modular helmet with the chin bar up.", "Llevar el casco modular con la mentonera levantada.")),
}


# ---------------------------------------------------------------- balance
Q("ba1", "balance", "Before you take a scooter off its centre stand, what do you do?", "Antes de bajar un scooter del caballete, ¿qué haces?",
  [("Hold the handlebar and keep a brake on.", "Sujeto el manillar y acciono un freno."), ("Start the engine and open the throttle.", "Arranco el motor y acelero."), ("Sit on it and push with both feet.", "Me siento y empujo con los dos pies.")],
  "So it doesn’t roll away when the wheel touches the ground.", "Para que no ruede al tocar la rueda el suelo.")
Q("ba2", "balance", "Where should you look while riding a moped?", "¿Hacia dónde debes mirar al conducir un ciclomotor?",
  [("Well ahead, where you want to go.", "Lejos, hacia donde quieres ir."), ("At the front wheel.", "A la rueda delantera."), ("Only at the vehicle just in front.", "Solo al vehículo de delante.")],
  "The moped goes where you look; looking far gives you time.", "El ciclomotor va hacia donde miras; mirar lejos te da tiempo.")
Q("ba3", "balance", "At what speed is it hardest to keep a moped balanced?", "¿A qué velocidad es más difícil mantener el equilibrio en un ciclomotor?",
  [("At low speed.", "A baja velocidad."), ("At 45 km/h.", "A 45 km/h."), ("Speed makes no difference.", "La velocidad no influye.")],
  "Slowly you must correct with the handlebar and your body.", "Despacio hay que corregir con el manillar y el cuerpo.")
Q("ba4", "balance", "According to the course, from about what speed does the gyroscopic effect help keep a two-wheeler upright?", "Según el curso, ¿a partir de qué velocidad el efecto giroscópico ayuda a mantener derecho un vehículo de dos ruedas?",
  [("About 30 km/h.", "Unos 30 km/h."), ("About 5 km/h.", "Unos 5 km/h."), ("Only above 45 km/h.", "Solo por encima de 45 km/h.")],
  "The spinning wheels resist leaning.", "Las ruedas al girar se oponen a la inclinación.")
Q("ba5", "balance", "You ride at walking pace in a queue. What helps keep the moped stable?", "Circulas al paso en una cola. ¿Qué ayuda a mantener estable el ciclomotor?",
  [("A light touch of the rear brake and a steady throttle.", "Un ligero toque de freno trasero y un gas constante."), ("Braking hard with the front brake.", "Frenar fuerte con el freno delantero."),
   ("Putting both feet down and paddling.", "Bajar los dos pies e ir apoyándolos.")],
  "And keep looking ahead, not at the ground.", "Y mira lejos, no al suelo.")
Q("ba6", "balance", "Where do you keep your feet in slow town traffic?", "¿Dónde llevas los pies con tráfico lento en ciudad?",
  [("On the floorboard or the footrests.", "En la plataforma o en los reposapiés."), ("Dragging on the ground for balance.", "Arrastrándolos por el suelo para equilibrarte."), ("One foot down, ready to stop.", "Un pie en el suelo, listo para parar.")],
  "Feet off the moped unbalance it.", "Los pies fuera del ciclomotor lo desequilibran.")
Q("ba7", "balance", "How should you hold the handlebar?", "¿Cómo debes sujetar el manillar?",
  [("Firmly but without tension, arms slightly bent.", "Con firmeza pero sin tensión, con los brazos algo flexionados."), ("Arms locked straight and stiff.", "Con los brazos rectos y rígidos."),
   ("Loosely, with one hand.", "Suelto, con una mano.")],
  "Tense arms pass every bump to the steering.", "Los brazos tensos transmiten cada bache a la dirección.")
Q("ba8", "balance", "You are about to pull out from the kerb. You have signalled and checked the mirror. What else?", "Vas a salir desde el bordillo. Ya has señalizado y mirado el espejo. ¿Qué más?",
  [("Turn your head to check the blind spot.", "Girar la cabeza para comprobar el ángulo muerto."), ("Sound the horn.", "Tocar el claxon."), ("Accelerate hard to join quickly.", "Acelerar fuerte para incorporarte rápido.")],
  "The mirror doesn’t show everything beside and behind you.", "El espejo no muestra todo lo que hay a tu lado y detrás.")
Q("ba9", "balance", "On a moped with gears, how do you move off?", "En un ciclomotor con marchas, ¿cómo inicias la marcha?",
  [("In first gear, letting the clutch out progressively as you accelerate.", "En primera, soltando el embrague progresivamente mientras aceleras."),
   ("In second gear, letting the clutch out at once.", "En segunda, soltando el embrague de golpe."), ("In any gear, with the throttle fully open.", "En cualquier marcha, con el acelerador a fondo.")],
  "A sudden start can lift the front wheel.", "Una salida brusca puede levantar la rueda delantera.")

# ---------------------------------------------------------------- brake
Q("bk1", "brake", "Which brake has the greatest stopping power on a moped?", "¿Qué freno tiene más capacidad de frenado en un ciclomotor?",
  [("The front brake.", "El delantero."), ("The rear brake.", "El trasero."), ("Both exactly the same.", "Los dos exactamente igual.")],
  "Braking throws the weight onto the front wheel; use it progressively.", "Al frenar, el peso carga la rueda delantera; úsalo de forma progresiva.")
Q("bk2", "brake", "On this automatic scooter, which lever brakes the front wheel?", "En este scooter automático, ¿qué maneta frena la rueda delantera?",
  [("2, the right one.", "La 2, la derecha."), ("1, the left one.", "La 1, la izquierda."), ("Neither: the front brake is a pedal.", "Ninguna: el freno delantero es un pedal.")],
  "The left lever is the rear brake (or both, if the brakes are linked).", "La maneta izquierda es el freno trasero (o los dos, si están combinados).", fig=D.q_levers)
Q("bk3", "brake", "On a moped with gears, how do you work the rear brake?", "En un ciclomotor con marchas, ¿cómo accionas el freno trasero?",
  [("With the right foot pedal.", "Con el pedal del pie derecho."), ("With the left lever.", "Con la maneta izquierda."), ("With the right lever.", "Con la maneta derecha.")],
  "The left lever is the clutch; the left foot changes gear.", "La maneta izquierda es el embrague; el pie izquierdo cambia de marcha.")
Q("bk4", "brake", "Braking hard, your front wheel locks like this. What do you do?", "Al frenar fuerte, la rueda delantera se bloquea así. ¿Qué haces?",
  [("Release that brake at once and brake again.", "Suelto ese freno enseguida y vuelvo a frenar."), ("Brake even harder.", "Freno todavía más fuerte."), ("Turn the handlebar sharply.", "Giro bruscamente el manillar.")],
  "A locked front wheel can’t steer and throws you off.", "Una rueda delantera bloqueada no dirige y te tira al suelo.", fig=D.q_lock)
Q("bk5", "brake", "According to the course, how is emergency braking shared on a two-wheeler?", "Según el curso, ¿cómo se reparte la frenada de emergencia en un vehículo de dos ruedas?",
  [("About 60–70 % front and 30–40 % rear.", "Un 60–70 % delante y un 30–40 % detrás."), ("Half and half.", "La mitad en cada rueda."), ("About 30–40 % front and 60–70 % rear.", "Un 30–40 % delante y un 60–70 % detrás.")],
  "The front wheel carries most of the weight when you brake.", "Al frenar, la rueda delantera soporta la mayor parte del peso.")
Q("bk6", "brake", "In an emergency stop, how should the moped be?", "En una frenada de emergencia, ¿cómo debe ir el ciclomotor?",
  [("Upright.", "Recto."), ("Leaning.", "Inclinado."), ("It makes no difference.", "Es indiferente.")],
  "Braking hard while leaning makes the tyres lose grip.", "Frenar fuerte inclinado hace perder adherencia a los neumáticos.")
Q("bk7", "brake", "When you brake hard on a moped, where does the weight go?", "Al frenar fuerte en un ciclomotor, ¿hacia dónde va el peso?",
  [("Forward: the rear wheel goes light and can lock.", "Hacia delante: la rueda trasera se descarga y puede bloquearse."), ("Backward: the front wheel goes light.", "Hacia atrás: la rueda delantera se descarga."),
   ("Nowhere: it stays the same.", "A ningún sitio: no cambia.")],
  "That is why the front brake does most of the work.", "Por eso el freno delantero hace la mayor parte del trabajo.")
Q("bk8", "brake", "What is true of engine braking on an automatic scooter?", "¿Qué ocurre con el freno motor en un scooter automático?",
  [("It is weak: close the throttle earlier and brake in time.", "Es escaso: cierra antes el gas y frena a tiempo."), ("It is strong: you hardly need the brakes.", "Es fuerte: apenas necesitas los frenos."),
   ("It only works with a passenger.", "Solo funciona con pasajero.")],
  "With gears, a lower gear brakes the engine.", "Con marchas, una marcha corta retiene el motor.")
Q("bk9", "brake", "On a long descent on an automatic scooter, how do you brake?", "En un descenso largo con un scooter automático, ¿cómo frenas?",
  [("Control the speed from the top and brake in turns, so the brakes don’t overheat.", "Controlo la velocidad desde arriba y freno a intervalos para que los frenos no se calienten."),
   ("With the rear brake on all the way down.", "Con el freno trasero accionado todo el descenso."), ("Engine off, coasting.", "Con el motor apagado, por inercia.")],
  "Overheated brakes lose their effect.", "Los frenos recalentados pierden eficacia.")
Q("bk10", "brake", "The road is wet. How do you brake?", "La calzada está mojada. ¿Cómo frenas?",
  [("Earlier and more gently, and never on painted lines or manhole covers.", "Antes y con más suavidad, y nunca sobre marcas pintadas ni tapas de alcantarilla."), ("Exactly as on a dry road.", "Exactamente igual que en seco."),
   ("Only with the front brake, hard.", "Solo con el delantero, fuerte.")],
  "On a wet road the braking distance is about twice as long.", "Con lluvia la distancia de frenado es aproximadamente el doble.")
Q("bk11", "brake", "Your scooter has ABS. How do you brake?", "Tu scooter tiene ABS. ¿Cómo frenas?",
  [("Still progressively and upright.", "Igualmente de forma progresiva y recto."), ("As hard as you can, even in the middle of a bend.", "Lo más fuerte posible, incluso en mitad de una curva."),
   ("Only with the rear brake.", "Solo con el freno trasero.")],
  "ABS stops a wheel locking; it doesn’t change the laws of physics.", "El ABS evita que la rueda se bloquee; no cambia las leyes de la física.")

# ---------------------------------------------------------------- bend
Q("bn1", "bend", "Where should you brake for this bend?", "¿Dónde debes frenar para esta curva?",
  [("At 1.", "En el 1."), ("At 2.", "En el 2."), ("At 3.", "En el 3.")],
  "On the straight, before the bend, with the moped upright.", "En la recta, antes de la curva, con el ciclomotor recto.", fig=D.q_brake_point)
Q("bn2", "bend", "Inside a bend, what do you do with the throttle?", "Dentro de una curva, ¿qué haces con el acelerador?",
  [("Keep a gentle, steady throttle.", "Mantengo un gas suave y constante."), ("Close it suddenly.", "Lo cierro de golpe."), ("Open it fully.", "Lo abro a fondo.")],
  "A steady throttle keeps the moped stable; then accelerate on the way out.", "Un gas constante mantiene estable el ciclomotor; después, acelera a la salida.")
Q("bn3", "bend", "You are in the middle of this bend. Where should you look?", "Estás en mitad de esta curva. ¿Hacia dónde debes mirar?",
  [("At 1.", "Al 1."), ("At 2.", "Al 2."), ("At 3.", "Al 3.")],
  "At the exit: the moped goes where you look.", "A la salida: el ciclomotor va hacia donde miras.", fig=D.q_look_exit)
Q("bn4", "bend", "Why must you keep away from the centre line in a bend?", "¿Por qué debes alejarte del eje de la calzada en una curva?",
  [("Because a leaning moped takes up more width.", "Porque el ciclomotor inclinado ocupa más anchura."), ("Because you go faster there.", "Porque allí se va más deprisa."),
   ("Because the centre line marks where to brake.", "Porque la línea central indica dónde frenar.")],
  "Your head and body lean towards the oncoming lane.", "Tu cabeza y tu cuerpo se inclinan hacia el carril contrario.")
Q("bn5", "bend", "What increases the centrifugal force in a bend?", "¿Qué aumenta la fuerza centrífuga en una curva?",
  [("More speed, more weight and a tighter bend.", "Más velocidad, más peso y una curva más cerrada."), ("Less speed.", "Menos velocidad."), ("A wider bend.", "Una curva más abierta.")],
  "It pushes you towards the outside of the bend.", "Te empuja hacia el exterior de la curva.")
Q("bn6", "bend", "In a bend, something forces you to brake hard. What do you do?", "En una curva, algo te obliga a frenar fuerte. ¿Qué haces?",
  [("Use both brakes and keep looking at the exit.", "Uso los dos frenos y sigo mirando a la salida."), ("Look at the obstacle and brake only with the front.", "Miro el obstáculo y freno solo con el delantero."),
   ("Close the throttle and let go of the handlebar.", "Cierro el gas y suelto el manillar.")],
  "If you look at the obstacle, you steer towards it.", "Si miras el obstáculo, te diriges hacia él.")
Q("bn7", "bend", "What do you do at the exit of a bend?", "¿Qué haces a la salida de una curva?",
  [("Accelerate progressively as you bring the moped upright.", "Acelero progresivamente mientras enderezo el ciclomotor."), ("Brake hard.", "Freno fuerte."), ("Lean further and close the throttle.", "Me inclino más y cierro el gas.")],
  "The throttle helps the moped stand up again.", "El gas ayuda al ciclomotor a enderezarse.")
Q("bn8", "bend", "With a passenger on board, the centrifugal force in a bend is…", "Con pasajero, la fuerza centrífuga en una curva es…",
  [("Greater.", "Mayor."), ("Smaller.", "Menor."), ("The same.", "La misma.")],
  "More weight, more force: take the bend more slowly.", "Más peso, más fuerza: toma la curva más despacio.")

# ---------------------------------------------------------------- group
Q("gr1", "group", "You ride with three friends on an interurban road. Which is the right way?", "Circulas con tres amigos por una vía interurbana. ¿Cuál es la forma correcta?",
  [("1.", "La 1."), ("2.", "La 2."), ("3.", "La 3.")],
  "One behind the other, with a safe gap, on the shoulder if it is usable.", "Uno detrás de otro, con distancia de seguridad, por el arcén si es transitable.", fig=D.q_group_pick)
Q("gr2", "group", "May two mopeds ride side by side on a wide shoulder?", "¿Pueden circular dos ciclomotores en paralelo por un arcén ancho?",
  [("No: only bicycles may ride two abreast.", "No: solo las bicicletas pueden ir en columna de a dos."), ("Yes, if the shoulder is wide enough.", "Sí, si el arcén es suficientemente ancho."), ("Yes, by day.", "Sí, de día.")],
  "RGC art. 36: mopeds must not ride side by side.", "Art. 36 del RGC: los ciclomotores no pueden circular en posición paralela.")
Q("gr3", "group", "According to the course, how should a large group of riders travel?", "Según el curso, ¿cómo debe circular un grupo numeroso de conductores?",
  [("In subgroups of three or four, with gaps between them.", "En subgrupos de tres o cuatro, separados entre sí."), ("All together, close to each other.", "Todos juntos, muy cerca unos de otros."),
   ("In pairs, side by side.", "Por parejas, en paralelo.")],
  "The gaps let other vehicles overtake safely.", "La separación permite a los demás adelantar con seguridad.")
Q("gr4", "group", "Which riders should ride at the front of a group?", "¿Qué conductores deben ir en cabeza de un grupo?",
  [("The least experienced.", "Los menos experimentados."), ("The most experienced.", "Los más experimentados."), ("Those with the fastest mopeds.", "Los de ciclomotores más rápidos.")],
  "So the group goes at their pace.", "Así el grupo va a su ritmo.")
Q("gr5", "group", "The rider in front of you in the group overtakes a lorry. What do you do?", "El conductor que va delante de ti en el grupo adelanta a un camión. ¿Qué haces?",
  [("Decide for yourself whether and when it is safe.", "Decido yo si es seguro y cuándo."), ("Follow straight away.", "Lo sigo inmediatamente."), ("Sound the horn and follow.", "Toco el claxon y lo sigo.")],
  "Every manoeuvre is your own decision.", "Cada maniobra es decisión tuya.")
Q("gr6", "group", "In a group, who is responsible for each rider’s riding?", "En un grupo, ¿quién es responsable de la conducción de cada uno?",
  [("Each rider.", "Cada conductor."), ("The leader.", "El que va en cabeza."), ("The last rider.", "El último.")],
  "Responsibility is individual.", "La responsabilidad es individual.")
Q("gr7", "group", "Why should a group leave gaps between its subgroups?", "¿Por qué un grupo debe dejar separación entre sus subgrupos?",
  [("So other vehicles can overtake them safely.", "Para que los demás vehículos puedan adelantarlos con seguridad."), ("To look better.", "Para que quede mejor."), ("There is no need.", "No hace falta.")],
  "A long, tight group can’t be overtaken.", "Un grupo largo y compacto no se puede adelantar.")

# ---------------------------------------------------------------- carry
Q("ca1", "carry", "With a passenger, how does braking change?", "Con pasajero, ¿cómo cambia la frenada?",
  [("It takes longer: leave a bigger gap.", "Es más larga: deja más distancia."), ("It is shorter.", "Es más corta."), ("It doesn’t change.", "No cambia.")],
  "More weight needs more metres to stop.", "Más peso necesita más metros para detenerse.")
Q("ca2", "carry", "You are going to carry a passenger. What do you do with the rear tyre?", "Vas a llevar pasajero. ¿Qué haces con el neumático trasero?",
  [("Raise its pressure as the manufacturer says.", "Le subo la presión según el fabricante."), ("Lower its pressure for more grip.", "Le bajo la presión para tener más agarre."),
   ("Leave it as when riding alone.", "Lo dejo como cuando voy solo.")],
  "It avoids wobble with the extra weight at the back.", "Evita la fluctuación con el peso extra atrás.", fig=D.q_pass_pressure)
Q("ca3", "carry", "Why can the rear brake work harder with a passenger?", "¿Por qué con pasajero el freno trasero puede trabajar más?",
  [("The rear wheel carries more weight and locks less easily.", "La rueda trasera lleva más peso y se bloquea menos."), ("Because the front brake no longer works.", "Porque el delantero deja de funcionar."),
   ("It can’t: it must be used less.", "No puede: hay que usarlo menos.")],
  "Still brake with both, progressively.", "Sigue frenando con los dos, de forma progresiva.")
Q("ca4", "carry", "How should your passenger lean in a bend?", "¿Cómo debe inclinarse tu pasajero en una curva?",
  [("With you, the same as you.", "Contigo, igual que tú."), ("Against the lean, to balance.", "Al contrario, para equilibrar."), ("Not at all, sitting upright.", "Nada, sentado recto.")],
  "Leaning the other way unbalances the moped.", "Inclinarse al contrario desequilibra el ciclomotor.")
Q("ca5", "carry", "Where must your passenger keep their feet?", "¿Dónde debe llevar los pies tu pasajero?",
  [("On the footrests, all the time.", "En los reposapiés, todo el tiempo."), ("On the ground whenever you stop.", "En el suelo cada vez que paras."), ("On the floorboard in front of you.", "En la plataforma, delante de ti.")],
  "And hold on to you or the grab rail.", "Y sujetarse a ti o al asidero.")
Q("ca6", "carry", "What is “wobble” (fluctuación)?", "¿Qué es la «fluctuación»?",
  [("A swaying of the tyres that harms grip and stability.", "Un vaivén de los neumáticos que perjudica la adherencia y la estabilidad."), ("A puncture.", "Un pinchazo."),
   ("The engine’s vibration at idle.", "La vibración del motor al ralentí.")],
  "Weight high and at the back, or low rear pressure, cause it.", "La provocan el peso alto y atrás o la poca presión trasera.")
Q("ca7", "carry", "Where do you put a heavy bag on a scooter?", "¿Dónde colocas una bolsa pesada en un scooter?",
  [("Low and near the centre, for example under the seat.", "Baja y cerca del centro, por ejemplo bajo el asiento."), ("In the top case.", "En el baúl."), ("Hanging from the handlebar.", "Colgada del manillar.")],
  "The top case is for light things.", "El baúl es para cosas ligeras.")
Q("ca8", "carry", "May you hang shopping bags from the handlebar?", "¿Puedes colgar bolsas de la compra del manillar?",
  [("No: they swing, move the steering and can catch the wheel.", "No: se balancean, mueven la dirección y pueden engancharse en la rueda."), ("Yes, if they are light.", "Sí, si son ligeras."),
   ("Yes, in town.", "Sí, en ciudad.")],
  "Nothing may hinder your control of the moped.", "Nada debe dificultar el control del ciclomotor.")

# ---------------------------------------------------------------- prevent
Q("pv1", "prevent", "What is preventive riding?", "¿Qué es la conducción preventiva?",
  [("Riding so that other people’s mistakes don’t hurt you.", "Conducir de forma que los errores de los demás no te hagan daño."), ("Riding as fast as the limit allows.", "Circular tan rápido como permita el límite."),
   ("Always insisting on your priority.", "Hacer valer siempre tu prioridad.")],
  "See, be seen, keep space and predict.", "Ver, ser visto, mantener espacio y prever.")
Q("pv2", "prevent", "This car is waiting to pull out. What is the safest thing to do?", "Este turismo espera para salir. ¿Qué es lo más seguro?",
  [("Ease off, cover the brakes and be ready in case the driver hasn’t seen you.", "Levantar el gas, preparar los frenos y estar listo por si el conductor no me ha visto."),
   ("Keep your speed: you have priority.", "Mantener la velocidad: tengo prioridad."), ("Sound the horn and accelerate.", "Tocar el claxon y acelerar.")],
  "A small moped is easy to miss.", "Un ciclomotor pequeño pasa fácilmente desapercibido.", fig=D.q_car_pullout)
Q("pv3", "prevent", "How often should you check your mirrors?", "¿Con qué frecuencia debes mirar los espejos?",
  [("Often, and always before you slow down or change position.", "A menudo, y siempre antes de frenar o cambiar de posición."), ("Only when you change lane.", "Solo al cambiar de carril."),
   ("Only when someone sounds the horn.", "Solo cuando alguien toca el claxon.")],
  "You need to know what is behind you before you act.", "Antes de actuar necesitas saber qué tienes detrás.")
Q("pv4", "prevent", "You want to move into the left lane. The mirror shows it clear. What do you do?", "Quieres pasar al carril izquierdo. El espejo lo muestra libre. ¿Qué haces?",
  [("Turn your head to check the blind spot before moving.", "Giro la cabeza para comprobar el ángulo muerto antes de desplazarme."), ("Move over: the mirror is clear.", "Me desplazo: el espejo está libre."),
   ("Signal and move at the same moment.", "Señalizo y me desplazo a la vez.")],
  "A vehicle beside your back wheel isn’t in the mirror.", "Un vehículo a la altura de tu rueda trasera no sale en el espejo.", fig=D.q_head_check)
Q("pv5", "prevent", "You come up behind this stopped bus. What should you expect?", "Llegas por detrás de este autobús detenido. ¿Qué debes esperar?",
  [("Someone stepping out in front of it: slow down and be ready to stop.", "Que alguien salga por delante de él: reduzco y me preparo para detenerme."),
   ("Nothing: passengers only get off on the pavement side.", "Nada: los viajeros solo bajan por el lado de la acera."), ("That the bus stays there a long time.", "Que el autobús se quede allí mucho tiempo.")],
  "People who have just got off often cross in front of the bus.", "Quien acaba de bajar suele cruzar por delante del autobús.", fig=D.q_bus_peds)
Q("pv6", "prevent", "Why ride a moped with the dipped beam on by day?", "¿Por qué circular de día en ciclomotor con la luz de cruce encendida?",
  [("So others see you sooner; it is recommended, not compulsory.", "Para que te vean antes; es recomendable, no obligatorio."), ("Because it is compulsory by day on a moped.", "Porque es obligatorio de día en ciclomotor."),
   ("To see the road better at midday.", "Para ver mejor la calzada a mediodía.")],
  "Being seen is half of your safety.", "Que te vean es la mitad de tu seguridad.")
Q("pv7", "prevent", "Why should you avoid riding alongside a lorry?", "¿Por qué debes evitar circular junto a un camión?",
  [("You may be in one of its blind spots.", "Puedes estar en uno de sus ángulos muertos."), ("Because lorries are slower.", "Porque los camiones son más lentos."),
   ("Because it is prohibited.", "Porque está prohibido.")],
  "If you can’t see the driver’s face in its mirror, they can’t see you.", "Si no ves la cara del conductor en su espejo, él no te ve.")
Q("pv8", "prevent", "You ride past parked cars with people inside. How far away do you keep?", "Pasas junto a coches aparcados con gente dentro. ¿A qué distancia te mantienes?",
  [("About a metre: a door can open.", "A un metro: se puede abrir una puerta."), ("As close as possible, to leave room for others.", "Lo más cerca posible, para dejar sitio a los demás."), ("It makes no difference.", "Es indiferente.")],
  "A door opening in front of you is a typical moped crash.", "Una puerta que se abre delante es un accidente típico del ciclomotor.")
Q("pv9", "prevent", "You stop in a traffic queue. How much room do you leave to the vehicle in front?", "Te detienes en una cola. ¿Cuánto espacio dejas con el vehículo de delante?",
  [("Enough to see its rear tyres on the road.", "El suficiente para ver sus neumáticos traseros sobre la calzada."), ("None, to stop others squeezing in.", "Ninguno, para que nadie se meta."),
   ("About 20 metres.", "Unos 20 metros.")],
  "So you can get round it if it breaks down or rolls back.", "Para poder rodearlo si se avería o va hacia atrás.")
Q("pv10", "prevent", "You have priority, but a car at the junction seems not to have seen you. What do you do?", "Tienes prioridad, pero un coche en el cruce parece no haberte visto. ¿Qué haces?",
  [("Ease off and be ready to stop.", "Levanto el gas y me preparo para detenerme."), ("Keep going: you have priority.", "Sigo: tengo prioridad."), ("Accelerate to pass before it.", "Acelero para pasar antes que él.")],
  "Being in the right won’t stop a car that hasn’t seen you.", "Tener razón no detiene a un coche que no te ha visto.")
Q("pv11", "prevent", "An oncoming car is waiting to turn left across your path. What do you do?", "Un coche de frente espera para girar a la izquierda cruzándose en tu camino. ¿Qué haces?",
  [("Slow down and make sure it has seen you.", "Reduzco y me aseguro de que me ha visto."), ("Speed up to pass first.", "Acelero para pasar primero."), ("Flash your lights and keep your speed.", "Le hago ráfagas y mantengo la velocidad.")],
  "Drivers often misjudge how fast a small vehicle is coming.", "Los conductores suelen calcular mal la velocidad de un vehículo pequeño.")

# ---------------------------------------------------------------- vulner
Q("vu1", "vulner", "According to the law, who are vulnerable road users?", "Según la ley, ¿quiénes son usuarios vulnerables?",
  [("Pedestrians, cyclists, VMP users, and moped and motorcycle riders and passengers.", "Peatones, ciclistas, usuarios de VMP y conductores y pasajeros de motocicletas y ciclomotores."),
   ("Only pedestrians.", "Solo los peatones."), ("Only children and older people.", "Solo los niños y las personas mayores.")],
  "They are more likely to be hurt, and more seriously, in an accident.", "Tienen más riesgo de sufrir lesiones, y más graves, en un accidente.")
Q("vu2", "vulner", "Your light has turned green, but this person is still crossing. What do you do?", "Tu semáforo se ha puesto en verde, pero esta persona sigue cruzando. ¿Qué haces?",
  [("Wait until they have finished crossing.", "Espero a que termine de cruzar."), ("Go: your light is green.", "Arranco: mi semáforo está en verde."), ("Sound the horn to hurry them.", "Toco el claxon para que se dé prisa.")],
  "Older people cross slowly; let them finish.", "Las personas mayores cruzan despacio; deja que terminen.", fig=D.q_elderly_cross)
Q("vu3", "vulner", "As a moped rider, are you a vulnerable road user?", "Como conductor de ciclomotor, ¿eres un usuario vulnerable?",
  [("Yes: the law includes moped riders and their passengers.", "Sí: la ley incluye a los conductores y pasajeros de ciclomotor."), ("No: only pedestrians and cyclists.", "No: solo los peatones y ciclistas."),
   ("Only if you are under 18.", "Solo si eres menor de 18 años.")],
  "With no bodywork, your body takes the blow.", "Sin carrocería, el golpe lo recibe tu cuerpo.")
Q("vu4", "vulner", "What should you expect now?", "¿Qué debes esperar ahora?",
  [("A child running out after the ball: slow down and be ready to stop.", "Un niño que sale detrás del balón: reduzco y me preparo para detenerme."), ("Nothing: the ball will stop by itself.", "Nada: el balón se parará solo."),
   ("Only the ball: swerve round it at the same speed.", "Solo el balón: lo esquivo a la misma velocidad.")],
  "A ball almost always has a child behind it.", "Detrás de un balón casi siempre hay un niño.", fig=D.q_ball)
Q("vu5", "vulner", "You ride past a school as the school day starts. What do you do?", "Pasas junto a un colegio a la hora de entrada. ¿Qué haces?",
  [("Slow down and expect children to cross anywhere.", "Reduzco y espero niños cruzando por cualquier sitio."), ("Keep your speed if no child is in sight.", "Mantengo la velocidad si no veo niños."),
   ("Sound the horn to warn them.", "Toco el claxon para avisarles.")],
  "Children are small, quick and unpredictable.", "Los niños son pequeños, rápidos e imprevisibles.")
Q("vu6", "vulner", "You overtake a cyclist. What side gap must you leave?", "Adelantas a un ciclista. ¿Qué separación lateral debes dejar?",
  [("At least 1.5 m.", "Al menos 1,5 m."), ("At least 0.5 m.", "Al menos 0,5 m."), ("At least 1 m in town.", "Al menos 1 m en poblado.")],
  "Cyclists wobble, above all on climbs.", "Los ciclistas oscilan, sobre todo en las subidas.")
Q("vu7", "vulner", "In town you ride behind a cyclist in your lane. What is the minimum distance?", "En poblado circulas detrás de un ciclista en tu carril. ¿Cuál es la distancia mínima?",
  [("5 metres.", "5 metros."), ("1 metre.", "1 metro."), ("There is none.", "No hay ninguna.")],
  "Since 1 October 2026.", "Desde el 1 de octubre de 2026.")
Q("vu8", "vulner", "You ride an electric moped. What should you bear in mind about pedestrians?", "Conduces un ciclomotor eléctrico. ¿Qué debes tener en cuenta con los peatones?",
  [("They may not hear you coming.", "Pueden no oírte llegar."), ("They hear it like any other moped.", "Lo oyen como cualquier otro ciclomotor."), ("Nothing different.", "Nada distinto.")],
  "Almost silent: watch them and be ready to stop.", "Casi silencioso: vigílalos y prepárate para detenerte.")
Q("vu9", "vulner", "May you ride along the pavement or a bike lane to get past a jam?", "¿Puedes circular por la acera o por el carril bici para salir de un atasco?",
  [("No.", "No."), ("Yes, at walking pace.", "Sí, al paso."), ("Yes, if they are empty.", "Sí, si están vacíos.")],
  "They belong to pedestrians and cyclists.", "Son de peatones y ciclistas.")

# ---------------------------------------------------------------- eco
Q("ec1", "eco", "Which way of riding uses the least fuel?", "¿Qué forma de conducir gasta menos combustible?",
  [("A smooth throttle, a steady speed and anticipation.", "Gas suave, velocidad constante y anticipación."), ("Accelerating hard to reach speed quickly.", "Acelerar fuerte para coger velocidad cuanto antes."),
   ("Braking late at every light.", "Frenar tarde en cada semáforo.")],
  "Every sharp acceleration and late braking wastes energy.", "Cada acelerón y cada frenazo tardío desperdician energía.")
Q("ec2", "eco", "According to the course, when should you switch the engine off at a stop?", "Según el curso, ¿cuándo debes apagar el motor en una parada?",
  [("When you will be stopped for more than about a minute.", "Cuando vayas a estar parado más de un minuto."), ("At every red light, even a few seconds.", "En cada semáforo en rojo, aunque sean segundos."),
   ("Never: it uses more to start again.", "Nunca: se gasta más al volver a arrancar.")],
  "Idling uses fuel and pollutes for nothing.", "El ralentí gasta y contamina para nada.")
Q("ec3", "eco", "The wait here will be several minutes. What do you do with the engine?", "La espera aquí será de varios minutos. ¿Qué haces con el motor?",
  [("Switch it off.", "Lo apago."), ("Leave it idling.", "Lo dejo al ralentí."), ("Rev it now and then to keep it warm.", "Lo acelero de vez en cuando para que no se enfríe.")],
  "Less fuel, less noise, less smoke.", "Menos combustible, menos ruido, menos humo.", fig=D.q_idle)
Q("ec4", "eco", "Under-inflated tyres…", "Los neumáticos con poca presión…",
  [("Use more fuel and wear out sooner.", "Gastan más combustible y se desgastan antes."), ("Save fuel.", "Ahorran combustible."), ("Make no difference.", "No influyen.")],
  "And they make the moped less stable.", "Y hacen el ciclomotor menos estable.")
Q("ec5", "eco", "Is it right to rev the engine like this while you wait?", "¿Es correcto acelerar así el motor mientras esperas?",
  [("No: it is needless noise and can be fined.", "No: es ruido innecesario y se puede sancionar."), ("Yes: it keeps the engine warm.", "Sí: mantiene caliente el motor."),
   ("Yes, while the light is red.", "Sí, mientras el semáforo está en rojo.")],
  "Noise is pollution too, above all at night.", "El ruido también contamina, sobre todo de noche.", fig=D.q_rev)
Q("ec6", "eco", "A friend takes the silencer off his moped so it sounds louder. That is…", "Un amigo quita el silenciador a su ciclomotor para que suene más. Eso está…",
  [("Prohibited on every road.", "Prohibido en todas las vías."), ("Allowed out of town.", "Permitido fuera de poblado."), ("Allowed if the moped passed its ITV.", "Permitido si el ciclomotor pasó la ITV.")],
  "An open exhaust (escape libre) is prohibited: RGC art. 7.", "El escape libre está prohibido: art. 7 del RGC.")
Q("ec7", "eco", "When may you use the horn in town?", "¿Cuándo puedes usar el claxon en poblado?",
  [("Only to avoid an accident.", "Solo para evitar un accidente."), ("To greet someone you know.", "Para saludar a un conocido."), ("To hurry the car in front at a green light.", "Para meter prisa al coche de delante en un verde.")],
  "Out of town, also to warn a driver that you are about to overtake.", "Fuera de poblado, también para avisar a un conductor de que vas a adelantarlo.")
Q("ec8", "eco", "An empty top case and a big screen you don’t need…", "Un baúl vacío y una cúpula grande que no necesitas…",
  [("Increase fuel use.", "Aumentan el consumo."), ("Reduce fuel use.", "Reducen el consumo."), ("Make no difference.", "No influyen.")],
  "Weight and air resistance cost energy.", "El peso y la resistencia del aire cuestan energía.")

# ---------------------------------------------------------------- gear
Q("eq1", "gear", "Which of these helmets protects your face and chin best?", "¿Cuál de estos cascos protege mejor la cara y la barbilla?",
  [("1.", "El 1."), ("2.", "El 2."), ("3.", "El 3.")],
  "The full-face helmet; a modular protects like one only with the chin bar closed.", "El integral; el modular solo protege igual con la mentonera cerrada.", fig=D.q_helmet_pick)
Q("eq2", "gear", "How do you ride with a modular helmet?", "¿Cómo circulas con un casco modular?",
  [("With the chin bar closed and locked.", "Con la mentonera cerrada y bloqueada."), ("With the chin bar up, to breathe better.", "Con la mentonera levantada, para respirar mejor."), ("Either way.", "De cualquier forma.")],
  "Open, it leaves your face and chin bare.", "Abierta, deja la cara y la barbilla al aire.")
Q("eq3", "gear", "Your helmet hit the ground hard, but you see no damage. What do you do?", "Tu casco ha golpeado fuerte contra el suelo, pero no ves daños. ¿Qué haces?",
  [("Replace it.", "Lo cambio."), ("Keep using it: there is no damage.", "Lo sigo usando: no tiene daños."), ("Paint over the scratches.", "Pinto los arañazos.")],
  "The inner shell may be crushed and no longer absorb a blow.", "El interior puede estar aplastado y ya no absorber un golpe.", fig=D.q_helmet_dropped)
Q("eq4", "gear", "How should a helmet fit?", "¿Cómo debe quedar un casco?",
  [("Snug: it must not move when you shake your head.", "Ajustado: no debe moverse al sacudir la cabeza."), ("Loose, for comfort.", "Holgado, para ir cómodo."), ("One size bigger, for winter.", "Una talla más, para el invierno.")],
  "And with the strap fastened and tight.", "Y con la correa abrochada y ajustada.")
Q("eq5", "gear", "How do you know a helmet is approved?", "¿Cómo sabes que un casco está homologado?",
  [("By its UNECE R22 label.", "Por su etiqueta UNECE R22."), ("By its price.", "Por su precio."), ("By its colour.", "Por su color.")],
  "Without approval it doesn’t count as a helmet.", "Sin homologación no vale como casco.")
Q("eq6", "gear", "Which of these riders will drivers see first at night?", "¿A cuál de estos conductores verán antes de noche?",
  [("2.", "Al 2."), ("1.", "Al 1."), ("Both the same, as their lights are on.", "A los dos igual, porque llevan la luz encendida.")],
  "Bright and reflective clothing makes you visible from far away.", "La ropa viva y reflectante te hace visible desde lejos.", fig=D.q_night_visible)
Q("eq7", "gear", "When may you use a dark-tinted visor?", "¿Cuándo puedes usar una pantalla oscura?",
  [("Only by day.", "Solo de día."), ("At any time.", "En cualquier momento."), ("Above all at night, against dazzle.", "Sobre todo de noche, contra los deslumbramientos.")],
  "At night or in a tunnel it hides what you need to see.", "De noche o en un túnel oculta lo que necesitas ver.")
Q("eq8", "gear", "Must you wear gloves on a moped?", "¿Debes llevar guantes en ciclomotor?",
  [("Yes on interurban roads, since 1 October 2026; in town they are advised.", "Sí en vías interurbanas, desde el 1 de octubre de 2026; en ciudad son recomendables."),
   ("Never: they are only advised.", "Nunca: solo son recomendables."), ("Only the passenger.", "Solo el pasajero.")],
  "In a fall the hands go down first.", "En una caída, las manos son lo primero que toca el suelo.")
Q("eq9", "gear", "What footwear must you wear on a moped?", "¿Qué calzado debes llevar en ciclomotor?",
  [("Closed, covering the whole foot.", "Cerrado, que cubra todo el pie."), ("Sandals are fine in summer.", "En verano valen sandalias."), ("Any footwear.", "Cualquier calzado.")],
  "On every road. Boots that cover the ankle protect best.", "En todas las vías. Las botas que cubren el tobillo protegen más.")
Q("eq10", "gear", "Which extra equipment protects your back and chest?", "¿Qué equipo adicional protege tu espalda y tu pecho?",
  [("A back protector or an airbag vest.", "Un protector de espalda o un chaleco airbag."), ("A scarf.", "Una bufanda."), ("A full backpack.", "Una mochila llena.")],
  "Together with a riding jacket with protectors.", "Junto con una chaqueta de moto con protecciones.")
