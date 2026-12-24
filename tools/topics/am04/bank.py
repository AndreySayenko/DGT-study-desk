# -*- coding: utf-8 -*-
"""Question bank for Category AM, Topic 4 (priority). In every question the FIRST option is the correct one
(the page shuffles options when it shows them). Ids must be unique and must not start with "ai". fig= gives a question
its picture (a drawing from diagrams.py), shown above the question as in the real exam."""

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
    "signed": dict(sec=1, en="Junctions with signs", es="Intersecciones señalizadas",
        recap=[("Priority follows agents, lights, vertical signs or markings.", "La prioridad sigue a agentes, semáforos, señales verticales o marcas viales."),
               ("Give way or STOP: give way to vehicles from either side.", "Ceda el paso o stop: ceder a los que vienen por cualquier lado."),
               ("STOP: always stop, at the line or just before the junction.", "Stop: detenerse siempre, en la línea o justo antes de la intersección."),
               ("Order: agents → temporary signs → lights → vertical signs → markings.", "Orden: agentes → circunstancial → semáforos → verticales → marcas viales.")],
        trap=("Thinking that at a give-way sign you only give way to the right.", "Pensar que en un ceda el paso solo se cede a la derecha.")),
    "unsigned": dict(sec=1, en="Junctions without signs", es="Intersecciones sin señalizar",
        recap=[("Give way to vehicles from your right.", "Ceder el paso a los que vienen por la derecha."),
               ("Except: paved road over unpaved.", "Salvo: la vía pavimentada sobre la que no lo está."),
               ("Except: rails over everyone.", "Salvo: los raíles sobre todos."),
               ("Except: inside a roundabout or on an autopista/autovía over those entering.", "Salvo: dentro de la glorieta o en autopista/autovía sobre los que acceden.")],
        trap=("Entering a roundabout because the car inside comes from your left.", "Entrar en la glorieta porque el que está dentro viene por tu izquierda.")),
    "conduct": dict(sec=1, en="How to act", es="Normas de actuación",
        recap=[("Without priority: don’t force the other to change path or speed.", "Sin prioridad: no obligar al otro a cambiar de trayectoria o velocidad."),
               ("Show it early, above all by slowing down gradually.", "Demostrarlo con antelación, sobre todo reduciendo la velocidad poco a poco."),
               ("With priority: don’t enter a junction or crossing where you’ll get stuck.", "Con prioridad: no entrar en una intersección o paso donde vas a quedar detenido."),
               ("Stuck in a junction with lights: leave without waiting for green.", "Detenido en una intersección con semáforo: salir sin esperar al verde.")],
        trap=("Thinking that a green light lets you enter a blocked junction.", "Pensar que el verde permite entrar en una intersección bloqueada.")),
    "vulnerable": dict(sec=2, en="Pedestrians, cyclists and animals", es="Peatones, ciclistas y animales",
        recap=[("As a rule drivers have priority on the carriageway and shoulder.", "Como norma, los conductores tienen prioridad en la calzada y el arcén."),
               ("Except: crossings and cañadas; turning into a road they cross; crossing a shoulder they use.", "Salvo: pasos y cañadas; al girar hacia una vía que cruzan; al cruzar un arcén que usan."),
               ("Turning with a cyclist close by: the cyclist first (mopeds named).", "Al girar con un ciclista próximo: pasa el ciclista (la norma nombra al ciclomotor)."),
               ("Single-platform streets: pedestrians first anywhere. Moped riders are vulnerable users.", "Plataforma única: el peatón primero en cualquier punto. El ciclomotorista es usuario vulnerable.")],
        trap=("Thinking pedestrians only have priority on a marked crossing.", "Pensar que el peatón solo tiene prioridad en un paso señalizado.")),
    "narrow": dict(sec=3, en="Narrow stretches", es="Estrechamientos",
        recap=[("Signs: R-6 blue square = you first; R-5 red circle = oncoming first.", "Señales: R-6 cuadrado azul = pasas tú; R-5 círculo rojo = pasa el que viene."),
               ("No signs: whoever entered first; in doubt, the 10-step list.", "Sin señales: el que entró primero; en duda, la lista de 10 puestos."),
               ("Two-wheeled moped 10th, three-wheeled 9th, light quadricycle 8th.", "Ciclomotor de dos ruedas 10.º, de tres 9.º, cuatriciclo ligero 8.º."),
               ("Same step: longer reversing distance. Steep (≥ 7 %): uphill first.", "Mismo puesto: mayor marcha atrás. Pendiente (≥ 7 %): pasa el que sube.")],
        trap=("Applying the list when it is clear who entered first.", "Aplicar la lista cuando está claro quién entró primero.")),
    "emergency": dict(sec=4, en="Emergency vehicles and police", es="Vehículos de urgencia y policía",
        recap=[("Police, fire, civil protection, ambulances, public or private, on urgent service.", "Policía, bomberos, protección civil, asistencia sanitaria, públicos o privados, en servicio urgente."),
               ("Blue light V-1 and siren together; light alone if no danger.", "Luz azul V-1 y sirena a la vez; solo luz si no hay peligro."),
               ("Make way: move right, or stop if needed.", "Facilitar el paso: apartarse a la derecha o detenerse si hace falta."),
               ("Police red light flashing forward: stop on the right, in front of the police.", "Luz roja policial hacia delante: detenerse a la derecha, delante de la policía.")],
        trap=("Taking the forward red light as a request to let the police pass.", "Tomar la luz roja hacia delante como una petición de paso.")),
}

