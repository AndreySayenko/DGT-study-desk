# -*- coding: utf-8 -*-
"""Question bank for Category AM, Topic 11 (first aid). In every question the FIRST option is the correct one (the
page shuffles options when it shows them). Ids must be unique and must not start with "ai".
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
    "duty": dict(sec=1, en="The duty to help", es="Deber de ayudar",
        recap=[("Involved users, and those who know of the accident, must help or call for help.", "Los implicados, y quienes tengan conocimiento del accidente, deben auxiliar o pedir auxilio."),
               ("Not helping is a crime: failure to help (omisión del deber de socorro).", "No prestar auxilio es delito: omisión del deber de socorro."),
               ("Non-involved users may go on if agents are there or help is clearly not needed.", "Los no implicados pueden seguir si ya están los agentes o su ayuda claramente no hace falta."),
               ("Deaths or serious injuries: don’t change the evidence, call the agents and stay.", "Muertos o heridos graves: no alterar las pruebas, avisar a los agentes y permanecer.")],
        trap=("Riding on because you were not involved, when nobody has helped yet.", "Seguir la marcha porque no estabas implicado, cuando nadie ha ayudado todavía.")),
    "protect": dict(sec=2, en="PAS: protect", es="PAS: proteger",
        recap=[("Order: protect yourself, the scene, the victims.", "Orden: autoprotegerse, proteger el lugar, proteger a las víctimas."),
               ("Moped off the carriageway, engine off; hazard lights if fitted; V-16 not compulsory.", "Ciclomotor fuera de la calzada, motor parado; luces de emergencia si las tiene; V-16 no obligatoria."),
               ("Vest: compulsory on a moped only if you ride for work, but it helps.", "Chaleco: en ciclomotor solo obligatorio si circulas por trabajo, pero ayuda."),
               ("Fire: injured out first; extinguisher at the base, or sand or blankets, never water.", "Fuego: primero sacar a los heridos; extintor en la base, o arena o mantas, nunca agua.")],
        trap=("Stopping in the lane right next to the crashed vehicle.", "Detenerse en el carril junto al vehículo accidentado.")),
    "alert": dict(sec=2, en="PAS: alert", es="PAS: avisar",
        recap=[("112: free, works without credit, the same in the whole EU, in your language.", "112: gratuito, funciona sin saldo, común en toda la UE, en tu idioma."),
               ("Say where (road, kilometre, direction), how many injured and how, what happened, who you are.", "Decir dónde (vía, kilómetro, sentido), cuántos heridos y cómo están, qué ha pasado y quién eres."),
               ("No need to alert or stay only if injuries are clearly minor, safety is restored and nobody asks.", "No hace falta avisar ni quedarse solo si las heridas son leves, la seguridad está restablecida y nadie lo pide."),
               ("Give your name and vehicle details to those involved who ask.", "Dar tus datos y los del vehículo a los implicados que los pidan.")],
        trap=("Leaving because the injuries look minor though someone asks you to stay.", "Marcharse porque las heridas parecen leves aunque alguien pide que te quedes.")),
    "help": dict(sec=2, en="PAS: help", es="PAS: socorrer",
        recap=[("Only as far as you know how; if unsure, wait for the medical team.", "Solo en la medida en que sepas; si dudas, espera a la ayuda sanitaria."),
               ("Keep calm; unconscious and breathing problems first.", "Calma; primero los inconscientes y quienes tienen problemas para respirar."),
               ("Loosen tight clothing, cover them even in summer.", "Aflojar la ropa que oprima, taparlos incluso en verano."),
               ("Never food, drink or medicines; don’t touch wounds or burns.", "Nunca comida, bebida ni medicamentos; no tocar heridas ni quemaduras.")],
        trap=("Giving water to a thirsty injured person.", "Dar agua a un herido que tiene sed.")),
    "assess": dict(sec=3, en="Initial assessment and ABC", es="Valoración inicial y ABC",
        recap=[("Assess all the injured first, 10–15 seconds each.", "Valorar a todos los heridos primero, 10–15 segundos cada uno."),
               ("Conscious: answers or reacts to pain. Unconscious: apply ABC.", "Consciente: contesta o reacciona al dolor. Inconsciente: regla ABC."),
               ("A: head-tilt, chin-lift; B: see, feel, hear; C: no breathing or pulse → CPR.", "A: frente-mentón; B: ver, sentir, oír; C: sin respiración o pulso → RCP."),
               ("Noisy breathing: airway partly blocked; irregular: possible brain damage.", "Respiración ruidosa: vía parcialmente obstruida; irregular: posible daño cerebral.")],
        trap=("Starting to treat the first injured person before looking at the others.", "Empezar a atender al primer herido antes de valorar a los demás.")),
    "helmet": dict(sec=3, en="The injured rider’s helmet", es="El casco del motorista herido",
        recap=[("Leave the helmet on: possible neck or spine injury.", "No quitar el casco: posible lesión en cuello o columna."),
               ("Check breathing and the carotid pulse with the helmet on.", "Comprobar respiración y pulso carotídeo con el casco puesto."),
               ("Off only if essential, for example for CPR.", "Quitarlo solo si es imprescindible, por ejemplo para la RCP."),
               ("At least two people who know how; neck–head–trunk kept in line.", "Mínimo dos personas que sepan; eje cuello-cabeza-tronco alineado.")],
        trap=("Taking the helmet off a conscious rider “so they can breathe better”.", "Quitar el casco a un motorista consciente «para que respire mejor».")),
    "recovery": dict(sec=4, en="Breathing casualties and the recovery position", es="Heridos que respiran y PLS",
        recap=[("Conscious and breathing: check for serious injuries and keep watching.", "Consciente que respira: descartar lesiones graves y seguir vigilándolo."),
               ("Unconscious and breathing: recovery position if left alone or vomiting or bleeding from mouth or nose.", "Inconsciente que respira: PLS si se le deja solo o vomita o sangra por boca o nariz."),
               ("Bleeding from an ear: lie them on that ear, without plugging it.", "Sangra por un oído: sobre ese lado, sin taponarlo."),
               ("Check breathing every 2–3 minutes.", "Comprobar la respiración cada 2–3 minutos.")],
        trap=("Putting someone with a bleeding ear on the other side.", "Colocar sobre el otro lado a quien sangra por un oído.")),
    "cpr": dict(sec=4, en="CPR", es="RCP",
        recap=[("Unconscious and not breathing: CPR at once, on a hard, flat surface.", "Inconsciente que no respira: RCP inmediata, sobre superficie dura y plana."),
               ("Heels of the hands in the centre of the chest, arms straight; 30 compressions, 2 breaths.", "Talones de las manos en el centro del pecho, brazos rectos; 30 compresiones y 2 ventilaciones."),
               ("Course: 4–5 cm, about 100 a minute; ERC 2025: 5–6 cm, 100–120.", "Curso: 4–5 cm, unas 100 por minuto; ERC 2025: 5–6 cm, 100–120."),
               ("Children: 5 breaths first; babies: two fingers.", "Niños: 5 ventilaciones iniciales; bebés: dos dedos.")],
        trap=("Bending the arms during the compressions.", "Doblar los brazos durante las compresiones.")),
    "bleed": dict(sec=4, en="Bleeding and shock", es="Hemorragias y shock",
        recap=[("Press on the wound; a soaked gauze stays, another goes on top.", "Presionar sobre la herida; la gasa empapada se queda y se pone otra encima."),
               ("Course: raise the limb and press the armpit or groin; tourniquet last.", "Curso: elevar el miembro y presionar en axila o ingle; torniquete al final."),
               ("Tourniquet: don’t loosen, visible, note the time.", "Torniquete: no aflojar, visible y anotar la hora."),
               ("Shock: cold sweat, pale, fast weak pulse; anti-shock position, covered, nothing to drink.", "Shock: sudor frío, palidez, pulso rápido y débil; posición antishock, tapado, sin bebidas.")],
        trap=("Removing the soaked gauze to put a clean one.", "Quitar la gasa empapada para poner una limpia.")),
    "injury": dict(sec=5, en="Fractures, wounds, burns, fire", es="Fracturas, heridas, quemaduras, fuego",
        recap=[("Fractures: don’t set them; immobilise both ends.", "Fracturas: no reducirlas; inmovilizar los dos extremos."),
               ("Wounds: sterile dressing; embedded objects stay in.", "Heridas: apósito estéril; los objetos clavados no se retiran."),
               ("Burns: cold water, damp sterile dressings, no creams, don’t burst blisters.", "Quemaduras: agua fría, apósitos estériles húmedos, sin pomadas, sin pinchar ampollas."),
               ("Person on fire: blanket or roll; extinguisher never at the face.", "Persona en llamas: manta o rodar; extintor nunca a la cara.")],
        trap=("Pulling out an object embedded in a wound.", "Sacar un objeto clavado en una herida.")),
    "transport": dict(sec=6, en="Moving the injured and the first-aid kit", es="Traslado y botiquín",
        recap=[("Wait for the ambulance.", "Esperar a la ambulancia."),
               ("Private vehicle only exceptionally: no way to call, or help over 30 minutes late and getting worse.", "Vehículo particular solo excepcionalmente: sin forma de avisar, o la ayuda tarda más de 30 minutos y empeora."),
               ("Keep the head–neck–trunk line; go with the injured; warn others, keep the rules.", "Eje cabeza-cuello-tronco; acompañar al herido; advertir a los demás y respetar las normas."),
               ("A first-aid kit is recommended, not compulsory.", "El botiquín es recomendable, no obligatorio.")],
        trap=("Thinking a non-priority vehicle carrying an injured person may ignore the rules.", "Pensar que un vehículo no prioritario con un herido puede saltarse las normas.")),
}


# ---------------------------------------------------------------- duty
Q("du1", "duty", "Who must help at a traffic accident?", "¿Quién debe auxiliar en un accidente de tráfico?",
  [("Those involved, and anyone who knows about it even if not involved.", "Los implicados, y cualquiera que tenga conocimiento de él aunque no esté implicado."),
   ("Only those involved.", "Solo los implicados."), ("Only doctors and agents.", "Solo los médicos y los agentes.")],
  "Help, or call for help, and avoid further danger.", "Auxiliar o pedir auxilio, y evitar mayores peligros.")
Q("du2", "duty", "Not helping someone helpless and in serious danger, when you could do it without risk, is…", "No socorrer a una persona desamparada y en peligro grave, pudiendo hacerlo sin riesgo, es…",
  [("A crime: failure to help.", "Un delito: omisión del deber de socorro."), ("A minor offence.", "Una infracción leve."), ("Allowed if you are in a hurry.", "Está permitido si tienes prisa.")],
  "If you can’t help, you must urgently call for help.", "Si no puedes socorrer, debes pedir auxilio con urgencia.")
Q("du3", "duty", "You come across an accident. The agents are already there and are dealing with it. What do you do?", "Encuentras un accidente. Los agentes ya están allí y lo atienden. ¿Qué haces?",
  [("Ride on carefully, unless they ask for help.", "Sigo la marcha con precaución, salvo que pidan ayuda."), ("Stop and help anyway.", "Me detengo y ayudo igualmente."), ("Stop on the carriageway to look.", "Me detengo en la calzada a mirar.")],
  "Non-involved users need not stop when the authorities are already there.", "Los no implicados no tienen que detenerse si la autoridad ya está presente.")
Q("du4", "duty", "In an accident with a dead or seriously injured person, what must you NOT do?", "En un accidente con un muerto o herido grave, ¿qué NO debes hacer?",
  [("Change the marks or evidence, unless it is needed for safety.", "Alterar las huellas o pruebas, salvo que sea necesario por seguridad."), ("Call the agents.", "Avisar a los agentes."), ("Stay at the scene.", "Permanecer en el lugar.")],
  "The evidence helps establish who was responsible.", "Las pruebas sirven para determinar la responsabilidad.")
Q("du5", "duty", "You are involved in an accident and another person involved asks for your details. What must you give?", "Estás implicado en un accidente y otro implicado te pide tus datos. ¿Qué debes darle?",
  [("Your identity and your vehicle’s details.", "Tu identidad y los datos de tu vehículo."), ("Only your phone number.", "Solo tu teléfono."), ("Nothing: only the police may ask.", "Nada: solo puede pedirlos la policía.")],
  "Name, ID number, number plate…", "Nombre, DNI, matrícula…")
Q("du6", "duty", "A driver who caused an accident with a seriously injured person deliberately leaves the scene. That is…", "Un conductor que ha causado un accidente con un herido grave abandona voluntariamente el lugar. Eso es…",
  [("A crime: leaving the scene of an accident.", "Un delito: abandono del lugar del accidente."), ("No offence if they phone later.", "Nada, si llama más tarde."), ("A minor offence.", "Una infracción leve.")],
  "Código Penal, art. 382 bis: prison and a driving ban.", "Código Penal, art. 382 bis: prisión y privación del permiso.")
Q("du7", "duty", "A minor collision with no injuries. What is the sensible thing to do?", "Un choque leve sin heridos. ¿Qué es lo sensato?",
  [("Agree, fill in the accident report form off the road and tell the insurers.", "Ponerse de acuerdo, rellenar la declaración amistosa fuera de la vía y avisar a las aseguradoras."),
   ("Argue on the carriageway until the police come.", "Discutir en la calzada hasta que llegue la policía."), ("Leave without saying anything.", "Marcharse sin decir nada.")],
  "By law you have 7 days to report it to your insurer.", "Por ley tienes 7 días para comunicarlo a tu aseguradora.")

# ---------------------------------------------------------------- protect
Q("pr1", "protect", "What is the right order at an accident?", "¿Cuál es el orden correcto ante un accidente?",
  [("Protect, alert, help.", "Proteger, avisar, socorrer."), ("Alert, protect, help.", "Avisar, proteger, socorrer."), ("Help, alert, protect.", "Socorrer, avisar, proteger.")],
  "The PAS rule.", "La regla PAS.")
Q("pr2", "protect", "You want to stop and help. Where do you stop your moped?", "Quieres detenerte a ayudar. ¿Dónde detienes tu ciclomotor?",
  [("1.", "En el 1."), ("2.", "En el 2."), ("3.", "En el 3.")],
  "Off the carriageway, without blocking traffic.", "Fuera de la calzada, sin obstaculizar la circulación.", fig=D.q_where_stop)
Q("pr3", "protect", "You stop your moped to help at an accident. What do you do with its engine?", "Detienes tu ciclomotor para ayudar en un accidente. ¿Qué haces con el motor?",
  [("Switch it off.", "Lo paro."), ("Leave it running.", "Lo dejo en marcha."), ("Rev it to warn others.", "Lo acelero para avisar a los demás.")],
  "Engines off at the scene, and no smoking.", "Motores parados en el lugar, y no fumar.")
Q("pr4", "protect", "Is the V-16 warning light compulsory on a moped?", "¿Es obligatoria la luz V-16 en un ciclomotor?",
  [("No.", "No."), ("Yes.", "Sí."), ("Only at night.", "Solo de noche.")],
  "It is compulsory for cars, vans, buses and lorries.", "Es obligatoria en turismos, furgonetas, autobuses y camiones.")
Q("pr5", "protect", "You get off your moped at an accident on an interurban road. Must you wear a reflective vest?", "Te bajas del ciclomotor en un accidente en una vía interurbana. ¿Debes llevar chaleco reflectante?",
  [("Only if you ride for work; otherwise it is advisable.", "Solo si circulas por trabajo; si no, es recomendable."), ("Yes, always.", "Sí, siempre."), ("Only in town.", "Solo en poblado.")],
  "The duty is for motorcycles, cars and other vehicles — not for mopeds, except riders at work.", "La obligación es para motocicletas, turismos y otros vehículos; no para ciclomotores, salvo quien trabaja con él.")
Q("pr6", "protect", "This moped is burning. How do you put the fire out?", "Este ciclomotor arde. ¿Cómo apagas el fuego?",
  [("Extinguisher at the base of the flames, or sand or blankets.", "Con el extintor en la base de las llamas, o con arena o mantas."), ("With water.", "Con agua."),
   ("Extinguisher at the top of the flames.", "Con el extintor en la parte alta de las llamas.")],
  "Never water on a vehicle fire.", "Nunca agua en el fuego de un vehículo.", fig=D.q_moped_fire)
Q("pr7", "protect", "A crashed vehicle is on fire with people inside. What comes first?", "Un vehículo accidentado arde con personas dentro. ¿Qué es lo primero?",
  [("Getting the injured out.", "Sacar a los heridos."), ("Putting out the fire.", "Apagar el fuego."), ("Taking photos for the insurer.", "Hacer fotos para el seguro.")],
  "Then the extinguisher at the base of the flames.", "Después, el extintor en la base de las llamas.")
Q("pr8", "protect", "May you move an injured person?", "¿Puedes mover a un herido?",
  [("Only if essential because of a danger, keeping head, neck and trunk in line.", "Solo si es imprescindible por un peligro, manteniendo alineados cabeza, cuello y tronco."),
   ("Yes, always, to make them comfortable.", "Sí, siempre, para que esté cómodo."), ("Never, not even if there is a fire.", "Nunca, ni siquiera si hay fuego.")],
  "A bad move can injure the spine.", "Un mal movimiento puede lesionar la columna.")

# ---------------------------------------------------------------- alert
Q("al1", "alert", "Your phone has no credit. Can you call this number?", "Tu móvil no tiene saldo. ¿Puedes llamar a este número?",
  [("Yes: it is free and works without credit.", "Sí: es gratuito y funciona sin saldo."), ("No.", "No."), ("Only from a landline.", "Solo desde un teléfono fijo.")],
  "112 is the emergency number in the whole EU.", "El 112 es el número de emergencias de toda la UE.", fig=D.q_112)
Q("al2", "alert", "Does 112 work in other EU countries?", "¿Funciona el 112 en otros países de la UE?",
  [("Yes, in the whole EU.", "Sí, en toda la UE."), ("No, only in Spain.", "No, solo en España."), ("Only in Spain and Portugal.", "Solo en España y Portugal.")],
  "Same number, and they answer in your language.", "El mismo número, y te atienden en tu idioma.")
Q("al3", "alert", "What should you tell 112?", "¿Qué debes decir al 112?",
  [("Where, how many are injured and how, what happened, and who you are.", "Dónde, cuántos heridos hay y cómo están, qué ha pasado y quién eres."),
   ("Only your name.", "Solo tu nombre."), ("Only the number plates.", "Solo las matrículas.")],
  "Also fire risk or dangerous goods.", "También el riesgo de incendio o si hay mercancías peligrosas.")
Q("al4", "alert", "On an interurban road, which detail of the place helps the emergency services most?", "En una vía interurbana, ¿qué dato del lugar ayuda más a los servicios de emergencia?",
  [("The road, the kilometre and the direction.", "La vía, el kilómetro y el sentido."), ("The colour of the vehicles.", "El color de los vehículos."), ("The weather.", "El tiempo que hace.")],
  "The exact place saves minutes.", "El lugar exacto ahorra minutos.")
Q("al5", "alert", "When may you leave an accident without alerting anyone or staying?", "¿Cuándo puedes marcharte de un accidente sin avisar ni quedarte?",
  [("Only if the injuries are clearly minor, safety is restored and nobody asks you to stay.", "Solo si las heridas son claramente leves, la seguridad está restablecida y nadie te pide que te quedes."),
   ("Whenever nobody looks badly hurt.", "Siempre que nadie parezca herido grave."), ("Whenever you are in a hurry.", "Siempre que tengas prisa.")],
  "All three conditions at once.", "Las tres condiciones a la vez.")
Q("al6", "alert", "In which language will 112 answer you?", "¿En qué idioma te atenderán en el 112?",
  [("In the caller’s language.", "En el idioma de quien llama."), ("Only in Spanish.", "Solo en español."), ("Only in English.", "Solo en inglés.")],
  "Free, no credit needed, whole EU, your language.", "Gratuito, sin saldo, toda la UE, tu idioma.")

# ---------------------------------------------------------------- help
Q("hp1", "help", "You don’t know first aid. What should you do?", "No sabes primeros auxilios. ¿Qué debes hacer?",
  [("Don’t do what you don’t know; protect, alert and wait for the medical team.", "No hacer lo que no sepas; proteger, avisar y esperar a los sanitarios."),
   ("Try anyway, as best you can.", "Intentarlo igualmente, como puedas."), ("Move the injured onto the shoulder at once.", "Llevar enseguida a los heridos al arcén.")],
  "The wrong help can make things worse.", "Una ayuda mal hecha puede empeorar las cosas.")
Q("hp2", "help", "An injured person is thirsty and asks for water. What do you do?", "Un herido tiene sed y pide agua. ¿Qué haces?",
  [("Give nothing to eat or drink.", "No le doy nada de comer ni de beber."), ("Give small sips.", "Le doy pequeños sorbos."), ("Give water if they are conscious.", "Le doy agua si está consciente.")],
  "Never food, drink or medicines.", "Nunca comida, bebida ni medicamentos.")
Q("hp3", "help", "Should you cover an injured person on a summer day?", "¿Debes tapar a un herido en un día de verano?",
  [("Yes, so they don’t lose body heat.", "Sí, para que no pierda calor corporal."), ("No, it’s summer.", "No, es verano."), ("Only if they ask.", "Solo si lo pide.")],
  "Even in summer.", "Incluso en verano.")
Q("hp4", "help", "What is the “golden hour”?", "¿Qué es la «hora de oro»?",
  [("The first hour after the accident, when most deaths happen.", "La primera hora tras el accidente, cuando se producen más muertes."),
   ("The hour with most traffic.", "La hora con más tráfico."), ("The time limit to call the insurer.", "El plazo para avisar a la aseguradora.")],
  "What is done in that hour is crucial.", "Lo que se haga en esa hora es crucial.")
Q("hp5", "help", "Which injured people do you help first?", "¿A qué heridos atiendes primero?",
  [("The unconscious and those with breathing problems.", "A los inconscientes y a quienes tienen problemas para respirar."), ("Whoever shouts loudest.", "A quien más grita."), ("The nearest one.", "Al más cercano.")],
  "Seriousness decides the order.", "El orden lo marca la gravedad.")
Q("hp6", "help", "An injured person has clothing pressing on the neck. What do you do?", "Un herido lleva ropa que le oprime el cuello. ¿Qué haces?",
  [("Loosen it.", "La aflojo."), ("Leave it as it is.", "La dejo como está."), ("Tighten it to support the neck.", "La aprieto para sujetar el cuello.")],
  "It helps the airway.", "Facilita la respiración.")
Q("hp7", "help", "May you put cream on an injured person’s wound or burn?", "¿Puedes poner pomada en una herida o quemadura de un herido?",
  [("No.", "No."), ("Yes, always.", "Sí, siempre."), ("Only on burns.", "Solo en quemaduras.")],
  "Don’t touch wounds or burns or put creams on them.", "No tocar heridas ni quemaduras ni ponerles pomadas.")

# ---------------------------------------------------------------- assess
Q("as1", "assess", "There are several injured people. What do you do first?", "Hay varios heridos. ¿Qué haces primero?",
  [("Assess them all, 10–15 seconds each.", "Valorarlos a todos, 10–15 segundos cada uno."), ("Fully treat the first one you find.", "Atender por completo al primero que encuentres."),
   ("Wait for the ambulance without looking at anyone.", "Esperar a la ambulancia sin mirar a nadie.")],
  "Then help in order of seriousness.", "Después, socorrer por orden de gravedad.")
Q("as2", "assess", "How do you know whether an injured person is conscious?", "¿Cómo sabes si un herido está consciente?",
  [("They answer simple questions asked loudly, or react to pain.", "Contesta a preguntas sencillas en voz alta o reacciona al dolor."), ("Their eyes are open.", "Tiene los ojos abiertos."),
   ("They are breathing.", "Respira.")],
  "A pinch on the back of the hand tests the reaction to pain.", "Un pellizco en el dorso de la mano comprueba la reacción al dolor.")
Q("as3", "assess", "In first aid, what does the ABC rule stand for?", "En primeros auxilios, ¿qué es la regla ABC?",
  [("Airway, breathing, circulation.", "Vía aérea, respiración (boca), circulación."), ("Alert, bandage, call.", "Avisar, vendar, llamar."), ("Ambulance, blanket, coffee.", "Ambulancia, manta, café.")],
  "Applied to an unconscious person.", "Se aplica a un herido inconsciente.")
Q("as4", "assess", "What is this manoeuvre for?", "¿Para qué sirve esta maniobra?",
  [("To open the airway.", "Para abrir la vía aérea."), ("To check the pulse.", "Para comprobar el pulso."), ("To stop a nosebleed.", "Para detener una hemorragia nasal.")],
  "The head-tilt, chin-lift moves the tongue forward.", "La maniobra frente-mentón separa la lengua y abre la vía aérea.", fig=D.q_head_tilt)
Q("as5", "assess", "How do you check whether an unconscious person is breathing?", "¿Cómo compruebas si un herido inconsciente respira?",
  [("See the chest move, feel the air, hear it.", "Ver si se mueve el pecho, sentir el aire, oírlo."), ("Squeeze their hand.", "Apretarle la mano."), ("Shake them hard.", "Zarandearlo con fuerza.")],
  "See, feel, hear.", "Ver, sentir, oír.")
Q("as6", "assess", "An unconscious person breathes noisily, as if snoring. What does it suggest?", "Un herido inconsciente respira con ruido, como roncando. ¿Qué indica?",
  [("The airway is partly blocked.", "La vía aérea está parcialmente obstruida."), ("Normal sleep.", "Un sueño normal."), ("A broken leg.", "Una pierna rota.")],
  "Irregular, gasping breathing suggests possible serious brain damage.", "La respiración irregular o entrecortada indica posible daño cerebral grave.")
Q("as7", "assess", "An injured person is not breathing and has no pulse. What is it?", "Un herido no respira y no tiene pulso. ¿Qué le ocurre?",
  [("Cardio-respiratory arrest: start CPR.", "Una parada cardiorrespiratoria: iniciar la RCP."), ("They are asleep.", "Está dormido."), ("Mild shock: raise the legs.", "Un shock leve: elevar las piernas.")],
  "C in the ABC rule: circulation.", "La C de la regla ABC: circulación.")

# ---------------------------------------------------------------- helmet
Q("hm1", "helmet", "This rider is conscious. Do you take off the helmet?", "Este motorista está consciente. ¿Le quitas el casco?",
  [("No: I leave it on.", "No: se lo dejo puesto."), ("Yes, so they breathe better.", "Sí, para que respire mejor."), ("Yes, to look for head wounds.", "Sí, para buscar heridas en la cabeza.")],
  "There may be a neck or spine injury.", "Puede haber una lesión en el cuello o la columna.", fig=D.q_rider_down)
Q("hm2", "helmet", "This rider is unconscious. How do you check breathing and pulse?", "Este motorista está inconsciente. ¿Cómo compruebas la respiración y el pulso?",
  [("With the helmet on: open the visor, carotid pulse in the neck.", "Con el casco puesto: abriendo la pantalla, pulso carotídeo en el cuello."),
   ("Take the helmet off first.", "Quitándole antes el casco."), ("Pulling the helmet by the chin strap.", "Tirando del casco por la correa.")],
  "Off only if essential, for example to do CPR.", "Solo se quita si es imprescindible, por ejemplo para la RCP.", fig=D.q_rider_down)
Q("hm3", "helmet", "When may an injured rider’s helmet be taken off?", "¿Cuándo se puede quitar el casco a un motorista herido?",
  [("Only if it is essential, for example to do CPR.", "Solo si es imprescindible, por ejemplo para hacer la RCP."), ("Always, as soon as you arrive.", "Siempre, nada más llegar."),
   ("When the ambulance is late.", "Cuando la ambulancia tarda.")],
  "And only by people who know the technique.", "Y solo quienes conozcan la técnica.")
Q("hm4", "helmet", "How many people does it take to remove an injured rider’s helmet?", "¿Cuántas personas hacen falta para quitar el casco a un motorista herido?",
  [("At least two who know the technique.", "Como mínimo dos que conozcan la técnica."), ("One, quickly.", "Una, rápidamente."), ("None: it must never come off.", "Ninguna: nunca se quita.")],
  "One holds neck and jaw; the other slides the helmet off.", "Una sujeta cuello y mandíbula; la otra saca el casco.")
Q("hm5", "helmet", "Why is taking off an injured rider’s helmet dangerous?", "¿Por qué es peligroso quitar el casco a un motorista herido?",
  [("A neck or spine injury may become paralysis.", "Una lesión de cuello o columna puede convertirse en parálisis."), ("Because it is illegal.", "Porque es ilegal."), ("Because the helmet may break.", "Porque el casco se puede romper.")],
  "Keep the neck–head–trunk line still.", "Mantén inmóvil el eje cuello-cabeza-tronco.")
Q("hm6", "helmet", "Two people remove a helmet. What does one of them do?", "Dos personas retiran un casco. ¿Qué hace una de ellas?",
  [("Holds the neck and jaw still, keeping head, neck and trunk in line.", "Sujeta cuello y mandíbula, manteniendo alineados cabeza, cuello y tronco."), ("Calls 112 meanwhile.", "Llama mientras al 112."),
   ("Holds the legs.", "Sujeta las piernas.")],
  "The other opens the strap, spreads the sides and slides the helmet off.", "La otra abre el cierre, separa los laterales y saca el casco.")

# ---------------------------------------------------------------- recovery
Q("rp1", "recovery", "An injured person is conscious and breathing. What do you do?", "Un herido está consciente y respira. ¿Qué haces?",
  [("Check for serious wounds, keep watching them and see to the others.", "Descarto heridas graves, sigo vigilándolo y atiendo a los demás."),
   ("Put them in the recovery position straight away.", "Lo pongo enseguida en posición lateral de seguridad."), ("Start CPR.", "Inicio la RCP.")],
  "Keep them still and covered.", "Mantenlo quieto y tapado.")
Q("rp2", "recovery", "In which case do you place an injured person like this?", "¿En qué caso colocas así a un herido?",
  [("Unconscious but breathing.", "Inconsciente, pero respira."), ("Not breathing.", "No respira."), ("Conscious with a broken leg.", "Consciente, con una pierna rota.")],
  "The recovery position (PLS) stops them choking.", "La posición lateral de seguridad (PLS) evita que se ahogue.", fig=D.q_recovery_pose)
Q("rp3", "recovery", "How often do you check the breathing of someone in the recovery position?", "¿Cada cuánto compruebas la respiración de quien está en posición lateral de seguridad?",
  [("Every 2–3 minutes.", "Cada 2–3 minutos."), ("Every 15 minutes.", "Cada 15 minutos."), ("There’s no need.", "No hace falta.")],
  "If they stop breathing they can go into cardiac arrest.", "Si deja de respirar puede sufrir una parada cardiaca.")
Q("rp4", "recovery", "This injured person is unconscious but breathing, and bleeds from the ear. How do you lay them?", "Este herido está inconsciente pero respira, y sangra por el oído. ¿Cómo lo colocas?",
  [("On the side of the bleeding ear, without plugging it.", "Sobre el lado del oído que sangra, sin taponarlo."), ("On the other side.", "Sobre el otro lado."), ("Face up, with the ear plugged.", "Boca arriba, con el oído taponado.")],
  "It may be a skull fracture: don’t stop the bleeding.", "Puede ser una fractura de cráneo: no detener la hemorragia.", fig=D.q_ear_blood)
Q("rp5", "recovery", "When do you put an unconscious, breathing person in the recovery position?", "¿Cuándo pones en posición lateral de seguridad a un herido inconsciente que respira?",
  [("If you must leave them alone, or they vomit or bleed from mouth or nose.", "Si tienes que dejarlo solo, o vomita o sangra por la boca o la nariz."),
   ("Only when they are conscious and talking.", "Solo cuando está consciente y habla."), ("Never if there is a road nearby.", "Nunca si hay una carretera cerca.")],
  "So they don’t choke.", "Para que no se ahogue.")
Q("rp6", "recovery", "How should an injured person be turned into the recovery position?", "¿Cómo se gira a un herido hasta la posición lateral de seguridad?",
  [("In one go, ideally two people, the head turning with the trunk.", "De una vez, mejor entre dos, girando la cabeza con el tronco."), ("Head first, then the body.", "Primero la cabeza y luego el cuerpo."),
   ("Legs first, then the head.", "Primero las piernas y luego la cabeza.")],
  "Keep the head–neck–trunk line.", "Mantén el eje cabeza-cuello-tronco.")

# ---------------------------------------------------------------- cpr
Q("cp1", "cpr", "An injured person is unconscious and not breathing. What do you do?", "Un herido está inconsciente y no respira. ¿Qué haces?",
  [("Start CPR at once.", "Inicio la RCP inmediatamente."), ("Put them in the recovery position.", "Lo pongo en posición lateral de seguridad."), ("Wait for the ambulance.", "Espero a la ambulancia.")],
  "Every minute without CPR counts.", "Cada minuto sin RCP cuenta.")
Q("cp2", "cpr", "In adult CPR, what is the ratio of compressions to breaths?", "En la RCP de un adulto, ¿cuál es la proporción de compresiones y ventilaciones?",
  [("30 compressions, 2 breaths.", "30 compresiones y 2 ventilaciones."), ("15 compressions, 1 breath.", "15 compresiones y 1 ventilación."), ("5 compressions, 5 breaths.", "5 compresiones y 5 ventilaciones.")],
  "Until help arrives or the person reacts.", "Hasta que llegue la ayuda o el herido reaccione.")
Q("cp3", "cpr", "Where do you place your hands for chest compressions?", "¿Dónde colocas las manos para las compresiones torácicas?",
  [("1.", "En el 1."), ("2.", "En el 2."), ("3.", "En el 3.")],
  "Heel of the hand on the centre of the chest, the other hand on top.", "Talón de la mano en el centro del pecho, la otra mano encima.", fig=D.q_chest_points)
Q("cp4", "cpr", "How should your arms be during chest compressions?", "¿Cómo deben estar los brazos durante las compresiones?",
  [("Straight, pressing with your body weight.", "Rectos, empujando con el peso del cuerpo."), ("Bent at the elbows.", "Doblados por los codos."), ("Only one arm, the other free.", "Un solo brazo, el otro libre.")],
  "Release without losing contact.", "Suelta sin perder el contacto.")
Q("cp5", "cpr", "According to the course, how deep and how fast are the compressions?", "Según el curso, ¿qué profundidad y ritmo tienen las compresiones?",
  [("About 4–5 cm, about 100 a minute.", "Unos 4–5 cm, unas 100 por minuto."), ("About 1 cm, 20 a minute.", "Cerca de 1 cm, 20 por minuto."), ("About 10 cm, 200 a minute.", "Unos 10 cm, 200 por minuto.")],
  "Current European guidelines: 5–6 cm, 100–120 a minute.", "Guías europeas actuales: 5–6 cm, 100–120 por minuto.")
Q("cp6", "cpr", "This child is unconscious and not breathing. How do you start CPR?", "Este niño está inconsciente y no respira. ¿Cómo inicias la RCP?",
  [("With 5 breaths, then cycles of 30 : 2.", "Con 5 ventilaciones y después ciclos de 30 : 2."), ("With 30 compressions at full adult strength.", "Con 30 compresiones con toda la fuerza de un adulto."),
   ("CPR is not done on children.", "La RCP no se hace a los niños.")],
  "Press with less force: one hand.", "Presiona con menos fuerza: con una mano.", fig=D.q_child)
Q("cp7", "cpr", "How do you do chest compressions on a baby?", "¿Cómo se hacen las compresiones a un bebé?",
  [("With two fingers.", "Con dos dedos."), ("With both hands.", "Con las dos manos."), ("With the fist.", "Con el puño.")],
  "Children: one hand; babies: two fingers.", "Niños: una mano; bebés: dos dedos.")
Q("cp8", "cpr", "Two rescuers are doing CPR. How often should they swap?", "Dos socorristas hacen la RCP. ¿Cada cuánto se turnan?",
  [("Every 1–2 minutes.", "Cada 1–2 minutos."), ("Every 10 minutes.", "Cada 10 minutos."), ("Never.", "Nunca.")],
  "Compressions lose quality as you tire.", "Las compresiones pierden calidad con el cansancio.")
Q("cp9", "cpr", "On what surface should the person be for CPR?", "¿Sobre qué superficie debe estar el herido para la RCP?",
  [("Face up, on a flat, hard surface.", "Boca arriba, sobre una superficie plana y dura."), ("On a soft mattress.", "Sobre un colchón blando."), ("On a slope, head down.", "En pendiente, con la cabeza hacia abajo.")],
  "A soft surface absorbs the compressions.", "Una superficie blanda absorbe las compresiones.")
Q("cp10", "cpr", "A defibrillator (AED) is at hand during CPR. What do you do?", "Durante la RCP hay un desfibrilador (DEA) a mano. ¿Qué haces?",
  [("Switch it on and follow its voice instructions.", "Lo enciendo y sigo sus instrucciones de voz."), ("Leave it: only doctors may use it.", "Lo dejo: solo pueden usarlo los médicos."),
   ("Use it only after an hour.", "Lo uso solo pasada una hora.")],
  "The 112 operator can also guide you.", "El operador del 112 también puede guiarte.")

# ---------------------------------------------------------------- bleed
Q("bl1", "bleed", "A wound is bleeding. What is the first thing to do?", "Una herida sangra. ¿Qué es lo primero?",
  [("Press directly on it with gauze or a clean cloth.", "Presionar directamente sobre ella con una gasa o un paño limpio."), ("Put on a tourniquet.", "Poner un torniquete."), ("Wash it with water.", "Lavarla con agua.")],
  "Direct pressure first.", "Primero, presión directa.")
Q("bl2", "bleed", "The gauze is soaked with blood. What do you do?", "La gasa está empapada de sangre. ¿Qué haces?",
  [("Put another on top without removing it.", "Pongo otra encima sin quitarla."), ("Remove it and put a clean one.", "La quito y pongo una limpia."), ("Stop pressing.", "Dejo de presionar.")],
  "Removing it would tear the clot.", "Quitarla arrancaría el coágulo.", fig=D.q_gauze_soaked)
Q("bl3", "bleed", "Pressure doesn’t stop an arm from bleeding. According to the course, what next?", "La presión no detiene la hemorragia de un brazo. Según el curso, ¿qué más haces?",
  [("Raise the arm and press in the armpit.", "Elevar el brazo y presionar en la axila."), ("Press on the neck.", "Presionar en el cuello."), ("Lower the arm.", "Bajar el brazo.")],
  "Leg: press in the groin. Current European guidance relies on direct pressure and, if needed, a tourniquet.", "Pierna: presionar en la ingle. Las guías europeas actuales se basan en la presión directa y, si hace falta, el torniquete.")
Q("bl4", "bleed", "What must you do with this tourniquet?", "¿Qué debes hacer con este torniquete?",
  [("Leave it tight and visible, with the time noted.", "Dejarlo apretado y visible, con la hora anotada."), ("Loosen it every 10 minutes.", "Aflojarlo cada 10 minutos."),
   ("Cover it with a blanket.", "Taparlo con una manta.")],
  "Don’t remove or loosen it.", "No retirarlo ni aflojarlo.", fig=D.q_tourniquet)
Q("bl5", "bleed", "What is the note with the time for?", "¿Para qué sirve la nota con la hora?",
  [("To tell the medical team when the tourniquet was put on.", "Para que los sanitarios sepan cuándo se puso el torniquete."), ("For the insurer.", "Para la aseguradora."),
   ("For the police report.", "Para el atestado policial.")],
  "Write it somewhere visible, next to the tourniquet.", "Anótala en un lugar visible, junto al torniquete.", fig=D.q_tourniquet)
Q("bl6", "bleed", "According to the course, when is a tourniquet used?", "Según el curso, ¿cuándo se usa un torniquete?",
  [("As a last resort: amputation or very serious bleeding.", "Como último recurso: amputación o hemorragia muy grave."), ("For any cut.", "En cualquier corte."), ("For burns.", "En las quemaduras.")],
  "Current guidance makes it the next step when pressure can’t stop life-threatening limb bleeding.", "Las guías actuales lo ponen como siguiente paso cuando la presión no detiene una hemorragia grave de un miembro.")
Q("bl7", "bleed", "After a crash, a conscious injured person bleeds from the nose. What do you do?", "Tras un accidente, un herido consciente sangra por la nariz. ¿Qué haces?",
  [("Don’t plug it; head straight or tilted forward.", "No taponarla; cabeza recta o inclinada hacia delante."), ("Plug the nose with cotton.", "Taponar la nariz con algodón."),
   ("Lay them face up with the head back.", "Tumbarlo boca arriba con la cabeza hacia atrás.")],
  "It may be a skull fracture.", "Puede ser una fractura de cráneo.")
Q("bl8", "bleed", "This injured person is pale, with cold sweat. What is this position for?", "Este herido está pálido, con sudor frío. ¿Para qué es esta posición?",
  [("For shock: the anti-shock position.", "Para el shock: es la posición antishock."), ("For a broken leg.", "Para una pierna rota."), ("For breathing problems.", "Para los problemas respiratorios.")],
  "Head lower than the body, lightly covered, nothing to drink.", "Cabeza más baja que el cuerpo, abrigo ligero, nada de beber.", fig=D.q_shock_pose)
Q("bl9", "bleed", "Which are signs of shock?", "¿Cuáles son síntomas de shock?",
  [("Cold sweat, pale skin, a fast, weak pulse.", "Sudor frío, piel pálida, pulso rápido y débil."), ("A red face and a slow pulse.", "Cara roja y pulso lento."), ("Fever and hunger.", "Fiebre y hambre.")],
  "It can follow a major loss of blood.", "Puede seguir a una pérdida importante de sangre.")

# ---------------------------------------------------------------- injury
Q("in1", "injury", "An injured person has a deformed, painful arm. What do you do?", "Un herido tiene un brazo deformado y doloroso. ¿Qué haces?",
  [("Don’t set it; immobilise it holding both ends.", "No reducirlo; inmovilizarlo sujetando los dos extremos."), ("Put the bone back in place.", "Colocar el hueso en su sitio."), ("Ask them to move it.", "Pedirle que lo mueva.")],
  "Never try to put the bone back.", "Nunca intentes recolocar el hueso.")
Q("in2", "injury", "In an open fracture, what do you do first?", "En una fractura abierta, ¿qué haces primero?",
  [("Cover the wound and control the bleeding.", "Cubrir la herida y controlar la hemorragia."), ("Push the bone back in.", "Meter el hueso hacia dentro."), ("Wash it with soap.", "Lavarla con jabón.")],
  "Then immobilise it.", "Después, inmovilizarla.")
Q("in3", "injury", "There is an object stuck in this injured person’s leg. What do you do?", "Este herido tiene un objeto clavado en la pierna. ¿Qué haces?",
  [("Don’t pull it out: dress around it and immobilise it all.", "No sacarlo: vendar alrededor e inmovilizarlo todo."), ("Pull it out quickly.", "Sacarlo rápidamente."), ("Push it further in.", "Empujarlo más hacia dentro.")],
  "Pulling it out can worsen the injury and the bleeding.", "Sacarlo puede empeorar la lesión y la hemorragia.", fig=D.q_embedded)
Q("in4", "injury", "What do you put on this burn?", "¿Qué pones sobre esta quemadura?",
  [("Cold water, then damp sterile dressings; no creams.", "Agua fría y después apósitos estériles húmedos; sin pomadas."), ("Butter or oil.", "Mantequilla o aceite."), ("A tight dry bandage.", "Un vendaje seco y apretado.")],
  "Raise the burnt part and watch for shock.", "Eleva la zona quemada y vigila el shock.", fig=D.q_burn)
Q("in5", "injury", "A burn has blisters. What do you do with them?", "Una quemadura tiene ampollas. ¿Qué haces con ellas?",
  [("Leave them: don’t burst or cut them.", "Dejarlas: no pincharlas ni cortarlas."), ("Burst them.", "Pincharlas."), ("Cut them off.", "Cortarlas.")],
  "They protect the skin underneath.", "Protegen la piel de debajo.")
Q("in6", "injury", "Clothing is stuck to a burn. What do you do?", "La ropa está pegada a una quemadura. ¿Qué haces?",
  [("Leave it: don’t remove it.", "Dejarla: no quitarla."), ("Pull it off.", "Arrancarla."), ("Soak it in oil and pull.", "Empaparla en aceite y tirar.")],
  "Cold water over it, no creams.", "Agua fría encima, sin pomadas.")
Q("in7", "injury", "A person’s clothes are on fire. What do you do?", "La ropa de una persona está ardiendo. ¿Qué haces?",
  [("Cover them with a blanket or roll them on the ground.", "Cubrirla con una manta o hacerla rodar por el suelo."), ("Tell them to run.", "Decirle que corra."), ("Aim the extinguisher at their face.", "Apuntar el extintor a su cara.")],
  "With an extinguisher, never at the face.", "Con extintor, nunca a la cara.")

# ---------------------------------------------------------------- transport
Q("tr1", "transport", "How should the injured be taken to hospital?", "¿Cómo se debe trasladar a los heridos al hospital?",
  [("By ambulance: wait for it.", "En ambulancia: hay que esperarla."), ("On your moped, as passenger.", "En tu ciclomotor, de pasajero."), ("In any car that is passing.", "En cualquier coche que pase.")],
  "A private vehicle only exceptionally.", "Un vehículo particular, solo excepcionalmente.")
Q("tr2", "transport", "When may an injured person be taken in a private vehicle?", "¿Cuándo se puede trasladar a un herido en un vehículo particular?",
  [("Only exceptionally: no way to call for help, or help over 30 minutes late while they get worse.", "Solo excepcionalmente: sin forma de pedir ayuda, o si tarda más de 30 minutos y el herido empeora."),
   ("Whenever it is faster.", "Siempre que sea más rápido."), ("Never.", "Nunca.")],
  "For example with uncontrollable bleeding, worsening shock or a tourniquet.", "Por ejemplo, con hemorragia incontrolable, shock que empeora o un torniquete.")
Q("tr3", "transport", "A private car is taking an injured person urgently to hospital. What may it do?", "Un turismo particular lleva urgentemente a un herido al hospital. ¿Qué puede hacer?",
  [("Warn others with horn and hazard lights or a handkerchief, still keeping the rules.", "Avisar con el claxon y la luz de emergencia o un pañuelo, respetando las normas."),
   ("Jump red lights.", "Saltarse los semáforos en rojo."), ("Ride on the left.", "Circular por la izquierda.")],
  "It is not a priority vehicle.", "No es un vehículo prioritario.")
Q("tr4", "transport", "Is it compulsory to carry a first-aid kit on a moped?", "¿Es obligatorio llevar botiquín en un ciclomotor?",
  [("No, but it is recommended.", "No, pero es recomendable."), ("Yes.", "Sí."), ("Only on interurban roads.", "Solo en vías interurbanas.")],
  "Gloves, gauze, dressings, tape, scissors, disinfectant…", "Guantes, gasas, apósitos, esparadrapo, tijeras, desinfectante…", fig=D.q_kit)
Q("tr5", "transport", "If an injured person must travel in a private car, what must be kept straight?", "Si un herido debe viajar en un turismo particular, ¿qué hay que mantener recto?",
  [("The head–neck–trunk line.", "El eje cabeza-cuello-tronco."), ("Only the legs.", "Solo las piernas."), ("Only the arms.", "Solo los brazos.")],
  "Go with them to watch their state.", "Acompáñale para vigilar su estado.")
