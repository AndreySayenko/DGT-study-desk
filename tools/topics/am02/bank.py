# -*- coding: utf-8 -*-
"""Question bank for Category AM, Topic 2 (use of the road). In every question the FIRST option is the correct one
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
    "safe": dict(sec=1, en="Safe use of the road", es="Uso seguro de la vía",
        recap=[("Don’t annoy, don’t surprise, warn, understand. Signalling gives no right to manoeuvre.", "No molestar, no sorprender, advertir, comprender. Señalizar no da derecho a maniobrar."),
               ("Phone: prohibited even just held in your hand.", "Móvil: prohibido incluso solo sujeto con la mano."),
               ("Helmet-integrated intercom or navigation: allowed. Earphones with music: no.", "Intercomunicador o navegador integrado en el casco: sí. Auriculares con música: no."),
               ("No weaving, no open exhaust, no radar detectors; refuel with engine and lights off.", "Nada de zigzag, escape libre ni detectores de radar; repostar con motor y luces apagados.")],
        trap=("Thinking earphones are fine because they are under the helmet.", "Pensar que los auriculares valen porque van bajo el casco.")),
    "roads": dict(sec=2, en="Types of road", es="Tipos de vía",
        recap=[("Autopistas and autovías: closed to mopeds and light quadricycles.", "Autopistas y autovías: prohibidas a ciclomotores y cuatriciclos ligeros."),
               ("Vía para automóviles: only automóviles — a moped is not one.", "Vía para automóviles: solo automóviles, y el ciclomotor no lo es."),
               ("Ordinary roads, streets and travesías: yes.", "Carreteras convencionales, calles y travesías: sí."),
               ("R-105: no mopeds. R-407b: track for mopeds, compulsory.", "R-105: prohibido ciclomotores. R-407b: vía para ciclomotores, obligatoria.")],
        trap=("Copying the cyclists’ exception: over-14 cyclists may use autovía shoulders, mopeds never.", "Copiar la excepción de los ciclistas: los mayores de 14 pueden usar el arcén de la autovía; los ciclomotores, nunca.")),
    "shoulder": dict(sec=3, en="The hard shoulder", es="El arcén",
        recap=[("Right-hand shoulder if passable and wide enough for your vehicle.", "Arcén derecho si es transitable y suficiente para tu vehículo."),
               ("If not: only the part of the carriageway you need.", "Si no: la parte imprescindible de la calzada."),
               ("Side by side: bicycles only (since October 2026).", "En paralelo: solo bicicletas (desde octubre de 2026)."),
               ("Overtaking on the shoulder: alongside ≤ 15 s or 200 m.", "Adelantar por el arcén: en paralelo ≤ 15 s o 200 m.")],
        trap=("Saying two-wheeled mopeds may ride two abreast on a wide shoulder — that rule is gone.", "Decir que los ciclomotores de dos ruedas pueden ir en columna de a dos por un arcén ancho: esa norma ya no existe.")),
    "carriage": dict(sec=4, en="On the carriageway", es="Por la calzada",
        recap=[("Keep right, as close to the edge as is sensible.", "Por la derecha, lo más cerca del borde que sea prudente."),
               ("Two-way street with two lanes each way: the right-hand lane.", "Calle de doble sentido con dos carriles por sentido: el derecho."),
               ("Island between two directions: on your left. One-way: either side.", "Isleta entre dos sentidos: a la izquierda. Sentido único: por cualquier lado."),
               ("Roundabout: centre on your left.", "Glorieta: centro a la izquierda.")],
        trap=("Using the “lane best for your destination” rule, written for automobiles.", "Aplicar «el carril que mejor convenga a su destino», pensado para automóviles.")),
    "lanes": dict(sec=5, en="Lanes and areas not for you", es="Carriles y zonas que no son para ti",
        recap=[("VAO: prohibited to mopeds; motorcycles may.", "VAO: prohibido a ciclomotores; las motos sí pueden."),
               ("Bus lane and cycle routes: not for mopeds.", "Carril bus y vías ciclistas: no para ciclomotores."),
               ("Pavements: no vehicle rides on them; parking only if the council allows it.", "Aceras: ningún vehículo circula por ellas; estacionar solo si lo permite el ayuntamiento."),
               ("Contraflow lane for traffic flow: motorcycles and cars only.", "Carril en sentido contrario por fluidez: solo motos y turismos.")],
        trap=("Swapping “motorcycle” and “moped” in VAO questions.", "Confundir «motocicleta» y «ciclomotor» en las preguntas del VAO.")),
    "tunnel": dict(sec=6, en="Tunnels", es="Túneles",
        recap=[("Distance when not overtaking: 100 m or 4 s.", "Distancia sin adelantar: 100 m o 4 s."),
               ("No stopping, parking, turning round or reversing.", "Prohibido parar, estacionar, cambiar de sentido y marcha atrás."),
               ("Two-way, one lane for you: no overtaking.", "Doble sentido con un carril para ti: no adelantar."),
               ("Held up over 2 minutes: engine off, position lights on.", "Detenido más de 2 minutos: motor apagado, luces de posición.")],
        trap=("Using a 2-second gap inside a tunnel.", "Dejar 2 segundos de separación dentro de un túnel.")),
    "crossing": dict(sec=6, en="Level crossings", es="Pasos a nivel",
        recap=[("Approach with extreme care, below the speed limit.", "Aproximarse con prudencia, por debajo de la velocidad máxima."),
               ("Barriers down or moving, or red light: don’t enter.", "Barreras bajadas o en movimiento, o semáforo rojo: no entrar."),
               ("No barriers: make sure no train comes; stopping only if STOP.", "Sin barreras: asegurarse de que no viene un tren; detenerse solo si hay STOP."),
               ("Stalled on it: push the moped clear, or warn the train driver.", "Parado en el paso: sacar el ciclomotor empujando o avisar al maquinista.")],
        trap=("Entering while the barriers are going up.", "Entrar mientras las barreras están subiendo.")),
}

# ---------------------------------------------------------------- safe
Q("sf1", "safe", "You signal that you are going to move left. Does that give you the right to do it?", "Señalizas que vas a desplazarte a la izquierda. ¿Te da eso derecho a hacerlo?",
  [("No. You may only do it if it is safe.", "No. Solo puedes hacerlo si es seguro."), ("Yes, once you have signalled.", "Sí, una vez señalizado."), ("Yes, if you signal for at least 3 seconds.", "Sí, si señalizas durante al menos 3 segundos.")],
  "Warning others is a duty; it never gives you priority.", "Advertir es una obligación; nunca da prioridad.")
Q("sf2", "safe", "May you hold your mobile phone in your hand while riding, just to look at the map?", "¿Puedes sujetar el móvil con la mano mientras conduces, solo para mirar el mapa?",
  [("No, even just holding it is prohibited.", "No, está prohibido incluso solo sujetarlo."), ("Yes, if you do not talk.", "Sí, si no hablas."), ("Yes, at less than 30 km/h.", "Sí, a menos de 30 km/h.")],
  "A phone may be used only without your hands and without headphones.", "El móvil solo puede usarse sin emplear las manos y sin auriculares.")
Q("sf3", "safe", "Your helmet has an approved wireless system built into it. What may you use it for while riding?", "Tu casco lleva integrado un sistema inalámbrico homologado. ¿Para qué puedes usarlo conduciendo?",
  [("Only to talk (intercom) or to navigate.", "Solo para intercomunicación o navegación."), ("For anything, music included.", "Para cualquier cosa, música incluida."), ("For nothing; it is prohibited.", "Para nada; está prohibido.")],
  "The exception covers helmet-integrated devices of motorcycle and moped riders, for intercom or navigation only.", "La excepción cubre los dispositivos integrados en el casco de motoristas y ciclomotoristas, solo para intercomunicación o navegación.")
Q("sf4", "safe", "May you ride with earphones connected to a music player under your helmet?", "¿Puedes conducir con auriculares conectados a un reproductor de música bajo el casco?",
  [("No.", "No."), ("Yes, at low volume.", "Sí, a bajo volumen."), ("Yes, in one ear only.", "Sí, en un solo oído.")],
  "Headphones connected to a sound device are prohibited while riding.", "Está prohibido conducir con auriculares conectados a aparatos de sonido.")
Q("sf5", "safe", "Your moped has a GPS on the handlebar. While riding…", "Tu ciclomotor lleva un GPS en el manillar. Mientras circulas…",
  [("you may look at it, but not handle it.", "puedes consultarlo, pero no manipularlo."), ("you may program a new route.", "puedes programar una ruta nueva."), ("you may not even have it switched on.", "no puedes ni tenerlo encendido.")],
  "The GPS is allowed, but handling it while moving is not.", "El GPS está permitido, pero no manipularlo en marcha.")
Q("sf6", "safe", "Which of these may you carry on your moped?", "¿Cuál de estos puedes llevar en tu ciclomotor?",
  [("An app that only says where speed cameras are.", "Una aplicación que solo informa de dónde hay radares."), ("A radar detector.", "Un detector de radar."), ("A radar jammer.", "Un inhibidor de radar.")],
  "Detectors and jammers are prohibited; devices that only warn of camera locations are allowed.", "Detectores e inhibidores están prohibidos; los avisadores que solo informan de la posición de los radares, permitidos.")
Q("sf7", "safe", "Riding a moped with an open exhaust (escape libre), without a silencer, is…", "Circular con un ciclomotor con escape libre, sin silenciador, está…",
  [("prohibited.", "prohibido."), ("allowed outside built-up areas.", "permitido fuera de poblado."), ("allowed by day.", "permitido de día.")],
  "Noise and fumes above the limits are prohibited, above all an open exhaust.", "Se prohíben los ruidos y gases por encima de los límites, en especial el escape libre.")
Q("sf8", "safe", "When you refuel your moped…", "Al repostar el ciclomotor…",
  [("the engine and the lights must be off, and the phone too.", "el motor y las luces deben estar apagados, y el móvil también."), ("you may leave the engine running if you are quick.", "puedes dejar el motor en marcha si eres rápido."), ("only the engine must be off.", "solo hay que apagar el motor.")],
  "Engine stopped, lights off, radio and phone off.", "Motor parado, luces apagadas, radio y móvil apagados.")
Q("sf9", "safe", "In a town jam, may you weave between the lanes of stopped cars to get ahead?", "En un atasco urbano, ¿puedes zigzaguear entre los carriles de coches parados para avanzar?",
  [("No, zigzagging between vehicles is prohibited.", "No, está prohibido circular en zigzag entre vehículos."), ("Yes, mopeds may.", "Sí, los ciclomotores pueden."), ("Yes, at walking pace.", "Sí, al paso.")],
  "Weaving and sudden manoeuvres are prohibited, especially in dense traffic.", "El zigzag y las maniobras súbitas están prohibidos, sobre todo con tráfico denso.")
Q("sf10", "safe", "The box on your moped opens and part of the load falls onto the road. What must you do?", "Se abre el baúl de tu ciclomotor y parte de la carga cae a la vía. ¿Qué debes hacer?",
  [("Signal it and remove it as soon as possible.", "Señalizarla y retirarla cuanto antes."), ("Carry on; the road service will remove it.", "Seguir; ya la retirará el servicio de carreteras."), ("Only call the police.", "Solo avisar a la policía.")],
  "Whoever creates an obstacle must signal it and get it removed as soon as possible.", "Quien crea un obstáculo debe señalizarlo y retirarlo lo antes posible.")

# ---------------------------------------------------------------- roads
Q("rd1", "roads", "May you ride a moped on an autovía?", "¿Puedes circular con un ciclomotor por una autovía?",
  [("No, never.", "No, nunca."), ("Yes, on the shoulder.", "Sí, por el arcén."), ("Yes, if you keep to the right-hand lane.", "Sí, si vas por el carril derecho.")],
  "Mopeds are banned from autopistas and autovías — shoulder included.", "Los ciclomotores tienen prohibidas las autopistas y autovías, arcén incluido.")
Q("rd2", "roads", "Which of these vehicles may use an autopista?", "¿Cuál de estos vehículos puede circular por una autopista?",
  [("A car.", "Un turismo."), ("A light quadricycle.", "Un cuatriciclo ligero."), ("A moped.", "Un ciclomotor.")],
  "A light quadricycle is a four-wheeled moped, so it is banned like any moped.", "El cuatriciclo ligero es un ciclomotor de cuatro ruedas, así que está prohibido como cualquier ciclomotor.")
Q("rd3", "roads", "Who may ride on the shoulder of an autovía, unless signs forbid it?", "¿Quién puede circular por el arcén de una autovía, salvo prohibición señalizada?",
  [("Cyclists over 14.", "Los ciclistas mayores de 14 años."), ("Mopeds.", "Los ciclomotores."), ("Both cyclists over 14 and mopeds.", "Los ciclistas mayores de 14 años y los ciclomotores.")],
  "The exception is only for cyclists. Mopeds may never use an autovía.", "La excepción es solo para ciclistas. Los ciclomotores nunca pueden usar la autovía.")
Q("rd4", "roads", "May you ride your moped on a road signed as a ‘vía para automóviles’?", "¿Puedes circular con tu ciclomotor por una vía señalizada como «vía para automóviles»?",
  [("No, it is reserved for automóviles and a moped is not one.", "No, está reservada a automóviles y el ciclomotor no lo es."), ("Yes, on its shoulder.", "Sí, por su arcén."), ("Yes, because it has a single carriageway.", "Sí, porque tiene una sola calzada.")],
  "A moped is not even a motor vehicle in law, so it cannot be an automóvil.", "Para la ley el ciclomotor ni siquiera es vehículo de motor, así que no puede ser automóvil.")
Q("rd5", "roads", "On an ordinary road (carretera convencional), may you ride a moped?", "¿Puedes circular con un ciclomotor por una carretera convencional?",
  [("Yes, on the right-hand shoulder if it is passable and wide enough.", "Sí, por el arcén derecho si es transitable y suficiente."), ("No, only in towns.", "No, solo en poblado."), ("Yes, always in the middle of the lane.", "Sí, siempre por el centro del carril.")],
  "Ordinary roads have no restrictions on who may use them; your place there is the shoulder.", "La carretera convencional no tiene limitaciones de uso; tu sitio en ella es el arcén.")
Q("rd6", "roads", "A ‘travesía’ is…", "Una travesía es…",
  [("the stretch of a carretera that runs through a town.", "el tramo de carretera que discurre por poblado."), ("a street with only one lane.", "una calle con un solo carril."), ("a road that crosses a railway.", "una vía que cruza un ferrocarril.")],
  "If the town has a bypass you can take, the stretch stops being a travesía.", "Si existe una variante a la que se tiene acceso, el tramo deja de ser travesía.")
Q("rd7", "roads", "You ride a moped. May you enter the street with this sign?", "Conduces un ciclomotor. ¿Puedes entrar en la calle con esta señal?",
  [("No. The sign forbids mopeds.", "No. La señal prohíbe la entrada a ciclomotores."), ("Yes, pushing it with the engine running.", "Sí, empujándolo con el motor en marcha."), ("Yes, if you are a local resident.", "Sí, si eres residente.")],
  "R-105 forbids mopeds — and vehicles for people with reduced mobility too.", "La R-105 prohíbe los ciclomotores, y también los vehículos para personas de movilidad reducida.", fig=D.q_r105)
Q("rd8", "roads", "Next to the road there is a track with this sign. On your moped…", "Junto a la carretera hay una vía con esta señal. Con tu ciclomotor…",
  [("you must use that track.", "debes circular por esa vía."), ("you may choose the track or the shoulder.", "puedes elegir esa vía o el arcén."), ("you may not use it.", "no puedes usarla.")],
  "R-407b: a track reserved for mopeds, compulsory for them and closed to the rest.", "R-407b: vía reservada para ciclomotores, obligatoria para ellos y prohibida al resto.", fig=D.q_r407b)
Q("rd9", "roads", "Which of these vehicles may NOT use an autovía?", "¿Cuál de estos vehículos NO puede circular por una autovía?",
  [("A vehicle for people with reduced mobility.", "Un vehículo para personas de movilidad reducida."), ("A 125 cm³ motorcycle.", "Una motocicleta de 125 cm³."), ("A van.", "Una furgoneta.")],
  "Autopistas and autovías are closed to mopeds, cycles, vehicles for reduced mobility, animal-drawn vehicles and VMP.", "Las autopistas y autovías están prohibidas a ciclomotores, ciclos, vehículos de movilidad reducida, tracción animal y VMP.")
Q("rd10", "roads", "The hard shoulder (arcén) is…", "El arcén es…",
  [("the paved strip next to the carriageway, not meant for automobiles except in exceptional cases.", "la franja afirmada contigua a la calzada, no destinada a automóviles salvo en casos excepcionales."), ("the strip between two carriageways.", "la franja entre dos calzadas."), ("a lane reserved for mopeds.", "un carril reservado a ciclomotores.")],
  "The strip between two carriageways is the median.", "La franja entre dos calzadas es la mediana.")
Q("rd11", "roads", "A ‘carril’ (lane) is wide enough for…", "Un carril permite el paso de…",
  [("one line of cars (not motorcycles).", "una fila de automóviles que no sean motocicletas."), ("two mopeds side by side.", "dos ciclomotores en paralelo."), ("one line of motorcycles.", "una fila de motocicletas.")],
  "That is the legal definition of a lane, marked or not.", "Es la definición legal de carril, delimitado o no.")
Q("rd12", "roads", "What distinguishes an autopista from an autovía?", "¿Qué distingue una autopista de una autovía?",
  [("The autopista has no access from neighbouring properties; the autovía has limited access.", "La autopista no tiene accesos desde las propiedades colindantes; la autovía los tiene limitados."), ("Only the autopista has separate carriageways.", "Solo la autopista tiene calzadas separadas."), ("Mopeds may use the autovía.", "Los ciclomotores pueden usar la autovía.")],
  "Both have separate carriageways and no level crossings, and both are closed to mopeds.", "Ambas tienen calzadas separadas y sin cruces a nivel, y ambas están prohibidas a los ciclomotores.")

# ---------------------------------------------------------------- shoulder
Q("sh1", "shoulder", "Out of town, on a road with a clean, wide shoulder, where must a moped ride?", "Fuera de poblado, en una carretera con un arcén limpio y ancho, ¿por dónde debe circular un ciclomotor?",
  [("On the right-hand shoulder.", "Por el arcén derecho."), ("In the right-hand lane, near the centre.", "Por el carril derecho, cerca del centro."), ("Wherever the rider prefers.", "Por donde prefiera el conductor.")],
  "Mopeds ride on the right-hand shoulder if it is passable and wide enough.", "Los ciclomotores circulan por el arcén derecho si es transitable y suficiente.")
Q("sh2", "shoulder", "The shoulder of this road is clean and wide. Which position is correct for your moped?", "El arcén de esta carretera está limpio y es ancho. ¿Qué posición es correcta para tu ciclomotor?",
  [("Position 1.", "La posición 1."), ("Position 2.", "La posición 2."), ("Both.", "Las dos.")],
  "With a passable, wide-enough shoulder, the moped rides on it.", "Con un arcén transitable y suficiente, el ciclomotor circula por él.", fig=D.q_shoulder_pos)
Q("sh3", "shoulder", "The shoulder ahead is covered in loose gravel and blocked by cones. What do you do?", "El arcén de delante está cubierto de gravilla suelta y cortado con conos. ¿Qué haces?",
  [("Use only the part of the carriageway you need, close to its edge.", "Uso la parte imprescindible de la calzada, junto a su borde."), ("Ride over the gravel slowly.", "Paso despacio por encima de la gravilla."), ("Move to the centre of the lane until the end of the road.", "Me coloco en el centro del carril hasta el final de la carretera.")],
  "When the shoulder is not passable, mopeds use the essential part of the carriageway.", "Si el arcén no es transitable, los ciclomotores usan la parte imprescindible de la calzada.", fig=D.q_shoulder_gravel)
Q("sh4", "shoulder", "You and a friend ride two-wheeled mopeds on this wide shoulder. May you ride like this?", "Tú y un amigo circuláis en ciclomotores de dos ruedas por este arcén ancho. ¿Podéis ir así?",
  [("No. Only bicycles may ride two abreast.", "No. Solo las bicicletas pueden ir en columna de a dos."), ("Yes, because the shoulder is wide enough.", "Sí, porque el arcén es suficiente."), ("Yes, by day.", "Sí, de día.")],
  "Since 1 October 2026 the Reglamento lets only bicycles ride two abreast. Mopeds: one behind the other.", "Desde el 1 de octubre de 2026 el Reglamento solo permite ir en columna de a dos a las bicicletas. Ciclomotores: uno detrás de otro.", fig=D.q_two_abreast)
Q("sh5", "shoulder", "Of the vehicles that must ride on the shoulder, which may ride two abreast?", "De los vehículos obligados a circular por el arcén, ¿cuáles pueden ir en columna de a dos?",
  [("Only bicycles.", "Solo las bicicletas."), ("Bicycles and two-wheeled mopeds.", "Las bicicletas y los ciclomotores de dos ruedas."), ("None.", "Ninguno.")],
  "RD 518/2026 removed the old exception for two-wheeled mopeds.", "El RD 518/2026 suprimió la antigua excepción de los ciclomotores de dos ruedas.")
Q("sh6", "shoulder", "You overtake another moped on the shoulder. For how long may you ride alongside it?", "Adelantas a otro ciclomotor por el arcén. ¿Durante cuánto tiempo puedes ir en paralelo?",
  [("No more than 15 seconds or 200 metres.", "No más de 15 segundos o 200 metros."), ("No more than 30 seconds or 500 metres.", "No más de 30 segundos o 500 metros."), ("As long as you need.", "El tiempo que necesites.")],
  "Vehicles obliged to use the shoulder may overtake each other only if they are alongside for no more than 15 s or 200 m.", "Los obligados a usar el arcén solo pueden adelantarse si la marcha en paralelo no supera 15 s o 200 m.", fig=D.q_overtake_shoulder)
Q("sh7", "shoulder", "Riding alongside another moped on the shoulder for more than 15 seconds while overtaking it is…", "Ir en paralelo con otro ciclomotor por el arcén más de 15 segundos al adelantarlo es…",
  [("a serious offence.", "una infracción grave."), ("a minor offence.", "una infracción leve."), ("allowed if the shoulder is wide.", "permitido si el arcén es ancho.")],
  "The Reglamento grades it as serious (art. 36.7).", "El Reglamento la califica de grave (art. 36.7).")
Q("sh8", "shoulder", "You drive a light quadricycle and the shoulder is narrower than your vehicle. Where do you drive?", "Conduces un cuatriciclo ligero y el arcén es más estrecho que tu vehículo. ¿Por dónde circulas?",
  [("On the part of the carriageway you need.", "Por la parte imprescindible de la calzada."), ("Half on the shoulder, half in the lane.", "Medio por el arcén, medio por el carril."), ("On the shoulder anyway.", "Por el arcén de todas formas.")],
  "The shoulder must be wide enough for each vehicle; if it is not, use the essential part of the carriageway.", "El arcén debe ser suficiente para cada vehículo; si no lo es, se usa la parte imprescindible de la calzada.", fig=D.q_quad_narrow)
Q("sh9", "shoulder", "On a signed stretch in a jam, motorcycles may use the shoulder you are riding on. What must they do?", "En un tramo señalizado y con atasco, las motocicletas pueden usar el arcén por el que circulas. ¿Qué deben hacer?",
  [("Not put you at risk, and leave the shoulder if necessary.", "No ponerte en riesgo y abandonar el arcén si es preciso."), ("Overtake you at up to 50 km/h.", "Adelantarte a 50 km/h como máximo."), ("Nothing special: you must leave the shoulder.", "Nada especial: eres tú quien debe dejar el arcén.")],
  "The new rule protects those obliged to ride on the shoulder: motorcycles at ≤ 30 km/h, single file, giving way to you.", "La nueva norma protege a los obligados a circular por el arcén: motos a ≤ 30 km/h, en columna de a uno, respetándote.")
Q("sh10", "shoulder", "Which of these vehicles must ride on the right-hand shoulder when it is passable and wide enough?", "¿Cuál de estos vehículos debe circular por el arcén derecho si es transitable y suficiente?",
  [("A moped.", "Un ciclomotor."), ("A motorcycle.", "Una motocicleta."), ("A car.", "Un turismo.")],
  "Automobiles, motorcycles included, ride on the carriageway, not on the shoulder.", "Los automóviles, motocicletas incluidas, circulan por la calzada y no por el arcén.")
Q("sh11", "shoulder", "Riding on the shoulder of an ordinary road, you may meet pedestrians walking on it. Where do they come from?", "Circulando por el arcén de una carretera convencional puedes encontrar peatones. ¿Cómo vienen?",
  [("Towards you: pedestrians walk on the left of their direction.", "De frente: los peatones circulan por la izquierda de su sentido."), ("From behind you, in your direction.", "Por detrás, en tu mismo sentido."), ("They may never walk on the shoulder.", "No pueden caminar nunca por el arcén.")],
  "Without a pavement, pedestrians use the left-hand shoulder of their direction — the one you ride on.", "Sin acera, los peatones usan el arcén izquierdo de su sentido: el mismo por el que tú circulas.")
Q("sh12", "shoulder", "Your moped has broken down and you push it along an ordinary road. On which side must you walk?", "Tu ciclomotor se ha averiado y lo empujas por una carretera convencional. ¿Por qué lado debes ir?",
  [("On the right, in the direction of traffic.", "Por la derecha, en el sentido de la circulación."), ("On the left, facing traffic.", "Por la izquierda, de frente a la circulación."), ("Either.", "Por cualquiera.")],
  "People pushing a cycle or a two-wheeled moped are pedestrians, but must keep to the right.", "Quienes empujan un ciclo o un ciclomotor de dos ruedas son peatones, pero deben circular por la derecha.")

# ---------------------------------------------------------------- carriage
Q("cw1", "carriage", "When you ride on the carriageway, where should you keep?", "Cuando circulas por la calzada, ¿dónde debes situarte?",
  [("To the right, as close to the edge as is sensible.", "A la derecha, lo más cerca del borde que sea prudente."), ("In the centre of the lane, to be seen.", "En el centro del carril, para que te vean."), ("Next to the centre line.", "Junto a la línea central.")],
  "Keep right and leave enough room to pass oncoming traffic safely.", "Por la derecha y con separación suficiente para cruzarse con seguridad.")
Q("cw2", "carriage", "You ride a moped in town on this street, with two lanes in each direction. Which lane do you use?", "Circulas en ciclomotor por esta calle, con dos carriles por sentido. ¿Qué carril usas?",
  [("Lane 1, the right-hand one.", "El carril 1, el derecho."), ("Lane 2, the left-hand one.", "El carril 2, el izquierdo."), ("Either, as it suits your destination.", "Cualquiera, según te convenga.")],
  "The DGT’s rule for mopeds: on two-way streets with two or more lanes each way, the right-hand lane.", "Criterio de la DGT para ciclomotores: en calles de doble sentido con dos o más carriles por sentido, el carril derecho.", fig=D.q_town_lanes)
Q("cw3", "carriage", "There is a traffic island between the two directions. On which side do you pass it?", "Hay una isleta entre los dos sentidos. ¿Por qué lado la pasas?",
  [("Path 1, keeping it on your left.", "Por la trayectoria 1, dejándola a la izquierda."), ("Path 2, keeping it on your right.", "Por la trayectoria 2, dejándola a la derecha."), ("Either side.", "Por cualquiera de los dos lados.")],
  "An island separating two directions is passed on its right; either side only on one-way roads.", "Una isleta que separa dos sentidos se deja a la izquierda; por cualquier lado solo en sentido único.", fig=D.q_island)
Q("cw4", "carriage", "You enter this roundabout. Which way do you go round?", "Entras en esta glorieta. ¿En qué sentido circulas?",
  [("Path 1, leaving the centre on your left.", "Por la trayectoria 1, dejando el centro a la izquierda."), ("Path 2, leaving the centre on your right.", "Por la trayectoria 2, dejando el centro a la derecha."), ("Either, by the shortest way.", "Por cualquiera, por el camino más corto.")],
  "In roundabouts, traffic goes round leaving the centre on the left.", "En las glorietas se circula dejando el centro a la izquierda.", fig=D.q_roundabout)
Q("cw5", "carriage", "On a one-way road there is a traffic island. On which side may you pass it?", "En una vía de sentido único hay una isleta. ¿Por qué lado puedes pasarla?",
  [("Either side.", "Por cualquier lado."), ("Only on its right.", "Solo por su derecha."), ("Only on its left.", "Solo por su izquierda.")],
  "With no oncoming traffic, both sides are allowed unless signs say otherwise.", "Sin tráfico en sentido contrario, se puede pasar por ambos lados salvo señalización.")
Q("cw6", "carriage", "On a road with two separate carriageways, which one do you use?", "En una vía con dos calzadas separadas, ¿cuál utilizas?",
  [("The one on the right for your direction.", "La de la derecha según tu sentido."), ("Either one.", "Cualquiera de las dos."), ("The one on the left.", "La de la izquierda.")],
  "Each carriageway carries one direction; yours is on the right.", "Cada calzada lleva un sentido; el tuyo es el de la derecha.")
Q("cw7", "carriage", "Approaching a bend with poor visibility on a two-way road, you must…", "Al llegar a una curva de visibilidad reducida en una vía de doble sentido, debes…",
  [("leave the opposite half of the road completely free.", "dejar completamente libre la mitad contraria."), ("move to the centre to see better.", "desplazarte al centro para ver mejor."), ("sound the horn and keep your position.", "tocar el claxon y mantener la posición.")],
  "On bends and brows with poor visibility, the opposite half is left completely free.", "En curvas y cambios de rasante de visibilidad reducida se deja libre por completo la mitad contraria.")
Q("cw8", "carriage", "In town, on a street with one lane in each direction and no shoulder, where do you ride?", "En poblado, por una calle con un carril por sentido y sin arcén, ¿por dónde circulas?",
  [("On the carriageway, keeping to the right.", "Por la calzada, por la derecha."), ("On the pavement, carefully.", "Por la acera, con cuidado."), ("In the centre of the street.", "Por el centro de la calle.")],
  "With no shoulder, the moped uses the carriageway like any vehicle, on the right.", "Sin arcén, el ciclomotor usa la calzada como cualquier vehículo, por la derecha.")

# ---------------------------------------------------------------- lanes
Q("ln1", "lanes", "May a moped use a VAO (high-occupancy) lane?", "¿Puede un ciclomotor circular por un carril VAO?",
  [("No, VAO lanes are prohibited to mopeds.", "No, el carril VAO está prohibido a los ciclomotores."), ("Yes, with a passenger.", "Sí, con un pasajero."), ("Yes, like motorcycles.", "Sí, igual que las motocicletas.")],
  "The Reglamento names mopeds among those banned from VAO lanes.", "El Reglamento cita expresamente a los ciclomotores entre los prohibidos en el carril VAO.")
Q("ln2", "lanes", "Which of these may use a VAO lane even with only the rider aboard?", "¿Cuál de estos puede usar un carril VAO aunque solo vaya el conductor?",
  [("A motorcycle.", "Una motocicleta."), ("A moped.", "Un ciclomotor."), ("A car towing a trailer.", "Un turismo con remolque.")],
  "Motorcycles may use VAO lanes without a passenger; mopeds and cars with trailers may not use them at all.", "Las motocicletas pueden usarlo sin pasajero; los ciclomotores y los turismos con remolque, nunca.")
Q("ln3", "lanes", "May you ride your moped in this lane?", "¿Puedes circular con tu ciclomotor por este carril?",
  [("No, it is reserved for buses.", "No, está reservado a los autobuses."), ("Yes, two-wheelers may.", "Sí, los vehículos de dos ruedas pueden."), ("Yes, if no bus is coming.", "Sí, si no viene ningún autobús.")],
  "A bus lane is for buses and only the vehicles its signs allow.", "El carril bus es para autobuses y solo para los vehículos que indique su señalización.", fig=D.q_bus_lane)
Q("ln4", "lanes", "May you ride your moped along this lane?", "¿Puedes circular con tu ciclomotor por este carril?",
  [("No, it is a cycle lane.", "No, es un carril bici."), ("Yes, with the engine at idle.", "Sí, con el motor al ralentí."), ("Yes, if it is empty.", "Sí, si está vacío.")],
  "Cycle routes are for cycles; other vehicles only where the authority allows it and signs say so.", "Las vías ciclistas son para ciclos; otros vehículos solo si lo autoriza la autoridad y lo indica la señalización.", fig=D.q_bike_lane)
Q("ln5", "lanes", "May you ride your moped a few metres along the pavement to reach a parking spot?", "¿Puedes circular unos metros por la acera con tu ciclomotor para llegar a un aparcamiento?",
  [("No. No vehicle may ride on pavements.", "No. Ningún vehículo puede circular por las aceras."), ("Yes, at walking pace.", "Sí, al paso."), ("Yes, if there are no pedestrians.", "Sí, si no hay peatones.")],
  "Since October 2026 the Reglamento says it plainly: pavements are for pedestrians, and riding any vehicle on them is prohibited.", "Desde octubre de 2026 el Reglamento lo dice claramente: las aceras son para los peatones y está prohibida la circulación de cualquier vehículo por ellas.")
Q("ln6", "lanes", "May you park your moped on the pavement?", "¿Puedes estacionar tu ciclomotor en la acera?",
  [("Only where the local bylaw allows it and pedestrians are not hindered.", "Solo si la ordenanza municipal lo permite y no se entorpece a los peatones."), ("Yes, always.", "Sí, siempre."), ("Never, in any town.", "Nunca, en ningún municipio.")],
  "Councils may regulate parking of two-wheelers on pavements, always protecting pedestrians.", "Los ayuntamientos pueden regular el estacionamiento de vehículos de dos ruedas en las aceras, protegiendo siempre a los peatones.")
Q("ln7", "lanes", "A lane has been opened against the usual direction to ease traffic. Who may use it?", "Se ha habilitado un carril en sentido contrario al habitual para mejorar la fluidez. ¿Quién puede usarlo?",
  [("Only motorcycles and cars without a trailer.", "Solo motocicletas y turismos sin remolque."), ("Any vehicle, mopeds included.", "Cualquier vehículo, ciclomotores incluidos."), ("Only buses.", "Solo los autobuses.")],
  "Opened for traffic flow, it admits only motorcycles and cars; mopeds are left out.", "Habilitado por fluidez, solo admite motocicletas y turismos; los ciclomotores quedan fuera.")
Q("ln8", "lanes", "In a pedestrian zone where the council lets bicycles in, may you ride your moped?", "En una zona peatonal donde el ayuntamiento permite las bicicletas, ¿puedes circular con tu ciclomotor?",
  [("No. Councils may admit cyclists and VMP there, not mopeds.", "No. El ayuntamiento puede admitir ciclistas y VMP, no ciclomotores."), ("Yes, like bicycles.", "Sí, como las bicicletas."), ("Yes, at walking pace.", "Sí, al paso.")],
  "The Reglamento lets councils open pedestrian zones only to cyclists and VMP users, giving way to pedestrians.", "El Reglamento solo permite a los ayuntamientos abrir las zonas peatonales a ciclistas y usuarios de VMP, respetando a los peatones.")
Q("ln9", "lanes", "May a town restrict mopeds from entering its low-emission zone?", "¿Puede un municipio restringir la entrada de ciclomotores en su zona de bajas emisiones?",
  [("Yes, according to environmental criteria such as the vehicle’s label.", "Sí, según criterios ambientales como el distintivo del vehículo."), ("No, mopeds are always exempt.", "No, los ciclomotores siempre están exentos."), ("Only on Sundays.", "Solo los domingos.")],
  "Low-emission zones may restrict any vehicle, totally or partly, on environmental grounds.", "Las zonas de bajas emisiones pueden restringir total o parcialmente a cualquier vehículo por motivos ambientales.")

# ---------------------------------------------------------------- tunnel
Q("tn1", "tunnel", "You follow this car into a tunnel and you do not intend to overtake. What gap must you keep at least?", "Sigues a este turismo al entrar en un túnel y no vas a adelantar. ¿Qué separación debes mantener como mínimo?",
  [("100 metres or 4 seconds.", "100 metros o 4 segundos."), ("50 metres or 2 seconds.", "50 metros o 2 segundos."), ("Enough to stop; there is no minimum.", "La suficiente para frenar; no hay mínimo.")],
  "In tunnels and underpasses, when not overtaking: at least 100 m or 4 s.", "En túneles y pasos inferiores, sin adelantar: al menos 100 m o 4 s.", fig=D.q_tunnel)
Q("tn2", "tunnel", "Which of these is prohibited inside a tunnel?", "¿Cuál de estas acciones está prohibida dentro de un túnel?",
  [("Turning round.", "Cambiar el sentido de la marcha."), ("Riding with the lights on.", "Circular con el alumbrado encendido."), ("Keeping a 4-second gap.", "Mantener 4 segundos de separación.")],
  "Stopping, parking, turning round and reversing are prohibited in tunnels.", "En los túneles está prohibido parar, estacionar, cambiar de sentido y marchar hacia atrás.")
Q("tn3", "tunnel", "In a two-way tunnel with one lane for each direction, may you overtake?", "En un túnel de doble sentido con un carril para cada sentido, ¿puedes adelantar?",
  [("No.", "No."), ("Yes, if the vehicle in front is slow.", "Sí, si el de delante va lento."), ("Yes, if you are on a two-wheeler.", "Sí, si vas en un vehículo de dos ruedas.")],
  "Overtaking in tunnels is allowed only with more than one lane for your direction.", "En los túneles solo se puede adelantar si hay más de un carril para tu sentido.")
Q("tn4", "tunnel", "A jam holds you up inside a tunnel for more than two minutes. What do you do?", "Un atasco te detiene dentro de un túnel más de dos minutos. ¿Qué haces?",
  [("Switch the engine off, keeping the position lights on.", "Paro el motor y mantengo encendidas las luces de posición."), ("Keep the engine running to leave quickly.", "Mantengo el motor en marcha para salir rápido."), ("Turn round and go back.", "Cambio de sentido y vuelvo.")],
  "Held up for more than two minutes in a tunnel or enclosed place: engine off.", "Detenido más de dos minutos en un túnel o lugar cerrado: motor apagado.")
Q("tn5", "tunnel", "The traffic light at the entrance of a tunnel is red. What do you do?", "El semáforo a la entrada de un túnel está en rojo. ¿Qué haces?",
  [("Stop and do not enter.", "Me detengo y no entro."), ("Enter carefully if the tunnel looks empty.", "Entro con precaución si el túnel parece vacío."), ("Enter with the hazard lights on.", "Entro con la luz de emergencia encendida.")],
  "In tunnels you must obey the lights, the panels and the instructions given over loudspeakers.", "En los túneles hay que obedecer los semáforos, los paneles y las instrucciones por megafonía.")
Q("tn6", "tunnel", "Which tunnels are signed?", "¿Qué túneles están señalizados?",
  [("Tunnels of any length; underpasses only if over 200 m.", "Los túneles de cualquier longitud; los pasos inferiores, si superan 200 m."), ("Only tunnels over 500 m.", "Solo los túneles de más de 500 m."), ("Only tunnels with lighting.", "Solo los túneles iluminados.")],
  "Tunnels are signed at any length; underpasses from 200 m.", "Los túneles se señalizan sea cual sea su longitud; los pasos inferiores, desde 200 m.")

# ---------------------------------------------------------------- crossing
Q("lc1", "crossing", "You reach this level crossing. The half-barrier is coming down and the red light is flashing. What do you do?", "Llegas a este paso a nivel. La semibarrera está bajando y parpadea la luz roja. ¿Qué haces?",
  [("Stop and do not enter.", "Me detengo y no entro."), ("Cross quickly before it is down.", "Cruzo rápido antes de que baje."), ("Go round the half-barrier on the left.", "Rodeo la semibarrera por la izquierda.")],
  "Barriers down or moving, or lights showing stop: do not enter.", "Barreras bajadas o en movimiento, o semáforo que indica detención: no se entra.", fig=D.q_barriers)
Q("lc2", "crossing", "This level crossing has no barriers and no lights. What must you do?", "Este paso a nivel no tiene barreras ni semáforos. ¿Qué debes hacer?",
  [("Make sure no train is coming before crossing.", "Asegurarme de que no viene ningún tren antes de cruzar."), ("Always stop completely before crossing.", "Detenerme siempre por completo antes de cruzar."), ("Cross with priority: there are no barriers.", "Cruzar con preferencia: no hay barreras.")],
  "You need not stop unless a STOP sign tells you to, but you must not enter without checking.", "No es obligatorio detenerse salvo señal de STOP, pero no se puede entrar sin comprobarlo.", fig=D.q_no_barriers)
Q("lc3", "crossing", "When approaching a level crossing you must…", "Al aproximarte a un paso a nivel debes…",
  [("take extreme care and slow down below the speed limit.", "extremar la prudencia y reducir la velocidad por debajo de la máxima."), ("keep your speed to cross quickly.", "mantener la velocidad para cruzar rápido."), ("sound the horn.", "tocar el claxon.")],
  "Extreme care and lower speed are compulsory near level crossings.", "Cerca de los pasos a nivel es obligatorio extremar la prudencia y reducir la velocidad.")
Q("lc4", "crossing", "Traffic on the other side of a level crossing is stopped. May you start crossing?", "El tráfico al otro lado de un paso a nivel está detenido. ¿Puedes empezar a cruzar?",
  [("No, not if you might get stuck on the crossing.", "No, si puedes quedar inmovilizado dentro del paso."), ("Yes, a moped fits anywhere.", "Sí, un ciclomotor cabe en cualquier sitio."), ("Yes, if the barriers are up.", "Sí, si las barreras están subidas.")],
  "Cross without delay, and only when you are sure you will not be stuck inside.", "Se cruza sin demora y solo cuando no haya riesgo de quedar inmovilizado dentro.")
Q("lc5", "crossing", "Your moped stalls in the middle of a level crossing. What do you do first?", "Tu ciclomotor se cala en medio de un paso a nivel. ¿Qué haces primero?",
  [("Get off and push it clear of the crossing at once.", "Bajo y lo saco del paso empujando de inmediato."), ("Try to start it until it works.", "Intento arrancarlo hasta que funcione."), ("Leave it there and call for help.", "Lo dejo ahí y pido ayuda.")],
  "Clear the crossing at once; if you cannot, warn the train driver and other road users in time.", "Hay que dejar el paso libre cuanto antes; si no se puede, avisar a tiempo al maquinista y a los demás.")
Q("lc6", "crossing", "Since October 2026, may you overtake on a level crossing?", "Desde octubre de 2026, ¿puedes adelantar en un paso a nivel?",
  [("No, with no exceptions.", "No, sin excepciones."), ("Yes, if you overtake a two-wheeler.", "Sí, si adelantas a un vehículo de dos ruedas."), ("Yes, if there are barriers.", "Sí, si hay barreras.")],
  "RD 518/2026 removed the old exception for overtaking two-wheelers on level crossings.", "El RD 518/2026 suprimió la antigua excepción que permitía adelantar a vehículos de dos ruedas en los pasos a nivel.")
Q("lc7", "crossing", "At a junction without priority signs, a tram comes from your left. Who goes first?", "En una intersección sin señales de prioridad, un tranvía viene por tu izquierda. ¿Quién pasa primero?",
  [("The tram.", "El tranvía."), ("You, because it comes from the left.", "Tú, porque viene por la izquierda."), ("Whoever arrives first.", "Quien llegue primero.")],
  "Trams have priority from the right and from the left, except over priority vehicles on urgent service.", "Los tranvías tienen prioridad por la derecha y por la izquierda, salvo frente a prioritarios en servicio de urgencia.")
Q("lc8", "crossing", "A train has passed and the barriers are going up, but have not finished. What do you do?", "Ha pasado el tren y las barreras están subiendo, pero aún no han terminado. ¿Qué haces?",
  [("Wait until they are fully up.", "Espero a que suban del todo."), ("Go under them: the train has passed.", "Paso por debajo: el tren ya ha pasado."), ("Cross if no other vehicle is waiting.", "Cruzo si no hay otros vehículos esperando.")],
  "Barriers in movement, up or down, mean you may not enter yet.", "Las barreras en movimiento, al subir o al bajar, significan que aún no se puede entrar.")