# ---------------------------------------------------------------------------------------------- 1.1 signed junctions
Q("sg1", "signed", "You want to turn left at this give-way sign. Which vehicles must you let through?", "Quieres girar a la izquierda en este ceda el paso. ¿A qué vehículos debes dejar pasar?",
  [("Both, 1 and 2.", "A los dos, el 1 y el 2."), ("Only 2, which comes from your right.", "Solo al 2, que viene por tu derecha."), ("Neither, if you arrived first.", "A ninguno, si llegaste primero.")],
  "At a give-way sign you give way to vehicles on the priority road whichever side they come from.", "En un ceda el paso se cede a los vehículos de la vía preferente vengan por el lado que vengan.", fig=D.q_give_way)
Q("sg2", "signed", "Nobody is coming. What must you do at this sign?", "No viene nadie. ¿Qué debes hacer ante esta señal?",
  [("Stop completely at the line, then go on when it is safe.", "Detenerte por completo en la línea y seguir cuando sea seguro."),
   ("Slow down and go on without stopping, as the road is clear.", "Reducir la velocidad y seguir sin detenerte, porque la vía está libre."),
   ("Stop only if a vehicle is coming.", "Detenerte solo si viene algún vehículo.")],
  "STOP always means a complete stop, even with nobody in sight; then you give way.", "El stop obliga siempre a detenerse por completo, aunque no se vea a nadie; después se cede el paso.", fig=D.q_stop)
Q("sg3", "signed", "There is a STOP sign but no stop line. Where do you stop?", "Hay una señal de stop pero no hay línea de detención. ¿Dónde te detienes?",
  [("Immediately before the junction.", "Inmediatamente antes de la intersección."), ("Next to the sign, wherever it is.", "Junto a la señal, esté donde esté."), ("Inside the junction, to see better.", "Dentro de la intersección, para ver mejor.")],
  "If you still can’t see from there, stop again where you can see, without putting anyone at risk.", "Si aun así no ves, detente de nuevo donde veas, sin poner a nadie en peligro.")
Q("sg4", "signed", "An agent waves you on, but your traffic light is red. What do you do?", "Un agente te indica que pases, pero tu semáforo está en rojo. ¿Qué haces?",
  [("Obey the agent and go on.", "Obedecer al agente y pasar."), ("Wait for the green light.", "Esperar al verde."), ("Give way to vehicles from the right and then go.", "Ceder a los de la derecha y luego pasar.")],
  "Agents come first in the order of precedence of signals.", "Los agentes van primero en el orden de prioridad de las señales.")
Q("sg5", "signed", "A temporary sign at road works contradicts a permanent sign. Which do you follow?", "Una señal circunstancial de obras contradice a una señal fija. ¿Cuál sigues?",
  [("The temporary sign.", "La circunstancial."), ("The permanent sign.", "La fija."), ("The road markings.", "Las marcas viales.")],
  "Order: agents → temporary signs → traffic lights → vertical signs → road markings.", "Orden: agentes → señalización circunstancial → semáforos → señales verticales → marcas viales.")
Q("sg6", "signed", "A traffic light is switched off and there is a give-way sign at the same junction. What applies?", "Un semáforo está apagado y en la misma intersección hay un ceda el paso. ¿Qué rige?",
  [("The give-way sign.", "El ceda el paso."), ("The right-hand rule.", "La regla de la derecha."), ("Nothing: you have priority.", "Nada: tienes prioridad.")],
  "With the light off, the vertical sign regulates the junction.", "Con el semáforo apagado, regula la intersección la señal vertical.")
Q("sg7", "signed", "A triangular warning sign shows a thick vertical line crossed by a thin one. It tells you that…", "Una señal triangular muestra un trazo vertical grueso cruzado por uno fino. Te indica que…",
  [("you have priority at the next junction.", "tienes prioridad en la próxima intersección."), ("you must give way at the next junction.", "debes ceder el paso en la próxima intersección."), ("a narrow stretch is coming.", "se acerca un estrechamiento.")],
  "P-1 family: the thick line is your road, which has priority; the thin line gives way to you.", "Familia P-1: el trazo grueso es tu vía, con prioridad; el fino te cede el paso.")
Q("sg8", "signed", "A flashing amber light at a junction…", "Un ámbar intermitente en una intersección…",
  [("asks for extra care and leaves the priority rules or signs in force.", "obliga a extremar la precaución y deja en vigor las normas o señales de prioridad."),
   ("gives you priority.", "te da prioridad."), ("obliges you to stop.", "te obliga a detenerte.")],
  "It gives no priority to anyone: the signs or the general rules decide.", "No da prioridad a nadie: deciden las señales o las normas generales.")

Q("sg9", "signed", "An inverted white triangle painted on the road before a junction means…", "Un triángulo blanco invertido pintado en la calzada antes de una intersección significa…",
  [("give way.", "ceda el paso."), ("you have priority.", "tienes prioridad."), ("stop completely.", "detención obligatoria.")],
  "Road markings regulate priority too: the painted triangle is a give-way marking.", "Las marcas viales también regulan la prioridad: el triángulo pintado es la marca de ceda el paso.")
