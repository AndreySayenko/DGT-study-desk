# -*- coding: utf-8 -*-
"""Question bank for Category AM, Topic 3 (speed). In every question the FIRST option is the correct one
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
    "concept": dict(sec=1, en="Speed concepts", es="Conceptos de velocidad",
        recap=[("Maximum and minimum: the allowed range for your vehicle on that road.", "Máxima y mínima: el margen permitido a tu vehículo en esa vía."),
               ("Adequate speed: suits the conditions and lets you stop before any obstacle you can see.", "Velocidad adecuada: se adapta a las circunstancias y permite detenerse ante cualquier obstáculo visible."),
               ("Exceso de velocidad: over the limit.", "Exceso de velocidad: por encima del límite."),
               ("Velocidad excesiva: too fast for the conditions, even inside the limit.", "Velocidad excesiva: demasiado rápido para las circunstancias, aunque sea dentro del límite.")],
        trap=("Thinking that riding inside the limit is always riding at an adequate speed.", "Pensar que ir dentro del límite es siempre ir a velocidad adecuada.")),
    "limits": dict(sec=2, en="Limits out of town", es="Límites fuera de poblado",
        recap=[("Mopeds (2 or 3 wheels) and light quadricycles: 45 km/h.", "Ciclomotores (2 o 3 ruedas) y cuatriciclos ligeros: 45 km/h."),
               ("Unpaved roads: 30 km/h for every vehicle.", "Vías sin pavimentar: 30 km/h para cualquier vehículo."),
               ("Trailer: −10 % → 40.5 km/h; ≤ 50 % unladen mass, by day, nobody in it.", "Remolque: −10 % → 40,5 km/h; ≤ 50 % de la masa en vacío, de día, sin nadie dentro."),
               ("A sign above 45 does not raise your limit; a sign below 45 binds you.", "Una señal superior a 45 no sube tu límite; una inferior te obliga.")],
        trap=("Giving a light quadricycle the 70 km/h of heavy quadricycles.", "Dar al cuatriciclo ligero los 70 km/h del cuatriciclo pesado.")),
    "town": dict(sec=2, en="Limits in town", es="Límites en poblado",
        recap=[("Single platform: 20. One lane per direction: 30.", "Plataforma única: 20. Un carril por sentido: 30."),
               ("Two or more lanes per direction and travesías: 50 generic — 45 on a moped.", "Dos o más carriles por sentido y travesías: 50 genérica; 45 en ciclomotor."),
               ("Bus and reserved lanes don’t count as lanes.", "Los carriles bus y reservados no se cuentan."),
               ("Urban autopistas and autovías: closed to mopeds.", "Autopistas y autovías urbanas: prohibidas al ciclomotor.")],
        trap=("Riding a moped at 50 because the street’s limit is 50.", "Circular en ciclomotor a 50 porque el límite de la calle es 50.")),
    "adapt": dict(sec=3, en="Adequate speed", es="Velocidad adecuada",
        recap=[("Adapt to yourself, the road, the vehicle and load, the weather and the traffic.", "Adáptate a ti, a la vía, al vehículo y su carga, a la meteorología y al tráfico."),
               ("Slow down near children, schools, stopped buses, cyclists and crossings without lights.", "Modera cerca de niños, colegios, autobuses parados, ciclistas y pasos sin semáforo."),
               ("Slow down on slippery roads, to avoid splashing, at roundabouts and with poor visibility.", "Modera con pavimento deslizante, para no salpicar, en glorietas y con poca visibilidad."),
               ("Speed races on public roads: prohibited, very serious.", "Competiciones de velocidad en vías públicas: prohibidas, muy grave.")],
        trap=("Keeping the limit near a school because there is no lower sign.", "Mantener el límite junto a un colegio porque no hay señal más baja.")),
    "minimum": dict(sec=4, en="Minimum speed", es="Velocidad mínima",
        recap=[("Don’t hold others up with an abnormally low speed without reason.", "No entorpecer con velocidad anormalmente reducida sin causa justificada."),
               ("Moped on an ordinary road: minimum 22.5 km/h, even with no traffic.", "Ciclomotor en carretera convencional: mínima 22,5 km/h, aunque no haya tráfico."),
               ("Exempt: cycles, animal-drawn and special vehicles; anyone when conditions make it unsafe.", "Exentos: ciclos, tracción animal y especiales; cualquiera si las circunstancias lo impiden."),
               ("Can’t reach the minimum and risk of being hit: hazard warning lights.", "No alcanzas la mínima y hay peligro de alcance: señal de emergencia.")],
        trap=("Thinking mopeds have no minimum speed, like bicycles.", "Pensar que el ciclomotor no tiene mínima, como la bicicleta.")),
    "distance": dict(sec=5, en="Safety distance", es="Distancia de seguridad",
        recap=[("Always: enough room to stop if the vehicle in front brakes hard.", "Siempre: espacio para detenerte si el de delante frena bruscamente."),
               ("Out of town, not overtaking: also room for an overtaker to pull in.", "Fuera de poblado y sin adelantar: también hueco para que se coloque quien adelanta."),
               ("Time gap: 2 s in town, 3 s on the road, +1 s in bad conditions.", "En tiempo: 2 s en ciudad, 3 s en carretera, +1 s con malas condiciones."),
               ("Cyclist ahead in town, same lane: ≥ 5 m. Tunnels: 100 m or 4 s.", "Ciclista delante en poblado, mismo carril: ≥ 5 m. Túneles: 100 m o 4 s.")],
        trap=("Applying the 50 m rule of heavy vehicles to a moped.", "Aplicar al ciclomotor los 50 m de los vehículos pesados.")),
    "stopping": dict(sec=6, en="Stopping distance", es="Distancia de detención",
        recap=[("Stopping distance = reaction distance + braking distance.", "Distancia de detención = distancia de reacción + distancia de frenado."),
               ("Reaction time ≈ 0.75 s; alcohol, drugs, fatigue and distractions lengthen it.", "Tiempo de reacción ≈ 0,75 s; el alcohol, las drogas, la fatiga y las distracciones lo alargan."),
               ("At 45 km/h: 12.5 m each second.", "A 45 km/h: 12,5 m cada segundo."),
               ("Braking distance: double speed ×4, rain ×2, snow or ice ×10.", "Distancia de frenado: doble velocidad ×4, lluvia ×2, nieve o hielo ×10.")],
        trap=("Thinking that double the speed means double the braking distance.", "Pensar que el doble de velocidad es el doble de distancia de frenado.")),
}

# ---------------------------------------------------------------------------------------------- 1. concepts
Q("co1", "concept", "What is the ‘adequate speed’?", "¿Qué es la «velocidad adecuada»?",
  [("The one that suits the circumstances at each moment and lets you stop before any obstacle you can see.", "La que se adapta a las circunstancias de cada momento y permite detenerse ante cualquier obstáculo visible."),
   ("The maximum speed allowed on that road.", "La velocidad máxima permitida en esa vía."),
   ("Any speed between the minimum and the maximum.", "Cualquier velocidad entre la mínima y la máxima.")],
  "Being inside the limits is not enough: the adequate speed also depends on the road, the weather, the traffic, your vehicle and you.", "Estar dentro de los límites no basta: la velocidad adecuada depende también de la vía, la meteorología, el tráfico, el vehículo y tú.")
Q("co2", "concept", "You ride a moped at 40 km/h on an ordinary road in thick fog and can barely see 15 metres. Your speed is…", "Circulas en ciclomotor a 40 km/h por una carretera convencional con niebla densa y apenas ves a 15 metros. Tu velocidad es…",
  [("excessive for the conditions, although you are under the limit.", "excesiva para las circunstancias, aunque estés por debajo del límite."),
   ("adequate, because it is under 45 km/h.", "adecuada, porque es inferior a 45 km/h."),
   ("speeding (exceso de velocidad).", "un exceso de velocidad.")],
  "Velocidad excesiva can happen inside the limit: you must be able to stop within what you can see.", "La velocidad excesiva puede darse dentro del límite: debes poder detenerte dentro de lo que ves.")
Q("co3", "concept", "‘Exceso de velocidad’ means riding…", "«Exceso de velocidad» significa circular…",
  [("above the maximum speed allowed, signed or generic.", "por encima de la velocidad máxima permitida, señalizada o genérica."),
   ("too fast for the conditions, even inside the limit.", "demasiado rápido para las circunstancias, aunque sea dentro del límite."),
   ("below the minimum speed.", "por debajo de la velocidad mínima.")],
  "Exceso de velocidad = over the limit. Too fast for the conditions is velocidad excesiva.", "Exceso de velocidad = por encima del límite. Demasiado rápido para las circunstancias es velocidad excesiva.")
Q("co4", "concept", "Your speed must let you stop…", "Tu velocidad debe permitirte detenerte…",
  [("within your field of vision and before any obstacle that may appear.", "dentro de los límites de tu campo de visión y ante cualquier obstáculo que pueda presentarse."),
   ("within 100 metres, whatever the visibility.", "en 100 metros, sea cual sea la visibilidad."),
   ("only if the vehicle in front brakes gently.", "solo si el vehículo de delante frena con suavidad.")],
  "That is the test of an adequate speed: never ride faster than what you can stop in the space you see clear.", "Esa es la prueba de la velocidad adecuada: no ir nunca más rápido de lo que te permite detenerte en el espacio que ves libre.")
Q("co5", "concept", "Which of these must you take into account to choose your speed, besides the limits?", "Además de los límites, ¿qué debes tener en cuenta para elegir tu velocidad?",
  [("Your own condition, the road, the moped and its load, the weather and the traffic.", "Tu propio estado, la vía, el ciclomotor y su carga, la meteorología y el tráfico."),
   ("Only the weather.", "Solo la meteorología."),
   ("Only the speed of the vehicles around you.", "Solo la velocidad de los vehículos que te rodean.")],
  "All of them count, and the more of them are unfavourable at once, the more you must slow down.", "Cuentan todas, y cuantas más sean desfavorables a la vez, más hay que moderar la velocidad.")
Q("co6", "concept", "Excessive speed (velocidad excesiva)…", "La velocidad excesiva…",
  [("is one of the main causes of crashes and makes their consequences worse.", "es una de las principales causas de accidente y agrava sus consecuencias."),
   ("only matters on autopistas.", "solo importa en autopistas."),
   ("is not an offence if you are under the limit.", "no es infracción si vas por debajo del límite.")],
  "Riding too fast for the conditions shortens the time to react and lengthens the distance to stop.", "Ir demasiado rápido para las circunstancias reduce el tiempo para reaccionar y alarga la distancia para detenerse.")
Q("co7", "concept", "The generic limits for each vehicle and road apply…", "Los límites genéricos de cada vehículo y vía rigen…",
  [("whenever no sign sets a different limit.", "siempre que ninguna señal fije un límite distinto."),
   ("only where a sign shows them.", "solo donde una señal los indique."),
   ("only by day.", "solo de día.")],
  "Generic limits need no sign. Signs can lower them — and a sign above your vehicle’s limit does not raise it.", "Los límites genéricos no necesitan señal. Las señales pueden rebajarlos, y una señal superior al límite de tu vehículo no lo aumenta.")

# ---------------------------------------------------------------------------------------------- 2.1 out of town
Q("lm1", "limits", "What is the generic maximum speed of a two-wheeled moped on an ordinary road?", "¿Cuál es la velocidad máxima genérica de un ciclomotor de dos ruedas en una carretera convencional?",
  [("45 km/h.", "45 km/h."), ("50 km/h.", "50 km/h."), ("70 km/h.", "70 km/h.")],
  "Cycles, two- and three-wheeled mopeds and light quadricycles: 45 km/h out of town.", "Ciclos, ciclomotores de dos y tres ruedas y cuatriciclos ligeros: 45 km/h fuera de poblado.")
Q("lm2", "limits", "What is the generic maximum speed of a three-wheeled moped out of town?", "¿Cuál es la velocidad máxima genérica de un ciclomotor de tres ruedas fuera de poblado?",
  [("45 km/h, the same as a two-wheeled moped.", "45 km/h, igual que el de dos ruedas."), ("70 km/h, like three-wheeled vehicles.", "70 km/h, como los vehículos de tres ruedas."), ("40 km/h.", "40 km/h.")],
  "A three-wheeled moped is still a moped: 45 km/h. The 70 km/h is for three-wheeled motor vehicles that are not mopeds.", "Un ciclomotor de tres ruedas sigue siendo ciclomotor: 45 km/h. Los 70 km/h son para los vehículos de tres ruedas que no son ciclomotores.")
Q("lm3", "limits", "You drive the light quadricycle in the picture on an ordinary road. What is your generic maximum speed?", "Conduces el cuatriciclo ligero de la imagen por una carretera convencional. ¿Cuál es tu velocidad máxima genérica?",
  [("45 km/h.", "45 km/h."), ("70 km/h.", "70 km/h."), ("90 km/h.", "90 km/h.")],
  "Light quadricycles share the moped’s limit. The 70 km/h is for heavy quadricycles.", "El cuatriciclo ligero comparte el límite del ciclomotor. Los 70 km/h son de los cuatriciclos pesados.", fig=D.q_quad)
Q("lm4", "limits", "You ride a moped on this road. What is the highest speed you may reach?", "Circulas en ciclomotor por esta vía. ¿A qué velocidad máxima puedes circular?",
  [("45 km/h.", "45 km/h."), ("60 km/h.", "60 km/h."), ("54 km/h.", "54 km/h.")],
  "A sign above your vehicle’s generic limit does not raise it: a moped stays at 45.", "Una señal superior al límite genérico de tu vehículo no lo aumenta: el ciclomotor sigue a 45.", fig=D.q_sign60)
Q("lm5", "limits", "You ride a moped on this road. What is the highest speed you may reach?", "Circulas en ciclomotor por esta vía. ¿A qué velocidad máxima puedes circular?",
  [("30 km/h.", "30 km/h."), ("45 km/h, the moped’s generic limit.", "45 km/h, el límite genérico del ciclomotor."), ("35 km/h.", "35 km/h.")],
  "A sign lower than your generic limit binds you: 30 km/h.", "Una señal inferior a tu límite genérico te obliga: 30 km/h.", fig=D.q_sign30)
Q("lm6", "limits", "What is the maximum speed on this track without a paved surface?", "¿Cuál es la velocidad máxima por este camino sin pavimentar?",
  [("30 km/h.", "30 km/h."), ("45 km/h.", "45 km/h."), ("20 km/h.", "20 km/h.")],
  "On roads without a paved surface the maximum is 30 km/h for every vehicle.", "En las vías sin pavimentar la máxima es de 30 km/h para cualquier vehículo.", fig=D.q_unpaved)
Q("lm7", "limits", "May you ride a moped on an autovía if you keep to 45 km/h?", "¿Puedes circular en ciclomotor por una autovía si no pasas de 45 km/h?",
  [("No, mopeds may not ride on autovías at all.", "No, los ciclomotores no pueden circular por autovías."), ("Yes, on the right-hand shoulder.", "Sí, por el arcén derecho."), ("Yes, in the right-hand lane.", "Sí, por el carril derecho.")],
  "Autopistas, autovías and vías para automóviles are closed to mopeds, whatever their speed.", "Las autopistas, autovías y vías para automóviles están prohibidas a los ciclomotores, sea cual sea su velocidad.")
Q("lm8", "limits", "A moped tows a trailer like the one in the picture on an ordinary road. What is its maximum speed?", "Un ciclomotor arrastra un remolque como el de la imagen por una carretera convencional. ¿Cuál es su velocidad máxima?",
  [("40.5 km/h.", "40,5 km/h."), ("35 km/h.", "35 km/h."), ("45 km/h.", "45 km/h.")],
  "With a trailer the generic maximum drops by 10 %: 45 − 4.5 = 40.5 km/h.", "Con remolque la máxima genérica se reduce un 10 %: 45 − 4,5 = 40,5 km/h.", fig=D.q_trailer)
Q("lm9", "limits", "May a moped tow a trailer?", "¿Puede un ciclomotor arrastrar un remolque?",
  [("Yes, if it weighs no more than 50 % of the moped’s unladen mass, by day, with nobody in it.", "Sí, si no supera el 50 % de la masa en vacío del ciclomotor, de día y sin nadie dentro."),
   ("No, never.", "No, nunca."),
   ("Yes, with no conditions, if it is approved.", "Sí, sin condiciones, si está homologado.")],
  "The same rule applies to motorcycles and three-wheeled vehicles: ≤ 50 % unladen mass, by day, nobody inside, −10 % speed.", "La misma norma vale para motocicletas y vehículos de tres ruedas: ≤ 50 % de la masa en vacío, de día, sin nadie dentro y −10 % de velocidad.")
Q("lm10", "limits", "May someone travel in the trailer towed by a moped?", "¿Puede viajar alguien en el remolque que arrastra un ciclomotor?",
  [("No, never.", "No, nunca."), ("Yes, one child.", "Sí, un niño."), ("Yes, if the speed is reduced by 10 %.", "Sí, si se reduce la velocidad un 10 %.")],
  "Nobody may travel in a trailer towed by a moped, a motorcycle or a three-wheeled vehicle.", "Nadie puede viajar en el remolque de un ciclomotor, una motocicleta o un vehículo de tres ruedas.")
Q("lm11", "limits", "When are you allowed to exceed 45 km/h on a moped to overtake?", "¿Cuándo puedes superar los 45 km/h en ciclomotor para adelantar?",
  [("Never: there is no extra speed for overtaking.", "Nunca: no hay velocidad extra para adelantar."), ("When overtaking a slow vehicle, by up to 20 km/h.", "Al adelantar a un vehículo lento, hasta 20 km/h más."), ("On straight stretches with good visibility.", "En rectas con buena visibilidad.")],
  "The limit is the same during an overtake. The old extra 20 km/h was removed in 2022 and never applied to mopeds.", "El límite es el mismo durante el adelantamiento. Los antiguos 20 km/h extra se suprimieron en 2022 y nunca se aplicaron a los ciclomotores.")
Q("lm12", "limits", "Someone alters the engine of a moped so that it goes faster than 45 km/h. This is…", "Alguien manipula el motor de un ciclomotor para que supere los 45 km/h. Esto…",
  [("prohibited: the moped no longer matches its type approval.", "está prohibido: el ciclomotor deja de corresponder a su homologación."),
   ("allowed if it is only used out of town.", "está permitido si solo se usa fuera de poblado."),
   ("allowed if the rider is over 18.", "está permitido si el conductor es mayor de edad.")],
  "A moped is defined by a design top speed of no more than 45 km/h. Tampering takes it outside its approval and its papers.", "El ciclomotor se define por una velocidad máxima por construcción no superior a 45 km/h. Manipularlo lo saca de su homologación y de su documentación.")

# ---------------------------------------------------------------------------------------------- 2.2 in town
Q("ur1", "town", "In a street like this one, where road and pavement are at the same level, what is the generic speed limit?", "En una calle como esta, con calzada y acera al mismo nivel, ¿cuál es el límite genérico de velocidad?",
  [("20 km/h.", "20 km/h."), ("30 km/h.", "30 km/h."), ("10 km/h.", "10 km/h.")],
  "Single-platform streets (road and pavement level): 20 km/h.", "Vías de plataforma única de calzada y acera: 20 km/h.", fig=D.q_platform)
Q("ur2", "town", "You ride a moped along this street, with one lane in each direction and no signs. What is your maximum speed?", "Circulas en ciclomotor por esta calle, con un carril por sentido y sin señales. ¿Cuál es tu velocidad máxima?",
  [("30 km/h.", "30 km/h."), ("45 km/h.", "45 km/h."), ("50 km/h.", "50 km/h.")],
  "Urban roads with a single lane per direction: 30 km/h.", "Vías urbanas de un único carril por sentido: 30 km/h.", fig=D.q_one_lane)
Q("ur3", "town", "You ride a moped along this street, with two lanes in each direction and no signs. What is your maximum speed?", "Circulas en ciclomotor por esta calle, con dos carriles por sentido y sin señales. ¿Cuál es tu velocidad máxima?",
  [("45 km/h.", "45 km/h."), ("50 km/h.", "50 km/h."), ("30 km/h.", "30 km/h.")],
  "The street’s generic limit is 50, but a moped never goes above its 45.", "El límite genérico de la calle es 50, pero un ciclomotor nunca supera sus 45.", fig=D.q_two_lanes)
Q("ur4", "town", "What is the maximum speed of a moped in a travesía with no signs?", "¿Cuál es la velocidad máxima de un ciclomotor en una travesía sin señalizar?",
  [("45 km/h.", "45 km/h."), ("50 km/h.", "50 km/h."), ("30 km/h.", "30 km/h.")],
  "Travesías have a generic 50 km/h; on a moped you stay at 45.", "Las travesías tienen una genérica de 50 km/h; en ciclomotor te quedas en 45.")
Q("ur5", "town", "A town street has one lane for cars and a bus lane in your direction. To set the generic limit, how many lanes does it have?", "Una calle tiene en tu sentido un carril para el tráfico general y un carril bus. A efectos del límite genérico, ¿cuántos carriles tiene?",
  [("One: bus and reserved lanes don’t count, so the limit is 30 km/h.", "Uno: los carriles bus y reservados no se cuentan, así que el límite es 30 km/h."),
   ("Two, so the limit is 50 km/h.", "Dos, así que el límite es 50 km/h."),
   ("It depends on whether buses are using it.", "Depende de si lo usan los autobuses.")],
  "Lanes reserved for public transport or other users are not counted when setting the urban limit.", "Los carriles reservados al transporte público u otros usuarios no se cuentan para fijar el límite urbano.")
Q("ur6", "town", "Who may lower the generic speed limits of urban streets?", "¿Quién puede rebajar los límites genéricos de las calles?",
  [("The town council, with signs.", "El ayuntamiento, mediante señales."), ("Nobody: they are fixed by law.", "Nadie: los fija la ley."), ("Only the DGT.", "Solo la DGT.")],
  "The municipal authority may lower them with specific signs, and exceptionally raise one-lane streets to 50 km/h.", "La autoridad municipal puede rebajarlos con señalización específica y, excepcionalmente, subir a 50 km/h las calles de un carril.")
Q("ur7", "town", "A one-lane-per-direction street is signed at 50 km/h. On a moped your maximum is…", "Una calle de un carril por sentido está señalizada a 50 km/h. En ciclomotor tu máxima es…",
  [("45 km/h.", "45 km/h."), ("50 km/h.", "50 km/h."), ("30 km/h.", "30 km/h.")],
  "The sign raises the street’s limit, but never above your vehicle’s: 45.", "La señal sube el límite de la calle, pero nunca por encima del de tu vehículo: 45.")
Q("ur8", "town", "May a moped use an urban autovía if it keeps to 45 km/h?", "¿Puede un ciclomotor circular por una autovía urbana si no pasa de 45 km/h?",
  [("No, autovías are closed to mopeds in towns too.", "No, las autovías están prohibidas a los ciclomotores también en poblado."),
   ("Yes, because the limit there is 80 km/h.", "Sí, porque allí el límite es 80 km/h."),
   ("Yes, in the right-hand lane.", "Sí, por el carril derecho.")],
  "The ban on mopeds covers every autopista and autovía. Urban ones also have a 60 km/h minimum.", "La prohibición alcanza a todas las autopistas y autovías. Las urbanas tienen además una mínima de 60 km/h.")
Q("ur9", "town", "Why are speed limits in towns low?", "¿Por qué los límites de velocidad en poblado son bajos?",
  [("Because pedestrians share the space and their chance of surviving a hit falls fast as speed rises.", "Porque los peatones comparten el espacio y su probabilidad de sobrevivir a un atropello cae deprisa al aumentar la velocidad."),
   ("To reduce noise only.", "Solo para reducir el ruido."),
   ("Because town roads are always narrower.", "Porque las vías urbanas son siempre más estrechas.")],
  "At 30 km/h most pedestrians survive a hit; at 50 many die; at 80 practically none survives.", "A 30 km/h la mayoría de los peatones sobrevive a un atropello; a 50 mueren muchos; a 80 prácticamente ninguno sobrevive.")

# ---------------------------------------------------------------------------------------------- 3. adequate speed
Q("ad1", "adapt", "In this situation you must…", "En esta situación debes…",
  [("slow down and be ready to stop: children may cross in front of the bus.", "moderar la velocidad y estar preparado para detenerte: pueden cruzar niños por delante del autobús."),
   ("keep your speed and sound the horn.", "mantener la velocidad y tocar el claxon."),
   ("overtake the bus quickly before it moves off.", "adelantar rápidamente al autobús antes de que arranque.")],
  "Approaching a stopped bus, above all a school bus, you must slow down and, if necessary, stop.", "Al aproximarse a un autobús parado, sobre todo de transporte escolar, hay que moderar la velocidad y, si es preciso, detenerse.", fig=D.q_school_bus)
Q("ad2", "adapt", "What should you do after this sign?", "¿Qué debes hacer tras esta señal?",
  [("Ride at a moderate speed: children may appear on the road.", "Circular a velocidad moderada: pueden aparecer niños en la vía."),
   ("Keep the same speed: the sign is only for cars.", "Mantener la misma velocidad: la señal es solo para turismos."),
   ("Stop at the sign.", "Detenerte junto a la señal.")],
  "Near schools and places with children you must slow down even if no lower limit is signed.", "Cerca de colegios y lugares con niños hay que moderar la velocidad aunque no haya un límite inferior señalizado.", fig=D.q_children)
Q("ad3", "adapt", "There is a big puddle beside people waiting on the pavement. What should you do?", "Hay un gran charco junto a personas que esperan en la acera. ¿Qué debes hacer?",
  [("Slow down so as not to splash them.", "Moderar la velocidad para no salpicarles."),
   ("Keep your speed: splashing is not an offence.", "Mantener la velocidad: salpicar no es infracción."),
   ("Sound the horn so they step back.", "Tocar el claxon para que se aparten.")],
  "You must slow down when you could splash water, gravel or other material onto other road users.", "Hay que moderar la velocidad cuando se pueda salpicar o proyectar agua, gravilla u otras materias a los demás usuarios.", fig=D.q_puddle)
Q("ad4", "adapt", "When must you ride at a moderate speed?", "¿Cuándo debes circular a velocidad moderada?",
  [("When approaching a roundabout.", "Al aproximarte a una glorieta."), ("Only when a sign tells you to.", "Solo cuando una señal lo indique."), ("Only in towns.", "Solo en poblado.")],
  "Roundabouts, level crossings, junctions without priority and places with poor visibility all call for a moderate speed.", "Glorietas, pasos a nivel, intersecciones sin prioridad y lugares de visibilidad reducida exigen velocidad moderada.")
Q("ad5", "adapt", "You approach a pedestrian crossing without traffic lights or agents, and a pedestrian is waiting. You must…", "Te acercas a un paso de peatones sin semáforo ni agente y un peatón espera para cruzar. Debes…",
  [("slow down and, if necessary, stop.", "moderar la velocidad y, si es preciso, detenerte."),
   ("keep going: the pedestrian must wait for you.", "seguir: el peatón debe esperar a que pases."),
   ("speed up to get past before they step off.", "acelerar para pasar antes de que baje de la acera.")],
  "Unregulated pedestrian crossings are on the list of places where you must slow down.", "Los pasos de peatones no regulados están en la lista de lugares donde hay que moderar la velocidad.")
Q("ad6", "adapt", "Out of town, you come up behind a cyclist on the shoulder. What should you do with your speed?", "Fuera de poblado alcanzas a un ciclista que va por el arcén. ¿Qué debes hacer con tu velocidad?",
  [("Moderate it.", "Moderarla."), ("Keep it: the cyclist is on the shoulder.", "Mantenerla: el ciclista va por el arcén."), ("Raise it to overtake as fast as possible.", "Aumentarla para adelantarle lo antes posible.")],
  "Cycles on the road or on its shoulder are one of the situations that require a moderate speed out of town.", "Los ciclos que circulan por la calzada o por su arcén son una de las situaciones que exigen velocidad moderada fuera de poblado.")
Q("ad7", "adapt", "The sun dazzles you as you ride. What should you do?", "El sol te deslumbra mientras circulas. ¿Qué debes hacer?",
  [("Slow down and, if necessary, stop, to avoid hitting anyone in front.", "Moderar la velocidad y, si es preciso, detenerte, para no alcanzar a nadie delante."),
   ("Keep your speed and look at the edge line.", "Mantener la velocidad y mirar la línea del borde."),
   ("Speed up to get out of the sun as soon as possible.", "Acelerar para salir del sol cuanto antes.")],
  "Dazzle is on the list of situations that require a moderate speed or stopping.", "El deslumbramiento está en la lista de situaciones que exigen moderar la velocidad o detenerse.")
Q("ad8", "adapt", "Which of these makes a moped need to slow down sooner than a car?", "¿Cuál de estas cosas obliga al ciclomotor a moderar antes que un turismo?",
  [("Side wind, gravel and wet painted lines, which upset a light, narrow vehicle more.", "El viento lateral, la gravilla y las marcas viales mojadas, que afectan más a un vehículo ligero y estrecho."),
   ("Its higher top speed.", "Su mayor velocidad máxima."),
   ("Its longer reaction time.", "Su mayor tiempo de reacción.")],
  "Two wheels and little mass: the moped loses grip and balance more easily, so it needs more margin.", "Dos ruedas y poca masa: el ciclomotor pierde adherencia y equilibrio con más facilidad, así que necesita más margen.")
Q("ad9", "adapt", "Racing other riders on a public road is…", "Hacer carreras con otros conductores en una vía pública…",
  [("prohibited, and a very serious offence.", "está prohibido y es infracción muy grave."),
   ("allowed at night when there is no traffic.", "está permitido de noche si no hay tráfico."),
   ("allowed if nobody exceeds the limit.", "está permitido si nadie supera el límite.")],
  "Speed races need an authorisation and a closed area. Otherwise they are a very serious offence.", "Las competiciones de velocidad necesitan autorización y una zona acondicionada. Si no, son infracción muy grave.")
Q("ad10", "adapt", "Near a market or a school, you must ride…", "Cerca de un mercado o de un colegio debes circular…",
  [("at a moderate speed, ready to stop.", "a velocidad moderada, preparado para detenerte."),
   ("at the minimum speed of the road.", "a la velocidad mínima de la vía."),
   ("at the generic limit, if there is no sign.", "al límite genérico, si no hay señal.")],
  "Places where children or many pedestrians are likely require a moderate speed.", "Los lugares con presencia previsible de niños o de muchos peatones exigen velocidad moderada.")
Q("ad11", "adapt", "On a narrow stretch you meet an oncoming car and cannot pass each other safely. You must…", "En un tramo estrecho viene un turismo de frente y no podéis cruzaros con seguridad. Debes…",
  [("slow down and, if necessary, stop.", "moderar la velocidad y, si es preciso, detenerte."),
   ("keep your speed: mopeds have priority.", "mantener la velocidad: el ciclomotor tiene prioridad."),
   ("sound the horn and carry on.", "tocar el claxon y seguir.")],
  "When you cannot pass an oncoming vehicle safely, slow down and stop if needed.", "Cuando no puedas cruzarte con otro vehículo con seguridad, modera la velocidad y detente si hace falta.")
Q("ad12", "adapt", "On a stretch of road houses and shops open directly onto the road. What should you do?", "En un tramo, las casas y comercios tienen acceso directo a la vía. ¿Qué debes hacer?",
  [("Moderate your speed: people and vehicles may come out at any moment.", "Moderar la velocidad: pueden salir personas o vehículos en cualquier momento."),
   ("Ride close to the centre line and keep your speed.", "Circular cerca de la línea central y mantener la velocidad."),
   ("Nothing special, if there is no sign.", "Nada especial, si no hay señal.")],
  "Stretches with buildings opening directly onto the road are on the list of places to slow down.", "Los tramos con edificios de inmediato acceso a la vía están en la lista de lugares para moderar la velocidad.")

# ---------------------------------------------------------------------------------------------- 4. minimum speed
Q("mn1", "minimum", "What is the minimum speed of a moped on an ordinary road?", "¿Cuál es la velocidad mínima de un ciclomotor en una carretera convencional?",
  [("22.5 km/h, half of its generic maximum.", "22,5 km/h, la mitad de su máxima genérica."), ("It has none.", "No tiene."), ("30 km/h.", "30 km/h.")],
  "Outside autopistas and autovías the minimum is half the generic maximum for each vehicle: half of 45.", "Fuera de autopistas y autovías la mínima es la mitad de la máxima genérica de cada vehículo: la mitad de 45.")
Q("mn2", "minimum", "Does the minimum speed apply when there is no other traffic on the road?", "¿Rige la velocidad mínima cuando no hay más tráfico en la vía?",
  [("Yes, even when no other vehicles are on the road.", "Sí, aunque no circulen otros vehículos."), ("No, only if someone is behind you.", "No, solo si alguien va detrás de ti."), ("Only on autopistas.", "Solo en autopistas.")],
  "The rule says so explicitly: the minimum applies even with no other traffic.", "La norma lo dice expresamente: la mínima rige aunque no circulen otros vehículos.")
Q("mn3", "minimum", "Which of these vehicles may ride below the minimum speed without needing a reason?", "¿Cuál de estos vehículos puede circular por debajo de la mínima sin necesidad de un motivo?",
  [("A bicycle.", "Una bicicleta."), ("A moped.", "Un ciclomotor."), ("A light quadricycle.", "Un cuatriciclo ligero.")],
  "The law exempts cycles, animal-drawn vehicles and special vehicles. Mopeds are not on that list.", "La ley exime a los ciclos, los vehículos de tracción animal y los especiales. Los ciclomotores no están en esa lista.")
Q("mn4", "minimum", "Your moped cannot keep the minimum speed on a long climb and there is a risk of being hit from behind. You must…", "Tu ciclomotor no puede mantener la mínima en una cuesta larga y hay peligro de que te alcancen por detrás. Debes…",
  [("switch on the hazard warning lights.", "encender la señal de emergencia."), ("sound the horn regularly.", "tocar el claxon periódicamente."), ("switch on the rear fog light.", "encender la luz antiniebla trasera.")],
  "A vehicle that cannot reach the minimum, with a risk of being hit from behind, must use its hazard warning lights.", "Un vehículo que no puede alcanzar la mínima, con peligro de alcance, debe llevar la señal de emergencia.")
Q("mn5", "minimum", "When may a moped ride below 22.5 km/h on an ordinary road?", "¿Cuándo puede un ciclomotor circular por debajo de 22,5 km/h en una carretera convencional?",
  [("When the traffic, the vehicle or the road make a higher speed unsafe.", "Cuando las circunstancias del tráfico, del vehículo o de la vía impidan ir más rápido sin riesgo."),
   ("Whenever the rider wants, because mopeds are slow.", "Cuando el conductor quiera, porque los ciclomotores son lentos."),
   ("Only at night.", "Solo de noche.")],
  "Anyone may go below the minimum when circumstances make a higher speed unsafe: fog, a jam, a steep climb…", "Cualquiera puede ir por debajo de la mínima cuando las circunstancias impidan ir más rápido sin riesgo: niebla, un atasco, una cuesta fuerte…")
Q("mn6", "minimum", "A round blue sign with the figure 40 means…", "Una señal redonda azul con la cifra 40 significa…",
  [("minimum speed: you must go at least 40 km/h.", "velocidad mínima: debes ir al menos a 40 km/h."),
   ("recommended speed of 40 km/h.", "velocidad recomendada de 40 km/h."),
   ("maximum speed of 40 km/h.", "velocidad máxima de 40 km/h.")],
  "Blue round sign (R-411) = minimum. Red ring = maximum. Blue square = recommended.", "Señal redonda azul (R-411) = mínima. Borde rojo = máxima. Cuadrado azul = recomendada.")
Q("mn7", "minimum", "Riding at an abnormally low speed without a reason…", "Circular a velocidad anormalmente reducida sin causa justificada…",
  [("is prohibited, because it holds up other traffic.", "está prohibido, porque entorpece la circulación."),
   ("is always the safest choice on a moped.", "es siempre lo más seguro en ciclomotor."),
   ("is allowed if you ride on the shoulder.", "está permitido si circulas por el arcén.")],
  "Slow is not automatically safe: vehicles that come up fast behind you and must overtake create risk.", "Ir lento no es automáticamente seguro: los vehículos que te alcanzan deprisa y tienen que adelantarte generan riesgo.")

# ---------------------------------------------------------------------------------------------- 5. safety distance
Q("ds1", "distance", "Behind another vehicle you must leave a gap that lets you…", "Detrás de otro vehículo debes dejar una distancia que te permita…",
  [("stop without hitting it if it brakes hard.", "detenerte sin chocar con él si frena bruscamente."),
   ("overtake it at any moment.", "adelantarlo en cualquier momento."),
   ("read its number plate.", "leer su matrícula.")],
  "The safety distance depends on your speed, the grip and your brakes.", "La distancia de seguridad depende de tu velocidad, la adherencia y tus frenos.")
Q("ds2", "distance", "In town, a cyclist rides in front of you in the same lane. What is the minimum gap?", "En poblado, un ciclista circula delante de ti en el mismo carril. ¿Cuál es la distancia mínima?",
  [("5 metres.", "5 metros."), ("1.5 metres.", "1,5 metros."), ("No minimum: just enough to stop.", "No hay mínima: solo la suficiente para detenerse.")],
  "Since 1 October 2026, in town you must keep at least 5 m behind a cyclist in the same lane. The 1.5 m is the side gap for overtaking.", "Desde el 1 de octubre de 2026, en poblado hay que dejar al menos 5 m con el ciclista que va delante en el mismo carril. Los 1,5 m son la separación lateral al adelantar.", fig=D.q_cyclist)
Q("ds3", "distance", "Out of town, on a road with one lane each way, you follow a car and do not intend to overtake. Your gap must also…", "Fuera de poblado, en una vía de un carril por sentido, sigues a un turismo sin intención de adelantarlo. Tu distancia debe además…",
  [("let a vehicle that overtakes you pull in safely in front of you.", "permitir que quien te adelante se coloque delante de ti con seguridad."),
   ("be at least 50 metres.", "ser de al menos 50 metros."),
   ("be at least 100 metres.", "ser de al menos 100 metros.")],
  "Out of town, when you are not signalling to overtake, leave room for the overtaker to pull in.", "Fuera de poblado, si no señalizas tu intención de adelantar, deja hueco para que se coloque quien te adelanta.")
Q("ds4", "distance", "In which case are you NOT required to leave room for an overtaking vehicle to pull in?", "¿En qué caso NO es obligatorio dejar hueco para que se coloque un vehículo que adelanta?",
  [("Where overtaking is prohibited.", "Donde esté prohibido adelantar."), ("On an ordinary road with one lane each way.", "En una carretera convencional de un carril por sentido."), ("Out of town, by night.", "Fuera de poblado, de noche.")],
  "Not needed in town, where overtaking is banned, with more than one lane your way, or in traffic too dense to overtake.", "No hace falta en poblado, donde esté prohibido adelantar, con más de un carril en tu sentido o con tráfico tan denso que no se pueda adelantar.")
Q("ds5", "distance", "Does the rule of keeping at least 50 m out of town apply to mopeds?", "¿Se aplica a los ciclomotores la norma de mantener al menos 50 m fuera de poblado?",
  [("No, it is for vehicles over 3,500 kg or longer than 10 m.", "No, es para vehículos de más de 3.500 kg o de más de 10 m."), ("Yes, always.", "Sí, siempre."), ("Only at night.", "Solo de noche.")],
  "The fixed 50 m is for heavy or long vehicles. A moped keeps a distance that lets it stop and, out of town, lets others pull in.", "Los 50 m fijos son para vehículos pesados o largos. El ciclomotor guarda una distancia que le permita detenerse y, fuera de poblado, que otros se coloquen.")
Q("ds6", "distance", "On this ordinary road the car in front passes the lamp post. How long should it take you to reach it, at least?", "En esta carretera convencional, el turismo de delante pasa junto a la farola. ¿Cuánto deberías tardar, como mínimo, en llegar a ella?",
  [("3 seconds.", "3 segundos."), ("1 second.", "1 segundo."), ("10 seconds.", "10 segundos.")],
  "A practical gap: 2 seconds in town, 3 on the open road, at least one more in bad conditions.", "Una distancia práctica: 2 segundos en ciudad, 3 en carretera y al menos uno más con malas condiciones.", fig=D.q_post)
Q("ds7", "distance", "It is raining hard. Compared with a dry day, your gap to the vehicle in front should be…", "Llueve con fuerza. Comparada con un día seco, tu distancia con el vehículo de delante debe ser…",
  [("longer.", "mayor."), ("the same, if you ride slowly.", "la misma, si vas despacio."), ("shorter, so you can follow its tracks.", "menor, para seguir sus rodadas.")],
  "On a wet road you need more metres to stop, so the gap must grow — at least one second more.", "Con la vía mojada necesitas más metros para detenerte, así que la distancia debe crecer: al menos un segundo más.")
Q("ds8", "distance", "In a tunnel, when you are not going to overtake, what gap must you keep from the vehicle in front?", "En un túnel, cuando no vas a adelantar, ¿qué distancia debes mantener con el vehículo de delante?",
  [("At least 100 metres or 4 seconds.", "Al menos 100 metros o 4 segundos."), ("At least 50 metres.", "Al menos 50 metros."), ("At least 2 seconds.", "Al menos 2 segundos.")],
  "Tunnels and underpasses: 100 m or 4 s for every vehicle when not overtaking (150 m or 6 s for heavy ones).", "Túneles y pasos inferiores: 100 m o 4 s para cualquier vehículo si no se adelanta (150 m o 6 s los pesados).")
Q("ds9", "distance", "A car follows you far too closely, as in the picture. What should you do?", "Un turismo te sigue demasiado cerca, como en la imagen. ¿Qué debes hacer?",
  [("Increase your gap in front, signal early and brake gently.", "Aumentar tu distancia delantera, señalizar con antelación y frenar con suavidad."),
   ("Brake sharply to warn the driver.", "Frenar bruscamente para avisar al conductor."),
   ("Speed up above the limit to get away.", "Acelerar por encima del límite para alejarte.")],
  "More room in front gives you time to brake gently, so the tailgater has time to react too.", "Más espacio delante te da tiempo para frenar con suavidad, y así el que va pegado también tiene tiempo para reaccionar.", fig=D.q_tailgater)
Q("ds10", "distance", "You intend to overtake the vehicle in front. While you wait for the moment, your gap must…", "Tienes intención de adelantar al vehículo de delante. Mientras esperas el momento, tu distancia debe…",
  [("still let you stop without hitting it if it brakes hard.", "seguir permitiéndote detenerte sin chocar si frena bruscamente."),
   ("be as short as possible, to overtake sooner.", "ser lo más corta posible, para adelantar antes."),
   ("be at least 50 metres.", "ser de al menos 50 metros.")],
  "Even when you mean to overtake, you must be able to stop without hitting the vehicle in front.", "Aunque tengas intención de adelantar, debes poder detenerte sin chocar con el de delante.")

# ---------------------------------------------------------------------------------------------- 6. stopping distance
Q("st1", "stopping", "The stopping distance is…", "La distancia de detención es…",
  [("the reaction distance plus the braking distance.", "la distancia de reacción más la distancia de frenado."),
   ("the braking distance only.", "solo la distancia de frenado."),
   ("the distance covered during the reaction time.", "la distancia recorrida durante el tiempo de reacción.")],
  "From seeing the danger to stopping: first you react (still at full speed), then you brake.", "Desde que ves el peligro hasta que paras: primero reaccionas (todavía a plena velocidad) y después frenas.")
Q("st2", "stopping", "What is a typical reaction time for an alert rider?", "¿Cuál es un tiempo de reacción habitual en un conductor atento?",
  [("About 0.75 seconds.", "Unos 0,75 segundos."), ("About 3 seconds.", "Unos 3 segundos."), ("About 0.1 seconds.", "Unos 0,1 segundos.")],
  "Usually between half a second and a second; 0.75 s is the figure used.", "Normalmente entre medio segundo y un segundo; la cifra de referencia es 0,75 s.")
Q("st3", "stopping", "At 45 km/h, how many metres does a moped cover each second?", "A 45 km/h, ¿cuántos metros recorre un ciclomotor cada segundo?",
  [("12.5 metres.", "12,5 metros."), ("45 metres.", "45 metros."), ("4.5 metres.", "4,5 metros.")],
  "45 ÷ 3.6 = 12.5 m/s. With 0.75 s of reaction you ride about 9 m before the brakes start working.", "45 ÷ 3,6 = 12,5 m/s. Con 0,75 s de reacción avanzas unos 9 m antes de que los frenos empiecen a actuar.")
Q("st4", "stopping", "If you double your speed, the braking distance…", "Si duplicas la velocidad, la distancia de frenado…",
  [("becomes about four times longer.", "se hace unas cuatro veces mayor."), ("doubles.", "se duplica."), ("stays the same.", "no cambia.")],
  "Braking distance grows with the square of speed: 2 × 2 = 4.", "La distancia de frenado crece con el cuadrado de la velocidad: 2 × 2 = 4.")
Q("st5", "stopping", "On a wet road, the braking distance compared with a dry road is about…", "Con la calzada mojada, la distancia de frenado comparada con la de firme seco es aproximadamente…",
  [("double.", "el doble."), ("the same, if the tyres are new.", "la misma, si los neumáticos son nuevos."), ("half.", "la mitad.")],
  "Rain roughly doubles the braking distance.", "La lluvia duplica aproximadamente la distancia de frenado.")
Q("st6", "stopping", "After this sign the road may be covered in ice. Compared with a dry road, your braking distance may be…", "Tras esta señal la calzada puede tener hielo. Comparada con el firme seco, tu distancia de frenado puede ser…",
  [("up to ten times longer.", "hasta diez veces mayor."), ("twice as long.", "el doble."), ("the same, if you brake hard.", "la misma, si frenas con fuerza.")],
  "Snow or ice can multiply the braking distance by ten. Better not to ride at all with ice on the road.", "La nieve o el hielo pueden multiplicar por diez la distancia de frenado. Lo mejor es no circular con hielo en la calzada.", fig=D.q_ice)
Q("st7", "stopping", "Which of these makes your reaction time longer?", "¿Cuál de estas cosas aumenta tu tiempo de reacción?",
  [("Fatigue, alcohol or looking at the phone.", "La fatiga, el alcohol o mirar el móvil."), ("Riding with dipped headlights by day.", "Circular con luz de cruce de día."), ("Wearing a full-face helmet.", "Llevar casco integral.")],
  "Alcohol, drugs, some medicines, fatigue and distractions all slow your reaction.", "El alcohol, las drogas, algunos medicamentos, la fatiga y las distracciones retrasan la reacción.")
Q("st8", "stopping", "Carrying a passenger on your moped makes the braking distance…", "Llevar un pasajero en el ciclomotor hace que la distancia de frenado sea…",
  [("longer.", "mayor."), ("shorter, because there is more weight on the road.", "menor, porque hay más peso sobre la calzada."), ("the same.", "la misma.")],
  "More mass needs more metres to stop. Leave a bigger gap with a passenger or load.", "Más masa necesita más metros para detenerse. Deja más distancia con pasajero o carga.")
Q("st9", "stopping", "Which of these does NOT change the braking distance?", "¿Cuál de estas cosas NO influye en la distancia de frenado?",
  [("The colour of the moped.", "El color del ciclomotor."), ("The state of the tyres.", "El estado de los neumáticos."), ("The road surface.", "El estado del firme.")],
  "Speed, mass, tyres, brakes, surface and weather all change the braking distance; colour does not.", "La velocidad, la masa, los neumáticos, los frenos, el firme y la meteorología influyen; el color, no.")
Q("st10", "stopping", "During the reaction time your moped…", "Durante el tiempo de reacción tu ciclomotor…",
  [("keeps moving at the same speed, because you haven’t braked yet.", "sigue avanzando a la misma velocidad, porque aún no has frenado."),
   ("is already slowing down.", "ya va reduciendo la velocidad."),
   ("stays still.", "está parado.")],
  "That is why the reaction distance grows with speed: at 45 km/h, about 9 m before braking even begins.", "Por eso la distancia de reacción crece con la velocidad: a 45 km/h, unos 9 m antes de empezar a frenar.")
