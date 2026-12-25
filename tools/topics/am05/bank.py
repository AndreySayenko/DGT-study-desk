# -*- coding: utf-8 -*-
"""Question bank for Category AM, Topic 5 (manoeuvres). In every question the FIRST option is the correct one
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
    "warn": dict(sec=2, en="Light and arm signals", es="Advertencias ópticas",
        recap=[("Lights first; failing that, the left arm.", "Primero las luces; en su defecto, el brazo izquierdo."),
               ("Left: arm horizontal. Right: arm bent upwards. Brake: up and down.", "Izquierda: brazo horizontal. Derecha: doblado hacia arriba. Frenar: arriba y abajo."),
               ("Indicator on for the whole move, off as soon as it ends.", "Intermitente durante todo el desplazamiento y apagado al terminar."),
               ("To let someone overtake: arm moved back to front, or right indicator.", "Para dejarse adelantar: brazo de atrás adelante o intermitente derecho.")],
        trap=("Thinking the right turn is signalled with the right arm.", "Pensar que el giro a la derecha se indica con el brazo derecho.")),
    "horn": dict(sec=2, en="Horn and flashes", es="Claxon y ráfagas",
        recap=[("Horn: to avoid an accident, on an emergency trip, and out of town to announce overtaking.", "Claxon: evitar un accidente, servicio de urgencia y, fuera de poblado, avisar del adelantamiento."),
               ("Flashes: the same cases, even in town, instead of the horn.", "Ráfagas: los mismos casos, incluso en poblado, en lugar del claxon."),
               ("Never to greet, complain or warn of police.", "Nunca para saludar, protestar o avisar de agentes."),
               ("Horn steady, not shrill; flashes very short.", "Claxon uniforme y no estridente; ráfagas muy cortas.")],
        trap=("Using the horn in town to announce an overtaking.", "Usar el claxon en poblado para avisar del adelantamiento.")),
    "join": dict(sec=3, en="Joining traffic and moving sideways", es="Incorporación y desplazamiento lateral",
        recap=[("Joining: observe, signal, give way to those already on the road.", "Incorporación: observar, señalizar y ceder el paso a los que circulan."),
               ("Moving off after a light or an agent is not joining.", "Reanudar la marcha tras un semáforo o agente no es incorporación."),
               ("Help a bus leave a signed stop; in town, stop if needed.", "Facilitar la salida del autobús de una parada; en poblado, detenerse si hace falta."),
               ("Lane change: respect whoever is in the lane; look over your shoulder.", "Cambio de carril: respetar al que va por él; mirar por encima del hombro.")],
        trap=("Thinking that a correction within your lane is a lateral move.", "Pensar que una corrección dentro del carril es un desplazamiento lateral.")),
    "overtake": dict(sec=5, en="When you overtake", es="Cuando adelantas",
        recap=[("On the left as a rule; on the right only in the listed cases.", "Por la izquierda como norma; por la derecha solo en los casos previstos."),
               ("Clearly faster than the other, with a safe side gap.", "Velocidad notoriamente superior y separación lateral suficiente."),
               ("Two-wheeler out of town: ≥ 1.5 m from anything.", "Dos ruedas fuera de poblado: ≥ 1,5 m con cualquier vehículo."),
               ("Can’t finish safely: slow down quickly and return.", "Si no puedes terminar con seguridad: reduce rápido y vuelve.")],
        trap=("Thinking the speed limit rises while overtaking.", "Pensar que el límite de velocidad sube al adelantar.")),
    "overtaken": dict(sec=5, en="When you are overtaken", es="Cuando te adelantan",
        recap=[("Keep to the right and never speed up.", "Ceñirse a la derecha y no aumentar nunca la velocidad."),
               ("On a narrow road, slow down or pull onto the shoulder to let them by.", "En vía estrecha, reducir o apartarse al arcén para dejar pasar."),
               ("Those overtaking you: ≥ 1.5 m; out of town 20 km/h below the limit.", "Quien te adelanta: ≥ 1,5 m; fuera de poblado, 20 km/h menos que el límite."),
               ("They may cross a continuous line if your speed allows it safely.", "Pueden pisar la continua si tu velocidad lo permite sin riesgo.")],
        trap=("Speeding up so the overtaking ends sooner.", "Acelerar para que el adelantamiento acabe antes.")),
    "noovertake": dict(sec=5, en="Where overtaking is forbidden", es="Dónde está prohibido adelantar",
        recap=[("Bends and brows with poor visibility; behind one that is overtaking.", "Curvas y rasantes sin visibilidad; detrás de otro que adelanta."),
               ("Pedestrian crossings, level crossings, cycle-route junctions: never.", "Pasos para peatones, pasos a nivel, cruces con vías ciclistas: nunca."),
               ("Junctions: forbidden, except roundabouts, signed priority, two-wheelers, on the right.", "Intersecciones: prohibido, salvo glorietas, prioridad señalizada, dos ruedas, por la derecha."),
               ("Tunnels with one lane your way.", "Túneles con un solo carril en tu sentido.")],
        trap=("Thinking two-wheelers may still be overtaken at level crossings.", "Pensar que aún se puede adelantar a los de dos ruedas en un paso a nivel.")),
    "turn": dict(sec=6, en="Turning and turning round", es="Cambio de dirección y de sentido",
        recap=[("Right: keep to the right edge. Left on a two-way road: next to the centre line.", "Derecha: ceñirse al borde derecho. Izquierda en doble sentido: junto al eje."),
               ("Out of town, a two-wheeled moped turns left from the right, off the carriageway.", "Fuera de poblado, el ciclomotor de dos ruedas gira a la izquierda desde la derecha, fuera de la calzada."),
               ("Turning round: a suitable place, shortest time; pull off right to wait.", "Cambio de sentido: lugar adecuado, menor tiempo; salir por la derecha para esperar."),
               ("No turning round where overtaking is forbidden, at level crossings or in tunnels.", "Prohibido donde no se puede adelantar, en pasos a nivel y en túneles.")],
        trap=("Applying the moped left-turn rule in town or to a light quadricycle.", "Aplicar la norma del giro del ciclomotor en poblado o al cuatriciclo ligero.")),
    "reverse": dict(sec=8, en="Reversing", es="Marcha atrás",
        recap=[("Forbidden as a rule; only when you cannot go forward, turn or turn round.", "Prohibida como norma; solo si no puedes avanzar, girar ni cambiar de sentido."),
               ("To complete a stop, parking or joining: ≤ 15 m, never into a junction.", "Para completar parada, estacionamiento o incorporación: ≤ 15 m, sin invadir un cruce."),
               ("Slowly, signalled, getting out to look if necessary.", "Lentamente, señalizada, bajándose a mirar si hace falta."),
               ("Pushing a two-wheeled moped on foot, you are a pedestrian.", "Empujando a pie un ciclomotor de dos ruedas, eres peatón.")],
        trap=("Thinking 15 m is the limit for any reversing.", "Pensar que los 15 m valen para cualquier marcha atrás.")),
    "park": dict(sec=9, en="Stopping and parking", es="Parada y estacionamiento",
        recap=[("Stop: under 2 minutes without leaving the vehicle. Parking: anything else voluntary.", "Parada: menos de 2 minutos sin abandonar el vehículo. Estacionamiento: el resto voluntario."),
               ("Out of town: off the carriageway, leaving the shoulder free.", "Fuera de poblado: fuera de la calzada, dejando libre el arcén."),
               ("Broken yellow line: no parking. Continuous: no stopping.", "Amarilla discontinua: prohibido estacionar. Continua: prohibido parar."),
               ("Pavements: only if a bylaw allows two-wheelers and pedestrians aren’t hindered.", "Aceras: solo si una ordenanza lo permite a los de dos ruedas y sin perjudicar a los peatones.")],
        trap=("Thinking that a stop is allowed on a pedestrian crossing if it is short.", "Pensar que se puede parar en un paso de peatones si es un momento.")),
}

# ---------------------------------------------------------------- warn
Q("wn1", "warn", "A moped rider makes this signal. What does it announce?", "Un ciclomotorista hace esta señal. ¿Qué anuncia?",
  [("A move or turn to the right.", "Un desplazamiento o giro a la derecha."), ("A move or turn to the left.", "Un desplazamiento o giro a la izquierda."), ("That they are going to stop.", "Que va a detenerse.")],
  "Left arm bent upwards with the palm extended: right. Horizontal: left.", "Brazo izquierdo doblado hacia arriba con la palma extendida: derecha. Horizontal: izquierda.", fig=D.q_arm_right)
Q("wn2", "warn", "What does this arm signal announce?", "¿Qué anuncia esta señal con el brazo?",
  [("A move or turn to the left.", "Un desplazamiento o giro a la izquierda."), ("That the one behind may overtake.", "Que el de detrás puede adelantar."), ("That the rider will slow down.", "Que va a reducir la velocidad.")],
  "Arm horizontal, palm down, towards the side the hand points to.", "Brazo horizontal con la palma hacia abajo, hacia el lado que indica la mano.", fig=D.q_arm_left)
Q("wn3", "warn", "The rider moves the arm up and down with short, quick movements. What does it mean?", "El conductor mueve el brazo de arriba abajo con movimientos cortos y rápidos. ¿Qué significa?",
  [("They are going to slow down a lot or stop.", "Que va a frenar considerablemente o detenerse."), ("They ask you to overtake.", "Que te pide que adelantes."), ("They are going to turn round.", "Que va a cambiar de sentido.")],
  "It replaces the brake light used repeatedly.", "Sustituye al uso reiterado de la luz de freno.", fig=D.q_arm_slow)
Q("wn4", "warn", "Why are arm signals made with the left arm on a moped?", "¿Por qué en el ciclomotor las señales con el brazo se hacen con el izquierdo?",
  [("Because the right hand works the throttle and front brake.", "Porque la mano derecha lleva el acelerador y el freno delantero."),
   ("Because it is the side of the shoulder.", "Porque es el lado del arcén."), ("Because the right arm is only for turning right.", "Porque el derecho es solo para girar a la derecha.")],
  "Letting go of the throttle side would mean losing control of speed and braking.", "Soltar el lado del acelerador supondría perder el control de la velocidad y la frenada.")
Q("wn5", "warn", "How long must the indicator stay on when you change lanes?", "¿Cuánto tiempo debe estar encendido el intermitente al cambiar de carril?",
  [("Until you are on your new line; then switch it off.", "Hasta que adoptas la nueva trayectoria; después se apaga."),
   ("Only for the first three flashes.", "Solo los tres primeros destellos."), ("Until you reach the next junction.", "Hasta llegar a la próxima intersección.")],
  "In a lateral move only the move itself is announced.", "En un desplazamiento lateral solo se avisa el propio desplazamiento.")
Q("wn6", "warn", "Your moped’s indicators have failed. How do you announce a turn?", "Tu ciclomotor tiene los intermitentes averiados. ¿Cómo anuncias un giro?",
  [("With the left arm.", "Con el brazo izquierdo."), ("With the horn.", "Con el claxon."), ("You need not announce it if nobody is behind.", "No hace falta anunciarlo si no hay nadie detrás.")],
  "Arm signals replace the lights. Get the indicators repaired as soon as possible.", "Las señales con el brazo sustituyen a las luminosas. Repara los intermitentes cuanto antes.")
Q("wn7", "warn", "You are on a narrow road and the driver behind wants to overtake. You can’t move fully to the right, but they can pass safely. How do you tell them?",
  "Vas por una vía estrecha y el de detrás quiere adelantar. No puedes ceñirte del todo a la derecha, pero puede pasar con seguridad. ¿Cómo se lo indicas?",
  [("Left arm horizontal, moved back to front, or the right indicator.", "Brazo izquierdo horizontal moviéndolo de atrás adelante, o el intermitente derecho."),
   ("With the left indicator.", "Con el intermitente izquierdo."), ("With the hazard lights.", "Con la luz de emergencia.")],
  "The left indicator would mean you are moving left — the opposite.", "El intermitente izquierdo significaría que te desplazas a la izquierda: lo contrario.")
Q("wn8", "warn", "The arm signal and the indicator of the vehicle ahead say different things. According to your course, which do you follow?", "La señal con el brazo y el intermitente del vehículo de delante se contradicen. Según tu curso, ¿cuál sigues?",
  [("The arm signal.", "La del brazo."), ("The indicator.", "La del intermitente."), ("Neither: you overtake it at once.", "Ninguna: lo adelantas enseguida.")],
  "The arm prevails. In practice: slow down and let the situation clear.", "Prevalece el brazo. En la práctica: reduce y deja que se aclare.")
Q("wn9", "warn", "You are going to park on the right. Besides the brake light, what must you use?", "Vas a estacionar a la derecha. Además de la luz de freno, ¿qué debes usar?",
  [("The right indicator.", "El intermitente derecho."), ("The horn.", "El claxon."), ("Nothing else.", "Nada más.")],
  "When you stop or park, also signal the side you pull over to.", "Al parar o estacionar se señaliza además el lado hacia el que te apartas.")

# ---------------------------------------------------------------- horn
Q("hn1", "horn", "In town, may you use the horn to tell a driver you are going to overtake?", "En poblado, ¿puedes usar el claxon para avisar a un conductor de que vas a adelantarle?",
  [("No; in town you may use short headlight flashes.", "No; en poblado puedes usar ráfagas cortas."), ("Yes, a short beep.", "Sí, un toque corto."), ("Yes, if the street has two lanes.", "Sí, si la calle tiene dos carriles.")],
  "The horn announces overtaking only out of town.", "El claxon solo avisa del adelantamiento fuera de poblado.")
Q("hn2", "horn", "On a narrow, winding mountain road, may you use the horn before a blind bend?", "En una carretera de montaña estrecha y con muchas curvas, ¿puedes usar el claxon antes de una curva sin visibilidad?",
  [("Yes, to avoid a possible accident.", "Sí, para evitar un posible accidente."), ("No, never out of town.", "No, nunca fuera de poblado."), ("Only at night.", "Solo de noche.")],
  "That is precisely the case the rule mentions.", "Es justo el caso que menciona la norma.")
Q("hn3", "horn", "A friend rides past you. May you greet them with the horn?", "Un amigo pasa a tu lado en su moto. ¿Puedes saludarle con el claxon?",
  [("No: using it for no traffic reason is forbidden.", "No: está prohibido usarlo sin motivo de circulación."), ("Yes, a short beep.", "Sí, un toque corto."), ("Yes, out of town.", "Sí, fuera de poblado.")],
  "The same applies to flashes, and to warning others about police.", "Lo mismo vale para las ráfagas y para avisar de agentes.")
Q("hn4", "horn", "How must headlight flashes be made?", "¿Cómo deben hacerse las ráfagas?",
  [("Very short, so as not to dazzle.", "Muy cortas, para no deslumbrar."), ("With the main beam held for a few seconds.", "Con la luz de carretera mantenida unos segundos."), ("Only with the dipped beam.", "Solo con la luz de cruce.")],
  "Dipped or main beam, or both alternately, at very short intervals.", "Corto o largo alcance, o ambos alternativamente, a intervalos muy cortos.")
Q("hn5", "horn", "You take an injured person to hospital on your moped. How may you warn others?", "Llevas a un herido al hospital en tu ciclomotor. ¿Cómo puedes avisar a los demás?",
  [("With the horn or flashes, and the hazard lights if you have them.", "Con el claxon o ráfagas, y la luz de emergencia si la tienes."),
   ("With a blue light.", "Con una luz azul."), ("You may not warn anybody.", "No puedes avisar a nadie.")],
  "You are not a priority vehicle: you must still obey every rule and signal.", "No eres vehículo prioritario: sigues obligado a respetar las normas y señales.")
Q("hn6", "horn", "What kind of horn may a moped have?", "¿Qué tipo de claxon puede llevar un ciclomotor?",
  [("A steady sound, not shrill.", "De sonido uniforme y no estridente."), ("Any sound, if it is loud.", "Cualquier sonido, si es potente."), ("A musical one, to be noticed.", "Uno musical, para llamar la atención.")],
  "It must not be mistaken for that of another kind of vehicle.", "No debe confundirse con el de otro tipo de vehículo.")

# ---------------------------------------------------------------- join
Q("jn1", "join", "You set off from a parked position at the kerb. What must you do?", "Arrancas desde un estacionamiento junto al bordillo. ¿Qué debes hacer?",
  [("Look, signal and give way to those already riding.", "Observar, señalizar y ceder el paso a los que ya circulan."),
   ("Signal and go: they must let you in.", "Señalizar y salir: deben dejarte pasar."), ("Sound the horn and go.", "Tocar el claxon y salir.")],
  "Signalling gives you no priority.", "Señalizar no te da prioridad.")
Q("jn2", "join", "In town, a bus at a signed stop signals that it is pulling out. What do you do?", "En poblado, un autobús en una parada señalizada indica que va a salir. ¿Qué haces?",
  [("Make it easier: move sideways or slow down, and stop if necessary.", "Facilitárselo: desplazarte o reducir, y detenerte si es preciso."),
   ("Speed up to pass before it pulls out.", "Acelerar para pasar antes de que salga."), ("Sound the horn so it waits.", "Tocar el claxon para que espere.")],
  "The bus driver must still take precautions, but you must help.", "El conductor del autobús sigue obligado a tener precaución, pero tú debes facilitarlo.", fig=D.q_bus_stop)
Q("jn3", "join", "You leave a garage across the pavement. Who do you give way to?", "Sales de un garaje cruzando la acera. ¿A quién cedes el paso?",
  [("To pedestrians and to vehicles from both sides.", "A los peatones y a los vehículos de ambos lados."), ("Only to vehicles from the right.", "Solo a los vehículos de la derecha."), ("To nobody, if you signal.", "A nadie, si señalizas.")],
  "Ride slowly enough to stop at once.", "Circula tan despacio como para detenerte en el acto.")
Q("jn4", "join", "The light turns green and you move off. Is that joining traffic?", "El semáforo se pone en verde y arrancas. ¿Es una incorporación a la circulación?",
  [("No: it is moving off after a detention.", "No: es reanudar la marcha tras una detención."), ("Yes, so you must give way.", "Sí, por lo que debes ceder el paso."), ("Yes, if you were the first in the queue.", "Sí, si eras el primero de la fila.")],
  "A detention imposed by a light, an agent or the traffic is not a manoeuvre.", "La detención impuesta por un semáforo, un agente o el tráfico no es maniobra.")
Q("jn5", "join", "On an acceleration lane, where do you check that you can join?", "En un carril de aceleración, ¿dónde compruebas que puedes incorporarte?",
  [("At its start, stopping there if necessary.", "Al principio, deteniéndote allí si es necesario."), ("At its end.", "Al final."), ("You don’t: the others must let you in.", "No lo compruebas: los demás deben dejarte entrar.")],
  "Then speed up along it and join before it ends.", "Después aceleras por él y te incorporas antes de que termine.")
Q("jn6", "join", "Is a small correction of your line inside your own lane a lateral move?", "¿Es un desplazamiento lateral una pequeña corrección de trayectoria dentro de tu carril?",
  [("No.", "No."), ("Yes, and you must signal it.", "Sí, y debes señalizarlo."), ("Yes, if there are vehicles behind.", "Sí, si hay vehículos detrás.")],
  "A lateral move means entering, partly or fully, a lane you were not using.", "El desplazamiento lateral supone invadir, parcial o totalmente, un carril por el que no circulabas.")
Q("jn7", "join", "You want to move into the left lane. A car is already in it, close behind. Who goes first?", "Quieres pasarte al carril izquierdo. Por él viene ya un turismo, cerca. ¿Quién tiene preferencia?",
  [("The car already in that lane.", "El turismo que ya circula por ese carril."), ("You, if you signal first.", "Tú, si señalizas primero."), ("You, because you are more vulnerable.", "Tú, por ser más vulnerable.")],
  "Every lane change respects the priority of whoever is in the lane you move into.", "Todo cambio de carril respeta la prioridad del que circula por el carril que quieres ocupar.")
Q("jn8", "join", "Before changing lanes on your moped, besides the mirrors…", "Antes de cambiar de carril en ciclomotor, además de los espejos…",
  [("…turn your head to check the blind spot.", "…giras la cabeza para revisar el ángulo muerto."), ("…sound the horn.", "…tocas el claxon."), ("…switch on the hazard lights.", "…enciendes la luz de emergencia.")],
  "Mirrors don’t show the area beside and just behind you.", "Los espejos no muestran la zona a tu lado y justo detrás.")

# ---------------------------------------------------------------- overtake
Q("ov1", "overtake", "As a rule, on which side do you overtake?", "Como norma general, ¿por qué lado se adelanta?",
  [("On the left.", "Por la izquierda."), ("On the side with more room.", "Por el lado con más espacio."), ("On the right, on a moped.", "Por la derecha, en ciclomotor.")],
  "The right is only for the cases the rules list.", "La derecha solo en los casos que fija la norma.")
Q("ov2", "overtake", "Out of town, you overtake this car on your two-wheeled moped. What side gap must you leave?", "Fuera de poblado adelantas a este turismo con tu ciclomotor de dos ruedas. ¿Qué separación lateral debes dejar?",
  [("At least 1.5 m.", "Al menos 1,5 m."), ("At least 1 m.", "Al menos 1 m."), ("Any gap that seems enough to you.", "La que te parezca suficiente.")],
  "Out of town, a two-wheeler overtaking any vehicle leaves at least 1.5 m.", "Fuera de poblado, el vehículo de dos ruedas que adelanta a cualquier otro deja al menos 1,5 m.", fig=D.q_overtake_gap)
Q("ov3", "overtake", "May you overtake on the right a car that is clearly signalling a left turn?", "¿Puedes adelantar por la derecha a un turismo que indica claramente que va a girar a la izquierda?",
  [("Yes, if there is room, with maximum care.", "Sí, si hay espacio y con la máxima precaución."), ("No, never on the right.", "No, nunca por la derecha."), ("Only in town.", "Solo en poblado.")],
  "It is one of the exceptions, in and out of town.", "Es una de las excepciones, dentro y fuera de poblado.")
Q("ov4", "overtake", "In town, on a street with two marked lanes in your direction, may you overtake on the right?", "En poblado, en una calle con dos carriles delimitados en tu sentido, ¿puedes adelantar por la derecha?",
  [("Yes, after making sure it is safe.", "Sí, tras asegurarte de que no hay peligro."), ("No.", "No."), ("Only buses.", "Solo a los autobuses.")],
  "That exception is for town only.", "Esa excepción es solo en poblado.")
Q("ov5", "overtake", "Halfway through an overtaking you see a car coming the other way. What do you do?", "A mitad de un adelantamiento ves venir un turismo de frente. ¿Qué haces?",
  [("Slow down quickly and return to your lane, signalling it.", "Reducir rápidamente y volver a tu carril, señalizándolo."),
   ("Speed up as much as you can.", "Acelerar todo lo posible."), ("Flash at the oncoming car to make it slow down.", "Hacer ráfagas al que viene para que frene.")],
  "On a moped, with little spare power, giving up early is usually the only safe choice.", "En ciclomotor, con poca reserva de potencia, desistir pronto suele ser la única opción segura.")
Q("ov6", "overtake", "The vehicle ahead has signalled that it is moving left. You wanted to overtake it. What do you do?", "El vehículo de delante ha señalizado que se desplaza a la izquierda. Querías adelantarlo. ¿Qué haces?",
  [("Wait: it has priority to move first.", "Esperar: tiene preferencia para desplazarse."), ("Overtake quickly before it moves.", "Adelantarlo rápido antes de que se mueva."), ("Sound the horn and overtake.", "Tocar el claxon y adelantar.")],
  "If after a reasonable time it does not move, you may overtake after warning it.", "Si tras un tiempo prudencial no se mueve, puedes adelantar avisándole.")
Q("ov7", "overtake", "When you finish overtaking, how do you return to your lane?", "Al terminar el adelantamiento, ¿cómo vuelves a tu carril?",
  [("As soon as possible and gradually, without making the other brake.", "Cuanto antes y de forma gradual, sin obligar al otro a frenar."),
   ("Sharply, right in front of it.", "Bruscamente, justo delante de él."), ("Only when you are 100 m ahead.", "Solo cuando le saques 100 m.")],
  "Signal the move back too.", "Señaliza también la vuelta.")
Q("ov8", "overtake", "Your moped is limited to 45 km/h. May you exceed it briefly to finish an overtaking?", "Tu ciclomotor está limitado a 45 km/h. ¿Puedes superarlo un momento para terminar un adelantamiento?",
  [("No: the limit is the same while overtaking.", "No: el límite es el mismo al adelantar."), ("Yes, by up to 20 km/h.", "Sí, hasta 20 km/h más."), ("Yes, if the road is straight.", "Sí, si la vía es recta.")],
  "If you can’t overtake within your limit, don’t overtake.", "Si no puedes adelantar dentro de tu límite, no adelantes.")
Q("ov9", "overtake", "In town you overtake a cyclist on your moped. What side gap must you leave?", "En poblado adelantas a un ciclista con tu ciclomotor. ¿Qué separación lateral debes dejar?",
  [("At least 1.5 m.", "Al menos 1,5 m."), ("At least 1 m.", "Al menos 1 m."), ("In town there is no minimum.", "En poblado no hay mínimo.")],
  "The 1.5 m to cyclists, pedestrians, mopeds or animals applies in and out of town.", "Los 1,5 m a ciclistas, peatones, ciclomotores o animales valen dentro y fuera de poblado.")
Q("ov10", "overtake", "You want to overtake a group of cyclists riding together. How must you treat them?", "Quieres adelantar a un grupo de ciclistas que circulan juntos. ¿Cómo debes considerarlos?",
  [("As one moving unit: overtake the whole group at once.", "Como una única unidad móvil: adelantar al grupo entero de una vez."),
   ("One by one, slipping in between them.", "Uno a uno, metiéndote entre ellos."), ("As pedestrians.", "Como peatones.")],
  "Don’t cut in halfway through the group.", "No te metas a mitad del grupo.")
Q("ov11", "overtake", "You want to overtake a slow tractor, but the car behind you has already started to overtake you. What do you do?", "Quieres adelantar a un tractor lento, pero el turismo de detrás ya ha empezado a adelantarte. ¿Qué haces?",
  [("Wait until it has finished, then check again.", "Esperar a que termine y volver a comprobar."), ("Pull out: you were there first.", "Salir: estabas antes."), ("Signal left so it gives up.", "Poner el intermitente izquierdo para que desista.")],
  "Before overtaking, check that nobody behind has started to overtake you.", "Antes de adelantar, comprueba que nadie de detrás ha empezado a adelantarte.")
Q("ov12", "overtake", "You are on a two-lane road in your direction and have just overtaken. Another slow vehicle is ahead. May you stay in the left lane to overtake it too?",
  "Vas por una vía con dos carriles en tu sentido y acabas de adelantar. Más adelante hay otro vehículo lento. ¿Puedes seguir en el carril izquierdo para adelantarlo también?",
  [("Yes, if you don’t bother faster vehicles behind.", "Sí, si no molestas a los que vienen detrás más rápido."), ("No, you must always return first.", "No, siempre debes volver antes."), ("Only in town.", "Solo en poblado.")],
  "With at least two lanes your way you may stay for a new overtaking.", "Con al menos dos carriles en tu sentido puedes permanecer para un nuevo adelantamiento.")

# ---------------------------------------------------------------- overtaken
Q("ob1", "overtaken", "A car is overtaking you. What must you do?", "Un turismo te está adelantando. ¿Qué debes hacer?",
  [("Keep to the right and not speed up.", "Ceñirte a la derecha y no aumentar la velocidad."), ("Speed up so it passes sooner.", "Acelerar para que pase antes."), ("Move to the centre so it sees you.", "Ir hacia el centro para que te vea.")],
  "Speeding up or making the overtaking harder is forbidden.", "Está prohibido aumentar la velocidad o dificultar el adelantamiento.")
Q("ob2", "overtaken", "Out of town, may this car overtake the moped by crossing the continuous line?", "Fuera de poblado, ¿puede este turismo adelantar al ciclomotor cruzando la línea continua?",
  [("Yes, if the moped’s speed lets it do so without risk.", "Sí, si la velocidad del ciclomotor permite hacerlo sin riesgo."), ("No, never.", "No, nunca."), ("Yes, if it sounds its horn first.", "Sí, si antes toca el claxon.")],
  "Cycles, mopeds, VMP, pedestrians and animals may be overtaken even where overtaking is forbidden, if it can be done safely.", "A ciclos, ciclomotores, VMP, peatones y animales se les puede adelantar incluso donde está prohibido, si se hace sin riesgo.", fig=D.q_overtaken_solid)
Q("ob3", "overtaken", "Out of town, how fast may a car go while it overtakes your moped on a road with a 90 km/h limit?", "Fuera de poblado, en una vía limitada a 90 km/h, ¿a qué velocidad puede ir un turismo mientras adelanta a tu ciclomotor?",
  [("At 70 km/h at most.", "A 70 km/h como máximo."), ("At 90 km/h.", "A 90 km/h."), ("At 110 km/h.", "A 110 km/h.")],
  "At least 20 km/h below the road’s limit, before and during the overtaking.", "Al menos 20 km/h por debajo del límite de la vía, antes y durante el adelantamiento.")
Q("ob4", "overtaken", "A car overtakes your moped on an ordinary road with one lane each way. What side gap must it leave?", "Un turismo adelanta a tu ciclomotor en una carretera de un carril por sentido. ¿Qué separación lateral debe dejarte?",
  [("At least 1.5 m.", "Al menos 1,5 m."), ("At least 1 m.", "Al menos 1 m."), ("Whatever fits in its lane.", "La que quepa en su carril.")],
  "It must move partly or fully into the other lane to do it.", "Para ello debe ocupar parte o la totalidad del carril contrario.")
Q("ob5", "overtaken", "On a narrow road with oncoming traffic, a queue forms behind your moped. What should you do?", "En una vía estrecha y con tráfico de frente, se forma una cola detrás de tu ciclomotor. ¿Qué debes hacer?",
  [("Slow down or move onto the shoulder, if usable, to let them by.", "Reducir o apartarte al arcén, si es practicable, para dejarles pasar."),
   ("Keep your line: they must wait.", "Mantener tu trayectoria: deben esperar."), ("Ride in the centre so nobody tries a risky overtaking.", "Ir por el centro para que nadie intente un adelantamiento arriesgado.")],
  "Vehicles with their own speed limit must make it easier for others to overtake.", "Los vehículos con límite específico de velocidad deben facilitar el adelantamiento.")
Q("ob6", "overtaken", "A car has started to overtake you and gives up, braking. What do you do?", "Un turismo ha empezado a adelantarte y desiste frenando. ¿Qué haces?",
  [("Help it get back into the lane.", "Facilitarle la vuelta al carril."), ("Speed up.", "Acelerar."), ("Brake hard at once.", "Frenar fuerte de inmediato.")],
  "You need not slow down if that is dangerous, but you must let it back in.", "No estás obligado a frenar si es peligroso, pero sí a facilitarle la vuelta.")
Q("ob7", "overtaken", "A van is overtaking you and a danger appears ahead. What must you do?", "Una furgoneta te está adelantando y aparece un peligro delante. ¿Qué debes hacer?",
  [("Slow down.", "Reducir la velocidad."), ("Keep your speed.", "Mantener la velocidad."), ("Speed up to get out of the way.", "Acelerar para quitarte de en medio.")],
  "Once an overtaking has started, the overtaken vehicle slows down if danger appears.", "Iniciado el adelantamiento, el adelantado reduce si surge un peligro.")
Q("ob8", "overtaken", "You plan to turn left soon and see a car about to overtake. Where do you position yourself?", "Vas a girar a la izquierda en breve y ves que un turismo va a adelantarte. ¿Dónde te colocas?",
  [("As far left as possible without hindering oncoming traffic, and it overtakes on your right.", "Lo más a la izquierda posible sin estorbar al que viene de frente, y te adelanta por la derecha."),
   ("At the right edge, as always.", "En el borde derecho, como siempre."), ("Stopped on the shoulder.", "Parado en el arcén.")],
  "That is the exception to keeping right when being overtaken.", "Es la excepción a ceñirse a la derecha cuando te adelantan.")
Q("ob9", "overtaken", "On a road with two lanes in each direction, a car overtakes your moped. How must it do it?", "En una vía con dos carriles por sentido, un turismo adelanta a tu ciclomotor. ¿Cómo debe hacerlo?",
  [("With a full change into the next lane.", "Con un cambio completo al carril contiguo."), ("Staying in your lane if there is room.", "Sin salir de tu carril si cabe."), ("On your right.", "Por tu derecha.")],
  "With more than one lane per direction, a full lane change is compulsory.", "Con más de un carril por sentido, el cambio completo de carril es obligatorio.")
Q("ob10", "overtaken", "A car wants to overtake your moped but a cyclist is coming the other way on the shoulder. May it overtake?",
  "Un turismo quiere adelantar a tu ciclomotor, pero por el arcén contrario viene un ciclista. ¿Puede adelantar?",
  [("Not if that endangers or hinders the cyclist.", "No, si pone en peligro o entorpece al ciclista."), ("Yes: the cyclist is on the shoulder.", "Sí: el ciclista va por el arcén."), ("Yes, if it sounds the horn.", "Sí, si toca el claxon.")],
  "The rule protects oncoming users even on the shoulder.", "La norma protege a los que vienen de frente incluso por el arcén.")

# ---------------------------------------------------------------- noovertake
Q("nf1", "noovertake", "At this junction the side roads have give-way signs. May the car overtake the moped?", "En esta intersección las vías laterales tienen ceda el paso. ¿Puede el turismo adelantar al ciclomotor?",
  [("Yes: two-wheelers may be overtaken at junctions.", "Sí: a los vehículos de dos ruedas se les puede adelantar en las intersecciones."),
   ("No: overtaking at junctions is always forbidden.", "No: adelantar en intersecciones está siempre prohibido."), ("Only if the moped is stopped.", "Solo si el ciclomotor está parado.")],
  "Overtaking two-wheelers is one of the exceptions to the junction rule.", "Adelantar a vehículos de dos ruedas es una de las excepciones en las intersecciones.", fig=D.q_junction_overtake)
Q("nf2", "noovertake", "Your moped is approaching a level crossing. May the car behind overtake you here?", "Tu ciclomotor se acerca a un paso a nivel. ¿Puede adelantarte aquí el turismo de detrás?",
  [("No: overtaking at and near level crossings is forbidden.", "No: está prohibido adelantar en los pasos a nivel y sus proximidades."),
   ("Yes: two-wheelers are an exception.", "Sí: los de dos ruedas son una excepción."), ("Yes, if no train is coming.", "Sí, si no viene el tren.")],
  "The exception for two-wheelers was deleted on 1 October 2026.", "La excepción de los vehículos de dos ruedas se suprimió el 1 de octubre de 2026.", fig=D.q_level_crossing)
Q("nf3", "noovertake", "May the car overtake your moped next to this pedestrian crossing?", "¿Puede el turismo adelantar a tu ciclomotor junto a este paso de peatones?",
  [("No, nor near it.", "No, ni en sus proximidades."), ("Yes, if nobody is crossing.", "Sí, si nadie está cruzando."), ("Yes, slowly.", "Sí, despacio.")],
  "Since October 2026 there are no exceptions at pedestrian crossings.", "Desde octubre de 2026 no hay excepciones en los pasos para peatones.", fig=D.q_zebra)
Q("nf4", "noovertake", "May you overtake on a bend with reduced visibility?", "¿Puedes adelantar en una curva de visibilidad reducida?",
  [("Only if the directions are clearly separated and you stay on your side.", "Solo si los sentidos están claramente delimitados y no invades el contrario."),
   ("Yes, if you sound the horn.", "Sí, si tocas el claxon."), ("Yes, a slow vehicle.", "Sí, a un vehículo lento.")],
  "Otherwise you cannot see whether you can finish or give up safely.", "Si no, no puedes ver si podrás terminar o desistir con seguridad.")
Q("nf5", "noovertake", "A lorry ahead is overtaking a tractor. May you overtake behind it, following the lorry?", "Un camión de delante adelanta a un tractor. ¿Puedes adelantar detrás de él, siguiendo al camión?",
  [("No, if its size stops you seeing the road ahead.", "No, si por su tamaño te impide ver la vía."), ("Yes, it opens the way.", "Sí, te abre el camino."), ("Yes, if you keep close.", "Sí, si vas pegado.")],
  "Overtaking behind another vehicle that hides the road is forbidden.", "Está prohibido adelantar detrás de otro que te tapa la vía.")
Q("nf6", "noovertake", "In a tunnel with one lane in your direction, may you overtake a cyclist?", "En un túnel con un solo carril en tu sentido, ¿puedes adelantar a un ciclista?",
  [("No.", "No."), ("Yes, keeping 1.5 m.", "Sí, dejando 1,5 m."), ("Yes, if the tunnel is lit.", "Sí, si el túnel está iluminado.")],
  "Tunnels, underpasses and “Tunnel” stretches with one lane your way: no overtaking.", "Túneles, pasos inferiores y tramos «Túnel» con un carril en tu sentido: prohibido adelantar.")
Q("nf7", "noovertake", "On a stretch where overtaking is forbidden, a car has broken down and blocks your lane. What may you do?", "En un tramo de adelantamiento prohibido, un turismo averiado ocupa tu carril. ¿Qué puedes hacer?",
  [("Pass it using the other half, after making sure it is safe.", "Rebasarlo por el sentido contrario, tras asegurarte de que no hay peligro."),
   ("Wait behind until the tow truck comes.", "Esperar detrás hasta que llegue la grúa."), ("Pass it on the shoulder at speed.", "Rebasarlo por el arcén deprisa.")],
  "Keep at least 1.5 m and 20 km/h below the limit.", "Deja al menos 1,5 m y reduce 20 km/h respecto al límite.")
Q("nf8", "noovertake", "On a no-overtaking stretch, a car is stopped in a queue at a red light. May you pass it using the other half of the road?", "En un tramo de adelantamiento prohibido, un turismo está parado en la cola de un semáforo. ¿Puedes rebasarlo por el sentido contrario?",
  [("No: it is stopped because of the traffic.", "No: está detenido por necesidades del tráfico."), ("Yes, a moped takes up little room.", "Sí, el ciclomotor ocupa poco."), ("Yes, if the light is red.", "Sí, si el semáforo está en rojo.")],
  "Only vehicles immobilised for other reasons (breakdown, accident…) may be passed.", "Solo se rebasa a los inmovilizados por otras causas (avería, accidente…).")
Q("nf9", "noovertake", "May you overtake at a roundabout?", "¿Puedes adelantar en una glorieta?",
  [("Yes: roundabouts are an exception to the junction rule.", "Sí: las glorietas son una excepción a la norma de las intersecciones."), ("No, never.", "No, nunca."), ("Only two-wheelers.", "Solo a los de dos ruedas.")],
  "Do it with care and the right signals.", "Con precaución y las señales correspondientes.")

# ---------------------------------------------------------------- turn
Q("tr1", "turn", "Out of town, on your two-wheeled moped, you want to turn left into the side road. There is no left-turn lane. Where do you wait?",
  "Fuera de poblado, con tu ciclomotor de dos ruedas, quieres girar a la izquierda hacia el camino. No hay carril de giro. ¿Dónde esperas?",
  [("In position 1, on the right, off the carriageway.", "En la posición 1, a la derecha, fuera de la calzada."), ("In position 2, next to the centre line.", "En la posición 2, junto a la línea central."),
   ("In either, it’s the same.", "En cualquiera de las dos, es igual.")],
  "Cycles and two-wheeled mopeds start the left turn from the right, off the carriageway whenever possible.", "Ciclos y ciclomotores de dos ruedas inician el giro a la izquierda desde la derecha, fuera de la calzada siempre que sea posible.", fig=D.q_left_turn)
Q("tr2", "turn", "On a light quadricycle, out of town, you turn left with no left-turn lane. Where do you position yourself?", "Con un cuatriciclo ligero, fuera de poblado, giras a la izquierda sin carril de giro. ¿Dónde te colocas?",
  [("Next to the centre line, without crossing it.", "Junto a la línea central, sin rebasarla."), ("On the right-hand shoulder.", "En el arcén derecho."), ("On the left-hand shoulder.", "En el arcén izquierdo.")],
  "The special rule is only for cycles and two-wheeled mopeds.", "La norma especial es solo para ciclos y ciclomotores de dos ruedas.")
Q("tr3", "turn", "In town, on your moped, you turn left from a two-way street. Where do you position yourself?", "En poblado, con tu ciclomotor, giras a la izquierda desde una calle de doble sentido. ¿Dónde te colocas?",
  [("Next to the centre line, without crossing it.", "Junto a la línea central, sin rebasarla."), ("At the right edge, waiting to cross.", "En el borde derecho, esperando para cruzar."), ("On the pavement.", "En la acera.")],
  "The waiting-on-the-right rule applies on interurban roads only.", "La norma de esperar a la derecha es solo para vías interurbanas.")
Q("tr4", "turn", "You are going to turn right. How do you position yourself?", "Vas a girar a la derecha. ¿Cómo te colocas?",
  [("As close as possible to the right edge.", "Lo más cerca posible del borde derecho."), ("In the centre of the lane.", "En el centro del carril."), ("Next to the centre line, to turn wider.", "Junto a la línea central, para abrir el giro.")],
  "Position early and turn in the shortest space and time.", "Colócate con antelación y gira en el menor espacio y tiempo.")
Q("tr5", "turn", "You turn left from a one-way street. Where do you position yourself?", "Giras a la izquierda desde una calle de sentido único. ¿Dónde te colocas?",
  [("As close as possible to the left edge.", "Lo más cerca posible del borde izquierdo."), ("At the right edge.", "En el borde derecho."), ("In the centre.", "En el centro.")],
  "On one-way roads you turn from the edge of the side you are turning to.", "En sentido único se gira desde el borde del lado hacia el que giras.")
Q("tr6", "turn", "Is leaning your moped to follow a bend a change of direction?", "¿Es un cambio de dirección inclinar el ciclomotor para seguir una curva?",
  [("No: following the road is not a manoeuvre.", "No: seguir el trazado de la vía no es maniobra."), ("Yes, and you must signal it.", "Sí, y debes señalizarlo."), ("Only on sharp bends.", "Solo en curvas cerradas.")],
  "A change of direction means taking another road, carriageway or leaving the road.", "El cambio de dirección supone tomar otra vía o calzada o salir de la vía.")
Q("tr7", "turn", "May you turn round here?", "¿Puedes cambiar de sentido aquí?",
  [("No: you may not turn round where overtaking is forbidden.", "No: no se puede cambiar de sentido donde está prohibido adelantar."),
   ("Yes, quickly, if nobody is coming.", "Sí, rápido, si no viene nadie."), ("Yes, a moped needs little room.", "Sí, el ciclomotor necesita poco espacio.")],
  "The continuous line forbids crossing it, and turning round where overtaking is forbidden.", "La línea continua prohíbe atravesarla y cambiar de sentido donde no se puede adelantar.", fig=D.q_uturn)
Q("tr8", "turn", "You want to turn round, but traffic is coming and the cars behind you can’t get past. What do you do?", "Quieres cambiar de sentido, pero viene tráfico y los de detrás no pueden pasar. ¿Qué haces?",
  [("Pull off the road to the right and wait there.", "Salir de la calzada por la derecha y esperar allí."), ("Wait in the middle with the left indicator on.", "Esperar en medio con el intermitente izquierdo."), ("Turn quickly between two cars.", "Girar deprisa entre dos coches.")],
  "Waiting on the carriageway must not hold up those behind.", "Esperar en la calzada no debe impedir seguir a los de detrás.")
Q("tr9", "turn", "Where is turning round forbidden?", "¿Dónde está prohibido el cambio de sentido?",
  [("On level crossings and in tunnels.", "En pasos a nivel y túneles."), ("On any road with two lanes.", "En cualquier vía con dos carriles."), ("Only where a sign forbids it.", "Solo donde lo prohíba una señal.")],
  "Also wherever overtaking is forbidden and where you can’t check it is safe.", "También donde está prohibido adelantar y donde no se pueda comprobar la seguridad.")
Q("tr10", "turn", "In a junction, turning left, which side of its centre do you leave?", "En una intersección, al girar a la izquierda, ¿por qué lado dejas el centro?",
  [("On your left, unless the junction is laid out otherwise.", "A tu izquierda, salvo que la intersección esté acondicionada de otro modo."), ("On your right.", "A tu derecha."), ("You cross it.", "Lo atraviesas.")],
  "That keeps your path clear of those turning left from the opposite side.", "Así tu trayectoria no choca con los que giran a la izquierda desde el lado opuesto.")

# ---------------------------------------------------------------- reverse
Q("rv1", "reverse", "To park, how far may this light quadricycle reverse at most?", "Para estacionar, ¿cuántos metros puede recorrer como máximo este cuatriciclo ligero marcha atrás?",
  [("15 m, without entering a junction.", "15 m, sin invadir un cruce."), ("25 m.", "25 m."), ("As far as it needs.", "Los que necesite.")],
  "As a complement to stopping, parking or joining: no more than 15 m.", "Como complemento de la parada, el estacionamiento o la incorporación: 15 m como máximo.", fig=D.q_reverse)
Q("rv2", "reverse", "When is reversing allowed as a main manoeuvre?", "¿Cuándo se permite circular marcha atrás?",
  [("When you can’t go forward, turn or turn round.", "Cuando no se puede avanzar, girar ni cambiar de sentido."), ("Whenever it is quicker.", "Siempre que sea más rápido."), ("Never.", "Nunca.")],
  "And always over the shortest distance needed.", "Y siempre con el recorrido mínimo indispensable.")
Q("rv3", "reverse", "You can’t see well behind your quadricycle while reversing. What may you do?", "No ves bien detrás de tu cuatriciclo al dar marcha atrás. ¿Qué puedes hacer?",
  [("Get out to look, or have someone guide you.", "Bajarte a mirar o que alguien te guíe."), ("Reverse quickly to spend less time.", "Ir rápido para tardar menos."), ("Sound the horn continuously.", "Tocar el claxon sin parar.")],
  "Reverse slowly and stop at once if you hear a warning.", "Ve despacio y detente en el acto si oyes un aviso.")
Q("rv4", "reverse", "You get off your two-wheeled moped and push it backwards out of a space. What are you in law?", "Te bajas de tu ciclomotor de dos ruedas y lo sacas empujándolo hacia atrás. ¿Qué eres para la norma?",
  [("A pedestrian.", "Un peatón."), ("A driver reversing.", "Un conductor dando marcha atrás."), ("A rider of a VMP.", "Un usuario de VMP.")],
  "Those who walk a two-wheeled moped are pedestrians.", "Quien lleva a pie un ciclomotor de dos ruedas es peatón.")
Q("rv5", "reverse", "How is reversing signalled by arm?", "¿Cómo se indica la marcha atrás con el brazo?",
  [("Arm horizontal, palm facing backwards.", "Brazo horizontal con la palma hacia atrás."), ("Arm bent upwards.", "Brazo doblado hacia arriba."), ("Arm moved up and down.", "Brazo de arriba abajo.")],
  "Or with the reversing light, which comes on by itself.", "O con la luz de marcha atrás, que se enciende sola.")

# ---------------------------------------------------------------- park
Q("pk1", "park", "Out of town, where must you leave your parked moped?", "Fuera de poblado, ¿dónde debes dejar estacionado el ciclomotor?",
  [("In position 1, beyond the shoulder.", "En la posición 1, más allá del arcén."), ("In position 2, on the shoulder.", "En la posición 2, en el arcén."), ("On the carriageway, at its right edge.", "En la calzada, junto a su borde derecho.")],
  "Out of town: off the carriageway, on the right, leaving the usable part of the shoulder free.", "Fuera de poblado: fuera de la calzada, a la derecha y dejando libre la parte transitable del arcén.", fig=D.q_park_out)
Q("pk2", "park", "What is a stop (parada)?", "¿Qué es una parada?",
  [("A voluntary immobilisation of under two minutes without leaving the vehicle.", "Una inmovilización voluntaria de menos de dos minutos sin abandonar el vehículo."),
   ("Any immobilisation of under five minutes.", "Toda inmovilización de menos de cinco minutos."), ("Stopping at a red light.", "Detenerse ante un semáforo en rojo.")],
  "A red light causes a detention, which is not voluntary.", "El semáforo provoca una detención, que no es voluntaria.")
Q("pk3", "park", "Next to this line, what may you do?", "Junto a esta línea, ¿qué puedes hacer?",
  [("Stop, but not park.", "Parar, pero no estacionar."), ("Neither stop nor park.", "Ni parar ni estacionar."), ("Park for up to two hours.", "Estacionar hasta dos horas.")],
  "Broken yellow line at the kerb: no parking.", "Línea amarilla discontinua en el bordillo: prohibido estacionar.", fig=D.q_yellow_broken)
Q("pk4", "park", "And next to this line?", "¿Y junto a esta línea?",
  [("Neither stop nor park.", "Ni parar ni estacionar."), ("Stop, but not park.", "Parar, pero no estacionar."), ("Park, if it is a moped.", "Estacionar, si es un ciclomotor.")],
  "Continuous yellow line: no stopping and no parking.", "Línea amarilla continua: prohibido parar y estacionar.", fig=D.q_yellow_solid)
Q("pk5", "park", "May you park your moped here?", "¿Puedes estacionar tu ciclomotor aquí?",
  [("Only if a town bylaw allows two-wheelers on the pavement, without hindering pedestrians.", "Solo si una ordenanza municipal lo permite a los de dos ruedas, sin perjudicar a los peatones."),
   ("Yes, mopeds may always park on pavements.", "Sí, los ciclomotores pueden estacionar siempre en las aceras."), ("Yes, for under two hours.", "Sí, menos de dos horas.")],
  "As a rule parking on pavements is forbidden.", "Como norma, está prohibido estacionar en las aceras.", fig=D.q_pavement)
Q("pk6", "park", "To reach a parking place allowed on the pavement, may you ride along the pavement?", "Para llegar a un aparcamiento permitido en la acera, ¿puedes circular por la acera?",
  [("No: walk the moped there, engine off.", "No: llévalo a pie, con el motor parado."), ("Yes, at walking pace.", "Sí, al paso."), ("Yes, if no pedestrians are near.", "Sí, si no hay peatones cerca.")],
  "Vehicles may never travel along pavements.", "Los vehículos nunca pueden circular por las aceras.")
Q("pk7", "park", "In town, on a two-way street, on which side may you park?", "En poblado, en una calle de doble sentido, ¿en qué lado puedes estacionar?",
  [("On the right.", "En el derecho."), ("On either side.", "En cualquiera."), ("On the left.", "En el izquierdo.")],
  "Both sides only on one-way streets.", "En ambos lados solo en las calles de sentido único.")
Q("pk8", "park", "May you stop on a pedestrian crossing for a moment to drop off a passenger?", "¿Puedes parar un momento en un paso de peatones para que se baje tu pasajero?",
  [("No: stopping on pedestrian crossings is forbidden.", "No: está prohibido parar en los pasos para peatones."), ("Yes, if it takes under two minutes.", "Sí, si dura menos de dos minutos."), ("Yes, at night.", "Sí, de noche.")],
  "Nor on cycle crossings, level crossings or in tunnels.", "Tampoco en pasos para ciclistas, pasos a nivel ni túneles.")
Q("pk9", "park", "You stop next to a parked car (double parking) to drop someone off and stay on the moped. Is it allowed?", "Te detienes junto a un coche estacionado (doble fila) para dejar a alguien sin bajarte del ciclomotor. ¿Está permitido?",
  [("Yes, it is a stop; parking in double file is not.", "Sí, es una parada; estacionar en doble fila, no."), ("No, never in double file.", "No, nunca en doble fila."), ("Yes, for up to ten minutes.", "Sí, hasta diez minutos.")],
  "Double parking with no driver is a serious offence.", "Estacionar en doble fila sin conductor es infracción grave.")
Q("pk10", "park", "Before walking away from your parked moped, what must you do?", "Antes de alejarte de tu ciclomotor estacionado, ¿qué debes hacer?",
  [("Stop the engine, take the key and lock the steering.", "Parar el motor, quitar la llave y bloquear la dirección."), ("Leave the engine idling.", "Dejar el motor al ralentí."), ("Switch on the hazard lights.", "Encender la luz de emergencia.")],
  "It must not move or be used without permission.", "No debe poder moverse ni usarse sin autorización.")
Q("pk11", "park", "When is stopping or parking a serious offence because of the gap left?", "¿Cuándo es infracción grave una parada o estacionamiento por el espacio que deja?",
  [("When less than 3 m is left to the opposite edge or a continuous line.", "Cuando quedan menos de 3 m hasta el borde opuesto o una línea continua."),
   ("When less than 5 m is left.", "Cuando quedan menos de 5 m."), ("Never, if it is a moped.", "Nunca, si es un ciclomotor.")],
  "Or when other vehicles can’t get past.", "O cuando no permite pasar a otros vehículos.")
Q("pk12", "park", "Traffic is stopped in this tunnel and will not move for several minutes. What do you do?", "El tráfico está detenido en este túnel y no avanzará en varios minutos. ¿Qué haces?",
  [("After two minutes, stop the engine and keep the position lights on.", "Pasados dos minutos, parar el motor y mantener las luces de posición."),
   ("Ride between the cars to the exit.", "Avanzar entre los coches hasta la salida."), ("Turn round and ride out.", "Cambiar de sentido y salir.")],
  "Turning round in tunnels is forbidden; the engine fumes are the danger.", "Cambiar de sentido en un túnel está prohibido; los humos son el peligro.", fig=D.q_tunnel_jam)
Q("pk13", "park", "Your moped breaks down on an ordinary road. Must you wear a high-visibility vest when you get off on the shoulder?", "Tu ciclomotor se avería en una carretera convencional. ¿Debes ponerte el chaleco de alta visibilidad al bajar al arcén?",
  [("It isn’t compulsory on a moped, but it is wise.", "En ciclomotor no es obligatorio, pero es prudente."), ("Yes, always.", "Sí, siempre."), ("Only at night.", "Solo de noche.")],
  "The vest is compulsory for motorcycles, cars and other vehicles; on a moped only if you ride for work.", "El chaleco es obligatorio en motocicletas, turismos y otros; en ciclomotor, solo si circulas por trabajo.")
Q("pk14", "park", "You deliver food on a moped. When must you wear a high-visibility vest?", "Haces reparto de comida en ciclomotor. ¿Cuándo debes llevar chaleco de alta visibilidad?",
  [("While riding, on every road.", "Mientras circulas, en todas las vías."), ("Only on interurban roads.", "Solo en vías interurbanas."), ("Only at night.", "Solo de noche.")],
  "New since 1 October 2026 for anyone working on a moped, motorcycle, bicycle or VMP.", "Novedad desde el 1 de octubre de 2026 para quien trabaja en ciclomotor, moto, bicicleta o VMP.")
Q("pk15", "park", "May you park in a loading and unloading zone?", "¿Puedes estacionar en una zona de carga y descarga?",
  [("No; during its hours it is a serious offence.", "No; en sus horas de uso es infracción grave."), ("Yes, two-wheelers may.", "Sí, los de dos ruedas pueden."), ("Yes, at night only.", "Sí, solo de noche.")],
  "A brief stop is not forbidden there, parking is.", "La parada no está prohibida allí; el estacionamiento sí.")