Q("sg10", "signed", "You have stopped at a STOP sign. Now you must…", "Te has detenido en un stop. Ahora debes…",
  [("give way to the vehicles on the priority road, from either side.", "ceder el paso a los vehículos de la vía preferente, vengan por donde vengan."),
   ("go on: stopping is all the sign asks.", "seguir: detenerse es lo único que pide la señal."),
   ("give way only to vehicles from your right.", "ceder el paso solo a los que vienen por tu derecha.")],
  "STOP = stop and then give way, like a give-way sign.", "Stop = detenerse y después ceder el paso, como en un ceda el paso.")

# ---------------------------------------------------------------------------------------------- 1.2 unsigned junctions
Q("un1", "unsigned", "In this junction without signs, who goes first?", "En esta intersección sin señales, ¿quién pasa primero?",
  [("The car, because it comes from your right.", "El turismo, porque viene por tu derecha."), ("You, because you are on a moped.", "Tú, porque vas en ciclomotor."), ("Whoever is faster.", "El que vaya más rápido.")],
  "Without signs you give way to vehicles approaching from your right.", "Sin señales se cede el paso a los vehículos que se aproximan por la derecha.", fig=D.q_right_car)
Q("un2", "unsigned", "You ride on the paved road. A car comes along the dirt track from your right. Who goes first?", "Circulas por la vía pavimentada. Un turismo llega por el camino de tierra desde tu derecha. ¿Quién pasa primero?",
  [("You.", "Tú."), ("The car, because it comes from your right.", "El turismo, porque viene por tu derecha."), ("Whoever arrives first.", "El que llegue antes.")],
  "A paved road has priority over an unpaved one, even if the unpaved one is on your right.", "La vía pavimentada tiene prioridad sobre la que no lo está, aunque esta venga por tu derecha.", fig=D.q_dirt)
Q("un3", "unsigned", "A tram reaches this junction without signs from your left. Who goes first?", "Un tranvía llega por tu izquierda a esta intersección sin señales. ¿Quién pasa primero?",
  [("The tram.", "El tranvía."), ("You, because it comes from your left.", "Tú, porque viene por tu izquierda."), ("Whoever arrives first.", "El que llegue antes.")],
  "Vehicles running on rails have priority over all other road users.", "Los vehículos que circulan sobre raíles tienen prioridad sobre los demás usuarios.", fig=D.q_tram)
Q("un4", "unsigned", "You want to enter this roundabout, which has no signs. A car is already going round. Who goes first?", "Quieres entrar en esta glorieta, que no tiene señales. Un turismo ya circula por ella. ¿Quién pasa primero?",
  [("The car already in the roundabout.", "El turismo que ya está en la glorieta."), ("You, because the car comes from your left.", "Tú, porque el turismo viene por tu izquierda."), ("Whoever is faster.", "El que vaya más rápido.")],
  "Vehicles inside a roundabout go before those wanting to enter.", "Los que están dentro de la glorieta pasan antes que los que quieren entrar.", fig=D.q_roundabout)
Q("un5", "unsigned", "Three vehicles reach this junction without signs at the same time. In what order do they go?", "Tres vehículos llegan a la vez a esta intersección sin señales. ¿En qué orden pasan?",
  [("1, then you, then 2.", "El 1, después tú y después el 2."), ("You, then 1, then 2.", "Tú, después el 1 y después el 2."), ("2, then you, then 1.", "El 2, después tú y después el 1.")],
  "Each gives way to the one on its right. Vehicle 1 has nobody on its right, so it goes first; you are on vehicle 2’s right.", "Cada uno cede al que tiene a su derecha. El 1 no tiene a nadie a su derecha y pasa primero; tú estás a la derecha del 2.", fig=D.q_three)
Q("un6", "unsigned", "You are already going round a roundabout without signs. A car wants to enter from your right. Who goes first?", "Ya circulas por una glorieta sin señales. Un turismo quiere entrar por tu derecha. ¿Quién pasa primero?",
  [("You.", "Tú."), ("The car, because it comes from your right.", "El turismo, porque viene por tu derecha."), ("The larger vehicle.", "El vehículo más grande.")],
  "Being inside the roundabout gives you priority over those entering, even from your right.", "Estar dentro de la glorieta te da prioridad sobre los que entran, aunque vengan por tu derecha.")
Q("un7", "unsigned", "Which of these is NOT an exception to the right-hand rule?", "¿Cuál de estas NO es una excepción a la regla de la derecha?",
  [("A bigger vehicle coming from the left.", "Un vehículo más grande que viene por la izquierda."), ("A tram coming from the left.", "Un tranvía que viene por la izquierda."), ("A vehicle already in a roundabout.", "Un vehículo que ya está en una glorieta.")],
  "The exceptions are: paved road, rails, roundabouts, and autopistas and autovías. Size gives no priority at a junction.", "Las excepciones son: vía pavimentada, raíles, glorietas, y autopistas y autovías. El tamaño no da prioridad en una intersección.")
Q("un8", "unsigned", "A warning sign shows a black X inside a red triangle. At the next junction…", "Una señal de peligro muestra un aspa negra dentro de un triángulo rojo. En la próxima intersección…",
  [("the general rule applies: give way to the right.", "rige la norma general: ceder el paso a la derecha."), ("you have priority.", "tienes prioridad."), ("you must stop.", "debes detenerte.")],
  "P-2 “junction with priority to the right” just reminds you of the general rule.", "La P-2 «intersección con prioridad de la derecha» solo recuerda la norma general.")

