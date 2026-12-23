# -*- coding: utf-8 -*-
"""Question bank for Category AM, Topic 1 (definitions and general concepts). In every question the FIRST option is
the correct one (the page shuffles options when it shows them). Ids must be unique and must not start with "ai".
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
    "people": dict(sec=1, en="Pedestrians, drivers, owners", es="Peatones, conductores, titulares",
        recap=[("Pedestrian: on foot, not a driver; also whoever walks a cycle or a two-wheeled moped.", "Peatón: a pie, sin ser conductor; también quien lleva a pie un ciclo o un ciclomotor de dos ruedas."),
               ("Driver: handles the steering or is in charge of a vehicle or of animals.", "Conductor: maneja la dirección o va al mando de un vehículo, o lleva animales a su cargo."),
               ("In a learner vehicle, the driver is the instructor (extra controls).", "En un vehículo de autoescuela, el conductor es el profesor (mandos adicionales)."),
               ("Owner = name on the register; policyholder = signs the insurance; habitual driver = declared, with consent.", "Titular = a su nombre en el registro; tomador = contrata el seguro; conductor habitual = declarado, con su consentimiento.")],
        trap=("Calling someone who pushes a moped on foot a ‘driver’.", "Llamar «conductor» a quien empuja un ciclomotor a pie.")),
    "vehdef": dict(sec=1, en="Vehicle, motor vehicle, automóvil", es="Vehículo, vehículo de motor, automóvil",
        recap=[("Vehicle: a machine able to travel on roads or land in common use.", "Vehículo: aparato apto para circular por vías o terrenos de uso común."),
               ("Motor vehicle: has a motor, except mopeds, trams, reduced-mobility vehicles, EPAC and VMP.", "Vehículo de motor: tiene motor, salvo ciclomotores, tranvías, vehículos de movilidad reducida, EPAC y VMP."),
               ("Automóvil: motor vehicle for people, goods or towing; special vehicles excluded.", "Automóvil: vehículo de motor para personas, cosas o tracción; se excluyen los especiales."),
               ("A moped is not a motor vehicle, but still needs a permit, a plate and insurance.", "El ciclomotor no es vehículo de motor, pero necesita permiso, matrícula y seguro.")],
        trap=("Thinking a moped is a motor vehicle because it has an engine.", "Pensar que el ciclomotor es vehículo de motor porque tiene motor.")),
    "users": dict(sec=2, en="Classifying road users", es="Clasificación de usuarios",
        recap=[("Road users: pedestrians, animals and vehicles.", "Usuarios: peatones, animales y vehículos."),
               ("Vehicles: without a motor, not considered motor vehicles, motor vehicles.", "Vehículos: sin motor, no considerados de motor y de motor."),
               ("Motor vehicles: automóviles and special vehicles.", "De motor: automóviles y vehículos especiales."),
               ("Mopeds, light quadricycles, EPAC and VMP share the middle family.", "Ciclomotores, cuatriciclos ligeros, EPAC y VMP comparten la familia del medio.")],
        trap=("Putting mopeds in the motor-vehicle branch next to motorcycles.", "Poner los ciclomotores en la rama de los vehículos de motor, junto a las motos.")),
    "am": dict(sec=3, en="The AM permit", es="El permiso AM",
        recap=[("AM: mopeds of 2 and 3 wheels, light quadricycles, reduced-mobility vehicles; from 15.", "AM: ciclomotores de 2 y 3 ruedas, cuatriciclos ligeros y vehículos de movilidad reducida; desde los 15."),
               ("Code 79.02: limited to three-wheeled mopeds and light quadricycles.", "Código 79.02: limitado a ciclomotores de tres ruedas y cuatriciclos ligeros."),
               ("A1 (and so A2 and A) includes AM; B also lets you drive mopeds.", "El A1 (y por tanto A2 y A) incluye el AM; el B también permite conducir ciclomotores."),
               ("Passenger from 15 if the vehicle is approved for two. Exam: 20 questions, 2 mistakes.", "Pasajero desde los 15 si el vehículo está homologado para dos. Examen: 20 preguntas, 2 fallos.")],
        trap=("Thinking an AM holder must be 18 to carry a passenger.", "Pensar que hay que tener 18 años para llevar pasajero con el AM.")),
    "moped": dict(sec=3, en="Mopeds and light quadricycles", es="Ciclomotores y cuatriciclos ligeros",
        recap=[("Moped (2 or 3 wheels): ≤ 45 km/h and ≤ 50 cm³, or ≤ 4 kW if electric.", "Ciclomotor (2 o 3 ruedas): ≤ 45 km/h y ≤ 50 cm³, o ≤ 4 kW si es eléctrico."),
               ("Light quadricycle: ≤ 45 km/h, ≤ 2 seats, ≤ 425 kg in running order.", "Cuatriciclo ligero: ≤ 45 km/h, ≤ 2 plazas, ≤ 425 kg en orden de marcha."),
               ("Reduced-mobility vehicle: built for it, tare ≤ 350 kg, ≤ 45 km/h on the flat.", "Movilidad reducida: construido para ello, tara ≤ 350 kg, ≤ 45 km/h en llano."),
               ("Over 45 km/h or over 50 cm³: a motorcycle, not a moped.", "Más de 45 km/h o más de 50 cm³: motocicleta, no ciclomotor.")],
        trap=("Using the old light-quadricycle figure, 350 kg tare.", "Usar la cifra antigua del cuatriciclo ligero, 350 kg de tara.")),
    "nb": dict(sec=4, en="Where a moped ends", es="Dónde termina el ciclomotor",
        recap=[("EPAC: ≤ 250 W, help only while pedalling, cuts off before 25 km/h; no permit.", "EPAC: ≤ 250 W, ayuda solo al pedalear, se corta antes de 25 km/h; sin permiso."),
               ("VMP: 6–25 km/h, one place, electric; a seat only if self-balancing.", "VMP: 6–25 km/h, una plaza, eléctrico; asiento solo si es autoequilibrado."),
               ("Motorcycle: > 50 cm³ and/or > 45 km/h; with sidecar it is still a motorcycle.", "Motocicleta: > 50 cm³ y/o > 45 km/h; con sidecar sigue siendo motocicleta."),
               ("Heavy quadricycle (15 kW, 450 kg) and motor cycle (1,000 W) are motor vehicles.", "Cuatriciclo pesado (15 kW, 450 kg) y ciclo de motor (1.000 W) son vehículos de motor.")],
        trap=("Thinking the AM covers any two-wheeler up to 125 cm³.", "Pensar que el AM cubre cualquier moto de hasta 125 cm³.")),
    "masses": dict(sec=5, en="Masses", es="Masas",
        recap=[("Tare: vehicle with fuel, tools and accessories, no people, no load.", "Tara: vehículo con combustible, herramientas y accesorios, sin personas ni carga."),
               ("Mass in running order: tare + 75 kg driver.", "Masa en orden de marcha: tara + 75 kg del conductor."),
               ("Laden mass: actual mass with passengers and load.", "Masa en carga: masa real con pasajeros y carga."),
               ("MMA: the legal ceiling; the laden mass may never exceed it.", "MMA: el techo legal; la masa en carga nunca puede superarla.")],
        trap=("Counting the passengers in the tare.", "Contar a los pasajeros en la tara.")),
}

# ---------------------------------------------------------------- people
Q("pe1", "people", "A person who travels on foot along a road without being a driver is a…", "La persona que transita a pie por una vía sin ser conductor es un…",
  [("pedestrian.", "peatón."), ("road user without rights.", "usuario sin derechos."), ("passenger.", "pasajero.")],
  "On public roads or on private land in common use.", "Por vías o terrenos públicos o privados de uso común.")
Q("pe2", "people", "Your moped has broken down and you push it along with the engine off. In this situation you are…", "Tu ciclomotor se ha averiado y lo empujas con el motor apagado. En esta situación eres…",
  [("a pedestrian.", "peatón."), ("a driver.", "conductor."), ("a passenger.", "pasajero.")],
  "Whoever walks a cycle or a two-wheeled moped is a pedestrian.", "Quien conduce a pie un ciclo o un ciclomotor de dos ruedas es peatón.", fig=D.q_pushing)
Q("pe3", "people", "This person is riding a moped on a public road. Legally, they are…", "Esta persona circula montada en un ciclomotor por una vía pública. Legalmente es…",
  [("a driver.", "conductor."), ("a pedestrian, because a moped is not a motor vehicle.", "peatón, porque el ciclomotor no es vehículo de motor."), ("a user exempt from the traffic rules.", "un usuario exento de las normas de tráfico.")],
  "Whoever handles the steering or is in command of a vehicle is its driver, whatever the vehicle.", "Quien maneja la dirección o va al mando de un vehículo es su conductor, sea cual sea el vehículo.", fig=D.q_riding)
Q("pe4", "people", "During a driving lesson, who is legally the driver of the school vehicle?", "Durante una clase práctica, ¿quién es legalmente el conductor del vehículo de la autoescuela?",
  [("The instructor, who is in charge of the additional controls.", "El profesor, que está a cargo de los mandos adicionales."), ("The learner, who holds the controls.", "El alumno, que lleva los mandos."), ("Both of them equally.", "Los dos por igual.")],
  "In learner vehicles the law makes the person in charge of the additional controls the driver.", "En los vehículos de aprendizaje, la ley considera conductor a quien está a cargo de los mandos adicionales.")
Q("pe5", "people", "Someone leading a horse along a road is legally…", "Quien guía un caballo por una vía es, legalmente…",
  [("a driver.", "conductor."), ("a pedestrian.", "peatón."), ("a rider with no obligations.", "un jinete sin obligaciones.")],
  "Whoever is in charge of one or more animals counts as a driver.", "Quien tiene a su cargo uno o varios animales es conductor.")
Q("pe6", "people", "A person with a disability moving at walking pace in a motorised wheelchair is…", "Una persona con discapacidad que circula al paso en una silla de ruedas con motor es…",
  [("a pedestrian.", "peatón."), ("a moped rider.", "conductor de ciclomotor."), ("a VMP rider.", "conductor de VMP.")],
  "At walking pace, with or without a motor, a wheelchair user is a pedestrian.", "Al paso, con o sin motor, quien va en silla de ruedas es peatón.")
Q("pe7", "people", "The person in whose name a moped is entered in the vehicle register is its…", "La persona a cuyo nombre figura inscrito un ciclomotor en el registro de vehículos es su…",
  [("owner (titular).", "titular."), ("policyholder (tomador).", "tomador."), ("habitual driver.", "conductor habitual.")],
  "The titular is whoever the register names. Insurance and use can belong to other people.", "El titular es quien figura en el registro. El seguro y el uso pueden corresponder a otras personas.")
Q("pe8", "people", "Who is the ‘tomador’ of a moped’s insurance?", "¿Quién es el tomador del seguro de un ciclomotor?",
  [("The person who takes out the insurance contract.", "La persona que contrata el seguro."), ("Always the owner of the moped.", "Siempre el titular del ciclomotor."), ("Whoever rides the moped most often.", "Quien conduce el ciclomotor con más frecuencia.")],
  "The policyholder signs the contract; they need not be the owner or the rider.", "El tomador firma el contrato; no tiene por qué ser el titular ni quien conduce.")
Q("pe9", "people", "Your mother owns the moped you ride every day. To be declared its habitual driver…", "Tu madre es la titular del ciclomotor que conduces a diario. Para que te declare conductor habitual…",
  [("you must agree to it and hold a permit for that vehicle.", "debes dar tu consentimiento y tener permiso para ese vehículo."), ("you must be 18.", "debes tener 18 años."), ("the moped must first be registered in your name.", "el ciclomotor tiene que pasar antes a tu nombre.")],
  "The owner declares the habitual driver, who must consent and hold a valid permit.", "El titular declara al conductor habitual, que debe consentirlo y tener permiso en vigor.")

# ---------------------------------------------------------------- vehdef
Q("vd1", "vehdef", "Is a moped a ‘motor vehicle’ in law?", "¿Es el ciclomotor un «vehículo de motor» para la ley?",
  [("No. The law leaves mopeds out of that definition.", "No. La ley excluye a los ciclomotores de esa definición."), ("Yes, because it has an engine.", "Sí, porque tiene motor."), ("Only if it has an electric motor.", "Solo si tiene motor eléctrico.")],
  "Mopeds, trams, reduced-mobility vehicles, EPAC and VMP are not motor vehicles in law.", "Ciclomotores, tranvías, vehículos de movilidad reducida, EPAC y VMP no son vehículos de motor para la ley.")
Q("vd2", "vehdef", "Which of these is NOT a motor vehicle in law?", "¿Cuál de estos NO es un vehículo de motor para la ley?",
  [("A light quadricycle.", "Un cuatriciclo ligero."), ("A motorcycle with a sidecar.", "Una motocicleta con sidecar."), ("A heavy quadricycle.", "Un cuatriciclo pesado.")],
  "The light quadricycle is a four-wheeled moped, and mopeds are excluded.", "El cuatriciclo ligero es un ciclomotor de cuatro ruedas, y los ciclomotores están excluidos.")
Q("vd3", "vehdef", "What does the law call a ‘vehicle’?", "¿Qué es un «vehículo» para la ley?",
  [("A machine able to travel on roads or on private land in common use.", "Un aparato apto para circular por las vías o terrenos de uso común."), ("Only a machine with an engine.", "Solo un aparato con motor."), ("Only a machine with a registration plate.", "Solo un aparato con matrícula.")],
  "A bicycle, a cart and a moped are all vehicles; an engine is not needed.", "Una bicicleta, un carro y un ciclomotor son vehículos; no hace falta motor.")
Q("vd4", "vehdef", "A farm tractor is…", "Un tractor agrícola es…",
  [("a special vehicle.", "un vehículo especial."), ("an automóvil.", "un automóvil."), ("a vehicle not considered a motor vehicle.", "un vehículo no considerado de motor.")],
  "Farm machinery is a special vehicle: a motor vehicle, but not an automóvil.", "La maquinaria agrícola es vehículo especial: de motor, pero no automóvil.")
Q("vd5", "vehdef", "An automóvil carries people or goods, or tows. Which motor vehicles are NOT automóviles?", "El automóvil transporta personas o cosas, o remolca. ¿Qué vehículos de motor NO son automóviles?",
  [("Special vehicles.", "Los vehículos especiales."), ("Motorcycles.", "Las motocicletas."), ("Vans.", "Las furgonetas.")],
  "The definition of automóvil excludes special vehicles.", "La definición de automóvil excluye a los vehículos especiales.")
Q("vd6", "vehdef", "A tram is…", "Un tranvía es…",
  [("a vehicle that runs on rails and is not considered a motor vehicle.", "un vehículo que circula por raíles y no se considera de motor."), ("a special vehicle.", "un vehículo especial."), ("an automóvil.", "un automóvil.")],
  "Trams are on the list of exclusions together with mopeds.", "Los tranvías están en la lista de exclusiones junto con los ciclomotores.")
Q("vd7", "vehdef", "The law does not count a moped as a motor vehicle. Does it still need a permit, a registration plate and insurance?", "La ley no considera al ciclomotor vehículo de motor. ¿Necesita aun así permiso, matrícula y seguro?",
  [("Yes: AM permit, registration and compulsory insurance.", "Sí: permiso AM, matrícula y seguro obligatorio."), ("No, none of them.", "No, ninguno de ellos."), ("Only insurance.", "Solo el seguro.")],
  "The label ‘not a motor vehicle’ does not free a moped from the permit, the plate, the insurance or the ITV.", "La etiqueta «no es vehículo de motor» no libra al ciclomotor del permiso, la matrícula, el seguro ni la ITV.")

# ---------------------------------------------------------------- users
Q("us1", "users", "Road users are…", "Los usuarios de la vía son…",
  [("pedestrians, animals and vehicles.", "los peatones, los animales y los vehículos."), ("only vehicles.", "solo los vehículos."), ("only drivers and pedestrians.", "solo los conductores y los peatones.")],
  "Animals on the road are users too.", "Los animales en la vía también son usuarios.")
Q("us2", "users", "Mopeds belong to the family of…", "Los ciclomotores pertenecen a la familia de…",
  [("vehicles not considered motor vehicles.", "vehículos no considerados de motor."), ("motor vehicles, like motorcycles.", "vehículos de motor, como las motocicletas."), ("special vehicles.", "vehículos especiales.")],
  "They have a motor, but the law leaves them out of the motor-vehicle family.", "Tienen motor, pero la ley los deja fuera de la familia de vehículos de motor.")
Q("us3", "users", "Motor vehicles are divided into…", "Los vehículos de motor se dividen en…",
  [("automóviles and special vehicles.", "automóviles y vehículos especiales."), ("mopeds and motorcycles.", "ciclomotores y motocicletas."), ("cars and lorries.", "turismos y camiones.")],
  "Mopeds are not motor vehicles, so they are not in this split.", "Los ciclomotores no son vehículos de motor, así que no entran en esta división.")
Q("us4", "users", "A motorcycle is…", "Una motocicleta es…",
  [("an automóvil.", "un automóvil."), ("a vehicle not considered a motor vehicle.", "un vehículo no considerado de motor."), ("a special vehicle.", "un vehículo especial.")],
  "Motorcycles are motor vehicles that carry people: automóviles.", "Las motocicletas son vehículos de motor que transportan personas: automóviles.")
Q("us5", "users", "A bicycle without any motor belongs to the family of…", "Una bicicleta sin ningún motor pertenece a la familia de…",
  [("vehicles without a motor.", "vehículos sin motor."), ("vehicles not considered motor vehicles.", "vehículos no considerados de motor."), ("special vehicles.", "vehículos especiales.")],
  "Cycles move by muscle power.", "Los ciclos se mueven por el esfuerzo muscular.")
Q("us6", "users", "A trailer towed by a car is…", "Un remolque arrastrado por un turismo es…",
  [("a vehicle without a motor.", "un vehículo sin motor."), ("a special vehicle.", "un vehículo especial."), ("an automóvil.", "un automóvil.")],
  "A trailer has no propulsion of its own.", "El remolque no tiene propulsión propia.")
Q("us7", "users", "Which of these vehicles is in the same family as a moped?", "¿Cuál de estos vehículos pertenece a la misma familia que el ciclomotor?",
  [("A personal mobility vehicle (VMP).", "Un vehículo de movilidad personal (VMP)."), ("A motorcycle.", "Una motocicleta."), ("A farm tractor.", "Un tractor agrícola.")],
  "Both are vehicles with a motor that the law does not count as motor vehicles.", "Ambos son vehículos con motor que la ley no considera de motor.")

# ---------------------------------------------------------------- am
Q("am1", "am", "What is the minimum age to obtain the AM permit?", "¿Cuál es la edad mínima para obtener el permiso AM?",
  [("15 years.", "15 años."), ("16 years.", "16 años."), ("14 years.", "14 años.")],
  "The AM permit can be obtained at 15.", "El permiso AM se puede obtener con 15 años cumplidos.")
Q("am2", "am", "Which vehicles does the AM permit let you drive?", "¿Qué vehículos autoriza a conducir el permiso AM?",
  [("Mopeds of two and three wheels, light quadricycles and vehicles for people with reduced mobility.", "Ciclomotores de dos y tres ruedas, cuatriciclos ligeros y vehículos para personas de movilidad reducida."),
   ("Mopeds and motorcycles up to 125 cm³.", "Ciclomotores y motocicletas de hasta 125 cm³."), ("Only two-wheeled mopeds.", "Solo ciclomotores de dos ruedas.")],
  "Motorcycles need an A1, A2 or A licence.", "Las motocicletas exigen el permiso A1, A2 o A.")
Q("am3", "am", "Does an A1 licence let you ride a moped?", "¿El permiso A1 autoriza a conducir ciclomotores?",
  [("Yes. The A1 includes the AM.", "Sí. El A1 lleva incluido el AM."), ("No, you also need the AM.", "No, también hace falta el AM."), ("Only three-wheeled mopeds.", "Solo ciclomotores de tres ruedas.")],
  "Getting the A1 implies getting the AM, and the A2 implies the A1.", "La concesión del A1 implica la del AM, y la del A2 implica la del A1.")
Q("am4", "am", "Does someone with a B licence need the AM permit to ride a moped?", "¿Necesita el permiso AM quien tiene el permiso B para conducir un ciclomotor?",
  [("No. The B licence also lets you drive mopeds.", "No. El permiso B también autoriza a conducir ciclomotores."), ("Yes, always.", "Sí, siempre."), ("Only for two-wheeled mopeds.", "Solo para los ciclomotores de dos ruedas.")],
  "Mopeds and light quadricycles are among the vehicles of the B licence.", "Los ciclomotores y los cuatriciclos ligeros están entre los vehículos del permiso B.")
Q("am5", "am", "This licence shows category AM with code 79.02. What may its holder drive?", "Este permiso muestra la clase AM con el código 79.02. ¿Qué puede conducir su titular?",
  [("Only three-wheeled mopeds and light quadricycles.", "Solo ciclomotores de tres ruedas y cuatriciclos ligeros."), ("Any moped, of two or three wheels.", "Cualquier ciclomotor, de dos o de tres ruedas."), ("Only two-wheeled mopeds.", "Solo ciclomotores de dos ruedas.")],
  "Code 79.02 limits the AM to three-wheeled mopeds and light quadricycles.", "El código 79.02 limita el AM a ciclomotores de tres ruedas y cuatriciclos ligeros.", fig=D.q_licence_7902)
Q("am6", "am", "When may an AM permit be limited to three-wheeled mopeds and light quadricycles?", "¿Cuándo puede quedar limitado el permiso AM a ciclomotores de tres ruedas y cuatriciclos ligeros?",
  [("When the test was passed on one of those vehicles.", "Cuando la prueba se superó con uno de esos vehículos."), ("When the holder is under 16.", "Cuando el titular tiene menos de 16 años."), ("When the holder has lost points.", "Cuando el titular ha perdido puntos.")],
  "A test passed on a three-wheeler or a quadricycle does not show you can balance a two-wheeler.", "Una prueba superada con un vehículo de tres o cuatro ruedas no demuestra que sepas manejar uno de dos.")
Q("am7", "am", "With this licence (category AM only), may you ride a 125 cm³ motorcycle?", "Con este permiso (solo la clase AM), ¿puedes conducir una motocicleta de 125 cm³?",
  [("No. Motorcycles need an A1, A2 or A licence.", "No. Las motocicletas exigen el permiso A1, A2 o A."), ("Yes, outside built-up areas.", "Sí, fuera de poblado."), ("Yes, if you are over 16.", "Sí, si tienes más de 16 años.")],
  "Over 50 cm³ it is a motorcycle, whatever speed you ride at.", "Con más de 50 cm³ es una motocicleta, vayas a la velocidad que vayas.", fig=D.q_licence_am)
Q("am8", "am", "The rider is 15, holds the AM permit and the moped is approved for two. May they carry this passenger, aged 16 and wearing a helmet?", "El conductor tiene 15 años, permiso AM y el ciclomotor está homologado para dos. ¿Puede llevar a este pasajero de 16 años con casco?",
  [("Yes.", "Sí."), ("No, the rider must be 18 to carry passengers.", "No, el conductor debe tener 18 años para llevar pasajeros."), ("No, mopeds may never carry passengers.", "No, los ciclomotores nunca pueden llevar pasajeros.")],
  "The rule sets no minimum age for the rider: from 15, with the AM, you may carry a passenger if the vehicle is approved for two and the passenger meets the rules.", "La norma no fija una edad mínima del conductor: desde los 15 años, con el AM, se puede llevar pasajero si el vehículo está homologado para dos y el pasajero cumple las normas.", fig=D.q_passenger_15)
Q("am9", "am", "In the AM theory test, how many questions are there and how many mistakes may you make?", "En la prueba teórica del AM, ¿cuántas preguntas hay y cuántos fallos se permiten?",
  [("20 questions, at most 2 mistakes.", "20 preguntas, como máximo 2 fallos."), ("30 questions, at most 3 mistakes.", "30 preguntas, como máximo 3 fallos."), ("20 questions, at most 4 mistakes.", "20 preguntas, como máximo 4 fallos.")],
  "Mistakes may not exceed 10 % of the questions. The 30-question test is the common one for other licences.", "Los fallos no pueden superar el 10 % de las preguntas. La de 30 preguntas es la prueba común de otros permisos.")
Q("am10", "am", "The practical part of the AM test consists of…", "La parte práctica de la prueba del AM consiste en…",
  [("two manoeuvres in a closed circuit.", "dos maniobras en circuito cerrado."), ("a ride in town traffic.", "un recorrido por el tráfico urbano."), ("a ride on interurban roads.", "un recorrido por vías interurbanas.")],
  "Slalom between cones at low speed and riding along a narrow strip. There is no test on open roads.", "Zigzag entre jalones a velocidad reducida y circular sobre una franja estrecha. No hay prueba en vías abiertas.")

# ---------------------------------------------------------------- moped
Q("mp1", "moped", "According to its data, this vehicle is a…", "Según sus datos, este vehículo es un…",
  [("moped.", "ciclomotor."), ("motorcycle.", "motocicleta."), ("personal mobility vehicle.", "vehículo de movilidad personal.")],
  "45 km/h and 50 cm³ or less: a moped, which the AM permit covers.", "45 km/h y 50 cm³ o menos: un ciclomotor, que cubre el permiso AM.", fig=D.q_plate_49)
Q("mp2", "moped", "What is the maximum speed by construction of a moped?", "¿Cuál es la velocidad máxima por construcción de un ciclomotor?",
  [("45 km/h.", "45 km/h."), ("50 km/h.", "50 km/h."), ("25 km/h.", "25 km/h.")],
  "25 km/h is the VMP and the EPAC; 45 km/h is the moped.", "25 km/h corresponde al VMP y a la EPAC; 45 km/h, al ciclomotor.")
Q("mp3", "moped", "Up to what engine capacity can a two-wheeled moped with a combustion engine have?", "¿Hasta qué cilindrada puede tener un ciclomotor de dos ruedas con motor de combustión?",
  [("50 cm³.", "50 cm³."), ("75 cm³.", "75 cm³."), ("125 cm³.", "125 cm³.")],
  "Over 50 cm³ it becomes a motorcycle.", "Con más de 50 cm³ pasa a ser motocicleta.")
Q("mp4", "moped", "This four-wheeler has two seats, a design speed of 45 km/h and 410 kg in running order. What is it?", "Este vehículo de cuatro ruedas tiene dos plazas, 45 km/h por construcción y 410 kg en orden de marcha. ¿Qué es?",
  [("A light quadricycle, which the AM permit covers.", "Un cuatriciclo ligero, que cubre el permiso AM."), ("A heavy quadricycle.", "Un cuatriciclo pesado."), ("A car (turismo).", "Un turismo.")],
  "Two seats, 45 km/h and up to 425 kg in running order: light quadricycle.", "Dos plazas, 45 km/h y hasta 425 kg en orden de marcha: cuatriciclo ligero.", fig=D.q_plate_light_quad)
Q("mp5", "moped", "An electric two-wheeler with a rated power of 3 kW and a design speed of 45 km/h is…", "Un vehículo eléctrico de dos ruedas con 3 kW de potencia y 45 km/h por construcción es…",
  [("a moped.", "un ciclomotor."), ("a motorcycle, because it is electric.", "una motocicleta, por ser eléctrico."), ("a VMP.", "un VMP.")],
  "Electric mopeds are limited by power (4 kW) instead of engine capacity.", "En los ciclomotores eléctricos el límite es la potencia (4 kW) en lugar de la cilindrada.", fig=D.q_plate_electric)
Q("mp6", "moped", "What is the maximum power of an electric two-wheeled moped?", "¿Cuál es la potencia máxima de un ciclomotor eléctrico de dos ruedas?",
  [("4 kW.", "4 kW."), ("11 kW.", "11 kW."), ("250 W.", "250 W.")],
  "250 W is the EPAC; 11 kW is the A1 motorcycle.", "250 W es la EPAC; 11 kW, la motocicleta del A1.")
Q("mp7", "moped", "How many seats may a light quadricycle have at most, driver included?", "¿Cuántas plazas puede tener como máximo un cuatriciclo ligero, incluida la del conductor?",
  [("Two.", "Dos."), ("Four.", "Cuatro."), ("One.", "Una.")],
  "At most two seats, the driver’s included.", "Como máximo dos plazas, incluida la del conductor.")
Q("mp8", "moped", "What mass limit applies to a light quadricycle today?", "¿Qué límite de masa se aplica hoy al cuatriciclo ligero?",
  [("425 kg in running order.", "425 kg en orden de marcha."), ("350 kg tare.", "350 kg de tara."), ("550 kg MMA.", "550 kg de MMA.")],
  "Since July 2025 the rule follows EU category L6e: 425 kg in running order. 350 kg tare is the old figure.", "Desde julio de 2025 se sigue la categoría europea L6e: 425 kg en orden de marcha. 350 kg de tara es la cifra antigua.")
Q("mp9", "moped", "This vehicle was built for a person with reduced mobility: tare 300 kg, no more than 45 km/h. Which permit lets you drive it?", "Este vehículo está construido para una persona con movilidad reducida: tara de 300 kg y no más de 45 km/h. ¿Qué permiso autoriza a conducirlo?",
  [("The AM permit.", "El permiso AM."), ("None; it needs no permit.", "Ninguno; no necesita permiso."), ("Only the B licence.", "Solo el permiso B.")],
  "Vehicles for people with reduced mobility are among the AM vehicles.", "Los vehículos para personas de movilidad reducida están entre los vehículos del AM.", fig=D.q_chair_car)
Q("mp10", "moped", "A vehicle for people with reduced mobility may have a tare of no more than…", "Un vehículo para personas de movilidad reducida puede tener una tara de hasta…",
  [("350 kg.", "350 kg."), ("425 kg.", "425 kg."), ("750 kg.", "750 kg.")],
  "350 kg tare, built (not adapted) for the purpose, unable to pass 45 km/h on the flat.", "350 kg de tara, construido (no adaptado) para ello y sin poder superar 45 km/h en llano.")
Q("mp11", "moped", "A three-wheeler with symmetrical wheels, 50 cm³ and 45 km/h by construction is…", "Un vehículo de tres ruedas simétricas, con 50 cm³ y 45 km/h por construcción, es…",
  [("a three-wheeled moped.", "un ciclomotor de tres ruedas."), ("a three-wheeled vehicle (an automóvil).", "un vehículo de tres ruedas (automóvil)."), ("a motorcycle with sidecar.", "una motocicleta con sidecar.")],
  "With 45 km/h and 50 cm³ or less it stays a moped, whatever the number of wheels (two or three).", "Con 45 km/h y 50 cm³ o menos sigue siendo ciclomotor, tenga dos o tres ruedas.", fig=D.q_top_trike)
Q("mp12", "moped", "This scooter has a 50 cm³ engine but reaches 60 km/h by construction. What is it?", "Este scooter tiene un motor de 50 cm³ pero alcanza 60 km/h por construcción. ¿Qué es?",
  [("A motorcycle.", "Una motocicleta."), ("A moped, because it has 50 cm³.", "Un ciclomotor, porque tiene 50 cm³."), ("A moped, if it is ridden at 45 km/h.", "Un ciclomotor, si se conduce a 45 km/h.")],
  "Both limits must be met. Over 45 km/h by construction it is a motorcycle.", "Hay que cumplir los dos límites. Con más de 45 km/h por construcción es motocicleta.", fig=D.q_plate_60kmh)

# ---------------------------------------------------------------- nb
Q("nb1", "nb", "This bicycle has a 250 W motor that only helps while you pedal and stops before 25 km/h. What do you need to ride it?", "Esta bicicleta tiene un motor de 250 W que solo ayuda al pedalear y se corta antes de 25 km/h. ¿Qué necesitas para conducirla?",
  [("No permit.", "Ningún permiso."), ("The AM permit.", "El permiso AM."), ("Registration and compulsory insurance.", "Matrícula y seguro obligatorio.")],
  "That is a pedal-assist bicycle (EPAC): no permit, no plate, no compulsory insurance.", "Es una bicicleta de pedaleo asistido (EPAC): sin permiso, sin matrícula y sin seguro obligatorio.", fig=D.q_ebike)
Q("nb2", "nb", "This two-wheeler has 125 cm³ and reaches 100 km/h. May you ride it with the AM permit?", "Este vehículo de dos ruedas tiene 125 cm³ y alcanza 100 km/h. ¿Puedes conducirlo con el permiso AM?",
  [("No, it is a motorcycle.", "No, es una motocicleta."), ("Yes, the AM covers up to 125 cm³.", "Sí, el AM cubre hasta 125 cm³."), ("Yes, if you never go over 45 km/h.", "Sí, si no pasas de 45 km/h.")],
  "Over 50 cm³ and over 45 km/h: a motorcycle, for the A1 licence at least.", "Más de 50 cm³ y más de 45 km/h: motocicleta, como mínimo del permiso A1.", fig=D.q_plate_125)
Q("nb3", "nb", "This electric kick scooter has one place and a design speed of 25 km/h. It is a…", "Este patinete eléctrico tiene una plaza y una velocidad de diseño de 25 km/h. Es un…",
  [("personal mobility vehicle (VMP).", "vehículo de movilidad personal (VMP)."), ("moped.", "ciclomotor."), ("motor cycle.", "ciclo de motor.")],
  "One place, electric only, 6–25 km/h by design: a VMP.", "Una plaza, solo eléctrico, 6–25 km/h por diseño: un VMP.", fig=D.q_vmp)
Q("nb4", "nb", "Which design speed range defines a personal mobility vehicle (VMP)?", "¿Qué velocidad de diseño define a un vehículo de movilidad personal (VMP)?",
  [("Between 6 and 25 km/h.", "Entre 6 y 25 km/h."), ("Between 25 and 45 km/h.", "Entre 25 y 45 km/h."), ("Up to 45 km/h.", "Hasta 45 km/h.")],
  "Faster than 25 km/h it is no longer a VMP.", "Por encima de 25 km/h deja de ser un VMP.")
Q("nb5", "nb", "May a personal mobility vehicle (VMP) have a seat?", "¿Puede llevar asiento un vehículo de movilidad personal (VMP)?",
  [("Only if it has a self-balancing system.", "Solo si tiene sistema de autoequilibrado."), ("Yes, always.", "Sí, siempre."), ("Never.", "Nunca.")],
  "A seated electric two-wheeler without self-balancing is not a VMP.", "Un vehículo eléctrico con asiento y sin autoequilibrado no es un VMP.")
Q("nb6", "nb", "A two-wheeler with a sidecar has three wheels that are not symmetrical about its long axis. It is a…", "Un vehículo de dos ruedas con sidecar tiene tres ruedas asimétricas respecto a su eje longitudinal. Es una…",
  [("motorcycle.", "motocicleta."), ("three-wheeled vehicle.", "vehículo de tres ruedas."), ("three-wheeled moped.", "ciclomotor de tres ruedas.")],
  "A sidecar does not change the class: it is still a motorcycle.", "El sidecar no cambia la clase: sigue siendo una motocicleta.", fig=D.q_top_sidecar)
Q("nb7", "nb", "A three-wheeler with symmetrical wheels and a 200 cm³ engine is…", "Un vehículo de tres ruedas simétricas con motor de 200 cm³ es…",
  [("a three-wheeled vehicle, which the AM does not cover.", "un vehículo de tres ruedas, que el AM no cubre."), ("a three-wheeled moped.", "un ciclomotor de tres ruedas."), ("a motorcycle with sidecar.", "una motocicleta con sidecar.")],
  "Over 50 cm³ it is no longer a moped.", "Con más de 50 cm³ deja de ser ciclomotor.")
Q("nb8", "nb", "This four-wheeler has 15 kW, reaches 80 km/h and weighs 450 kg in running order. May you drive it with the AM permit?", "Este vehículo de cuatro ruedas tiene 15 kW, alcanza 80 km/h y pesa 450 kg en orden de marcha. ¿Puedes conducirlo con el permiso AM?",
  [("No, it is a heavy quadricycle.", "No, es un cuatriciclo pesado."), ("Yes, quadricycles are AM vehicles.", "Sí, los cuatriciclos son vehículos del AM."), ("Yes, if it has only two seats.", "Sí, si solo tiene dos plazas.")],
  "Only the light quadricycle (45 km/h, 425 kg) is an AM vehicle.", "Solo el cuatriciclo ligero (45 km/h, 425 kg) es vehículo del AM.", fig=D.q_plate_heavy_quad)
Q("nb9", "nb", "A ‘motor cycle’ (ciclo de motor, L1e-A) with a 1,000 W motor…", "Un ciclo de motor (L1e-A) con motor de 1.000 W…",
  [("is a motor vehicle and must be registered.", "es vehículo de motor y debe matricularse."), ("needs no registration, like a pedal-assist bicycle.", "no necesita matrícula, como la bicicleta de pedaleo asistido."), ("is a VMP.", "es un VMP.")],
  "It is not on the law’s list of exclusions. Since May 2026 it has its own code, 07.", "No está en la lista de exclusiones de la ley. Desde mayo de 2026 tiene su propio código, el 07.")
Q("nb10", "nb", "The motor of a pedal-assist bicycle must stop helping…", "El motor de una bicicleta de pedaleo asistido debe dejar de ayudar…",
  [("before 25 km/h, and whenever you stop pedalling.", "antes de 25 km/h y siempre que se deja de pedalear."), ("at 45 km/h.", "a los 45 km/h."), ("only when you brake.", "solo al frenar.")],
  "That is what keeps it a bicycle and not a moped.", "Eso es lo que la mantiene como bicicleta y no como ciclomotor.")
Q("nb11", "nb", "Which of these needs a driving permit?", "¿Cuál de estos vehículos necesita permiso de conducción?",
  [("A moped.", "Un ciclomotor."), ("A pedal-assist bicycle.", "Una bicicleta de pedaleo asistido."), ("A personal mobility vehicle (VMP).", "Un vehículo de movilidad personal (VMP).")],
  "Neither the EPAC nor the VMP needs a permit; the moped needs the AM.", "Ni la EPAC ni el VMP necesitan permiso; el ciclomotor necesita el AM.")
Q("nb12", "nb", "A two-wheeled motorcycle is one with an engine over 50 cm³…", "Una motocicleta de dos ruedas es la que tiene un motor de más de 50 cm³…",
  [("and/or a design speed over 45 km/h.", "y/o una velocidad por construcción superior a 45 km/h."), ("and a speed over 100 km/h.", "y una velocidad superior a 100 km/h."), ("only if it is over 125 cm³.", "solo si supera los 125 cm³.")],
  "Either condition is enough to make it a motorcycle.", "Basta con cualquiera de las dos condiciones para que sea motocicleta.")

# ---------------------------------------------------------------- masses
Q("ms1", "masses", "A moped is weighed with a full tank and its tools, with nobody on it and no luggage. That mass is its…", "Se pesa un ciclomotor con el depósito lleno y sus herramientas, sin nadie encima y sin equipaje. Esa masa es su…",
  [("tare.", "tara."), ("laden mass.", "masa en carga."), ("maximum authorised mass.", "masa máxima autorizada.")],
  "Tare: the vehicle with its fluids, tools and accessories, without people or load.", "Tara: el vehículo con sus líquidos, herramientas y accesorios, sin personas ni carga.", fig=D.q_scale_empty)
Q("ms2", "masses", "The same moped is weighed with rider, passenger and luggage. What does the scale show?", "Se pesa el mismo ciclomotor con conductor, pasajero y equipaje. ¿Qué indica la báscula?",
  [("Its laden mass.", "Su masa en carga."), ("Its tare.", "Su tara."), ("Its mass in running order.", "Su masa en orden de marcha.")],
  "The laden mass is what the vehicle weighs right now, people and load included.", "La masa en carga es lo que pesa el vehículo en ese momento, con personas y carga.", fig=D.q_scale_loaded)
Q("ms3", "masses", "The mass in running order is…", "La masa en orden de marcha es…",
  [("the tare plus 75 kg for the driver.", "la tara más 75 kg del conductor."), ("the tare plus passengers and load.", "la tara más los pasajeros y la carga."), ("the MMA minus the load.", "la MMA menos la carga.")],
  "It is the figure used for the light quadricycle’s 425 kg limit.", "Es la cifra que se usa para el límite de 425 kg del cuatriciclo ligero.")
Q("ms4", "masses", "The maximum authorised mass (MMA) is…", "La masa máxima autorizada (MMA) es…",
  [("the most the loaded vehicle may weigh to use public roads.", "lo máximo que puede pesar el vehículo cargado para circular por las vías públicas."), ("what the vehicle weighs with nobody on it.", "lo que pesa el vehículo sin nadie encima."), ("what the vehicle weighs with the driver only.", "lo que pesa el vehículo solo con el conductor.")],
  "It is a legal ceiling, not the weight at a given moment.", "Es un techo legal, no el peso en un momento dado.")
Q("ms5", "masses", "Does the tare include the passengers?", "¿Incluye la tara a los pasajeros?",
  [("No, it includes no people and no load.", "No, no incluye personas ni carga."), ("Yes, all of them.", "Sí, a todos."), ("Only the driver.", "Solo al conductor.")],
  "With the driver it is the mass in running order; with everyone, the laden mass.", "Con el conductor es la masa en orden de marcha; con todos, la masa en carga.")
Q("ms6", "masses", "Which mass does the light quadricycle’s 425 kg limit refer to?", "¿A qué masa se refiere el límite de 425 kg del cuatriciclo ligero?",
  [("Mass in running order.", "A la masa en orden de marcha."), ("Laden mass.", "A la masa en carga."), ("MMA.", "A la MMA.")],
  "Batteries of electric quadricycles are not counted.", "No se cuentan las baterías de los cuatriciclos eléctricos.")
Q("ms7", "masses", "With you and a passenger on it, your moped weighs more than its MMA. May you ride it like that?", "Contigo y un pasajero encima, tu ciclomotor pesa más que su MMA. ¿Puedes circular así?",
  [("No. The laden mass may never exceed the MMA.", "No. La masa en carga nunca puede superar la MMA."), ("Yes, inside built-up areas.", "Sí, dentro de poblado."), ("Yes, if you keep below 45 km/h.", "Sí, si no pasas de 45 km/h.")],
  "The MMA is the most the loaded vehicle may weigh on public roads.", "La MMA es lo máximo que puede pesar el vehículo cargado en las vías públicas.")
