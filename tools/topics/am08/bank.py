# -*- coding: utf-8 -*-
"""Question bank for Category AM, Topic 8 (signs). In every question the FIRST option is the correct one (the page
shuffles options when it shows them). Ids must be unique and must not start with "ai". The facts are those of the
shared sign catalogue (Category B, Topic 8) seen from the seat of a moped.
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
    "order": dict(sec=1, en="Order of priority and where signs apply", es="Orden de prioridad y aplicación",
        recap=[("Agent → temporary signs → traffic light → upright sign → marking.", "Agente → señalización circunstancial → semáforo → señal vertical → marca vial."),
               ("Same group, contradicting: the most restrictive.", "Mismo grupo y contradictorias: la más restrictiva."),
               ("A sign on the left binds only those going straight on or left.", "Una señal a la izquierda solo obliga a quien sigue recto o gira a la izquierda."),
               ("Signs beat general rules.", "Las señales prevalecen sobre las normas generales.")],
        trap=("Obeying the traffic light when an agent says otherwise.", "Obedecer al semáforo cuando el agente indica otra cosa.")),
    "agents": dict(sec=2, en="Agents’ signals", es="Señales de los agentes",
        recap=[("Arm raised vertically: everyone approaching stops.", "Brazo en alto: se detienen todos los que se acercan."),
               ("Arms out sideways: those crossing their line stop.", "Brazos extendidos: se detienen quienes cortan su dirección."),
               ("Arm out moving up and down: slow down.", "Brazo extendido arriba y abajo: reducir la velocidad."),
               ("Short whistle blasts: stop; one long blast: go.", "Toques cortos de silbato: detenerse; uno largo: reanudar la marcha.")],
        trap=("Stopping inside the junction when the arm goes up.", "Detenerse dentro del cruce cuando el agente levanta el brazo.")),
    "beacon": dict(sec=3, en="Temporary signs and beaconing", es="Señalización circunstancial y balizamiento",
        recap=[("Yellow-background signs: roadworks; they beat the white ones.", "Señales de fondo amarillo: obras; prevalecen sobre las blancas."),
               ("Variable message signs: at most two alternating messages.", "Paneles de mensaje variable: como máximo dos mensajes alternos."),
               ("Helpers of the agents: visible from 150 m.", "Auxiliares de los agentes: visibles a 150 m."),
               ("Red flag: road closed; yellow flag: extreme care.", "Bandera roja: vía cerrada; amarilla: extremar la precaución.")],
        trap=("Following the white sign instead of the yellow one at roadworks.", "Seguir la señal blanca en lugar de la amarilla en obras.")),
    "lights": dict(sec=4, en="Traffic lights", es="Semáforos",
        recap=[("Steady amber: stop as for red, unless you can’t stop safely.", "Amarillo fijo: detenerse como en rojo, salvo que no puedas hacerlo con seguridad."),
               ("Flashing amber: extreme care, give way if needed.", "Amarillo intermitente: extremar la precaución y ceder el paso si procede."),
               ("Flashing red: no passing for now (level crossings…).", "Rojo intermitente: prohibido pasar de momento (pasos a nivel…)."),
               ("Red cross over a lane: don’t use it.", "Aspa roja sobre un carril: no ocuparlo.")],
        trap=("Taking flashing amber as permission to ignore a STOP.", "Tomar el amarillo intermitente como permiso para saltarse un STOP.")),
    "warn": dict(sec=5, en="Warning signs", es="Señales de advertencia",
        recap=[("Red-bordered triangle: danger ahead.", "Triángulo con borde rojo: peligro próximo."),
               ("P-19 slippery, P-28 chippings, P-29 crosswind.", "P-19 deslizante, P-28 gravilla, P-29 viento transversal."),
               ("P-29 does not say which side the wind comes from.", "La P-29 no indica de qué lado sopla el viento."),
               ("On two wheels, grip and balance signs matter most.", "Sobre dos ruedas importan sobre todo las de adherencia y equilibrio.")],
        trap=("Thinking the windsock shows the wind’s side.", "Pensar que la manga indica de qué lado sopla el viento.")),
    "noentry": dict(sec=6, en="No-entry signs on a moped", es="Prohibición de entrada en ciclomotor",
        recap=[("R-100 and R-101 stop everyone.", "La R-100 y la R-101 detienen a todos."),
               ("R-102 and R-103 ban motor vehicles: not mopeds.", "La R-102 y la R-103 prohíben vehículos de motor: no el ciclomotor."),
               ("R-104 bans motorcycles, not mopeds.", "La R-104 prohíbe motocicletas, no ciclomotores."),
               ("R-105 bans mopeds.", "La R-105 prohíbe ciclomotores.")],
        trap=("Thinking a moped is a motor vehicle.", "Pensar que el ciclomotor es un vehículo de motor.")),
    "other": dict(sec=6, en="Other regulatory signs", es="Otras señales de reglamentación",
        recap=[("STOP: stop at the line and give way.", "STOP: detenerse en la línea y ceder el paso."),
               ("R-303 no left turn includes U-turns; R-304 lets you turn left.", "La R-303 incluye el cambio de sentido; la R-304 permite girar a la izquierda."),
               ("R-305: no overtaking motor vehicles if you must use the oncoming side.", "R-305: no adelantar a vehículos de motor invadiendo el sentido contrario."),
               ("R-413: dipped beam for everyone.", "R-413: luz de cruce para todos.")],
        trap=("Thinking R-304 also bans turning left.", "Pensar que la R-304 también prohíbe girar a la izquierda.")),
    "info": dict(sec=7, en="Indication signs", es="Señales de indicación",
        recap=[("S-1 and S-1a: no mopeds.", "S-1 y S-1a: prohibidas al ciclomotor."),
               ("S-28: 10 km/h, games allowed; S-47: 20 km/h.", "S-28: 10 km/h, juegos permitidos; S-47: 20 km/h."),
               ("S-51 lanes: only the vehicles drawn.", "Carriles S-51: solo los vehículos dibujados."),
               ("Blue squares advise; red rings order.", "Los cuadrados azules aconsejan; los círculos rojos obligan.")],
        trap=("Riding a moped onto an autovía.", "Entrar con el ciclomotor en una autovía.")),
    "marks": dict(sec=8, en="Road markings", es="Marcas viales",
        recap=[("Continuous line: don’t cross it.", "Línea continua: no se cruza."),
               ("Continuous + broken: obey the line on your side.", "Continua + discontinua: se obedece la de tu lado."),
               ("Stop line: stop; give-way line: edge forward to see.", "Línea de detención: parar; de ceda el paso: avanzar para ver."),
               ("Hatched area: only those obliged to use the shoulder.", "Cebreado: solo los obligados a circular por el arcén.")],
        trap=("Thinking a moped can never enter a hatched area.", "Pensar que el ciclomotor nunca puede entrar en un cebreado.")),
    "moped": dict(sec=9, en="Signs that single out the moped", es="Señales que distinguen al ciclomotor",
        recap=[("R-407b: compulsory for mopeds.", "R-407b: obligatoria para ciclomotores."),
               ("Cycle and VMP tracks: closed to mopeds.", "Vías para ciclos y VMP: cerradas al ciclomotor."),
               ("Advanced stop box with a motorcycle: mopeds too.", "Avanza-motos con motocicleta: también ciclomotores."),
               ("S-891: 1.5 m for you when others overtake.", "S-891: 1,5 m para ti cuando te adelantan.")],
        trap=("Riding a moped on a cycle track.", "Circular en ciclomotor por una vía ciclista.")),
    "vsigns": dict(sec=10, en="Signs on vehicles", es="Señales en los vehículos",
        recap=[("V-1 blue: priority vehicle on urgent service.", "V-1 azul: prioritario en servicio urgente."),
               ("V-2 amber: obstacle or slow work vehicle.", "V-2 amarillo: obstáculo o vehículo de trabajo lento."),
               ("V-13 “L”: first licence, AM included, for a year.", "V-13 «L»: primer permiso, también el AM, durante un año."),
               ("V-16: not compulsory on mopeds; V-20: not under 1 m wide.", "V-16: no obligatoria en ciclomotor; V-20: no en menos de 1 m de ancho.")],
        trap=("Thinking the AM doesn’t count as a first licence.", "Pensar que el AM no cuenta como primer permiso.")),
}

# ---------------------------------------------------------------- order
Q("or1", "order", "An agent tells you to go on while the traffic light is red. What do you do?", "Un agente te indica que sigas mientras el semáforo está en rojo. ¿Qué haces?",
  [("Follow the agent.", "Obedeces al agente."), ("Wait for green.", "Esperas al verde."), ("Go on only if no one is coming.", "Sigues solo si no viene nadie.")],
  "Agents’ orders come first of all.", "Las órdenes de los agentes prevalecen sobre todo lo demás.")
Q("or2", "order", "Which comes first: a traffic light or an upright sign?", "¿Qué prevalece: un semáforo o una señal vertical?",
  [("The traffic light.", "El semáforo."), ("The upright sign.", "La señal vertical."), ("The most recent one.", "La más reciente.")],
  "Order: agents, temporary signs, lights, upright signs, markings.", "Orden: agentes, señalización circunstancial, semáforos, señales verticales, marcas viales.")
Q("or3", "order", "Two upright signs contradict each other. Which do you obey?", "Dos señales verticales se contradicen. ¿Cuál obedeces?",
  [("The more restrictive one.", "La más restrictiva."), ("The one on the right.", "La de la derecha."), ("The bigger one.", "La más grande.")],
  "Within the same group, the most restrictive wins.", "Dentro del mismo grupo prevalece la más restrictiva.")
Q("or4", "order", "A sign stands only on the left of the road. Whom does it bind?", "Una señal está solo a la izquierda de la vía. ¿A quién obliga?",
  [("Those going straight on or turning left.", "A quienes siguen recto o giran a la izquierda."), ("Everyone.", "A todos."), ("Only those turning right.", "Solo a quienes giran a la derecha.")],
  "On the right, a sign binds everyone.", "A la derecha, la señal obliga a todos.")
Q("or5", "order", "A sign and a general traffic rule say different things. Which do you follow?", "Una señal y una norma general de circulación dicen cosas distintas. ¿Qué sigues?",
  [("The sign.", "La señal."), ("The general rule.", "La norma general."), ("Whichever is less strict.", "La menos estricta.")],
  "Signs prevail over the general rules.", "Las señales prevalecen sobre las normas generales.")
Q("or6", "order", "At roadworks, a yellow-background sign and a white one contradict each other. Which do you obey?", "En obras, una señal de fondo amarillo y otra de fondo blanco se contradicen. ¿Cuál obedeces?",
  [("The yellow one.", "La amarilla."), ("The white one.", "La blanca."), ("Neither.", "Ninguna.")],
  "Temporary roadworks signs come before the permanent ones.", "La señalización circunstancial de obras prevalece sobre la permanente.")

# ---------------------------------------------------------------- agents
Q("ag1", "agents", "What does this agent’s signal mean for you?", "¿Qué indica esta señal del agente para ti?",
  [("Stop.", "Detenerte."), ("Slow down.", "Reducir la velocidad."), ("Go on.", "Seguir.")],
  "Arm raised vertically: everyone coming towards the agent stops.", "Brazo levantado verticalmente: se detienen todos los que se acerquen al agente.", fig=D.q_agent_up)
Q("ag2", "agents", "You are already inside the junction when the agent raises an arm vertically. What do you do?", "Ya estás dentro de la intersección cuando el agente levanta el brazo verticalmente. ¿Qué haces?",
  [("Clear the junction.", "Terminas de salir de la intersección."), ("Stop where you are.", "Te detienes donde estás."), ("Reverse out.", "Sales marcha atrás.")],
  "Drivers already inside the junction carry on.", "Quienes ya están dentro de la intersección continúan.")
Q("ag3", "agents", "What does this agent’s signal mean for you?", "¿Qué indica esta señal del agente para ti?",
  [("Slow down.", "Reducir la velocidad."), ("Stop.", "Detenerte."), ("Speed up.", "Acelerar.")],
  "Arm out, moving up and down: slow down.", "Brazo extendido moviéndose de arriba abajo: reducir la velocidad.", fig=D.q_agent_side)
Q("ag4", "agents", "An agent blows one long blast on the whistle. What does it mean?", "Un agente da un toque largo de silbato. ¿Qué significa?",
  [("Move off again.", "Reanudar la marcha."), ("Stop.", "Detenerse."), ("Pull over.", "Apartarse al arcén.")],
  "Short blasts: stop. One long blast: go.", "Toques cortos: detenerse. Uno largo: reanudar la marcha.")
Q("ag5", "agents", "An agent swings a red light towards you. What do you do?", "Un agente balancea una luz roja hacia ti. ¿Qué haces?",
  [("Stop.", "Te detienes."), ("Slow down only.", "Solo reduces."), ("Go on with care.", "Sigues con precaución.")],
  "The swinging light stops the users it is aimed at.", "El balanceo de la luz detiene a quienes se dirige.")
Q("ag6", "agents", "An agent stands with both arms out sideways. You are coming towards their chest. What do you do?", "Un agente tiene los brazos extendidos a los lados. Te acercas de frente a su pecho. ¿Qué haces?",
  [("Stop.", "Te detienes."), ("Go on.", "Sigues."), ("Turn right.", "Giras a la derecha.")],
  "Arms out sideways stop those crossing the line of the arms.", "Los brazos extendidos detienen a quienes cortan la dirección de los brazos.")
Q("ag7", "agents", "From how far must people helping the agents be visible?", "¿Desde qué distancia deben ser visibles las personas que auxilian a los agentes?",
  [("At least 150 m.", "Al menos 150 m."), ("50 m.", "50 m."), ("500 m.", "500 m.")],
  "Bright clothing and retroreflective elements.", "Prendas llamativas y elementos retrorreflectantes.")

# ---------------------------------------------------------------- beacon
Q("bc1", "beacon", "How many messages may a variable message sign show alternately?", "¿Cuántos mensajes puede mostrar alternativamente un panel de mensaje variable?",
  [("Two at most.", "Dos como máximo."), ("Four.", "Cuatro."), ("As many as needed.", "Los que hagan falta.")],
  "More would be hard to read while riding.", "Más serían difíciles de leer en marcha.")
Q("bc2", "beacon", "A person directing traffic at roadworks shows you a red flag. What does it mean?", "Una persona que regula el tráfico en obras te muestra una bandera roja. ¿Qué significa?",
  [("The road is closed: stop.", "La vía está cerrada: detenerte."), ("Slow down.", "Reducir la velocidad."), ("Overtaking is allowed.", "Se permite adelantar.")],
  "Red flag: closed. Yellow: extreme care. Green: open again.", "Roja: cerrada. Amarilla: extremar la precaución. Verde: vía abierta de nuevo.")
Q("bc3", "beacon", "And a yellow flag?", "¿Y una bandera amarilla?",
  [("Take extreme care.", "Extremar la precaución."), ("Stop.", "Detenerse."), ("End of roadworks.", "Fin de obras.")],
  "Yellow: danger nearby, be extra careful.", "Amarilla: peligro próximo, máxima precaución.")
Q("bc4", "beacon", "On a road with roadworks, what colour is the background of the warning signs?", "En una vía en obras, ¿de qué color es el fondo de las señales de peligro?",
  [("Yellow.", "Amarillo."), ("White.", "Blanco."), ("Blue.", "Azul.")],
  "Yellow-background signs are temporary and prevail.", "Las señales de fondo amarillo son circunstanciales y prevalecen.")
Q("bc5", "beacon", "Can you cross a lane-dividing beacon line when its lights are red?", "¿Puedes cruzar una línea de balizas luminosas que separa carriles cuando están en rojo?",
  [("No, only when they are green.", "No, solo cuando están en verde."), ("Yes, with care.", "Sí, con precaución."), ("Yes, on a moped.", "Sí, en ciclomotor.")],
  "Green, orange or red: you may only cross them when green.", "Verdes, naranjas o rojas: solo se cruzan en verde.")

# ---------------------------------------------------------------- lights
Q("tl1", "lights", "The light turns steady amber when you are 40 m away. What do you do?", "El semáforo se pone en amarillo fijo cuando estás a 40 m. ¿Qué haces?",
  [("Stop, as for red.", "Detenerte como en rojo."), ("Speed up to get through.", "Acelerar para pasar."), ("Go on with care.", "Seguir con precaución.")],
  "Steady amber means stop, unless you are too close to stop safely.", "El amarillo fijo obliga a detenerse, salvo que estés tan cerca que no puedas hacerlo con seguridad.")
Q("tl2", "lights", "What does this traffic light require?", "¿Qué exige este semáforo?",
  [("Extreme care, and to give way where needed.", "Extremar la precaución y ceder el paso si procede."), ("Stopping always.", "Detenerse siempre."), ("Nothing special.", "Nada en especial.")],
  "Flashing amber does not cancel other signs that make you stop.", "El amarillo intermitente no exime de otras señales que obliguen a detenerse.", fig=D.q_flash_amber)
Q("tl3", "lights", "A flashing amber light and a STOP sign at the same junction. What do you do?", "Un amarillo intermitente y una señal de STOP en la misma intersección. ¿Qué haces?",
  [("Stop at the STOP.", "Detenerte en el STOP."), ("Go on: the light lets you.", "Seguir: el semáforo lo permite."), ("Just slow down.", "Solo reducir.")],
  "Flashing amber is a warning, not a permission.", "El amarillo intermitente advierte; no autoriza.")
Q("tl4", "lights", "The round red light is on, but this green arrow is lit. May you turn right?", "Está encendida la luz roja, pero también esta flecha verde. ¿Puedes girar a la derecha?",
  [("Yes, with care, giving way to the lane you join and to pedestrians.", "Sí, con precaución, cediendo el paso al carril al que te incorporas y a los peatones."),
   ("No, red wins.", "No, prevalece el rojo."), ("Yes, with priority over everyone.", "Sí, con prioridad sobre todos.")],
  "The green arrow lets you go in its direction, carefully.", "La flecha verde permite pasar en su dirección, con precaución.", fig=D.q_arrow_green)
Q("tl5", "lights", "Two red lights flash alternately before a level crossing. What do they mean?", "Dos luces rojas se encienden alternativamente antes de un paso a nivel. ¿Qué indican?",
  [("No passing for now.", "Prohibido pasar de momento."), ("Take care and go on.", "Precaución y seguir."), ("The barrier is broken.", "La barrera está averiada.")],
  "Flashing red: temporarily no passing.", "Rojo intermitente: prohibición temporal de paso.")
Q("tl6", "lights", "A red cross is lit over your lane. What must you do?", "Sobre tu carril se enciende un aspa roja. ¿Qué debes hacer?",
  [("Leave the lane as soon as possible.", "Abandonar el carril lo antes posible."), ("Stop in the lane.", "Detenerte en el carril."), ("Nothing: it is for lorries.", "Nada: es para camiones.")],
  "The red cross forbids using that lane.", "El aspa roja prohíbe ocupar ese carril.")
Q("tl7", "lights", "The light is green, but the traffic beyond the junction is stopped. What do you do?", "El semáforo está en verde, pero el tráfico tras la intersección está detenido. ¿Qué haces?",
  [("Wait before the junction.", "Esperar antes de la intersección."), ("Go in: you have green.", "Entrar: tienes verde."), ("Ride between the cars.", "Pasar entre los coches.")],
  "Green does not let you get stuck inside the junction blocking others.", "El verde no permite quedarse detenido dentro del cruce obstruyendo a los demás.")
Q("tl8", "lights", "A steady red light is on the far side of the junction. Where do you stop?", "Un semáforo rojo fijo está al otro lado de la intersección. ¿Dónde te detienes?",
  [("Before entering the junction, at the stop line.", "Antes de entrar en la intersección, en la línea de detención."), ("Just under the light.", "Justo bajo el semáforo."), ("In the middle of the junction.", "En el centro del cruce.")],
  "Never enter the junction on red.", "En rojo nunca se entra en la intersección.")

# ---------------------------------------------------------------- warn
Q("wn1", "warn", "What does this sign warn you about?", "¿De qué advierte esta señal?",
  [("Strong crosswind.", "Viento transversal fuerte."), ("An airfield.", "Un aeródromo."), ("A beach.", "Una playa.")],
  "It does not say from which side the wind comes.", "No indica de qué lado sopla el viento.", fig=D.q_p29)
Q("wn2", "warn", "This sign warns of…", "Esta señal advierte de…",
  [("Loose chippings thrown up by vehicles.", "Proyección de gravilla."), ("Falling rocks.", "Desprendimiento de piedras."), ("Roadworks.", "Obras.")],
  "On a moped, loose gravel can make you lose grip.", "En ciclomotor, la gravilla suelta puede hacerte perder la adherencia.", fig=D.q_p28)
Q("wn3", "warn", "What does this sign mean?", "¿Qué indica esta señal?",
  [("Slippery road.", "Pavimento deslizante."), ("Bends ahead.", "Curvas peligrosas."), ("Unpaved road.", "Vía sin asfaltar.")],
  "Brake and lean gently.", "Frena e inclina con suavidad.", fig=D.q_p19)
Q("wn4", "warn", "Does the crosswind sign tell you which side the wind will hit you from?", "¿Indica la señal de viento transversal de qué lado te dará el viento?",
  [("No.", "No."), ("Yes, the side the windsock points to.", "Sí, el lado hacia el que apunta la manga."), ("Yes, always from the right.", "Sí, siempre desde la derecha.")],
  "Hold the handlebar firmly and be ready for gusts from either side.", "Sujeta firme el manillar y prepárate para rachas de cualquier lado.")
Q("wn5", "warn", "What shape and border do warning signs have?", "¿Qué forma y borde tienen las señales de advertencia de peligro?",
  [("Triangle with a red border.", "Triángulo con borde rojo."), ("Circle with a red border.", "Círculo con borde rojo."), ("Blue square.", "Cuadrado azul.")],
  "Red rings are prohibitions; blue circles obligations.", "Los círculos rojos prohíben; los azules obligan.")
Q("wn6", "warn", "Which of these warning signs matters most for your grip on a moped?", "¿Cuál de estas señales de peligro importa más para la adherencia en ciclomotor?",
  [("Ice or snow on the road (P-34).", "Pavimento con hielo o nieve (P-34)."), ("Pedestrians (P-20).", "Peatones (P-20)."), ("Wild animals (P-24).", "Animales en libertad (P-24).")],
  "Grip and balance signs: P-19, P-28, P-29, P-15, P-34.", "Señales de adherencia y equilibrio: P-19, P-28, P-29, P-15, P-34.")
Q("wn7", "warn", "Where does a warning sign usually stand on an interurban road?", "¿Dónde suele estar una señal de peligro en una vía interurbana?",
  [("Some distance before the danger.", "A cierta distancia antes del peligro."), ("Right at the danger.", "Justo en el peligro."), ("After the danger.", "Después del peligro.")],
  "It gives you time to adapt your speed.", "Te da tiempo para adaptar la velocidad.")

# ---------------------------------------------------------------- noentry
Q("ne1", "noentry", "Riding a moped, may you enter this road?", "En ciclomotor, ¿puedes entrar en esta vía?",
  [("No.", "No."), ("Yes.", "Sí."), ("Only by day.", "Solo de día.")],
  "R-105 bans mopeds.", "La R-105 prohíbe los ciclomotores.", fig=D.q_r105)
Q("ne2", "noentry", "Riding a moped, may you enter this road?", "En ciclomotor, ¿puedes entrar en esta vía?",
  [("Yes: a moped is not a motor vehicle.", "Sí: el ciclomotor no es vehículo de motor."), ("No.", "No."), ("Only pushing it.", "Solo empujándolo.")],
  "R-102 bans motor vehicles, and the Traffic Law leaves mopeds out of that term.", "La R-102 prohíbe vehículos de motor, y la Ley de Tráfico excluye de ese término a los ciclomotores.", fig=D.q_r102)
Q("ne3", "noentry", "Riding a moped, may you enter this road?", "En ciclomotor, ¿puedes entrar en esta vía?",
  [("Yes: it bans motorcycles.", "Sí: prohíbe las motocicletas."), ("No.", "No."), ("Only if you carry no passenger.", "Solo si no llevas pasajero.")],
  "R-104 is for motorcycles; mopeds are stopped by R-105.", "La R-104 es para motocicletas; a los ciclomotores los detiene la R-105.", fig=D.q_r104)
Q("ne4", "noentry", "Which sign forbids entry to mopeds?", "¿Qué señal prohíbe la entrada a los ciclomotores?",
  [("R-105.", "R-105."), ("R-104.", "R-104."), ("R-102.", "R-102.")],
  "R-105 shows a moped in a red ring.", "La R-105 muestra un ciclomotor en un círculo rojo.")
Q("ne5", "noentry", "Is a moped a “motor vehicle” in the Traffic Law?", "¿Es el ciclomotor un «vehículo de motor» según la Ley de Tráfico?",
  [("No.", "No."), ("Yes.", "Sí."), ("Only if it has an engine over 50 cm³.", "Solo si su motor supera 50 cm³.")],
  "That is why signs that ban motor vehicles don’t stop it.", "Por eso las señales que prohíben vehículos de motor no lo detienen.")
Q("ne6", "noentry", "A red ring with a white bar (R-101). May a moped enter?", "Un círculo rojo con una franja blanca (R-101). ¿Puede entrar un ciclomotor?",
  [("No, it bans every vehicle.", "No, prohíbe el acceso a todos los vehículos."), ("Yes.", "Sí."), ("Only residents.", "Solo residentes.")],
  "R-100 and R-101 stop everyone.", "La R-100 y la R-101 detienen a todos.")
Q("ne7", "noentry", "R-103 bans motor vehicles except two-wheeled motorcycles. May a moped enter?", "La R-103 prohíbe vehículos de motor excepto motocicletas de dos ruedas. ¿Puede entrar un ciclomotor?",
  [("Yes.", "Sí."), ("No.", "No."), ("Only with a passenger.", "Solo con pasajero.")],
  "It is not a motor vehicle, so the ban does not reach it.", "No es vehículo de motor, así que la prohibición no le alcanza.")
Q("ne8", "noentry", "Besides mopeds, which vehicles does R-105 ban?", "Además de los ciclomotores, ¿qué vehículos prohíbe la R-105?",
  [("Vehicles for people with reduced mobility.", "Los vehículos para personas de movilidad reducida."), ("Bicycles.", "Las bicicletas."), ("Motorcycles.", "Las motocicletas.")],
  "They are treated like mopeds.", "Se equiparan a los ciclomotores.")

# ---------------------------------------------------------------- other
Q("ob1", "other", "What must you do at this sign?", "¿Qué debes hacer ante esta señal?",
  [("Stop at the line and give way.", "Detenerte en la línea y ceder el paso."), ("Give way without stopping if no one is coming.", "Ceder el paso sin detenerte si no viene nadie."), ("Slow down only.", "Solo reducir.")],
  "At a STOP you always stop, even with no traffic.", "En un STOP siempre se detiene, aunque no haya tráfico.", fig=D.q_r2)
Q("ob2", "other", "Under this sign, may you overtake a car by using the oncoming lane?", "Bajo esta señal, ¿puedes adelantar a un turismo invadiendo el carril contrario?",
  [("No.", "No."), ("Yes, on a moped.", "Sí, en ciclomotor."), ("Yes, if it is slow.", "Sí, si va despacio.")],
  "R-305 bans overtaking motor vehicles when you must use the oncoming side.", "La R-305 prohíbe adelantar a vehículos de motor si hay que invadir el sentido contrario.", fig=D.q_r305)
Q("ob3", "other", "Does R-304 (no U-turn) also forbid turning left?", "¿La R-304 (media vuelta prohibida) prohíbe también girar a la izquierda?",
  [("No.", "No."), ("Yes.", "Sí."), ("Only in town.", "Solo en poblado.")],
  "R-303 (no left turn) is the one that includes U-turns.", "La R-303 (giro a la izquierda prohibido) es la que incluye el cambio de sentido.")
Q("ob4", "other", "What must you do at this sign?", "¿Qué debes hacer ante esta señal?",
  [("Switch on the dipped beam, by day too.", "Encender la luz de cruce, también de día."), ("Use the main beam.", "Usar la luz de carretera."), ("Switch on fog lights.", "Encender las antiniebla.")],
  "R-413 applies to everyone, mopeds included.", "La R-413 obliga a todos, ciclomotores incluidos.", fig=D.q_r413)
Q("ob5", "other", "Under R-307 (no stopping or parking), may you stop briefly to drop off a passenger?", "Bajo la R-307 (parada y estacionamiento prohibido), ¿puedes parar un momento para dejar a tu pasajero?",
  [("No.", "No."), ("Yes, for under 2 minutes.", "Sí, menos de 2 minutos."), ("Yes, on a moped.", "Sí, en ciclomotor.")],
  "R-307 forbids stopping too; R-308 forbids only parking.", "La R-307 prohíbe también parar; la R-308 solo estacionar.")
Q("ob6", "other", "A sign shows 30 in a red ring. On your moped you…", "Una señal muestra 30 en un círculo rojo. En tu ciclomotor…",
  [("Must not exceed 30 km/h.", "No debes superar 30 km/h."), ("Must ride at least at 30.", "Debes ir al menos a 30."), ("May ignore it: you are slower than cars.", "Puedes ignorarla: vas más lento que los turismos.")],
  "A red ring with a figure is a maximum (R-301).", "Un círculo rojo con una cifra es un máximo (R-301).")

# ---------------------------------------------------------------- info
Q("in1", "info", "On a moped, may you ride past this sign?", "En ciclomotor, ¿puedes pasar esta señal?",
  [("No, mopeds may not use autopistas.", "No, el ciclomotor no puede circular por autopistas."), ("Yes, on the shoulder.", "Sí, por el arcén."), ("Yes, at 45 km/h.", "Sí, a 45 km/h.")],
  "S-1 autopista and S-1a autovía: no mopeds.", "S-1 autopista y S-1a autovía: prohibidas al ciclomotor.", fig=D.q_s1)
Q("in2", "info", "This sign marks a zone where…", "Esta señal indica una zona en la que…",
  [("The limit is 10 km/h and pedestrians may use the whole street.", "El límite es 10 km/h y los peatones pueden usar toda la calle."), ("Mopeds are forbidden.", "Se prohíbe el ciclomotor."), ("The limit is 30 km/h.", "El límite es 30 km/h.")],
  "S-28 residential zone: 10 km/h, games allowed.", "S-28 calle residencial: 10 km/h, juegos permitidos.", fig=D.q_s28)
Q("in3", "info", "What is the speed limit in a coexistence zone (S-47)?", "¿Cuál es el límite en una zona de coexistencia (S-47)?",
  [("20 km/h.", "20 km/h."), ("10 km/h.", "10 km/h."), ("30 km/h.", "30 km/h.")],
  "S-28 is 10 km/h; S-47 is 20 km/h.", "La S-28 es 10 km/h; la S-47, 20 km/h.")
Q("in4", "info", "A blue square sign with a speed figure (S-7) means…", "Una señal cuadrada azul con una cifra de velocidad (S-7) indica…",
  [("An advised speed.", "Una velocidad aconsejada."), ("A maximum speed.", "Una velocidad máxima."), ("A minimum speed.", "Una velocidad mínima.")],
  "The red ring R-301 is the limit; the blue square is advice.", "El círculo rojo R-301 es el límite; el cuadrado azul, un consejo.")
Q("in5", "info", "May you ride your moped in a bus lane signed S-51?", "¿Puedes circular en ciclomotor por un carril bus señalizado con S-51?",
  [("Only if the sign admits mopeds.", "Solo si la señal admite ciclomotores."), ("Yes, always.", "Sí, siempre."), ("Yes, at night.", "Sí, de noche.")],
  "Only the vehicles drawn on the sign may use it.", "Solo los vehículos dibujados en la señal pueden usarlo.")
Q("in6", "info", "What does this sign announce?", "¿Qué anuncia esta señal?",
  [("An advanced stop box for motorcycles, mopeds and cycles.", "Una zona de espera adelantada para motos, ciclomotores y ciclos."), ("A moped track.", "Una vía para ciclomotores."), ("A motorcycle parking.", "Un aparcamiento de motos.")],
  "S-49: the motorcycle pictogram also covers mopeds.", "S-49: el pictograma de motocicleta incluye a los ciclomotores.", fig=D.q_s49)
Q("in7", "info", "What colour are the signs of autopistas and autovías?", "¿De qué color son las señales de autopistas y autovías?",
  [("Blue.", "Azules."), ("Green.", "Verdes."), ("White.", "Blancas.")],
  "Blue for autopistas and autovías, roads you may not use on a moped.", "Azul para autopistas y autovías, vías por las que no puedes circular en ciclomotor.")

# ---------------------------------------------------------------- marks
Q("mk1", "marks", "A continuous white line runs along the middle of the road. May you cross it to overtake?", "Una línea blanca continua recorre el centro de la vía. ¿Puedes cruzarla para adelantar?",
  [("No.", "No."), ("Yes, if no one is coming.", "Sí, si no viene nadie."), ("Yes, on a moped.", "Sí, en ciclomotor.")],
  "A continuous line must not be crossed or ridden on.", "La línea continua no se puede atravesar ni circular sobre ella.")
Q("mk2", "marks", "A continuous and a broken line run side by side. On your side is the broken one. May you cross?", "Una línea continua y una discontinua van juntas. De tu lado está la discontinua. ¿Puedes cruzarlas?",
  [("Yes, you obey the line on your side.", "Sí, se obedece la de tu lado."), ("No, never.", "No, nunca."), ("Only to turn.", "Solo para girar.")],
  "The other side may not cross back over its continuous line.", "Los del otro lado no pueden cruzar su línea continua.")
Q("mk3", "marks", "May a moped enter this marked area?", "¿Puede un ciclomotor entrar en esta zona marcada?",
  [("Yes, as a vehicle obliged to use the shoulder.", "Sí, como vehículo obligado a circular por el arcén."), ("No, nobody may.", "No, nadie puede."), ("Only to park.", "Solo para estacionar.")],
  "Hatched area: closed to all except those who must use the shoulder.", "Cebreado: cerrado a todos salvo a los obligados a circular por el arcén.", fig=D.q_hatch)
Q("mk4", "marks", "At a continuous stop line with STOP, where do you stop?", "En una línea de detención continua con STOP, ¿dónde te detienes?",
  [("At the line, and again further on if you still can’t see.", "En la línea, y de nuevo más adelante si aún no ves."), ("Wherever you can see.", "Donde veas bien."), ("Only if a car is coming.", "Solo si viene un coche.")],
  "Stop line: stop, then stop again where you can see.", "Línea de detención: parar, y volver a parar donde haya visibilidad.")
Q("mk5", "marks", "At a broken give-way line across the road, may you edge forward to see?", "Ante una línea discontinua transversal de ceda el paso, ¿puedes avanzar despacio para ver?",
  [("Yes, without stopping if nobody is coming.", "Sí, sin detenerte si no viene nadie."), ("No, you must stop.", "No, debes detenerte."), ("Only at night.", "Solo de noche.")],
  "Give way does not require a stop.", "El ceda el paso no obliga a detenerse.")
Q("mk6", "marks", "How far apart are the two lines of an advanced stop box?", "¿Qué separación tienen las dos líneas de un avanza-motos?",
  [("4 m.", "4 m."), ("1 m.", "1 m."), ("10 m.", "10 m.")],
  "Two continuous lines across the road, 4 m apart.", "Dos marcas transversales continuas separadas 4 m.")
Q("mk7", "marks", "Painted markings on the road, when wet…", "Las marcas pintadas en la calzada, mojadas…",
  [("Grip less than asphalt: cross them upright.", "Agarran menos que el asfalto: písalas con el vehículo recto."), ("Grip more.", "Agarran más."), ("Are the same.", "Son iguales.")],
  "Avoid braking or leaning hard on them.", "Evita frenar o inclinarte con fuerza sobre ellas.")
Q("mk8", "marks", "What colour are the edge posts on your left?", "¿De qué color son los hitos de arista a tu izquierda?",
  [("White.", "Blancos."), ("Yellow.", "Amarillos."), ("Red.", "Rojos.")],
  "White on the left, white or yellow on the right.", "Blancos a la izquierda; blancos o amarillos a la derecha.")

# ---------------------------------------------------------------- moped
Q("mp1", "moped", "Riding a moped, what must you do at this sign?", "En ciclomotor, ¿qué debes hacer ante esta señal?",
  [("Use that track.", "Circular por esa vía."), ("Avoid it.", "Evitarla."), ("Push the moped.", "Empujar el ciclomotor.")],
  "R-407b: reserved and compulsory for mopeds.", "R-407b: reservada y obligatoria para ciclomotores.", fig=D.q_r407b)
Q("mp2", "moped", "May you ride your moped on a cycle track (R-407a)?", "¿Puedes circular en ciclomotor por una vía ciclista (R-407a)?",
  [("No.", "No."), ("Yes, at walking speed.", "Sí, al paso."), ("Yes, if it is electric.", "Sí, si es eléctrico.")],
  "Cycle and VMP tracks are closed to mopeds.", "Las vías para ciclos y VMP están cerradas al ciclomotor.")
Q("mp3", "moped", "The light is red and there is an advanced stop box with a motorcycle painted in it. On a moped…", "Semáforo en rojo y un avanza-motos con una motocicleta pintada. En ciclomotor…",
  [("You may wait inside the box.", "Puedes esperar dentro de la zona."), ("You must stop at the first line.", "Debes detenerte en la primera línea."), ("You may go through on red.", "Puedes pasar en rojo.")],
  "The motorcycle pictogram also covers mopeds.", "El pictograma de motocicleta incluye a los ciclomotores.")
Q("mp4", "moped", "The advanced stop box shows only a bicycle. On a moped…", "El avanza-motos solo tiene pintada una bicicleta. En ciclomotor…",
  [("Stop at the first line.", "Te detienes en la primera línea."), ("Wait inside the box.", "Esperas dentro."), ("Go round the cars.", "Rodeas a los coches.")],
  "Only the vehicles painted in it may use the box.", "Solo los vehículos pintados pueden ocupar la zona.")
Q("mp5", "moped", "What does sign S-891 remind drivers of?", "¿Qué recuerda la señal S-891 a los conductores?",
  [("To leave at least 1.5 m when overtaking cycles or mopeds.", "Dejar al menos 1,5 m al adelantar a ciclos o ciclomotores."), ("A 1.5 m height limit.", "Un límite de altura de 1,5 m."), ("A minimum distance of 15 m.", "Una distancia mínima de 15 m.")],
  "It protects you when others overtake.", "Te protege cuando te adelantan.")
Q("mp6", "moped", "May a car overtake your moped on a stretch with R-305 (no overtaking)?", "¿Puede un turismo adelantar a tu ciclomotor en un tramo con R-305 (adelantamiento prohibido)?",
  [("R-305 bans overtaking motor vehicles, so it doesn’t ban it — if it can be done safely.", "La R-305 prohíbe adelantar a vehículos de motor, así que no lo prohíbe, si puede hacerse con seguridad."),
   ("No, never.", "No, nunca."), ("Yes, without any gap.", "Sí, sin separación.")],
  "The overtaker still needs room, visibility and 1.5 m.", "Quien adelanta sigue necesitando espacio, visibilidad y 1,5 m.")

# ---------------------------------------------------------------- vsigns
Q("vs1", "vsigns", "You got your AM, your first licence, two months ago. What must you carry on your moped?", "Obtuviste el AM, tu primer permiso, hace dos meses. ¿Qué debes llevar en el ciclomotor?",
  [("The V-13 “L” sign, at the rear.", "La señal V-13 «L», detrás."), ("Nothing: the AM doesn’t count.", "Nada: el AM no cuenta."), ("A V-4 speed sign.", "Una señal V-4 de velocidad.")],
  "The AM is a driving licence; the L is carried during the first year.", "El AM es un permiso de conducción; la L se lleva durante el primer año.", fig=D.q_v13)
Q("vs2", "vsigns", "For how long must a novice carry the V-13?", "¿Durante cuánto tiempo debe llevar un novel la V-13?",
  [("One year.", "Un año."), ("Two years.", "Dos años."), ("Six months.", "Seis meses.")],
  "If the licence is suspended, the year is extended by that time.", "Si se suspende el permiso, el año se amplía en ese tiempo.")
Q("vs3", "vsigns", "What does this light mean?", "¿Qué indica esta luz?",
  [("A vehicle working on the road, stopped or slow (40 km/h or less).", "Un vehículo trabajando en la vía, parado o lento (40 km/h o menos)."), ("A priority vehicle.", "Un vehículo prioritario."), ("A broken-down vehicle.", "Un vehículo averiado.")],
  "V-2: amber, vehicle-obstacle.", "V-2: amarillo auto, vehículo-obstáculo.", fig=D.q_v2)
Q("vs4", "vsigns", "What does this blue light mean?", "¿Qué indica esta luz azul?",
  [("A priority vehicle on urgent service.", "Un vehículo prioritario en servicio urgente."), ("A slow vehicle.", "Un vehículo lento."), ("A driving-school vehicle.", "Un vehículo de autoescuela.")],
  "Give way and make its passage easier.", "Cédele el paso y facilita su marcha.", fig=D.q_v1)
Q("vs5", "vsigns", "Must a moped carry a V-16 warning light?", "¿Debe llevar un ciclomotor la señal V-16?",
  [("No, it is not compulsory.", "No, no es obligatoria."), ("Yes, always.", "Sí, siempre."), ("Only on interurban roads.", "Solo en vías interurbanas.")],
  "It is compulsory on cars, vans, buses and lorries.", "Es obligatoria en turismos, furgonetas, autobuses y camiones.")
Q("vs6", "vsigns", "What does a V-16 light on a car mean?", "¿Qué indica una V-16 encendida en un turismo?",
  [("It is immobilised on the carriageway, or its load fell onto it.", "Está inmovilizado en la calzada o su carga ha caído sobre ella."), ("It is a slow vehicle.", "Es un vehículo lento."), ("It carries goods.", "Transporta mercancías.")],
  "Slow down and be ready to go round it.", "Reduce y prepárate para rodearlo.")
Q("vs7", "vsigns", "Must your moped carry a V-20 panel if a load sticks out behind?", "¿Debe llevar tu ciclomotor un panel V-20 si la carga sobresale por detrás?",
  [("No, it is not used on vehicles under 1 m wide.", "No, no se usa en vehículos de menos de 1 m de ancho."), ("Yes, always.", "Sí, siempre."), ("Only at night.", "Solo de noche.")],
  "On a moped the load may stick out only 0.25 m behind (Topic 6).", "En ciclomotor la carga solo puede sobresalir 0,25 m por detrás (Tema 6).")
Q("vs8", "vsigns", "A long vehicle (V-6) is ahead. How long is it at least?", "Delante va un vehículo largo (V-6). ¿Cuánto mide como mínimo?",
  [("More than 12 m.", "Más de 12 m."), ("More than 6 m.", "Más de 6 m."), ("More than 20 m.", "Más de 20 m.")],
  "Overtaking it takes longer.", "Adelantarlo lleva más tiempo.")
Q("vs9", "vsigns", "What does a blind-spot sticker on a lorry warn you about?", "¿De qué te advierte la señal de ángulos muertos de un camión?",
  [("Its driver may not see you beside it.", "De que su conductor puede no verte a su lado."), ("It turns slowly.", "De que gira despacio."), ("It carries dangerous goods.", "De que lleva mercancías peligrosas.")],
  "Never wait beside its front corner.", "Nunca esperes junto a su esquina delantera.")