Q("un9", "unsigned", "At a junction without signs a car comes from your right and wants to turn left, across your path. Who goes first?", "En una intersección sin señales, un turismo llega por tu derecha y quiere girar a la izquierda, cruzando tu trayectoria. ¿Quién pasa primero?",
  [("The car, because it comes from your right.", "El turismo, porque viene por tu derecha."), ("You, because it is turning.", "Tú, porque él gira."), ("You, because you go straight on.", "Tú, porque sigues recto.")],
  "The right-hand rule does not depend on where each vehicle is going.", "La regla de la derecha no depende de hacia dónde va cada vehículo.")

# ---------------------------------------------------------------------------------------------- 1.3 how to act
Q("cd1", "conduct", "You must give way. When may you go on?", "Debes ceder el paso. ¿Cuándo puedes seguir?",
  [("When you are sure you won’t force the other to change path or speed abruptly.", "Cuando estés seguro de no obligar al otro a cambiar bruscamente de trayectoria o velocidad."),
   ("When the other vehicle is at least 10 metres away.", "Cuando el otro vehículo esté a más de 10 metros."),
   ("As soon as you have signalled.", "En cuanto hayas señalizado.")],
  "Giving way means not forcing the one with priority to brake or swerve.", "Ceder el paso significa no obligar al que tiene prioridad a frenar o a desviarse.")
Q("cd2", "conduct", "Your light is green, but cars are queued just after this junction. What do you do?", "Tu semáforo está en verde, pero hay coches parados justo después de esta intersección. ¿Qué haces?",
  [("Wait before the box until there is room to get across.", "Esperar antes de la cuadrícula hasta que haya sitio para cruzar."),
   ("Enter: the light is green.", "Entrar: el semáforo está en verde."),
   ("Enter and weave between the cars.", "Entrar y pasar entre los coches.")],
  "Even with priority you must not enter a junction where you will probably stop and block the cross traffic.", "Aun con prioridad no debes entrar en una intersección donde previsiblemente quedarás detenido bloqueando el tráfico transversal.", fig=D.q_box)
Q("cd3", "conduct", "You are stuck inside a junction with traffic lights, blocking the cross traffic. You…", "Te has quedado detenido dentro de una intersección con semáforo y bloqueas el tráfico transversal. Tú…",
  [("leave it without waiting for your light to change, without hindering those on green.", "sales sin esperar a que cambie tu semáforo, sin entorpecer a los que tienen verde."),
   ("wait for your green light.", "esperas a tu verde."),
   ("reverse out of it.", "sales marcha atrás.")],
  "Clear the junction as soon as you can do so without getting in the way of those moving.", "Despeja la intersección en cuanto puedas sin entorpecer a los que circulan.")
Q("cd4", "conduct", "How do you show early that you are going to give way?", "¿Cómo muestras con antelación que vas a ceder el paso?",
  [("By slowing down gradually.", "Reduciendo la velocidad paulatinamente."), ("By flashing your headlight.", "Con ráfagas de luz."), ("By sounding the horn.", "Tocando el claxon.")],
  "Your way of riding should tell others, above all by gradual braking.", "Tu forma de circular debe indicarlo, sobre todo reduciendo la velocidad poco a poco.")
Q("cd5", "conduct", "With priority, may you enter a pedestrian crossing where you will probably have to stop on it?", "Teniendo prioridad, ¿puedes entrar en un paso de peatones donde probablemente quedarás detenido?",
  [("No.", "No."), ("Yes, if nobody is crossing at that moment.", "Sí, si en ese momento no cruza nadie."), ("Yes, on a moped, because it takes little room.", "Sí, en ciclomotor, porque ocupa poco.")],
  "Nor a cycle crossing or a junction: don’t stop on them.", "Tampoco en un paso para ciclistas ni en una intersección: no te quedes detenido en ellos.")
Q("cd6", "conduct", "A yellow criss-cross grid painted in a junction means…", "Una cuadrícula amarilla pintada en una intersección significa…",
  [("don’t enter if you might have to stop inside it.", "no entrar si puedes quedar detenido dentro."), ("a parking area for mopeds.", "zona de aparcamiento para ciclomotores."), ("a stopping place for buses.", "zona de parada de autobuses.")],
  "It keeps the junction clear for the cross traffic.", "Mantiene la intersección despejada para el tráfico transversal.")
Q("cd7", "conduct", "You have priority at a junction, but a van turning across your path doesn’t seem to see you. What should you do?", "Tienes prioridad en una intersección, pero una furgoneta que gira hacia tu trayectoria no parece verte. ¿Qué debes hacer?",
  [("Slow down and be ready to stop: having priority won’t protect you.", "Reducir y estar preparado para detenerte: tener prioridad no te protege."),
   ("Keep your speed: you have priority.", "Mantener la velocidad: tienes prioridad."),
   ("Speed up to cross before it.", "Acelerar para cruzar antes que ella.")],
  "A moped is easy to miss. Ride defensively even when the rule is on your side.", "El ciclomotor pasa desapercibido con facilidad. Circula a la defensiva aunque la norma esté de tu lado.")

# ---------------------------------------------------------------------------------------------- 2. pedestrians, cyclists, animals
Q("vu1", "vulnerable", "As a general rule, on the carriageway and the shoulder, who has priority when paths cross?", "Como norma general, en la calzada y el arcén, ¿quién tiene prioridad cuando se cruzan las trayectorias?",
  [("Drivers, except in the cases set out.", "Los conductores, salvo en los casos señalados."), ("Pedestrians, always.", "Los peatones, siempre."), ("Animals, always.", "Los animales, siempre.")],
  "The exceptions protect pedestrians, cyclists and animals in specific situations.", "Las excepciones protegen a peatones, ciclistas y animales en situaciones concretas.")
