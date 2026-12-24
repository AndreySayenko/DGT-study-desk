# -*- coding: utf-8 -*-
"""Question bank for Category AM, Topic 10 (accidents and risk factors). In every question the FIRST option is the
correct one (the page shuffles options when it shows them). Ids must be unique and must not start with "ai".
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
    "accid": dict(sec=1, en="Moped accidents", es="La accidentalidad de los ciclomotores",
        recap=[("Moped riders and passengers are vulnerable users: more risk of injury, and more serious injuries.", "Conductores y pasajeros de ciclomotor son usuarios vulnerables: más riesgo de lesiones, y más graves."),
               ("Human factor 70–90 %; road 10–35 %; vehicle 4–13 %.", "Factor humano 70–90 %; vía 10–35 %; vehículo 4–13 %."),
               ("More accidents in towns, more deaths on interurban roads.", "Más accidentes en ciudad, más fallecidos en carretera."),
               ("No bodywork: the fastened helmet is what saves lives.", "Sin carrocería: lo que salva vidas es el casco abrochado.")],
        trap=("Thinking the vehicle is the main cause of accidents.", "Creer que el vehículo es la causa principal de los accidentes.")),
    "novice": dict(sec=2, en="Young and new riders", es="Jóvenes y conductores noveles",
        recap=[("Road accidents are the main cause of injury and death at 15–29.", "Los accidentes de tráfico son la primera causa de lesiones y muerte entre los 15 y los 29 años."),
               ("The risk rises from 14–15, the age of the first moped riders.", "El riesgo crece desde los 14–15 años, la edad de los primeros ciclomotoristas."),
               ("Why: inexperience, speeding, breaking rules, alcohol and drugs.", "Por qué: inexperiencia, velocidad, infracciones, alcohol y drogas."),
               ("With friends, young riders take more risks.", "Con amigos, los jóvenes asumen más riesgos.")],
        trap=("Overestimating your own skill.", "Sobrevalorar la propia habilidad.")),
    "decide": dict(sec=2, en="Decision-making", es="La toma de decisiones",
        recap=[("Perceive → predict → decide → act.", "Percibir → prever → decidir → actuar."),
               ("About 90 % of the information comes through the eyes.", "Cerca del 90 % de la información llega por la vista."),
               ("Most accidents start with not seeing or misjudging.", "La mayoría de los accidentes empiezan por no ver o valorar mal."),
               ("When in doubt, don’t.", "Ante la duda, abstente.")],
        trap=("Relying only on the mirrors: turn your head before moving sideways.", "Fiarse solo de los espejos: gira la cabeza antes de desplazarte lateralmente.")),
    "seen": dict(sec=3, en="Seeing and being seen", es="Ver y ser visto",
        recap=[("Others see a moped late and misjudge its speed and distance.", "Los demás ven tarde el ciclomotor y calculan mal su velocidad y distancia."),
               ("Blind spots: beside and just behind a car; along a lorry’s right side, just in front and behind.", "Ángulos muertos: al lado y justo detrás de un turismo; a lo largo del lado derecho de un camión, justo delante y detrás."),
               ("No face in their mirror = they don’t see you.", "Sin cara en su espejo, no te ve."),
               ("Dipped beam by day recommended; bright or reflective clothing; a door’s width from parked cars.", "Luz de cruce de día recomendable; ropa viva o reflectante; una puerta de separación de los aparcados.")],
        trap=("Squeezing along the right of a lorry at a junction.", "Meterse por la derecha de un camión en un cruce.")),
    "speed": dict(sec=4, en="Unsuitable speed", es="La velocidad inadecuada",
        recap=[("More speed: tunnel vision, worse anticipation and reaction, worse injuries.", "Más velocidad: efecto túnel, peor anticipación y reacción, lesiones más graves."),
               ("Reaction time ≈ 0.75 s; stopping distance = reaction + braking.", "Tiempo de reacción ≈ 0,75 s; detención = reacción + frenado."),
               ("At 45 km/h: 12.5 m every second.", "A 45 km/h: 12,5 m cada segundo."),
               ("Rain ×2, snow or ice ×10.", "Lluvia ×2, nieve o hielo ×10.")],
        trap=("Thinking 45 km/h is always a suitable speed.", "Creer que 45 km/h siempre es una velocidad adecuada.")),
    "fatigue": dict(sec=5, en="Sleep and fatigue", es="El sueño y la fatiga",
        recap=[("Main cause of fatigue: riding for long periods without proper breaks.", "Principal causa de fatiga: conducir mucho tiempo sin descansar."),
               ("Breaks every 2 hours or 200 km, for 20–30 minutes.", "Descansos cada 2 horas o 200 km, de 20 a 30 minutos."),
               ("Drowsiness peaks: 3–5 h and 14–16 h; microsleeps.", "Picos de somnolencia: 3–5 h y 14–16 h; microsueños."),
               ("Coffee has a rebound effect; only rest works.", "El café tiene efecto rebote; solo funciona descansar.")],
        trap=("Thinking you must fall asleep to crash from drowsiness.", "Creer que hay que dormirse para tener un accidente por sueño.")),
    "medic": dict(sec=6, en="Illness and medicines", es="Enfermedades y medicamentos",
        recap=[("Know your illness and your medicines’ side effects; ask the doctor.", "Conoce tu enfermedad y los efectos de tus medicamentos; consulta al médico."),
               ("Never mix medicines with alcohol; don’t self-medicate.", "Nunca mezcles medicamentos y alcohol; no te automediques."),
               ("Extra care at the start of a treatment.", "Más cuidado al empezar un tratamiento."),
               ("The pictogram warns: read the leaflet.", "El pictograma advierte: lee el prospecto.")],
        trap=("Thinking the pictogram forbids riding.", "Creer que el pictograma prohíbe conducir.")),
    "distract": dict(sec=6, en="Distractions and devices", es="Distracciones y dispositivos",
        recap=[("Phone held in the hand: forbidden, 6 points, 200 €.", "Móvil sujeto con la mano: prohibido, 6 puntos, 200 €."),
               ("Earphones, a phone inside the helmet, handling the sat-nav: 3 points.", "Auriculares, móvil dentro del casco, manipular el navegador: 3 puntos."),
               ("A certified wireless device built into the helmet: allowed for intercom or navigation.", "Dispositivo inalámbrico certificado integrado en el casco: permitido para intercomunicación o navegación."),
               ("A mounted sat-nav may be looked at, not handled.", "El navegador sujeto se puede mirar, no manipular.")],
        trap=("Thinking music through earphones at low volume is allowed.", "Creer que la música con auriculares a poco volumen está permitida.")),
    "alcohol": dict(sec=7, en="Alcohol and drugs", es="Alcohol y drogas",
        recap=[("Under 18: 0.0, on any vehicle.", "Menores de 18: 0,0, en cualquier vehículo."),
               ("First 2 years of the licence: 0.15 mg/l in air (0.3 g/l blood); then 0.25 (0.5).", "Dos primeros años del permiso: 0,15 mg/l en aire (0,3 g/l en sangre); después 0,25 (0,5)."),
               ("Peak 30–90 minutes after drinking; nothing fools the breathalyser.", "Pico entre 30 y 90 minutos después de beber; nada engaña al etilómetro."),
               ("Drugs: forbidden, except prescribed medicines that don’t affect riding.", "Drogas: prohibidas, salvo medicamentos con receta que no afecten a la conducción.")],
        trap=("Applying the 0.15 mg/l of new riders to a rider under 18.", "Aplicar los 0,15 mg/l de los noveles a un menor de 18.")),
    "law": dict(sec=7, en="Tests and penalties", es="Pruebas y sanciones",
        recap=[("Any rider can be tested, also at a preventive check.", "Cualquier conductor puede ser sometido a las pruebas, también en un control preventivo."),
               ("Second test at least 10 minutes later; contrast analysis paid in advance, refunded if negative.", "Segunda prueba al menos 10 minutos después; análisis de contraste pagado antes y devuelto si es negativo."),
               ("Up to twice the limit: 500 €, 4 points; more: 1,000 €, 6 points; drugs: 1,000 €, 6 points.", "Hasta el doble: 500 €, 4 puntos; más: 1.000 €, 6 puntos; drogas: 1.000 €, 6 puntos."),
               ("Crime: over 0.60 mg/l in air, or refusing the tests.", "Delito: más de 0,60 mg/l en aire, o negarse a las pruebas.")],
        trap=("Thinking only those involved in an accident can be tested.", "Creer que solo se puede hacer la prueba a los implicados en un accidente.")),
    "road": dict(sec=8, en="Slippery surfaces", es="Zonas deslizantes",
        recap=[("Paint, metal covers, rails, gravel, oil, wet leaves: low grip.", "Pintura, tapas metálicas, raíles, gravilla, aceite, hojas mojadas: poca adherencia."),
               ("Slow down before them and cross upright, without braking or leaning on them.", "Reduce antes y pasa enderezado, sin frenar ni inclinar encima."),
               ("Rails: as close to a right angle as possible.", "Raíles: lo más perpendicular posible."),
               ("The road is a factor in 10–35 % of accidents.", "La vía interviene en el 10–35 % de los accidentes.")],
        trap=("Braking hard on top of the slippery patch.", "Frenar fuerte encima de la zona deslizante.")),
    "weather": dict(sec=8, en="Bad weather", es="Meteorología adversa",
        recap=[("Rain: most dangerous with the first drops; braking distance can double.", "Lluvia: más peligrosa con las primeras gotas; la distancia de frenado puede duplicarse."),
               ("No main beam in rain or fog: it reflects back.", "Sin luz de carretera con lluvia o niebla: se refleja."),
               ("Ice: the most dangerous, ×10; bridges and shade. Best not to ride.", "Hielo: lo más peligroso, ×10; puentes y sombras. Mejor no circular."),
               ("Wind: slow down, firm grip; screen effect; the windsock shows side and strength.", "Viento: reduce, sujeta firme; efecto pantalla; la manga indica lado e intensidad.")],
        trap=("Thinking heavy rain is more dangerous than the first drops.", "Creer que la lluvia intensa es más peligrosa que las primeras gotas.")),
}


# ---------------------------------------------------------------- accid
Q("ac1", "accid", "Which factor is behind most traffic accidents?", "¿Qué factor está detrás de la mayoría de los accidentes de tráfico?",
  [("The human factor.", "El factor humano."), ("The vehicle.", "El vehículo."), ("The road.", "La vía.")],
  "The human factor causes 70–90 % of accidents; the road 10–35 %, the vehicle 4–13 %.", "El factor humano causa el 70–90 % de los accidentes; la vía, el 10–35 %; el vehículo, el 4–13 %.")
Q("ac2", "accid", "Are moped riders vulnerable road users?", "¿Los conductores de ciclomotor son usuarios vulnerables de la vía?",
  [("Yes, riders and their passengers.", "Sí, los conductores y sus pasajeros."), ("Only riders under 18.", "Solo los menores de 18 años."), ("No, only pedestrians and cyclists.", "No, solo los peatones y los ciclistas.")],
  "The law includes moped and motorcycle riders and passengers among the vulnerable users.", "La ley incluye a conductores y pasajeros de ciclomotores y motocicletas entre los usuarios vulnerables.")
Q("ac3", "accid", "Where do more accidents with victims happen?", "¿Dónde se producen más accidentes con víctimas?",
  [("In towns, although more people die on interurban roads.", "En vías urbanas, aunque mueren más personas en las interurbanas."),
   ("On autopistas and autovías.", "En autopistas y autovías."), ("On interurban roads, although more people die in towns.", "En vías interurbanas, aunque mueren más personas en ciudad.")],
  "More accidents in town; more deaths out of town, where speeds are higher.", "Más accidentes en ciudad; más fallecidos fuera, donde se circula más deprisa.")
Q("ac4", "accid", "Why are moped accidents so often serious?", "¿Por qué los accidentes de ciclomotor son a menudo graves?",
  [("The rider has no bodywork to protect them.", "El conductor no tiene carrocería que le proteja."), ("Mopeds are faster than cars.", "Los ciclomotores son más rápidos que los turismos."),
   ("Moped brakes don’t work in town.", "Los frenos del ciclomotor no funcionan en ciudad.")],
  "In a crash the body takes the blow; the head injury is what kills.", "En un choque el golpe lo recibe el cuerpo; lo que mata es la lesión en la cabeza.")
Q("ac5", "accid", "Which is one of the main reasons for the high death rate of moped riders?", "¿Cuál es uno de los principales motivos de la alta mortalidad de los conductores de ciclomotor?",
  [("Not wearing the helmet, or wearing it unfastened.", "No usar el casco, o llevarlo sin abrochar."), ("Riding with the dipped beam on.", "Circular con la luz de cruce encendida."),
   ("Using both brakes at once.", "Usar los dos frenos a la vez.")],
  "The helmet absorbs much of the impact; unfastened, it can fly off.", "El casco absorbe gran parte del impacto; sin abrochar, puede salir despedido.")
Q("ac6", "accid", "Which of these is among the most frequent causes of accidents?", "¿Cuál de estas es una de las causas más frecuentes de accidente?",
  [("Distraction, not keeping the safety distance, unsuitable speed.", "La distracción, no guardar la distancia de seguridad, la velocidad inadecuada."),
   ("Wearing bright clothing.", "Llevar ropa de colores vivos."), ("Signalling too early.", "Señalizar demasiado pronto.")],
  "Also: not giving way, wrong turns, illegal overtaking.", "También: no ceder el paso, giros indebidos, adelantamientos antirreglamentarios.")

# ---------------------------------------------------------------- novice
Q("nv1", "novice", "When do young riders have the most accidents?", "¿Cuándo tienen más accidentes los conductores jóvenes?",
  [("At night and in the early hours, at weekends, going out with friends.", "De noche y de madrugada, los fines de semana, al salir con amigos."),
   ("On weekday mornings with little traffic.", "Las mañanas laborables con poco tráfico."), ("Only in summer at midday.", "Solo en verano a mediodía.")],
  "Leisure, night, alcohol and several occupants: the classic combination.", "Ocio, noche, alcohol y varios ocupantes: la combinación clásica.")
Q("nv2", "novice", "Why do young riders have a higher accident rate?", "¿Por qué los conductores jóvenes tienen más accidentes?",
  [("Inexperience, speeding, breaking rules, alcohol and drugs.", "Inexperiencia, velocidad, infracciones, alcohol y drogas."),
   ("Because their reflexes are slower.", "Porque sus reflejos son más lentos."), ("Because they always ride older mopeds.", "Porque siempre llevan ciclomotores más viejos.")],
  "Good reflexes don’t make up for a lack of experience.", "Unos buenos reflejos no compensan la falta de experiencia.")
Q("nv3", "novice", "Riding with a group of friends, a young rider tends to…", "Circulando con un grupo de amigos, un conductor joven tiende a…",
  [("Take more risks, to show off.", "Asumir más riesgos, para lucirse."), ("Ride more carefully.", "Conducir con más prudencia."), ("Ride more slowly than alone.", "Ir más despacio que solo.")],
  "The group pushes up the risk; don’t let others set your speed.", "El grupo aumenta el riesgo; no dejes que otros marquen tu velocidad.")
Q("nv4", "novice", "What is typical of a new rider?", "¿Qué es típico de un conductor novel?",
  [("Overestimating their skill and underestimating the risk.", "Sobrevalorar su habilidad e infravalorar el riesgo."),
   ("Seeing danger everywhere and never taking risks.", "Ver peligro en todas partes y no arriesgar nunca."), ("Having the most experience on the road.", "Tener la mayor experiencia en la vía.")],
  "Feeling in control is not the same as being in control.", "Sentirse en control no es lo mismo que tener el control.")
Q("nv5", "novice", "From what age does the accident risk of young people rise sharply?", "¿Desde qué edad aumenta mucho el riesgo de accidente de los jóvenes?",
  [("From 14–15, the age of the first moped riders.", "Desde los 14–15 años, la edad de los primeros ciclomotoristas."), ("From 25.", "Desde los 25 años."), ("Only from 18.", "Solo desde los 18 años.")],
  "Road accidents are the main cause of injury and death at 15–29.", "Los accidentes son la primera causa de lesiones y muerte entre los 15 y los 29 años.")

# ---------------------------------------------------------------- decide
Q("dc1", "decide", "About how much of the information you need to ride comes through your eyes?", "¿Qué parte de la información necesaria para conducir llega por la vista?",
  [("About 90 %.", "Cerca del 90 %."), ("About 50 %.", "Cerca del 50 %."), ("About 25 %.", "Cerca del 25 %.")],
  "Vision is by far the main source: look far ahead and check the mirrors.", "La vista es con mucho la fuente principal: mira a lo lejos y revisa los espejos.")
Q("dc2", "decide", "What is the right order of the steps of a decision in traffic?", "¿Cuál es el orden correcto de los pasos de una decisión en el tráfico?",
  [("Perceive, predict, decide, act.", "Percibir, prever, decidir, actuar."), ("Act, decide, perceive, predict.", "Actuar, decidir, percibir, prever."), ("Decide, act, predict, perceive.", "Decidir, actuar, prever, percibir.")],
  "From perceiving to acting is your reaction time.", "De percibir a actuar transcurre tu tiempo de reacción.")
Q("dc3", "decide", "Most accidents begin with…", "La mayoría de los accidentes empiezan por…",
  [("A mistake in seeing or judging the situation.", "Un fallo al ver o valorar la situación."), ("A lack of physical strength.", "Falta de fuerza física."), ("A mechanical breakdown.", "Una avería mecánica.")],
  "Not seeing, or misjudging, comes before the crash.", "No ver, o valorar mal, es lo que precede al accidente.")
Q("dc4", "decide", "Before moving sideways or changing lane, besides using the mirrors you should…", "Antes de desplazarte lateralmente o cambiar de carril, además de mirar los espejos debes…",
  [("Turn your head to check the blind spot.", "Girar la cabeza para comprobar el ángulo muerto."), ("Sound the horn.", "Tocar el claxon."), ("Switch on the main beam.", "Encender la luz de carretera.")],
  "Mirrors leave gaps: a quick look over your shoulder covers them.", "Los espejos dejan huecos: un vistazo por encima del hombro los cubre.")
Q("dc5", "decide", "A car is waiting to come out of a side road on your right. What should you predict?", "Un turismo espera para salir de una vía lateral a tu derecha. ¿Qué debes prever?",
  [("That it may pull out because its driver hasn’t seen you.", "Que puede salir porque su conductor no te ha visto."), ("That it will always wait for you.", "Que siempre te esperará."),
   ("That it will flash its lights before moving.", "Que hará ráfagas antes de moverse.")],
  "Slow down and keep your fingers ready on the brakes.", "Reduce y lleva los dedos preparados sobre los frenos.")

# ---------------------------------------------------------------- seen
Q("vs1", "seen", "Why do other drivers often fail to see a moped?", "¿Por qué los demás conductores a menudo no ven un ciclomotor?",
  [("It is narrow and small, and they misjudge its speed and distance.", "Es estrecho y pequeño, y calculan mal su velocidad y distancia."),
   ("Because mopeds are always too loud.", "Porque los ciclomotores siempre hacen demasiado ruido."), ("Because moped lights are too bright.", "Porque las luces del ciclomotor son demasiado intensas.")],
  "The classic crash: a car turns across you, its driver “looked but didn’t see”.", "El accidente clásico: un coche te corta el paso; su conductor «miró pero no vio».")
Q("vs2", "seen", "You are beside this lorry, which is indicating right. What do you do?", "Vas al lado de este camión, que señaliza a la derecha. ¿Qué haces?",
  [("Stay behind it and let it turn: its driver can’t see you.", "Me quedo detrás y le dejo girar: su conductor no me ve."),
   ("Overtake it on the right before it turns.", "Lo adelanto por la derecha antes de que gire."), ("Sound the horn and stay level with it.", "Toco el claxon y sigo a su altura.")],
  "Along a lorry’s right side you are in its biggest blind spot.", "A lo largo del lado derecho de un camión estás en su mayor ángulo muerto.", fig=D.q_blind_lorry)
Q("vs3", "seen", "This oncoming car is waiting to turn left across your lane. What should you assume?", "Este turismo, que viene de frente, espera para girar a la izquierda cruzando tu carril. ¿Qué debes suponer?",
  [("That its driver may not have seen you: slow down and be ready to brake.", "Que su conductor puede no haberte visto: reduce y prepárate para frenar."),
   ("That it will always give way to you.", "Que siempre te cederá el paso."), ("That it will wait until you flash your light.", "Que esperará a que le hagas una ráfaga.")],
  "It must give way, but many moped crashes are exactly this one.", "Debe cederte el paso, pero muchos accidentes de ciclomotor son justo este.", fig=D.q_turn_across)
Q("vs4", "seen", "You can’t see the driver’s face in the mirror of the vehicle ahead. What does that mean?", "No ves la cara del conductor en el retrovisor del vehículo de delante. ¿Qué significa?",
  [("The driver can’t see you either.", "Que el conductor tampoco te ve a ti."), ("You are at a safe distance.", "Que vas a una distancia segura."), ("Their mirror is broken.", "Que su espejo está roto.")],
  "Move to where you can see their mirror — and they can see you.", "Colócate donde veas su espejo, y él a ti.")
Q("vs5", "seen", "You ride past these parked cars. Which is the safest position?", "Pasas junto a estos coches aparcados. ¿Cuál es la posición más segura?",
  [("2.", "La 2."), ("1.", "La 1."), ("3.", "La 3.")],
  "About a door’s width (≈ 1 m) from the cars. 1 is where doors open; 3 is in the oncoming lane.", "Cerca de una puerta (≈ 1 m) de los coches. En la 1 se abren las puertas; la 3 es el carril contrario.", fig=D.q_door_zone)
Q("vs6", "seen", "What is the main danger in this picture?", "¿Cuál es el principal peligro de esta imagen?",
  [("A car door opening into your path.", "Una puerta que se abre en tu trayectoria."), ("A car reversing at speed.", "Un coche que da marcha atrás a gran velocidad."), ("The road ending.", "Que la vía se termina.")],
  "Leave a door’s width, and watch for people in parked cars.", "Deja una puerta de separación y fíjate en si hay gente dentro de los coches aparcados.", fig=D.q_door_zone)
Q("vs7", "seen", "For a moped, riding with the dipped beam on by day is…", "En un ciclomotor, circular de día con la luz de cruce encendida es…",
  [("Recommended, though not compulsory.", "Recomendable, aunque no obligatorio."), ("Compulsory on every road.", "Obligatorio en todas las vías."), ("Prohibited.", "Prohibido.")],
  "Compulsory by day for motorcycles; for mopeds, only on reversible and similar lanes.", "Obligatorio de día para motocicletas; para ciclomotores, solo en carriles reversibles y similares.")
Q("vs8", "seen", "Which clothing helps other drivers see you?", "¿Qué ropa ayuda a que los demás te vean?",
  [("Bright or reflective clothing.", "Ropa de colores vivos o reflectante."), ("Dark clothing, so as not to dazzle.", "Ropa oscura, para no deslumbrar."), ("The colour makes no difference.", "El color no influye.")],
  "At night, reflective elements make the difference.", "De noche, los elementos reflectantes marcan la diferencia.")
Q("vs9", "seen", "For the driver of a lorry or bus, where are you hardest to see?", "Para el conductor de un camión o autobús, ¿dónde es más difícil verte?",
  [("Along its right side, and just in front of or behind it.", "A lo largo de su lado derecho, y justo delante o detrás."),
   ("Two vehicles behind it.", "Dos vehículos por detrás."), ("Far ahead in the oncoming lane.", "Lejos, en el carril contrario.")],
  "Big vehicles have big blind spots.", "Los vehículos grandes tienen grandes ángulos muertos.")

# ---------------------------------------------------------------- speed
Q("sp1", "speed", "What is the “tunnel effect”?", "¿Qué es el «efecto túnel»?",
  [("At speed the field of vision narrows: only the centre is seen sharply.", "Con la velocidad se reduce el campo visual: solo se ve nítido el centro."),
   ("The darkness on entering a tunnel.", "La oscuridad al entrar en un túnel."), ("The noise inside the helmet.", "El ruido dentro del casco.")],
  "The sides go by too fast to be taken in — dangerous at junctions.", "Los laterales pasan demasiado rápido para captarlos: peligroso en las intersecciones.")
Q("sp2", "speed", "The stopping distance is…", "La distancia de detención es…",
  [("The reaction distance plus the braking distance.", "La distancia de reacción más la de frenado."), ("Only the braking distance.", "Solo la distancia de frenado."), ("Only the reaction distance.", "Solo la distancia de reacción.")],
  "From seeing the obstacle to stopping.", "Desde que se ve el obstáculo hasta que se para.")
Q("sp3", "speed", "What is a typical reaction time?", "¿Cuál es un tiempo de reacción habitual?",
  [("About 0.75 seconds.", "Unos 0,75 segundos."), ("About 3 seconds.", "Unos 3 segundos."), ("About 0.1 seconds.", "Unos 0,1 segundos.")],
  "Normally between half a second and one second.", "Normalmente entre medio segundo y un segundo.")
Q("sp4", "speed", "At the speed shown, how many metres do you cover every second?", "A la velocidad indicada, ¿cuántos metros recorres cada segundo?",
  [("12.5 m.", "12,5 m."), ("4.5 m.", "4,5 m."), ("45 m.", "45 m.")],
  "km/h ÷ 3.6 = m/s: 45 ÷ 3.6 = 12.5.", "km/h ÷ 3,6 = m/s: 45 ÷ 3,6 = 12,5.", fig=D.q_speedo)
Q("sp5", "speed", "You ride at the speed shown on a town street with one lane in each direction, with no speed sign. Is it right?", "Circulas a la velocidad indicada por una calle de poblado con un único carril por sentido, sin señal de velocidad. ¿Es correcto?",
  [("No: the limit there is 30 km/h.", "No: allí el límite es de 30 km/h."), ("Yes: a moped may go at 45 km/h anywhere.", "Sí: el ciclomotor puede ir a 45 km/h en cualquier vía."),
   ("Yes, if there are no pedestrians.", "Sí, si no hay peatones.")],
  "45 km/h is the moped’s ceiling; lower limits come first.", "45 km/h es el techo del ciclomotor; antes mandan los límites más bajos.", fig=D.q_speedo)
Q("sp6", "speed", "Which of these makes your reaction time longer?", "¿Cuál de estas cosas alarga tu tiempo de reacción?",
  [("Fatigue, alcohol or distractions.", "La fatiga, el alcohol o las distracciones."), ("Wearing gloves.", "Llevar guantes."), ("Riding by day.", "Circular de día.")],
  "Also drugs, some medicines, illness, stress and heat.", "También las drogas, algunos medicamentos, la enfermedad, el estrés y el calor.")
Q("sp7", "speed", "How does rain affect the braking distance?", "¿Cómo afecta la lluvia a la distancia de frenado?",
  [("It can double it.", "Puede duplicarla."), ("It doesn’t change it.", "No la cambia."), ("It halves it.", "La reduce a la mitad.")],
  "Rain ×2; snow or ice ×10.", "Lluvia ×2; nieve o hielo ×10.")
Q("sp8", "speed", "On snow or ice, the braking distance can be multiplied by…", "Con nieve o hielo, la distancia de frenado puede multiplicarse por…",
  [("10.", "10."), ("2.", "2."), ("1.5.", "1,5.")],
  "Grip is almost nil.", "La adherencia es casi nula.")
Q("sp9", "speed", "Riding at 45 km/h at night in heavy rain…", "Circular a 45 km/h de noche y con lluvia intensa…",
  [("May be too fast: speed must suit the conditions.", "Puede ser demasiado rápido: la velocidad debe adecuarse a las circunstancias."),
   ("Is always right, because it is the limit.", "Siempre es correcto, porque es el límite."), ("Is compulsory, to keep traffic flowing.", "Es obligatorio, para no entorpecer.")],
  "Ride at a speed at which you can stop within the distance you see to be clear.", "Circula a una velocidad que te permita detenerte en el espacio que ves libre.")

# ---------------------------------------------------------------- fatigue
Q("fa1", "fatigue", "What is the main cause of fatigue?", "¿Cuál es la principal causa de la fatiga?",
  [("Riding for long periods without proper breaks.", "Conducir mucho tiempo sin descansar o descansando mal."), ("Riding with gloves.", "Conducir con guantes."), ("Riding in town.", "Circular por ciudad.")],
  "Rest before it’s too late.", "Descansa antes de que sea tarde.")
Q("fa2", "fatigue", "On a long trip, how often should you rest?", "En un viaje largo, ¿cada cuánto debes descansar?",
  [("At least every 2 hours or 200 km, for 20–30 minutes.", "Como máximo cada 2 horas o 200 km, de 20 a 30 minutos."), ("Every 5 hours.", "Cada 5 horas."), ("Only when you feel sleepy.", "Solo cuando tengas sueño.")],
  "At moped speeds the 2 hours come long before the 200 km.", "A la velocidad del ciclomotor, las 2 horas llegan mucho antes que los 200 km.")
Q("fa3", "fatigue", "Why is it especially risky to ride at the time shown?", "¿Por qué es especialmente arriesgado conducir a la hora indicada?",
  [("It is one of the peak times for drowsiness.", "Es una de las horas de más somnolencia."), ("Because there is more traffic.", "Porque hay más tráfico."),
   ("Because speed limits are lower at night.", "Porque de noche los límites de velocidad son menores.")],
  "Peaks: early hours (3–5 h) and early afternoon (14–16 h).", "Picos: madrugada (3–5 h) y primera hora de la tarde (14–16 h).", fig=D.q_night_clock)
Q("fa4", "fatigue", "What is a microsleep?", "¿Qué es un microsueño?",
  [("A few seconds asleep without realising it.", "Unos segundos dormido sin darse cuenta."), ("A short nap during a break.", "Una pequeña siesta durante un descanso."),
   ("An illness that prevents getting a licence.", "Una enfermedad que impide obtener el permiso.")],
  "At 45 km/h, three seconds asleep is almost 40 m with nobody in control.", "A 45 km/h, tres segundos dormido son casi 40 m sin nadie al mando.")
Q("fa5", "fatigue", "You feel sleepy while riding. What is best?", "Tienes sueño mientras conduces. ¿Qué es lo mejor?",
  [("Stop somewhere safe and rest.", "Parar en un lugar seguro y descansar."), ("Open the visor and carry on.", "Abrir la visera y seguir."), ("Speed up to arrive sooner.", "Acelerar para llegar antes.")],
  "Only rest works.", "Solo funciona descansar.")
Q("fa6", "fatigue", "Coffee or tea to fight sleep…", "El café o el té para combatir el sueño…",
  [("Have a rebound effect: sleep comes back suddenly.", "Tienen efecto rebote: el sueño vuelve de golpe."), ("Remove sleep completely.", "Lo eliminan por completo."), ("Are compulsory on long trips.", "Son obligatorios en viajes largos.")],
  "They delay sleep, they don’t replace it.", "Retrasan el sueño, no lo sustituyen.")
Q("fa7", "fatigue", "Compared with a car, on a moped fatigue…", "Comparado con un coche, en ciclomotor la fatiga…",
  [("Comes sooner, because of wind, noise, vibration and temperature.", "Aparece antes, por el viento, el ruido, las vibraciones y la temperatura."),
   ("Comes later.", "Aparece más tarde."), ("Is exactly the same.", "Es exactamente igual.")],
  "Plan your breaks with that in mind.", "Tenlo en cuenta al planificar los descansos.")
Q("fa8", "fatigue", "What does heat do to the rider?", "¿Qué efecto tiene el calor en el conductor?",
  [("Longer reaction time, more mistakes and more fatigue.", "Más tiempo de reacción, más errores y más fatiga."), ("Faster reactions.", "Reacciones más rápidas."),
   ("Nothing, if you wear a helmet.", "Ninguno, si llevas casco.")],
  "Drink water and wear light, ventilated gear with its protections.", "Bebe agua y lleva equipación ligera y ventilada con sus protecciones.")

# ---------------------------------------------------------------- medic
Q("md1", "medic", "You must start a new medicine. What should you do before riding?", "Tienes que empezar un medicamento nuevo. ¿Qué debes hacer antes de conducir?",
  [("Ask the doctor or pharmacist and read the leaflet.", "Consultar al médico o farmacéutico y leer el prospecto."), ("Nothing, if it was prescribed.", "Nada, si está recetado."),
   ("Drink coffee to cancel its effects.", "Tomar café para anular sus efectos.")],
  "Not everyone reacts the same; take extra care at the start of a treatment.", "No todos reaccionan igual; extrema el cuidado al empezar un tratamiento.")
Q("md2", "medic", "Can natural or alternative remedies affect your riding?", "¿Pueden los remedios naturales o alternativos afectar a la conducción?",
  [("Yes, they can have negative effects too.", "Sí, también pueden tener efectos negativos."), ("No, never.", "No, nunca."), ("Only if taken with water.", "Solo si se toman con agua.")],
  "Read their leaflet as well.", "Lee también su prospecto.")
Q("md3", "medic", "When is extra care needed with a medicine?", "¿Cuándo hay que tener más cuidado con un medicamento?",
  [("At the start of the treatment.", "Al comienzo del tratamiento."), ("Only after a year of taking it.", "Solo tras un año tomándolo."), ("Only on motorways.", "Solo en autopistas.")],
  "Try not to ride, or be very careful, in the first days.", "Procura no conducir, o hazlo con mucha precaución, los primeros días.")
Q("md4", "medic", "What does the pictogram on this box mean?", "¿Qué significa el pictograma de esta caja?",
  [("Read the leaflet: it may affect your ability to drive.", "Leer el prospecto: puede afectar a la capacidad de conducir."), ("Riding is forbidden while you take it.", "Está prohibido conducir mientras se toma."),
   ("It is only for professional drivers.", "Es solo para conductores profesionales.")],
  "It warns, it doesn’t forbid.", "Advierte, no prohíbe.", fig=D.q_medicine)
Q("md5", "medic", "Antihistamines for allergies can cause…", "Los antihistamínicos para la alergia pueden provocar…",
  [("Drowsiness, especially the older ones.", "Somnolencia, sobre todo los más antiguos."), ("Better concentration.", "Mejor concentración."), ("No effect at all.", "Ningún efecto.")],
  "Newer ones are safer, but never with alcohol.", "Los más nuevos son más seguros, pero nunca con alcohol.")

# ---------------------------------------------------------------- distract
Q("ds1", "distract", "Using a phone held in your hand while riding a moped…", "Usar el móvil sujeto con la mano mientras conduces un ciclomotor…",
  [("Costs 6 points and 200 €, even when stopped at a red light.", "Cuesta 6 puntos y 200 €, aunque estés parado en un semáforo."), ("Costs only 3 points.", "Cuesta solo 3 puntos."),
   ("Is allowed at a red light.", "Está permitido en un semáforo en rojo.")],
  "Stopped at a red light you are still riding.", "Parado en un semáforo sigues conduciendo.")
Q("ds2", "distract", "Is this use of the phone allowed while you ride?", "¿Está permitido este uso del móvil mientras conduces?",
  [("Yes, fixed in a mount and only looked at, without handling it.", "Sí, sujeto en un soporte y solo mirándolo, sin manipularlo."),
   ("No: a phone may never be on the handlebar.", "No: el móvil nunca puede ir en el manillar."), ("Yes, and you may also type a new address while riding.", "Sí, y también puedes escribir una nueva dirección circulando.")],
  "Handling a sat-nav while riding costs 3 points.", "Manipular el navegador circulando cuesta 3 puntos.", fig=D.q_gps)
Q("ds3", "distract", "You want to change the route on this sat-nav. What do you do?", "Quieres cambiar la ruta en este navegador. ¿Qué haces?",
  [("Stop somewhere safe first.", "Detenerme antes en un lugar seguro."), ("Do it while riding slowly.", "Hacerlo circulando despacio."), ("Do it with one hand on the handlebar.", "Hacerlo con una mano en el manillar.")],
  "Set the route before moving off, or stop to change it.", "Programa la ruta antes de salir o detente para cambiarla.", fig=D.q_gps)
Q("ds4", "distract", "Riding with earphones, listening to music…", "Conducir con auriculares escuchando música…",
  [("Is forbidden and costs 3 points.", "Está prohibido y cuesta 3 puntos."), ("Is allowed at low volume.", "Está permitido a poco volumen."), ("Is allowed in one ear.", "Está permitido en un oído.")],
  "They take your attention and your hearing.", "Restan atención y oído.")
Q("ds5", "distract", "May you use an intercom built into your helmet?", "¿Puedes usar un intercomunicador integrado en el casco?",
  [("Yes, if it is certified or approved and used only to talk or navigate.", "Sí, si está certificado u homologado y se usa solo para intercomunicarse o navegar."),
   ("No, never.", "No, nunca."), ("Yes, any device, also to watch videos.", "Sí, cualquier dispositivo, también para ver vídeos.")],
  "Only certified wireless devices built into the helmet, and without affecting safety.", "Solo dispositivos inalámbricos certificados integrados en el casco, y sin afectar a la seguridad.")
Q("ds6", "distract", "May you wedge your phone between the helmet and your head to talk?", "¿Puedes llevar el móvil metido entre el casco y la cabeza para hablar?",
  [("No: it is an offence with 3 points.", "No: es una infracción de 3 puntos."), ("Yes, because your hands are free.", "Sí, porque llevas las manos libres."), ("Yes, in town only.", "Sí, solo en ciudad.")],
  "The law names it expressly.", "La ley lo menciona expresamente.")
Q("ds7", "distract", "Using the phone while riding has been compared to riding with about…", "Usar el móvil conduciendo se ha comparado con conducir con aproximadamente…",
  [("1 g/l of alcohol in the blood.", "1 g/l de alcohol en sangre."), ("0.1 g/l of alcohol in the blood.", "0,1 g/l de alcohol en sangre."), ("No alcohol: it has no effect.", "Nada de alcohol: no tiene efecto.")],
  "Attention drops, signs go unnoticed, distances are misjudged.", "Baja la atención, se pasan señales por alto y se calculan mal las distancias.")

# ---------------------------------------------------------------- alcohol
Q("al1", "alcohol", "What alcohol limit applies to a 16-year-old moped rider?", "¿Qué tasa de alcohol se aplica a un conductor de ciclomotor de 16 años?",
  [("0.0 mg/l.", "0,0 mg/l."), ("0.15 mg/l.", "0,15 mg/l."), ("0.25 mg/l.", "0,25 mg/l.")],
  "Under 18: no alcohol at all, on any vehicle.", "Menores de 18: nada de alcohol, en cualquier vehículo.")
Q("al2", "alcohol", "How does alcohol act on the nervous system?", "¿Cómo actúa el alcohol sobre el sistema nervioso?",
  [("As a depressant, after a first euphoric phase.", "Como depresor, tras una primera fase euforizante."), ("As a stimulant that sharpens reflexes.", "Como estimulante que agudiza los reflejos."),
   ("It has no effect in small amounts.", "No tiene efecto en pequeñas cantidades.")],
  "It gives a false sense of safety and control.", "Da una falsa sensación de seguridad y control.")
Q("al3", "alcohol", "This 16-year-old rider gives this result. Is it allowed?", "Este conductor de 16 años da este resultado. ¿Está permitido?",
  [("No: under 18 the limit is 0.", "No: para los menores de 18 la tasa es 0."), ("Yes: it is below 0.15 mg/l.", "Sí: está por debajo de 0,15 mg/l."), ("Yes: it is below 0.25 mg/l.", "Sí: está por debajo de 0,25 mg/l.")],
  "The 0.15 of new riders only matters from 18.", "Los 0,15 de los noveles solo cuentan desde los 18.", fig=D.q_breath_16)
Q("al4", "alcohol", "This 19-year-old rider gives this result. Is it within the limit?", "Este conductor de 19 años da este resultado. ¿Está dentro del límite?",
  [("No: in the first two years of the licence the limit is 0.15 mg/l.", "No: los dos primeros años del permiso la tasa es de 0,15 mg/l."), ("Yes: it is below 0.25 mg/l.", "Sí: está por debajo de 0,25 mg/l."),
   ("Yes: adults have no limit on mopeds.", "Sí: los adultos no tienen límite en ciclomotor.")],
  "Over 0.15 and up to 0.30 for a new rider: 500 € and 4 points.", "Más de 0,15 y hasta 0,30 en un novel: 500 € y 4 puntos.", fig=D.q_breath_new)
Q("al5", "alcohol", "This rider gives this result. Which statement is correct?", "Este conductor da este resultado. ¿Qué afirmación es correcta?",
  [("It is below their limit of 0.25 mg/l, but alcohol already affects them.", "Está por debajo de su tasa de 0,25 mg/l, pero el alcohol ya le afecta."),
   ("It is over the limit: 4 points.", "Supera la tasa: 4 puntos."), ("It is a crime.", "Es un delito.")],
  "Licence held for more than two years: general limit. The only safe level is 0.", "Permiso con más de dos años: tasa general. La única tasa segura es 0.", fig=D.q_breath_adult)
Q("al6", "alcohol", "After drinking, when does the alcohol level reach its peak?", "Después de beber, ¿cuándo alcanza su máximo la tasa de alcohol?",
  [("30–90 minutes later.", "Entre 30 y 90 minutos después."), ("Immediately.", "Inmediatamente."), ("12 hours later.", "12 horas después.")],
  "It is in the blood after 5 minutes and leaves very slowly.", "Pasa a la sangre a los 5 minutos y desaparece muy lentamente.")
Q("al7", "alcohol", "Which of these lowers the alcohol level before a breath test?", "¿Cuál de estas cosas reduce la tasa de alcohol antes de una prueba?",
  [("None: only time.", "Ninguna: solo el tiempo."), ("A strong coffee.", "Un café cargado."), ("Chewing gum.", "Un chicle.")],
  "Exercise, sweets, water or a nap don’t work either.", "Tampoco funcionan el ejercicio, los caramelos, el agua ni una siesta.")
Q("al8", "alcohol", "When does alcohol pass into the blood faster?", "¿Cuándo pasa el alcohol más rápido a la sangre?",
  [("On an empty stomach.", "Con el estómago vacío."), ("After a big meal.", "Después de una comida abundante."), ("With beer rather than spirits.", "Con cerveza más que con destilados.")],
  "Fizzy and hot drinks also act faster; spirits faster than beer or wine.", "Las bebidas con gas o calientes también actúan antes; los destilados, más que la cerveza o el vino.")
Q("al9", "alcohol", "May you ride with drugs in your body?", "¿Puedes conducir con drogas en el organismo?",
  [("No, except prescribed medicines that don’t affect riding.", "No, salvo medicamentos con receta que no afecten a la conducción."), ("Yes, in small amounts.", "Sí, en pequeñas cantidades."),
   ("Yes, in town.", "Sí, en ciudad.")],
  "Mixed with alcohol, the effects become unpredictable.", "Mezcladas con alcohol, los efectos son imprevisibles.")
Q("al10", "alcohol", "Who is affected more by the same amount of alcohol?", "¿A quién afecta más la misma cantidad de alcohol?",
  [("Inexperienced and young riders.", "A los conductores inexpertos y jóvenes."), ("Experienced riders.", "A los conductores experimentados."), ("It affects everyone the same.", "Afecta a todos por igual.")],
  "That is why their limit is lower.", "Por eso su tasa es más baja.")

# ---------------------------------------------------------------- law
Q("lw1", "law", "At a preventive check, without any offence or accident, can an agent test you for alcohol?", "En un control preventivo, sin infracción ni accidente, ¿puede un agente hacerte la prueba de alcohol?",
  [("Yes.", "Sí."), ("No, only after an accident.", "No, solo tras un accidente."), ("Only if you are over 18.", "Solo si eres mayor de 18 años.")],
  "Any driver can be tested at a preventive check.", "Cualquier conductor puede ser sometido a la prueba en un control preventivo.")
Q("lw2", "law", "After a positive breath test, when is the second test done?", "Tras una prueba de alcohol positiva, ¿cuándo se hace la segunda?",
  [("At least 10 minutes after the first.", "Al menos 10 minutos después de la primera."), ("Immediately.", "Inmediatamente."), ("The next day.", "Al día siguiente.")],
  "You, your companions or witnesses may check the time.", "Tú, tus acompañantes o testigos podéis controlar el tiempo.")
Q("lw3", "law", "Who pays for a contrast analysis (for example, a blood test)?", "¿Quién paga un análisis de contraste (por ejemplo, de sangre)?",
  [("You pay in advance; it is refunded if negative.", "Lo pagas tú por adelantado; se devuelve si es negativo."), ("Always the State.", "Siempre el Estado."), ("Your insurer.", "Tu aseguradora.")],
  "If positive, it is charged to you.", "Si es positivo, corre de tu cuenta.")
Q("lw4", "law", "Refusing the alcohol or drug test is…", "Negarse a la prueba de alcohol o drogas es…",
  [("A crime.", "Un delito."), ("A minor offence.", "Una infracción leve."), ("Allowed if you feel fine.", "Está permitido si te encuentras bien.")],
  "It can mean prison, besides losing your licence.", "Puede acarrear prisión, además de la privación del permiso.")
Q("lw5", "law", "A 17-year-old rider is fined for riding after drinking alcohol. Who answers for the fine?", "Multan a un conductor de 17 años por circular tras beber alcohol. ¿Quién responde de la multa?",
  [("The rider, and jointly the parents or guardians.", "El conductor y, solidariamente, sus padres o tutores."), ("Nobody: minors are not fined.", "Nadie: a los menores no se les multa."),
   ("Only the bar that served the drink.", "Solo el bar que sirvió la bebida.")],
  "Same rule as for any other offence by a minor (Topic 9).", "La misma regla que para cualquier otra infracción de un menor (Tema 9).")
Q("lw6", "law", "Above which level in exhaled air is riding after drinking a crime?", "¿A partir de qué tasa en aire espirado es delito conducir tras beber?",
  [("0.60 mg/l.", "0,60 mg/l."), ("0.30 mg/l.", "0,30 mg/l."), ("1.00 mg/l.", "1,00 mg/l.")],
  "That is 1.2 g/l in blood. Riding under the influence is a crime at any level.", "Equivale a 1,2 g/l en sangre. Conducir bajo la influencia es delito con cualquier tasa.")
Q("lw7", "law", "A rider who has held the licence for 1 year gives 0.35 mg/l. How many points do they lose?", "Un conductor con el permiso desde hace 1 año da 0,35 mg/l. ¿Cuántos puntos pierde?",
  [("6.", "6."), ("4.", "4."), ("None.", "Ninguno.")],
  "New riders: over 0.30 mg/l is over twice their limit — 1,000 € and 6 points.", "Noveles: más de 0,30 mg/l es más del doble de su tasa: 1.000 € y 6 puntos.")

# ---------------------------------------------------------------- road
Q("rd1", "road", "Which surface gives the best grip?", "¿Qué superficie ofrece mejor adherencia?",
  [("Dry, clean, rough asphalt.", "Asfalto seco, limpio y rugoso."), ("Wet cobbles.", "Adoquines mojados."), ("Wet painted markings.", "Marcas viales mojadas.")],
  "Smooth, shiny or wet surfaces grip less.", "Las superficies lisas, brillantes o mojadas agarran menos.")
Q("rd2", "road", "How should you cross these rails?", "¿Cómo debes cruzar estos raíles?",
  [("Upright, as close to a right angle as possible.", "Enderezado, lo más perpendicular posible."), ("Riding along them, inside the groove.", "Circulando a lo largo de ellos, dentro de la ranura."),
   ("Leaning over and braking on them.", "Inclinado y frenando encima de ellos.")],
  "At a shallow angle the wheel can drop into the groove.", "Con poco ángulo la rueda puede meterse en la ranura.", fig=D.q_rails)
Q("rd3", "road", "It is raining and there is a pedestrian crossing ahead. What do you do?", "Llueve y hay un paso de peatones delante. ¿Qué haces?",
  [("Slow down before it and cross upright, without braking on the white stripes.", "Reduzco antes y paso enderezado, sin frenar sobre las franjas blancas."),
   ("Brake firmly on the white stripes.", "Freno con fuerza sobre las franjas blancas."), ("Speed up to cross it quickly.", "Acelero para pasarlo rápido.")],
  "Wet paint is very slippery.", "La pintura mojada es muy deslizante.", fig=D.q_wet_zebra)
Q("rd4", "road", "There is a metal cover on this wet road. What do you do?", "En esta calzada mojada hay una tapa metálica. ¿Qué haces?",
  [("Avoid it if it is safe to do so, or cross it upright without braking or leaning.", "La evito si puedo hacerlo con seguridad, o paso enderezado sin frenar ni inclinar."),
   ("Brake on it.", "Freno encima de ella."), ("Lean over it to turn.", "Me inclino encima para girar.")],
  "Wet metal has very little grip.", "El metal mojado tiene muy poca adherencia.", fig=D.q_manhole)
Q("rd5", "road", "There is loose gravel on the bend ahead. What do you do?", "Hay gravilla suelta en la curva de delante. ¿Qué haces?",
  [("Slow down before the bend and take it as upright as possible, with no sudden moves.", "Reduzco antes de la curva y la tomo lo más enderezado posible, sin movimientos bruscos."),
   ("Brake hard in the middle of the gravel.", "Freno fuerte en medio de la gravilla."), ("Lean more to get through faster.", "Me inclino más para pasar antes.")],
  "Brake before, not on, the gravel.", "Frena antes de la gravilla, no encima.", fig=D.q_gravel_bend)
Q("rd6", "road", "Where are oil and diesel stains most common?", "¿Dónde son más frecuentes las manchas de aceite y gasoil?",
  [("At roundabouts, bus stops and petrol stations.", "En glorietas, paradas de autobús y gasolineras."), ("On long motorway straights.", "En las rectas largas de autopista."), ("Only in car parks.", "Solo en los aparcamientos.")],
  "On a wet road, a rainbow sheen gives them away.", "Con el suelo mojado, los reflejos de colores las delatan.")
Q("rd7", "road", "In the rain, why are painted road markings dangerous on a moped?", "Con lluvia, ¿por qué las marcas viales son peligrosas en ciclomotor?",
  [("They are very slippery.", "Son muy deslizantes."), ("They hide potholes.", "Ocultan baches."), ("They dazzle.", "Deslumbran.")],
  "Slow down before them, cross upright and don’t brake on them.", "Reduce antes, pasa enderezado y no frenes encima.")

# ---------------------------------------------------------------- weather
Q("wt1", "weather", "When is rain most dangerous?", "¿Cuándo es más peligrosa la lluvia?",
  [("With the first drops.", "Con las primeras gotas."), ("After an hour of rain.", "Tras una hora lloviendo."), ("When it stops.", "Cuando para.")],
  "The first drops mix with dust and oil into a slippery film.", "Las primeras gotas forman con el polvo y el aceite una película deslizante.")
Q("wt2", "weather", "Where does ice usually form first?", "¿Dónde suele formarse antes el hielo?",
  [("On bridges, in shade and in dips.", "En puentes, zonas de sombra y hondonadas."), ("On sunny straights.", "En rectas soleadas."), ("On roads with heavy traffic at midday.", "En vías con mucho tráfico a mediodía.")],
  "Also near 0 °C, at night and at dawn.", "También cerca de 0 °C, de noche y al amanecer.")
Q("wt3", "weather", "In fog, why shouldn’t you use the main beam?", "Con niebla, ¿por qué no debes usar la luz de carretera?",
  [("It reflects back and dazzles you.", "Se refleja y te deslumbra."), ("It is not bright enough.", "No ilumina lo suficiente."), ("It drains the battery.", "Gasta la batería.")],
  "The mirror effect: use the dipped beam and slow down.", "Efecto espejo: usa la de cruce y reduce la velocidad.")
Q("wt4", "weather", "What does this device beside the road show?", "¿Qué indica este dispositivo junto a la carretera?",
  [("The side and the strength of the wind.", "El lado y la intensidad del viento."), ("A rest area.", "Una zona de descanso."), ("Falling rocks.", "Desprendimientos.")],
  "The P-29 sign warns of crosswind; the windsock also shows its side and strength.", "La señal P-29 avisa del viento lateral; la manga indica además su lado e intensidad.", fig=D.q_windsock)
Q("wt5", "weather", "The windsock is stretched out almost horizontal. What do you do?", "La manga de viento está casi horizontal. ¿Qué haces?",
  [("Slow down and hold the handlebar firmly: the wind is strong.", "Reduzco y sujeto el manillar con firmeza: el viento es fuerte."),
   ("Speed up to get past quickly.", "Acelero para pasar rápido."), ("Nothing: it is only for aircraft.", "Nada: es solo para aviones.")],
  "Mopeds are among the vehicles most affected by wind.", "Los ciclomotores están entre los vehículos más afectados por el viento.", fig=D.q_windsock)
Q("wt6", "weather", "What is the “screen effect” with wind?", "¿Qué es el «efecto pantalla» con viento?",
  [("A sudden change of wind as a building, tunnel or lorry blocks it or stops blocking it.", "Un cambio brusco del viento cuando un edificio, un túnel o un camión lo tapan o dejan de taparlo."),
   ("Dazzle on the visor.", "El deslumbramiento en la visera."), ("Mist on the visor.", "El vaho en la visera.")],
  "Expect a push as you pass a lorry or leave a tunnel.", "Espera un empujón al pasar un camión o salir de un túnel.")
Q("wt7", "weather", "What is aquaplaning?", "¿Qué es el aquaplaning?",
  [("The tyre floats on water and stops obeying steering and brakes.", "El neumático flota sobre el agua y deja de obedecer a la dirección y a los frenos."),
   ("Ice on the road.", "Hielo en la calzada."), ("Water splashed by another vehicle.", "Agua salpicada por otro vehículo.")],
  "Worse with too much speed, worn tyres and on two wheels.", "Peor con exceso de velocidad, neumáticos gastados y en dos ruedas.")
Q("wt8", "weather", "The road is icy. What is the best advice for a moped rider?", "La calzada tiene hielo. ¿Cuál es el mejor consejo para un conductor de ciclomotor?",
  [("Not to ride.", "No circular."), ("Ride fast to cross the ice quickly.", "Ir rápido para pasar pronto el hielo."), ("Brake firmly to test the grip.", "Frenar fuerte para probar la adherencia.")],
  "Ice is the most dangerous situation: stopping distance ×10.", "El hielo es la situación más peligrosa: distancia de detención ×10.")