Q("vu2", "vulnerable", "You turn right into this street. Two pedestrians are crossing it where there is no crossing. Who goes first?", "Giras a la derecha hacia esta calle. Dos peatones la cruzan donde no hay paso. ¿Quién pasa primero?",
  [("The pedestrians.", "Los peatones."), ("You, because there is no pedestrian crossing.", "Tú, porque no hay paso de peatones."), ("Whoever arrives first.", "El que llegue antes.")],
  "When you turn into a road that pedestrians are crossing, they go first even without a crossing.", "Cuando giras hacia una vía que están cruzando peatones, pasan ellos aunque no haya paso.", fig=D.q_turn_ped)
Q("vu3", "vulnerable", "You are about to turn right across this cycle lane. The cyclist rides straight on. Who goes first?", "Vas a girar a la derecha cruzando este carril bici. El ciclista sigue recto. ¿Quién pasa primero?",
  [("The cyclist.", "El ciclista."), ("You, because you signalled first.", "Tú, porque señalizaste antes."), ("You, because mopeds have priority over bicycles.", "Tú, porque el ciclomotor tiene prioridad sobre la bicicleta.")],
  "Cyclists on a signed cycle lane, and cyclists close by when a moped turns, go first.", "El ciclista que circula por un carril bici señalizado, y el que está próximo cuando el ciclomotor gira, pasa primero.", fig=D.q_turn_bike)
Q("vu4", "vulnerable", "Passengers have just got off a bus at a signed stop and are walking between the bus and the nearest pavement. You…", "Unos viajeros acaban de bajar de un autobús en una parada señalizada y caminan entre el autobús y la acera más próxima. Tú…",
  [("let them pass.", "les dejas pasar."), ("have priority: they are on the carriageway.", "tienes prioridad: están en la calzada."), ("pass slowly between them.", "pasas despacio entre ellos.")],
  "Bus passengers between the bus and the nearest pedestrian zone or refuge go first.", "Los viajeros que están entre el autobús y la zona peatonal o refugio más próximo pasan primero.")
Q("vu5", "vulnerable", "A group of cyclists is crossing a junction and the first one has already started. You…", "Un grupo de ciclistas cruza una intersección y el primero ya ha empezado. Tú…",
  [("let the whole group pass.", "dejas pasar a todo el grupo."), ("go after the first cyclist.", "pasas detrás del primer ciclista."), ("have priority over the rest of the group.", "tienes prioridad sobre el resto del grupo.")],
  "Once the first has started crossing (or entered a roundabout), the group counts as one moving unit.", "En cuanto el primero ha iniciado el cruce (o entrado en una glorieta), el grupo cuenta como una unidad móvil.")
Q("vu6", "vulnerable", "A school row is crossing the road where there is no pedestrian crossing. You…", "Una fila escolar cruza la vía donde no hay paso de peatones. Tú…",
  [("let it pass.", "la dejas pasar."), ("have priority.", "tienes prioridad."), ("sound the horn so they hurry.", "tocas el claxon para que se den prisa.")],
  "School rows, troops on foot and organised processions go first.", "Las filas escolares, las tropas en formación y las comitivas organizadas pasan primero.")
Q("vu7", "vulnerable", "Sheep are crossing on a signed cañada. Who has priority?", "Unas ovejas cruzan por una cañada señalizada. ¿Quién tiene prioridad?",
  [("The animals.", "Los animales."), ("You.", "Tú."), ("Whoever arrives first.", "El que llegue antes.")],
  "On a signed cañada the animals go first.", "En una cañada señalizada pasan primero los animales.")
Q("vu8", "vulnerable", "A pedestrian crosses this street, where road and pavement are at the same level, away from any crossing. Who goes first?", "Un peatón cruza esta calle, con calzada y acera al mismo nivel, lejos de cualquier paso. ¿Quién pasa primero?",
  [("The pedestrian: in a single-platform zone pedestrians have priority anywhere.", "El peatón: en una zona de plataforma única tiene prioridad en cualquier punto."),
   ("You, because there is no crossing.", "Tú, porque no hay paso."), ("You, if you sound the horn first.", "Tú, si tocas antes el claxon.")],
  "Since 1 October 2026 the pedestrian has priority at any point of a single-platform street.", "Desde el 1 de octubre de 2026 el peatón tiene prioridad en cualquier punto de una calle de plataforma única.", fig=D.q_platform_ped)
Q("vu9", "vulnerable", "You leave a garage across the pavement and a pedestrian is walking along it. You…", "Sales de un garaje cruzando la acera y un peatón camina por ella. Tú…",
  [("let the pedestrian pass.", "dejas pasar al peatón."), ("have priority because you are leaving.", "tienes prioridad porque sales."), ("sound the horn and go.", "tocas el claxon y sales.")],
  "Crossing a pedestrian zone by a passage made for it, the pedestrian goes first.", "Al cruzar una zona peatonal por un paso habilitado, pasa primero el peatón.")
Q("vu10", "vulnerable", "Since October 2026, which of these is legally a vulnerable road user?", "Desde octubre de 2026, ¿cuál de estos es legalmente un usuario vulnerable?",
  [("A moped rider.", "El conductor de un ciclomotor."), ("A bus driver.", "El conductor de un autobús."), ("A van driver.", "El conductor de una furgoneta.")],
  "Pedestrians, cyclists, VMP riders and riders and passengers of mopeds and motorcycles.", "Peatones, ciclistas, conductores de VMP y conductores y pasajeros de ciclomotores y motocicletas.")
Q("vu11", "vulnerable", "Out of town you turn into a side road. A cyclist on the shoulder of the road you are leaving is close by and goes straight on. You…", "Fuera de poblado giras hacia una vía lateral. Un ciclista que va por el arcén de la vía que dejas está próximo y sigue recto. Tú…",
  [("let the cyclist go first.", "dejas pasar primero al ciclista."), ("turn first, because the cyclist is on the shoulder.", "giras primero, porque el ciclista va por el arcén."), ("sound the horn and turn.", "tocas el claxon y giras.")],
  "Cyclists on a shoulder, and cyclists close by when a moped turns, have priority.", "Los ciclistas que van por el arcén, y los que están próximos cuando el ciclomotor gira, tienen prioridad.")
Q("vu12", "vulnerable", "On a moped, you cross a shoulder used by pedestrians who have no pavement. You…", "En ciclomotor cruzas un arcén por el que caminan peatones que no tienen acera. Tú…",
  [("let them go first.", "les dejas pasar."), ("have priority on the shoulder.", "tienes prioridad en el arcén."), ("sound the horn and cross.", "tocas el claxon y cruzas.")],
  "When your vehicle crosses a shoulder used by pedestrians, cyclists or animals with no pedestrian zone, they go first.", "Cuando cruzas un arcén por el que van peatones, ciclistas o animales sin zona peatonal, pasan primero ellos.")
Q("vu13", "vulnerable", "Your light turns green while a pedestrian is still crossing in front of you. You…", "Tu semáforo se pone en verde mientras un peatón aún cruza delante de ti. Tú…",
  [("wait until the pedestrian has finished crossing.", "esperas a que el peatón termine de cruzar."), ("go: the green gives you priority.", "pasas: el verde te da prioridad."), ("sound the horn so they hurry.", "tocas el claxon para que se dé prisa.")],
  "A green light never lets you run into someone who is still crossing.", "El verde nunca te permite echarte encima de quien aún está cruzando.")

# ---------------------------------------------------------------------------------------------- 3. narrow stretches
Q("nr1", "narrow", "In a narrow stretch without signs, who goes first?", "En un estrechamiento sin señales, ¿quién pasa primero?",
  [("The vehicle that entered first.", "El vehículo que entró primero."), ("The heavier vehicle.", "El más pesado."), ("Always the one going uphill.", "Siempre el que sube.")],
  "The list of vehicles only applies when it is unclear who entered first.", "La lista de vehículos solo se aplica si hay duda sobre quién entró primero.")
Q("nr2", "narrow", "You and this bus reach a narrow stretch without signs at the same time. Who goes first?", "Este autobús y tú llegáis a la vez a un estrechamiento sin señales. ¿Quién pasa primero?",
  [("The bus.", "El autobús."), ("You, because a moped is quicker to get through.", "Tú, porque el ciclomotor pasa más rápido."), ("The one going downhill.", "El que baje.")],
  "In doubt, the vehicle harder to manoeuvre goes first: bus 5th, two-wheeled moped 10th.", "En caso de duda pasa el de mayor dificultad de maniobra: autobús 5.º, ciclomotor de dos ruedas 10.º.", fig=D.q_narrow_bus)
Q("nr3", "narrow", "You drive this light quadricycle. A two-wheeled moped reaches the narrow stretch at the same time. Who goes first?", "Conduces este cuatriciclo ligero. Un ciclomotor de dos ruedas llega a la vez al estrechamiento. ¿Quién pasa primero?",
  [("You, in the light quadricycle.", "Tú, con el cuatriciclo ligero."), ("The two-wheeled moped.", "El ciclomotor de dos ruedas."), ("The one that would reverse further.", "El que tendría que retroceder más.")],
  "Light quadricycles are 8th in the list, two-wheeled mopeds 10th: the quadricycle goes first.", "Los cuatriciclos ligeros son 8.º en la lista y los ciclomotores de dos ruedas 10.º: pasa el cuatriciclo.", fig=D.q_narrow_quad)
Q("nr4", "narrow", "In doubt in a narrow stretch, your two-wheeled moped meets a car. Who goes first?", "Con duda en un estrechamiento, tu ciclomotor de dos ruedas se encuentra con un turismo. ¿Quién pasa primero?",
  [("The car.", "El turismo."), ("Your moped.", "Tu ciclomotor."), ("The one that arrived from the right.", "El que llegó por la derecha.")],
  "Cars are 7th; two-wheeled mopeds are last, 10th.", "Los turismos son 7.º; los ciclomotores de dos ruedas, los últimos, 10.º.")
Q("nr5", "narrow", "In doubt in a narrow stretch, your two-wheeled moped meets a bicycle. They share the same step, so…", "Con duda en un estrechamiento, tu ciclomotor de dos ruedas se encuentra con una bicicleta. Comparten puesto, así que…",
  [("the one that would have to reverse further goes first.", "pasa el que tendría que retroceder más distancia."), ("the bicycle always goes first.", "la bicicleta pasa siempre."), ("the moped always goes first.", "el ciclomotor pasa siempre.")],
  "Same step: longer reversing distance; if equal, greater width, length or MMA.", "Mismo puesto: mayor distancia de marcha atrás; si es igual, mayor anchura, longitud o MMA.")
Q("nr6", "narrow", "Where is a three-wheeled moped in the order of a narrow stretch?", "¿Dónde está el ciclomotor de tres ruedas en el orden de un estrechamiento?",
  [("9th, ahead of two-wheeled mopeds.", "9.º, por delante de los ciclomotores de dos ruedas."), ("10th, with two-wheeled mopeds.", "10.º, con los de dos ruedas."), ("1st.", "1.º.")],
  "With three-wheeled vehicles and motorcycles with sidecar.", "Con los vehículos de tres ruedas y las motos con sidecar.")
Q("nr7", "narrow", "You reach this narrow bridge. What does the sign mean for you?", "Llegas a este puente estrecho. ¿Qué significa la señal para ti?",
  [("You have priority over oncoming vehicles.", "Tienes prioridad respecto al sentido contrario."), ("You must give way to oncoming vehicles.", "Debes ceder el paso al sentido contrario."), ("Entry is forbidden.", "Entrada prohibida.")],
  "R-6, square and blue: the priority is yours.", "R-6, cuadrada y azul: la prioridad es tuya.", fig=D.q_r6)
Q("nr8", "narrow", "You reach this narrow bridge. What does the sign mean for you?", "Llegas a este puente estrecho. ¿Qué significa la señal para ti?",
  [("You must give way to oncoming vehicles.", "Debes ceder el paso a los que vienen de frente."), ("You have priority.", "Tienes prioridad."), ("Only mopeds may cross.", "Solo pueden pasar ciclomotores.")],
  "R-5, round with a red border: the oncoming vehicles go first.", "R-5, redonda con borde rojo: pasan primero los que vienen de frente.", fig=D.q_r5)
Q("nr9", "narrow", "On a narrow bridge two vehicles meet. One end had a give-way sign. Who reverses?", "En un puente estrecho se encuentran dos vehículos. En un extremo había un ceda el paso. ¿Quién retrocede?",
  [("The one that came in by the give-way end.", "El que entró por el extremo del ceda el paso."), ("The one that came in by the other end.", "El que entró por el otro extremo."), ("The lighter one.", "El más ligero.")],
  "Also when that end has an R-5 sign.", "También cuando ese extremo tiene la señal R-5.")
Q("nr10", "narrow", "A narrow stretch on a slope of 9 %. Who goes first?", "Un estrechamiento en una pendiente del 9 %. ¿Quién pasa primero?",
  [("The vehicle going uphill, unless it could reach a lay-by first.", "El que sube, salvo que pueda llegar antes a un apartadero."), ("The vehicle going downhill.", "El que baja."), ("The lighter vehicle.", "El más ligero.")],
  "On steep gradients (7 % or more) uphill goes first.", "En pendientes pronunciadas (7 % o más) pasa el que sube.")
Q("nr11", "narrow", "In doubt in a narrow stretch, a lorry and a bus meet. Who goes first?", "Con duda en un estrechamiento, se encuentran un camión y un autobús. ¿Quién pasa primero?",
  [("The bus.", "El autobús."), ("The lorry.", "El camión."), ("The one going downhill.", "El que baja.")],
  "Buses are 5th and lorries 6th in the list.", "Los autobuses son 5.º y los camiones 6.º en la lista.")

# ---------------------------------------------------------------------------------------------- 4. emergency vehicles and police
Q("em1", "emergency", "An ambulance with blue lights and siren comes up behind you. What do you do?", "Una ambulancia con luces azules y sirena se acerca por detrás. ¿Qué haces?",
  [("Move to your right, and stop if necessary, to let it through.", "Apartarte a tu derecha y detenerte si es preciso para dejarla pasar."),
   ("Speed up to keep ahead of it.", "Acelerar para seguir por delante."),
   ("Brake hard where you are.", "Frenar bruscamente donde estás.")],
  "As soon as you notice an emergency vehicle, make way: normally move right, or stop.", "En cuanto percibas un vehículo de urgencia, facilítale el paso: normalmente apartándote a la derecha o deteniéndote.", fig=D.q_ambulance)
Q("em2", "emergency", "The police car behind you, with blue lights and siren, switches on a red light flashing forward. You must…", "El coche de policía que va detrás de ti, con luces azules y sirena, activa una luz roja que destella hacia delante. Debes…",
  [("stop on the right, in front of the police vehicle, and stay there.", "detenerte a la derecha, delante del vehículo policial, y permanecer allí."),
   ("move aside and let it pass.", "apartarte y dejarlo pasar."),
   ("ride on to the next town.", "seguir hasta el próximo pueblo.")],
  "The forward red light is an order to stop (since July 2025). Then follow the agent’s instructions.", "La luz roja hacia delante es una orden de detención (desde julio de 2025). Después, sigue las instrucciones del agente.", fig=D.q_police)
Q("em3", "emergency", "When is a vehicle on urgent service a priority vehicle?", "¿Cuándo es prioritario un vehículo en servicio de urgencia?",
  [("When it uses its blue light and siren at the same time.", "Cuando usa a la vez la luz azul y la sirena."), ("Only when it uses the horn.", "Solo cuando usa el claxon."), ("When it switches on its dipped headlights.", "Cuando enciende la luz de cruce.")],
  "The light alone is enough only when leaving out the siren is no danger.", "Solo la luz basta únicamente cuando omitir la sirena no entraña peligro.")
Q("em4", "emergency", "What colour is the V-1 light of priority vehicles?", "¿De qué color es la luz V-1 de los vehículos prioritarios?",
  [("Blue.", "Azul."), ("Amber.", "Amarilla."), ("Green.", "Verde.")],
  "One or more blue lights. Amber lights belong to works and assistance vehicles.", "Una o varias luces azules. Las luces amarillas son de vehículos de obras y de auxilio.")
Q("em5", "emergency", "Which of these is a priority vehicle?", "¿Cuál de estos es un vehículo prioritario?",
  [("A private ambulance on urgent service with light and siren on.", "Una ambulancia privada en servicio urgente con luz y sirena."), ("A taxi with its hazard lights on.", "Un taxi con la luz de emergencia encendida."), ("A school bus.", "Un autobús escolar.")],
  "Emergency vehicles count whether public or private, when on urgent service and signalling it.", "Los vehículos de urgencia cuentan sean públicos o privados, si están en servicio urgente y lo señalizan.")
Q("em6", "emergency", "A priority vehicle on urgent service must always obey…", "Un vehículo prioritario en servicio urgente debe obedecer siempre…",
  [("the orders of traffic agents.", "las órdenes de los agentes."), ("the speed limits.", "los límites de velocidad."), ("the traffic lights.", "los semáforos.")],
  "It may skip limits and other rules on its own responsibility, never an agent’s orders.", "Puede no respetar límites y otras normas bajo su responsabilidad, nunca las órdenes de los agentes.")
Q("em7", "emergency", "You must rush someone to hospital in an ordinary car. What may you do?", "Debes llevar urgentemente a alguien al hospital en un coche normal. ¿Qué puedes hacer?",
  [("Warn with the horn on and off and hazard lights, obeying every rule.", "Avisar con el claxon intermitente y la luz de emergencia, respetando todas las normas."),
   ("Exceed the limits, because it is an emergency.", "Superar los límites, porque es una urgencia."),
   ("Take priority at junctions.", "Pasar con prioridad en las intersecciones.")],
  "An ordinary vehicle in an emergency has no priority; it may also wave a handkerchief.", "Un vehículo normal en una urgencia no tiene prioridad; también puede agitar un pañuelo.")
Q("em8", "emergency", "After stopping at the order of the police, you…", "Tras detenerte por orden de la policía, tú…",
  [("stay in your place and follow the agent’s instructions.", "permaneces en tu sitio y sigues las instrucciones del agente."),
   ("walk to the police car.", "vas andando al coche policial."),
   ("ride on if nobody comes within a minute.", "sigues si nadie viene en un minuto.")],
  "Instructions may come by loudspeaker or another clear means.", "Las instrucciones pueden darse por megafonía u otro medio claro.")
Q("em9", "emergency", "On an autovía with two lanes per direction, traffic stops. Where is the emergency corridor?", "En una autovía de dos carriles por sentido, el tráfico se detiene. ¿Dónde se forma el carril de emergencia?",
  [("In the centre, between the two lanes.", "En el centro, entre los dos carriles."), ("On the right-hand shoulder.", "En el arcén derecho."), ("On the left-hand shoulder.", "En el arcén izquierdo.")],
  "With three or more lanes it goes between the leftmost lane and the next one.", "Con tres o más carriles se forma entre el carril de más a la izquierda y su contiguo.")
Q("em10", "emergency", "Besides emergency services, who may also have priority when on service?", "Además de los servicios de urgencia, ¿quién puede tener también prioridad cuando presta servicio?",
  [("Road maintenance crews and vehicles going to a roadside assistance.", "Los equipos de mantenimiento de la vía y los vehículos que acuden a un auxilio en carretera."),
   ("Taxis.", "Los taxis."), ("Delivery mopeds.", "Los ciclomotores de reparto.")],
  "They have priority when on service and signalling it.", "Tienen prioridad cuando prestan servicio y lo señalizan.")
Q("em11", "emergency", "On a two-way road, an ambulance with lights and siren comes towards you. You…", "En una vía de doble sentido viene de frente una ambulancia con luces y sirena. Tú…",
  [("slow down, move to your right and stop if necessary.", "reduces, te apartas a tu derecha y te detienes si es preciso."),
   ("keep going: it is in the other direction.", "sigues: va en el otro sentido."),
   ("flash your headlight to warn it.", "le haces ráfagas para avisarle.")],
  "It may need your side of the road to overtake. Make room whichever direction it comes from.", "Puede necesitar tu lado de la vía para adelantar. Hazle sitio venga en el sentido que venga.")
Q("em12", "emergency", "May you follow closely behind an ambulance on urgent service to get through the traffic faster?", "¿Puedes seguir de cerca a una ambulancia en servicio urgente para avanzar más rápido entre el tráfico?",
  [("No: you have no priority and must keep a safe distance.", "No: no tienes prioridad y debes guardar la distancia de seguridad."),
   ("Yes, if you switch on your hazard lights.", "Sí, si enciendes la luz de emergencia."),
   ("Yes, on a moped, because it takes little room.", "Sí, en ciclomotor, porque ocupa poco.")],
  "Its priority is not yours. Others may close the gap the moment it has passed.", "Su prioridad no es la tuya. Los demás pueden cerrar el hueco en cuanto ha pasado.")
