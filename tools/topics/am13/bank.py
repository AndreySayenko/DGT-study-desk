# -*- coding: utf-8 -*-
"""Question bank for Category AM, Topic 13 (the moped: structure, controls, engine, maintenance, safety and
equipment). In every question the FIRST option is the correct one (the page shuffles options when it shows them).
Ids must be unique and must not start with "ai". fig= gives a question its picture (a drawing from diagrams.py),
shown above the question as in the real exam."""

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
    "structure": dict(sec=1, en="How a moped is built", es="Estructura del ciclomotor",
        recap=[("The frame carries everything: engine, transmission, wheels, brakes, suspension, steering, lights.", "El bastidor lo sostiene todo: motor, transmisión, ruedas, frenos, suspensión, dirección y alumbrado."),
               ("Scooter: engine and automatic transmission in one unit that swings with the rear wheel.", "Scooter: motor y transmisión automática en un conjunto que oscila con la rueda trasera."),
               ("Geared moped: clutch lever, gear pedal, rear-brake pedal, usually a chain.", "Con marchas: maneta de embrague, pedal de cambio, pedal de freno trasero y normalmente cadena."),
               ("Light quadricycle: four wheels, steering wheel, two pedals, belts — still a moped.", "Cuatriciclo ligero: cuatro ruedas, volante, dos pedales y cinturones; sigue siendo ciclomotor.")],
        trap=("Looking for a clutch lever on an automatic scooter.", "Buscar la maneta de embrague en un scooter automático.")),
    "controls": dict(sec=2, en="The controls", es="Los mandos",
        recap=[("Scooter: right lever front brake, left lever rear brake, throttle on the right.", "Scooter: maneta derecha freno delantero, izquierda freno trasero, acelerador a la derecha."),
               ("Geared: left hand clutch, left foot gears, right foot rear brake.", "Con marchas: mano izquierda embrague, pie izquierdo marchas, pie derecho freno trasero."),
               ("Blue lamp = main beam; red oil-can or battery lamp = act on it.", "Testigo azul = luz de carretera; testigo rojo de aceite o batería = actuar."),
               ("Two-wheeled moped: left mirror compulsory; closed quadricycle: interior and left.", "Ciclomotor de dos ruedas: espejo izquierdo obligatorio; cuatriciclo cerrado: interior e izquierdo.")],
        trap=("Thinking the right mirror is the compulsory one.", "Creer que el espejo obligatorio es el derecho.")),
    "engine": dict(sec=3, en="Engine, fuel and exhaust", es="Motor, alimentación y escape",
        recap=[("Four phases: intake, compression, explosion, exhaust; the spark plug lights the mixture.", "Cuatro fases: admisión, compresión, explosión y escape; la bujía enciende la mezcla."),
               ("Two-stroke: two piston movements, oil with the petrol (2T). Four-stroke: four, oil in the crankcase.", "Dos tiempos: dos movimientos, aceite con la gasolina (2T). Cuatro tiempos: cuatro, aceite en el cárter."),
               ("Dirty air filter: more fuel, less power, more pollution.", "Filtro de aire sucio: más consumo, menos potencia, más contaminación."),
               ("The silencer is compulsory; the catalytic converter cleans the gases.", "El silenciador es obligatorio; el catalizador depura los gases.")],
        trap=("Putting more oil in the two-stroke mixture “to protect the engine”.", "Echar más aceite a la mezcla «para proteger el motor».")),
    "lube": dict(sec=3, en="Lubrication and cooling", es="Engrase y refrigeración",
        recap=[("Oil level: engine stopped and cold, moped upright and level, between MIN and MAX.", "Nivel de aceite: motor parado y frío, ciclomotor derecho y en llano, entre MIN y MAX."),
               ("Oil change with the engine warm; used oil to a collection point.", "Cambio de aceite con el motor caliente; aceite usado al punto de recogida."),
               ("Air cooling: keep the fins and the fan clean.", "Refrigeración por aire: aletas y ventilador limpios."),
               ("Liquid cooling: level cold; never open the tank hot.", "Por líquido: nivel en frío; nunca abrir el depósito en caliente.")],
        trap=("Checking the oil on the side stand right after a ride.", "Comprobar el aceite sobre la pata de cabra nada más llegar.")),
    "elec": dict(sec=3, en="Electrics and electric mopeds", es="Sistema eléctrico y ciclomotores eléctricos",
        recap=[("The battery powers the moped with the engine stopped; the generator recharges it.", "La batería da electricidad con el motor parado; el generador la recarga."),
               ("Battery lamp on while riding: the charging fails. Top up only with distilled water.", "Testigo de batería en marcha: falla la carga. Rellenar solo con agua destilada."),
               ("Several lights fail at once: a fuse — replace it with one of the same rating.", "Fallan varias luces a la vez: un fusible; cambiarlo por otro del mismo amperaje."),
               ("Electric: up to 4 kW; maker’s charger, dry and ventilated place; range falls with cold.", "Eléctrico: hasta 4 kW; cargador del fabricante, lugar seco y ventilado; la autonomía baja con frío.")],
        trap=("Fitting a stronger fuse so it doesn’t blow again.", "Poner un fusible más fuerte para que no vuelva a fundirse.")),
    "trans": dict(sec=3, en="The transmission", es="La transmisión",
        recap=[("Scooter: a belt between two pulleys changes the ratio by itself; a centrifugal clutch.", "Scooter: una correa entre dos poleas cambia sola la relación; embrague centrífugo."),
               ("Belt and rollers: changed when the maker says; a worn belt slips or breaks.", "Correa y rodillos: se cambian cuando dice el fabricante; una correa gastada patina o se rompe."),
               ("Geared: clutch, gearbox, chain. Grease and tension the chain, always after rain.", "Con marchas: embrague, caja de cambios, cadena. Engrasar y tensar la cadena, siempre tras la lluvia."),
               ("Too slack, the chain jumps off; too tight, it wears everything.", "Muy floja, la cadena se sale; muy tensa, lo desgasta todo.")],
        trap=("Tightening the chain as hard as possible.", "Tensar la cadena al máximo.")),
    "safety": dict(sec=4, en="Active and passive safety", es="Seguridad activa y pasiva",
        recap=[("Active safety avoids the accident: tyres, brakes, suspension, steering, lights.", "La activa evita el accidente: neumáticos, frenos, suspensión, dirección y alumbrado."),
               ("Passive safety reduces the harm: on a moped, above all the helmet and your gear.", "La pasiva reduce los daños: en ciclomotor, sobre todo el casco y tu equipo."),
               ("Tyres: maker’s pressure, checked cold; change at the wear indicators; no bulges or cracks.", "Neumáticos: presión del fabricante, en frío; cambiar en los indicadores de desgaste; sin bultos ni grietas."),
               ("Brake fluid between MIN and MAX; a falling level = worn pads or a leak.", "Líquido de frenos entre MIN y MAX; si baja = pastillas gastadas o fuga.")],
        trap=("Checking the tyre pressure when the tyres are hot.", "Comprobar la presión con los neumáticos calientes.")),
    "check": dict(sec=5, en="Checks, maintenance and breakdowns", es="Comprobaciones, mantenimiento y averías",
        recap=[("Before riding: tyres, brakes, lights and horn, mirrors, fuel or charge, steering, disc lock off.", "Antes de salir: neumáticos, frenos, luces y claxon, espejos, combustible o carga, dirección, antirrobo quitado."),
               ("Follow the maker’s schedule; pass the ITV when due; check after a fall.", "Seguir el plan del fabricante; pasar la ITV cuando toque; revisar tras una caída."),
               ("Black smoke = too much fuel or too little air; bluish white = burnt oil.", "Humo negro = exceso de combustible o falta de aire; blanco azulado = aceite quemado."),
               ("White smoke on a cold start that goes away = water vapour, normal.", "Humo blanco al arrancar en frío que desaparece = vapor de agua, normal.")],
        trap=("Taking white smoke on a cold morning for a breakdown.", "Tomar por avería el humo blanco de una mañana fría.")),
    "equip": dict(sec=6, en="Accessories, spares and equipment", es="Accesorios, repuestos y equipamiento",
        recap=[("Accessories must be approved; a major change needs the ITV.", "Los accesorios deben estar homologados; una reforma importante necesita la ITV."),
               ("Tuning a moped beyond 45 km/h is an illegal modification.", "Trucar el ciclomotor por encima de 45 km/h es una reforma ilegal."),
               ("No compulsory spares or equipment on a moped or light quadricycle.", "Sin repuestos ni equipamiento obligatorios en ciclomotor o cuatriciclo ligero."),
               ("Riding for work: a high-visibility vest on. Anti-theft: steering lock, disc lock with reminder cable.", "Por trabajo: chaleco de alta visibilidad puesto. Antirrobo: bloqueo de dirección, antirrobo de disco con cable recordatorio.")],
        trap=("Thinking a moped must carry the V-16 like a car.", "Creer que el ciclomotor debe llevar la V-16 como un turismo.")),
}

# ---------------------------------------------------------------- structure
Q("sr1", "structure", "What is the frame of a moped?", "¿Qué es el bastidor de un ciclomotor?",
  [("The structure that carries all the other parts.", "La estructura que sostiene todos los demás elementos."), ("The plastic body panels.", "El carenado de plástico."),
   ("The engine casing.", "La carcasa del motor.")],
  "Engine, wheels, suspension and steering are all fixed to it.", "El motor, las ruedas, la suspensión y la dirección van fijados a él.")
Q("sr2", "structure", "On a typical scooter, the engine and the transmission…", "En un scooter típico, el motor y la transmisión…",
  [("Form one unit that swings with the rear wheel.", "Forman un conjunto que oscila con la rueda trasera."), ("Are fixed to the handlebar.", "Van fijados al manillar."),
   ("Are in the front wheel.", "Van en la rueda delantera.")],
  "On an electric moped the motor is usually in the rear wheel hub.", "En un ciclomotor eléctrico el motor suele ir en el buje de la rueda trasera.")
Q("sr3", "structure", "Does an automatic scooter have a clutch lever?", "¿Tiene un scooter automático maneta de embrague?",
  [("No: its left lever is the rear brake.", "No: su maneta izquierda es el freno trasero."), ("Yes, on the left.", "Sí, a la izquierda."), ("Yes, on the right.", "Sí, a la derecha.")],
  "Its clutch is centrifugal and works by itself.", "Su embrague es centrífugo y funciona solo.")
Q("sr4", "structure", "Which part joins the front wheel to the handlebar?", "¿Qué elemento une la rueda delantera con el manillar?",
  [("The fork.", "La horquilla."), ("The swingarm.", "El basculante."), ("The rear shock absorber.", "El amortiguador trasero.")],
  "The fork also holds the front suspension.", "La horquilla lleva además la suspensión delantera.")
Q("sr5", "structure", "What does the suspension do?", "¿Qué hace la suspensión?",
  [("Keeps the wheels on the ground and absorbs the bumps.", "Mantiene las ruedas en el suelo y absorbe los baches."), ("Makes the moped faster.", "Hace el ciclomotor más rápido."),
   ("Only makes the ride comfortable; it does not affect safety.", "Solo da comodidad; no influye en la seguridad.")],
  "A wheel that bounces off the road cannot brake or steer.", "Una rueda que rebota y pierde el suelo no puede frenar ni girar.")
Q("sr6", "structure", "A light quadricycle with a design speed of 45 km/h is…", "Un cuatriciclo ligero con velocidad máxima por construcción de 45 km/h es…",
  [("A moped.", "Un ciclomotor."), ("A motorcycle.", "Una motocicleta."), ("A car.", "Un turismo.")],
  "So it is driven with an AM licence (Topic 1).", "Por eso se conduce con el permiso AM (Tema 1).")
Q("sr7", "structure", "What does a light quadricycle usually have that a two-wheeled moped does not?", "¿Qué suele tener un cuatriciclo ligero que no tiene un ciclomotor de dos ruedas?",
  [("A steering wheel, pedals and seat belts.", "Volante, pedales y cinturones de seguridad."), ("A clutch lever.", "Una maneta de embrague."), ("A kick-start.", "Un pedal de arranque.")],
  "Its controls are like those of an automatic car.", "Sus mandos son como los de un coche automático.")

# ---------------------------------------------------------------- controls
Q("ct1", "controls", "On a scooter, which lever works the front brake?", "En un scooter, ¿qué maneta acciona el freno delantero?",
  [("The right one.", "La derecha."), ("The left one.", "La izquierda."), ("Neither: the front brake is a pedal.", "Ninguna: el freno delantero es un pedal.")],
  "The left lever works the rear brake (or both, if they are linked).", "La izquierda acciona el trasero (o los dos, si están combinados).")
Q("ct2", "controls", "Which control do you use to tell others you are going to turn?", "¿Qué mando usas para avisar a los demás de que vas a girar?",
  [("3.", "El 3."), ("1.", "El 1."), ("2.", "El 2.")],
  "The arrows are the indicators; cancel them after the turn.", "Las flechas son los intermitentes; anúlalos después del giro.", fig=D.q_switches)
Q("ct3", "controls", "On a geared moped, what do you work with your left foot?", "En un ciclomotor con marchas, ¿qué accionas con el pie izquierdo?",
  [("The gears.", "Las marchas."), ("The rear brake.", "El freno trasero."), ("The clutch.", "El embrague.")],
  "The right foot works the rear brake; the clutch is the left lever.", "El pie derecho acciona el freno trasero; el embrague es la maneta izquierda.")
Q("ct4", "controls", "On a geared moped, the left lever is…", "En un ciclomotor con marchas, la maneta izquierda es…",
  [("The clutch.", "El embrague."), ("The rear brake.", "El freno trasero."), ("The front brake.", "El freno delantero.")],
  "Unlike on a scooter, where it is the rear brake.", "A diferencia del scooter, donde es el freno trasero.")
Q("ct5", "controls", "What is control 1 for?", "¿Para qué sirve el mando 1?",
  [("To stop the engine quickly, for example after a fall.", "Para parar el motor rápidamente, por ejemplo tras una caída."), ("To start the engine.", "Para arrancar el motor."),
   ("To switch on the main beam.", "Para encender la luz de carretera.")],
  "It is the engine stop switch; the round button is the starter.", "Es el interruptor de paro del motor; el botón redondo es el de arranque.", fig=D.q_kill_switch)
Q("ct6", "controls", "In this light quadricycle, which pedal is the brake?", "En este cuatriciclo ligero, ¿qué pedal es el freno?",
  [("1.", "El 1."), ("2.", "El 2."), ("Neither: it brakes with a lever.", "Ninguno: frena con una palanca.")],
  "The wide pedal on the left is the brake; the narrow one on the right, the accelerator.", "El pedal ancho de la izquierda es el freno; el estrecho de la derecha, el acelerador.", fig=D.q_quad_pedals)
Q("ct7", "controls", "In an automatic light quadricycle, which foot works the brake?", "En un cuatriciclo ligero automático, ¿con qué pie se acciona el freno?",
  [("The right foot, which also works the accelerator.", "Con el derecho, que también acciona el acelerador."), ("The left foot.", "Con el izquierdo."), ("Either, as you like.", "Con cualquiera, a tu gusto.")],
  "One foot for both pedals, so you don’t press both at once.", "Un solo pie para los dos pedales, para no pisar los dos a la vez.")
Q("ct8", "controls", "This blue lamp is lit on your dashboard. What does it tell you?", "En tu cuadro está encendido este testigo azul. ¿Qué te indica?",
  [("The main beam is on.", "Que la luz de carretera está encendida."), ("An indicator is on.", "Que un intermitente está activado."), ("The battery is not charging.", "Que la batería no carga.")],
  "Dip it when you meet or follow other road users.", "Cámbiala a cruce al cruzarte con otros o al seguirlos.", fig=D.q_main_beam)
Q("ct9", "controls", "A green lamp keeps flashing on your dashboard after you have turned. What do you do?", "Después de girar, un testigo verde sigue parpadeando en tu cuadro. ¿Qué haces?",
  [("Cancel the indicator.", "Anular el intermitente."), ("Stop and check the oil.", "Parar y comprobar el aceite."), ("Nothing: it shows the lights are on.", "Nada: indica que las luces están encendidas.")],
  "A forgotten indicator misleads the others.", "Un intermitente olvidado confunde a los demás.")
Q("ct10", "controls", "Which mirror must a two-wheeled moped have at least?", "¿Qué espejo debe llevar como mínimo un ciclomotor de dos ruedas?",
  [("1, the left one.", "El 1, el izquierdo."), ("2, the right one.", "El 2, el derecho."), ("Neither: mirrors are optional.", "Ninguno: los espejos son opcionales.")],
  "The right one is optional, but very useful.", "El derecho es opcional, pero muy útil.", fig=D.q_mirrors)
Q("ct11", "controls", "Which mirrors must a light quadricycle with a closed body have?", "¿Qué espejos debe llevar un cuatriciclo ligero con carrocería cerrada?",
  [("An interior one and a left one.", "Uno interior y otro izquierdo."), ("Only a right one.", "Solo uno derecho."), ("None.", "Ninguno.")],
  "Like a small car.", "Como un coche pequeño.")
Q("ct12", "controls", "When do you adjust the mirrors?", "¿Cuándo regulas los espejos?",
  [("Sitting on the moped, stopped, before setting off.", "Sentado en el ciclomotor, parado, antes de salir."), ("While riding, on a straight.", "En marcha, en una recta."),
   ("Standing beside the moped.", "De pie junto al ciclomotor.")],
  "Only in your riding position do they show what you need to see.", "Solo en tu postura de conducción muestran lo que necesitas ver.")

# ---------------------------------------------------------------- engine
Q("en1", "engine", "In a two-stroke engine, the four phases take…", "En un motor de dos tiempos, las cuatro fases se hacen en…",
  [("Two movements of the piston.", "Dos movimientos del pistón."), ("Four movements of the piston.", "Cuatro movimientos del pistón."), ("One movement of the piston.", "Un movimiento del pistón.")],
  "A four-stroke needs four.", "Un cuatro tiempos necesita cuatro.")
Q("en2", "engine", "What is the right order of the engine’s phases?", "¿Cuál es el orden correcto de las fases del motor?",
  [("Intake, compression, explosion, exhaust.", "Admisión, compresión, explosión y escape."), ("Compression, intake, exhaust, explosion.", "Compresión, admisión, escape y explosión."),
   ("Explosion, intake, compression, exhaust.", "Explosión, admisión, compresión y escape.")],
  "The mixture comes in, is squeezed, burns and goes out.", "La mezcla entra, se comprime, se quema y sale.")
Q("en3", "engine", "Your moped has a two-stroke engine without a separate oil tank. What goes into the fuel tank?", "Tu ciclomotor tiene un motor de dos tiempos sin depósito de aceite aparte. ¿Qué va en el depósito de combustible?",
  [("Petrol mixed with two-stroke oil, in the proportion the maker gives.", "Gasolina mezclada con aceite de dos tiempos, en la proporción que indica el fabricante."),
   ("Only petrol: the oil goes in the crankcase.", "Solo gasolina: el aceite va en el cárter."), ("Petrol with as much oil as possible, to protect the engine.", "Gasolina con todo el aceite posible, para proteger el motor.")],
  "Too little oil seizes the engine; too much makes smoke and dirt.", "Poco aceite gripa el motor; demasiado hace humo y suciedad.", fig=D.q_two_stroke_mix)
Q("en4", "engine", "In a four-stroke engine, where is the oil?", "En un motor de cuatro tiempos, ¿dónde está el aceite?",
  [("In the crankcase.", "En el cárter."), ("Mixed with the petrol.", "Mezclado con la gasolina."), ("In the radiator.", "En el radiador.")],
  "A pump sends it round the engine; the tank holds only petrol.", "Una bomba lo reparte por el motor; el depósito lleva solo gasolina.")
Q("en5", "engine", "What lights the mixture of air and petrol in a moped engine?", "¿Qué enciende la mezcla de aire y gasolina en el motor de un ciclomotor?",
  [("The spark plug.", "La bujía."), ("The battery.", "La batería."), ("The exhaust.", "El escape.")],
  "A worn plug makes starting hard and raises consumption.", "Una bujía gastada dificulta el arranque y aumenta el consumo.")
Q("en6", "engine", "What is the largest engine a petrol moped can have?", "¿Cuál es la cilindrada máxima de un ciclomotor de gasolina?",
  [("50 cm³.", "50 cm³."), ("125 cm³.", "125 cm³."), ("75 cm³.", "75 cm³.")],
  "And 45 km/h at most by design.", "Y 45 km/h como máximo por construcción.")
Q("en7", "engine", "What can happen if a two-stroke engine runs without oil?", "¿Qué puede ocurrir si un motor de dos tiempos funciona sin aceite?",
  [("It can seize.", "Puede griparse."), ("It runs better.", "Funciona mejor."), ("Nothing: two-strokes need no oil.", "Nada: los dos tiempos no necesitan aceite.")],
  "The piston sticks in the cylinder: the rear wheel can lock.", "El pistón se agarra al cilindro y la rueda trasera puede bloquearse.")
Q("en8", "engine", "A dirty air filter makes the engine…", "Un filtro de aire sucio hace que el motor…",
  [("Use more fuel and pollute more.", "Consuma más y contamine más."), ("Use less fuel.", "Consuma menos."), ("Run cooler.", "Funcione más frío.")],
  "Clean or change it as the maker says — more often with dust.", "Límpialo o cámbialo según el fabricante, más a menudo con polvo.")
Q("en9", "engine", "May you ride with the silencer taken off the exhaust?", "¿Puedes circular con el silenciador quitado del escape?",
  [("No: riding with an open exhaust is prohibited.", "No: está prohibido circular con escape libre."), ("Yes, out of town.", "Sí, fuera de poblado."), ("Yes, if the moped is old.", "Sí, si el ciclomotor es antiguo.")],
  "The silencer is compulsory.", "El silenciador es obligatorio.")
Q("en10", "engine", "What does the catalytic converter do?", "¿Qué hace el catalizador?",
  [("It cleans the exhaust gases.", "Depura los gases de escape."), ("It raises the power.", "Aumenta la potencia."), ("It cools the engine.", "Refrigera el motor.")],
  "It is part of the exhaust.", "Forma parte del escape.")

# ---------------------------------------------------------------- lube
Q("lu1", "lube", "You check the oil of your four-stroke moped and see this. What do you do?", "Compruebas el aceite de tu ciclomotor de cuatro tiempos y ves esto. ¿Qué haces?",
  [("Top up with the oil the maker says, to between MIN and MAX.", "Añadir el aceite que indica el fabricante, hasta quedar entre MIN y MAX."), ("Nothing: the level is fine.", "Nada: el nivel es correcto."),
   ("Fill it above MAX, to be safe.", "Llenarlo por encima del MAX, por si acaso.")],
  "Below MIN the engine is short of oil; above MAX is also wrong.", "Por debajo del MIN falta aceite; por encima del MAX tampoco es correcto.", fig=D.q_dipstick)
Q("lu2", "lube", "How do you check the oil level of a four-stroke moped?", "¿Cómo compruebas el nivel de aceite de un ciclomotor de cuatro tiempos?",
  [("Engine stopped and cold, moped upright and level.", "Con el motor parado y frío y el ciclomotor derecho y en llano."), ("With the engine running, on the side stand.", "Con el motor en marcha, sobre la pata de cabra."),
   ("Right after a long ride, leaning on the side stand.", "Nada más terminar un viaje largo, apoyado en la pata de cabra.")],
  "On the centre stand, so the reading is right.", "Sobre el caballete, para que la lectura sea correcta.")
Q("lu3", "lube", "When is the oil best changed?", "¿Cuándo es mejor cambiar el aceite?",
  [("With the engine warm, as the oil flows out better.", "Con el motor caliente, porque el aceite sale mejor."), ("With the engine running.", "Con el motor en marcha."),
   ("Only when the oil lamp comes on.", "Solo cuando se enciende el testigo del aceite.")],
  "And as often as the maker’s schedule says.", "Y con la frecuencia que indique el plan del fabricante.")
Q("lu4", "lube", "Your scooter has a two-stroke engine with a separate oil tank, and this red lamp comes on. What does it tell you?", "Tu scooter tiene un motor de dos tiempos con depósito de aceite aparte y se enciende este testigo rojo. ¿Qué te indica?",
  [("Little oil is left in the tank: top it up.", "Que queda poco aceite en el depósito: rellénalo."), ("It is time to change the gearbox oil.", "Que toca cambiar el aceite de la caja de cambios."),
   ("The main beam is on.", "Que la luz de carretera está encendida.")],
  "Use two-stroke (2T) oil; without it the engine seizes.", "Usa aceite de dos tiempos (2T); sin él el motor se gripa.", fig=D.q_oil_light)
Q("lu5", "lube", "What do you do with used engine oil?", "¿Qué haces con el aceite usado del motor?",
  [("Take it to a collection point.", "Llevarlo a un punto de recogida."), ("Pour it down the drain with plenty of water.", "Tirarlo al desagüe con mucha agua."), ("Put it in the rubbish.", "Tirarlo a la basura.")],
  "It is highly polluting.", "Es muy contaminante.")
Q("lu6", "lube", "The fins of your air-cooled engine are covered in mud. What can happen if you ride like this?", "Las aletas de tu motor refrigerado por aire están cubiertas de barro. ¿Qué puede ocurrir si circulas así?",
  [("The engine overheats.", "Que el motor se caliente en exceso."), ("The engine uses less fuel.", "Que el motor consuma menos."), ("Nothing: the fins are only decoration.", "Nada: las aletas son decorativas.")],
  "The air must flow past the fins to cool the cylinder.", "El aire tiene que pasar por las aletas para refrigerar el cilindro.", fig=D.q_fins)
Q("lu7", "lube", "The engine is hot and the coolant tank is steaming. What must you never do now?", "El motor está caliente y el depósito de refrigerante echa vapor. ¿Qué no debes hacer nunca ahora?",
  [("Open the cap of the tank.", "Abrir el tapón del depósito."), ("Wait for the engine to cool.", "Esperar a que el motor se enfríe."), ("Switch the engine off.", "Apagar el motor.")],
  "The hot liquid is under pressure and can scald you.", "El líquido caliente está a presión y puede quemarte.", fig=D.q_radiator_hot)
Q("lu8", "lube", "When do you check the coolant level?", "¿Cuándo compruebas el nivel del líquido refrigerante?",
  [("With the engine cold.", "Con el motor frío."), ("With the engine hot, at high revs.", "Con el motor caliente y muy revolucionado."), ("Never: it cannot run low.", "Nunca: no puede bajar.")],
  "Between MIN and MAX in the expansion tank.", "Entre MIN y MAX en el vaso de expansión.")
Q("lu9", "lube", "How is an air-cooled moped engine cooled?", "¿Cómo se refrigera el motor de un ciclomotor refrigerado por aire?",
  [("By the air passing its fins, on scooters helped by a fan.", "Con el aire que pasa por sus aletas, ayudado en los scooters por un ventilador."), ("By coolant in a radiator.", "Con líquido en un radiador."),
   ("Only by the fuel.", "Solo con el combustible.")],
  "Keep the fins and the fan’s grille clean.", "Mantén limpias las aletas y la rejilla del ventilador.")
Q("lu10", "lube", "On a four-stroke moped, the red oil-can lamp comes on while you ride. What do you do?", "En un ciclomotor de cuatro tiempos se enciende en marcha el testigo rojo de la aceitera. ¿Qué haces?",
  [("Stop safely, switch off and check the oil.", "Parar con seguridad, apagar el motor y comprobar el aceite."), ("Keep riding to the next town.", "Seguir hasta el próximo pueblo."),
   ("Rev the engine to raise the pressure.", "Acelerar para subir la presión.")],
  "Low oil pressure can wreck the engine.", "La falta de presión de aceite puede destrozar el motor.")

# ---------------------------------------------------------------- elec
Q("el1", "elec", "What gives the moped electricity when the engine is stopped?", "¿Qué da electricidad al ciclomotor con el motor parado?",
  [("The battery.", "La batería."), ("The generator.", "El generador."), ("The spark plug.", "La bujía.")],
  "With the engine running, the generator recharges it.", "Con el motor en marcha, el generador la recarga.")
Q("el2", "elec", "This red lamp comes on while you ride. What does it mean?", "Mientras circulas se enciende este testigo rojo. ¿Qué significa?",
  [("The battery is not being charged: have it checked.", "Que la batería no se está cargando: hazlo revisar."), ("The battery is fully charged.", "Que la batería está cargada del todo."),
   ("The headlight bulb has blown.", "Que se ha fundido la lámpara del faro.")],
  "If you carry on, the battery will run flat.", "Si sigues, la batería se agotará.", fig=D.q_battery_light)
Q("el3", "elec", "A battery that is not maintenance-free is topped up with…", "Una batería que no es sin mantenimiento se rellena con…",
  [("Distilled water.", "Agua destilada."), ("Tap water.", "Agua del grifo."), ("Brake fluid.", "Líquido de frenos.")],
  "Keep its terminals clean and tight too.", "Mantén también sus bornes limpios y apretados.")
Q("el4", "elec", "Several lights stop working at the same time. What is the likely cause?", "Dejan de funcionar varias luces a la vez. ¿Cuál es la causa probable?",
  [("A blown fuse.", "Un fusible fundido."), ("A worn tyre.", "Un neumático gastado."), ("Low oil.", "Poco aceite.")],
  "One bulb fails on its own; several together point to a fuse.", "Una lámpara falla sola; varias a la vez apuntan a un fusible.")
Q("el5", "elec", "You replace a blown fuse. With which one?", "Cambias un fusible fundido. ¿Por cuál?",
  [("One of the same rating.", "Por otro del mismo amperaje."), ("A stronger one, so it doesn’t blow again.", "Por uno más fuerte, para que no vuelva a fundirse."), ("A piece of wire.", "Por un trozo de cable.")],
  "A stronger fuse no longer protects the circuit. If it blows again, have it checked.", "Uno más fuerte ya no protege el circuito. Si vuelve a fundirse, hazlo revisar.")
Q("el6", "elec", "How should you charge your electric moped?", "¿Cómo debes cargar tu ciclomotor eléctrico?",
  [("With the maker’s charger, in a dry, ventilated place.", "Con el cargador del fabricante, en un lugar seco y ventilado."), ("With any charger whose plug fits.", "Con cualquier cargador cuyo conector encaje."),
   ("Covered with a blanket, so the battery stays warm.", "Tapado con una manta, para que la batería no se enfríe.")],
  "Away from heat and from anything that burns.", "Lejos del calor y de materiales que ardan.", fig=D.q_ev_charge)
Q("el7", "elec", "On a cold day, the range of your electric moped…", "En un día frío, la autonomía de tu ciclomotor eléctrico…",
  [("Falls.", "Baja."), ("Rises.", "Sube."), ("Stays the same.", "No cambia.")],
  "Speed, weight and hills also reduce it.", "La velocidad, el peso y las cuestas también la reducen.")
Q("el8", "elec", "What is the maximum power of an electric moped?", "¿Cuál es la potencia máxima de un ciclomotor eléctrico?",
  [("4 kW.", "4 kW."), ("11 kW.", "11 kW."), ("15 kW.", "15 kW.")],
  "Above that it is no longer a moped (Topic 1).", "Por encima ya no es un ciclomotor (Tema 1).")
Q("el9", "elec", "After a fall, your electric moped’s battery is swollen. What do you do?", "Tras una caída, la batería de tu ciclomotor eléctrico está hinchada. ¿Qué haces?",
  [("Don’t use or charge it; have it checked.", "No usarla ni cargarla; hacerla revisar."), ("Charge it fully to test it.", "Cargarla del todo para probarla."), ("Use it as long as it works.", "Usarla mientras funcione.")],
  "A damaged battery can catch fire.", "Una batería dañada puede incendiarse.")
Q("el10", "elec", "Why must you take extra care near pedestrians on an electric moped?", "¿Por qué debes extremar la precaución cerca de peatones en un ciclomotor eléctrico?",
  [("They may not hear you coming.", "Porque pueden no oírte llegar."), ("Electric mopeds brake worse.", "Porque los eléctricos frenan peor."), ("Electric mopeds have no horn.", "Porque los eléctricos no tienen claxon.")],
  "It makes almost no noise.", "Apenas hace ruido.")

# ---------------------------------------------------------------- trans
Q("tr1", "trans", "How does a scooter’s automatic transmission change the ratio?", "¿Cómo cambia la relación la transmisión automática de un scooter?",
  [("By itself, with a belt between two pulleys.", "Sola, con una correa entre dos poleas."), ("With a gear pedal.", "Con un pedal de cambio."), ("With a clutch lever.", "Con una maneta de embrague.")],
  "It is called the variator (variador).", "Se llama variador.")
Q("tr2", "trans", "What engages a scooter’s centrifugal clutch?", "¿Qué hace que conecte el embrague centrífugo de un scooter?",
  [("The engine revs as they rise.", "Las vueltas del motor al subir."), ("The left lever.", "La maneta izquierda."), ("The side stand.", "La pata de cabra.")],
  "At idle it is disengaged and the scooter stays still.", "Al ralentí está desconectado y el scooter no avanza.")
Q("tr3", "trans", "You have ridden your geared moped in the rain and its chain looks like this. What should you do?", "Has circulado con lluvia en tu ciclomotor con marchas y la cadena está así. ¿Qué debes hacer?",
  [("Clean and grease the chain and check its tension.", "Limpiar y engrasar la cadena y comprobar su tensión."), ("Nothing: the rain has cleaned it.", "Nada: la lluvia la ha limpiado."),
   ("Tighten it as hard as possible.", "Tensarla al máximo.")],
  "Always after riding in the rain.", "Siempre después de circular con lluvia.", fig=D.q_chain_dry)
Q("tr4", "trans", "A chain that is too slack…", "Una cadena demasiado floja…",
  [("Can jump off the sprockets.", "Puede salirse de los piñones."), ("Lasts longer.", "Dura más."), ("Makes the moped faster.", "Hace el ciclomotor más rápido.")],
  "Keep the slack the owner’s manual gives.", "Mantén la holgura que indica el manual.")
Q("tr5", "trans", "A chain that is too tight…", "Una cadena demasiado tensa…",
  [("Wears the chain, the sprockets and the bearings faster.", "Desgasta antes la cadena, los piñones y los rodamientos."), ("Can never come off, so it is best.", "No se sale nunca, así que es lo mejor."),
   ("Saves fuel.", "Ahorra combustible.")],
  "Neither too slack nor too tight.", "Ni muy floja ni muy tensa.")
Q("tr6", "trans", "How much slack should your moped’s chain have?", "¿Cuánta holgura debe tener la cadena de tu ciclomotor?",
  [("What the owner’s manual says.", "La que indica el manual."), ("None at all.", "Ninguna."), ("As much as possible.", "Toda la posible.")],
  "Each moped has its own figure.", "Cada ciclomotor tiene su propia cifra.")
Q("tr7", "trans", "The engine revs up but your scooter barely moves. What is the likely cause?", "El motor sube de vueltas pero tu scooter apenas avanza. ¿Cuál es la causa probable?",
  [("The belt or the clutch slips.", "Patina la correa o el embrague."), ("The tyres have too much pressure.", "Los neumáticos tienen demasiada presión."), ("The battery is flat.", "La batería está descargada.")],
  "Have the transmission checked.", "Haz revisar la transmisión.")
Q("tr8", "trans", "When is a scooter’s transmission belt replaced?", "¿Cuándo se cambia la correa de transmisión de un scooter?",
  [("When the maker’s schedule says.", "Cuando lo indica el plan del fabricante."), ("Only when it breaks.", "Solo cuando se rompe."), ("Never: it lasts as long as the scooter.", "Nunca: dura lo que el scooter.")],
  "A worn belt slips or breaks.", "Una correa gastada patina o se rompe.")

# ---------------------------------------------------------------- safety
Q("sa1", "safety", "Your tyre has this bulge on its sidewall. May you ride with it?", "Tu neumático tiene este bulto en el flanco. ¿Puedes circular con él?",
  [("No: change it before riding.", "No: cámbialo antes de circular."), ("Yes, slowly.", "Sí, despacio."), ("Yes, if its pressure is right.", "Sí, si tiene la presión correcta.")],
  "A bulge or a crack can make the tyre burst.", "Un bulto o una grieta pueden hacer reventar el neumático.", fig=D.q_tyre_bulge)
Q("sa2", "safety", "The tread of your tyre has worn down to the wear indicator. What should you do?", "La banda de rodadura de tu neumático se ha gastado hasta el indicador de desgaste. ¿Qué debes hacer?",
  [("Change the tyre.", "Cambiar el neumático."), ("Raise its pressure.", "Subir su presión."), ("Nothing until the next ITV.", "Nada hasta la próxima ITV.")],
  "At the wear indicator the tread has no depth left to clear water.", "En el indicador de desgaste ya no queda dibujo para evacuar el agua.", fig=D.q_tyre_worn)
Q("sa3", "safety", "When do you check the tyre pressure?", "¿Cuándo compruebas la presión de los neumáticos?",
  [("With the tyres cold.", "Con los neumáticos fríos."), ("After a long ride, when they are hot.", "Tras un viaje largo, cuando están calientes."), ("Only at the ITV.", "Solo en la ITV.")],
  "Hot tyres show more pressure than they really have.", "En caliente marcan más presión de la real.")
Q("sa4", "safety", "What pressure should your moped’s tyres have?", "¿Qué presión deben tener los neumáticos de tu ciclomotor?",
  [("What the maker says.", "La que indica el fabricante."), ("As low as possible, for more grip.", "Lo más baja posible, para agarrar más."), ("The highest the tyre can take.", "La máxima que admita el neumático.")],
  "With a passenger, the maker may give a higher rear pressure.", "Con pasajero, el fabricante puede indicar más presión detrás.")
Q("sa5", "safety", "Which of these is part of active safety?", "¿Cuál de estos elementos es de seguridad activa?",
  [("The brakes.", "Los frenos."), ("The helmet.", "El casco."), ("The back protector.", "El protector de espalda.")],
  "Active safety helps avoid the accident; passive safety reduces the harm.", "La activa ayuda a evitar el accidente; la pasiva reduce los daños.")
Q("sa6", "safety", "Which of these is part of passive safety?", "¿Cuál de estos elementos es de seguridad pasiva?",
  [("The helmet.", "El casco."), ("The tyres.", "Los neumáticos."), ("The lights.", "El alumbrado.")],
  "On a moped, your gear is your bodywork.", "En ciclomotor, tu equipo es tu carrocería.")
Q("sa7", "safety", "The brake fluid is below MIN. What can it mean?", "El líquido de frenos está por debajo del MIN. ¿Qué puede significar?",
  [("Worn pads or a leak: have the brakes checked.", "Pastillas gastadas o una fuga: haz revisar los frenos."), ("The brakes are new.", "Que los frenos son nuevos."),
   ("Nothing: the level always falls in winter.", "Nada: el nivel siempre baja en invierno.")],
  "The fluid must be between MIN and MAX.", "El líquido debe estar entre MIN y MAX.", fig=D.q_brake_fluid)
Q("sa8", "safety", "What does ABS do?", "¿Qué hace el ABS?",
  [("It stops the wheels locking when you brake hard.", "Impide que las ruedas se bloqueen al frenar fuerte."), ("It brakes for you when it sees an obstacle.", "Frena por ti cuando ve un obstáculo."),
   ("It lets you brake hard in the middle of a bend without risk.", "Permite frenar fuerte en mitad de una curva sin riesgo.")],
  "You keep control of the moped, but physics still applies.", "Mantienes el control del ciclomotor, pero la física sigue mandando.")
Q("sa9", "safety", "On a scooter with linked brakes (CBS), the left lever…", "En un scooter con frenos combinados (CBS), la maneta izquierda…",
  [("Also brakes the front wheel in part.", "Frena también en parte la rueda delantera."), ("Works only the horn.", "Solo acciona el claxon."), ("Does nothing while moving.", "No hace nada en marcha.")],
  "The brakes are shared out between both wheels.", "El frenado se reparte entre las dos ruedas.")
Q("sa10", "safety", "Your headlight is aimed too high. What happens?", "Tu faro apunta demasiado alto. ¿Qué ocurre?",
  [("It dazzles others.", "Deslumbra a los demás."), ("You see better without disturbing anyone.", "Ves mejor sin molestar a nadie."), ("The battery charges faster.", "La batería carga más rápido.")],
  "A passenger at the back lifts the beam more.", "Un pasajero detrás lo levanta aún más.")
Q("sa11", "safety", "Badly maintained brakes or tyres…", "Unos frenos o neumáticos mal mantenidos…",
  [("Can cause an accident.", "Pueden causar un accidente."), ("Only affect comfort.", "Solo afectan a la comodidad."), ("Only matter at the ITV.", "Solo importan en la ITV.")],
  "Active safety only works if it is maintained.", "La seguridad activa solo funciona si se mantiene.")
Q("sa12", "safety", "In a light quadricycle with a closed body, what is part of its passive safety?", "En un cuatriciclo ligero con carrocería cerrada, ¿qué forma parte de su seguridad pasiva?",
  [("Its structure and its seat belts.", "Su estructura y sus cinturones."), ("Its horn.", "Su claxon."), ("Its indicators.", "Sus intermitentes.")],
  "The belts must be fastened.", "Hay que abrocharse los cinturones.")

# ---------------------------------------------------------------- check
Q("ck1", "check", "What should you check before riding?", "¿Qué debes comprobar antes de circular?",
  [("Tyres, brakes, lights and mirrors.", "Neumáticos, frenos, luces y espejos."), ("Only the fuel.", "Solo el combustible."), ("Nothing, if you rode yesterday.", "Nada, si circulaste ayer.")],
  "A quick look takes a minute.", "Un vistazo rápido lleva un minuto.")
Q("ck2", "check", "Once the engine is warm, your moped leaves bluish-white smoke. What is the likely cause?", "Con el motor ya caliente, tu ciclomotor echa humo blanco azulado. ¿Cuál es la causa probable?",
  [("The engine burns oil.", "Que el motor quema aceite."), ("Too much fuel.", "Exceso de combustible."), ("Water vapour, normal with a warm engine.", "Vapor de agua, normal con el motor caliente.")],
  "In a two-stroke, it can also be too much oil in the mixture.", "En un dos tiempos también puede ser demasiado aceite en la mezcla.", fig=D.q_smoke_blue)
Q("ck3", "check", "Your moped leaves black smoke when it accelerates. What is the likely cause?", "Tu ciclomotor echa humo negro al acelerar. ¿Cuál es la causa probable?",
  [("Too much fuel or too little air, for example a dirty air filter.", "Exceso de combustible o falta de aire, por ejemplo un filtro de aire sucio."),
   ("The engine burns oil.", "Que el motor quema aceite."), ("Water vapour.", "Vapor de agua.")],
  "Or a badly tuned carburettor.", "O un carburador mal reglado.", fig=D.q_smoke_black)
Q("ck4", "check", "On a cold morning white smoke comes out of the exhaust and goes away as the engine warms up. It is…", "Una mañana fría sale humo blanco del escape que desaparece al calentarse el motor. Es…",
  [("Water vapour: normal.", "Vapor de agua: normal."), ("Burnt oil.", "Aceite quemado."), ("Too much fuel.", "Exceso de combustible.")],
  "If it doesn’t go away with the engine warm, have it checked.", "Si no desaparece con el motor caliente, hazlo revisar.")
Q("ck5", "check", "Your moped won’t start. Which is a likely cause?", "Tu ciclomotor no arranca. ¿Cuál es una causa probable?",
  [("A flat battery.", "La batería descargada."), ("Tyres with too much pressure.", "Neumáticos con demasiada presión."), ("A dirty mirror.", "Un espejo sucio.")],
  "Also a worn spark plug or no fuel.", "También una bujía gastada o falta de combustible.")
Q("ck6", "check", "On many scooters the starter does nothing unless…", "En muchos scooters el botón de arranque no hace nada si no…",
  [("You pull a brake lever, with the side stand up.", "Aprietas una maneta de freno, con la pata de cabra recogida."), ("You sound the horn.", "Tocas el claxon."), ("You switch on the main beam.", "Enciendes la luz de carretera.")],
  "It stops the scooter setting off by surprise.", "Así el scooter no sale de golpe.")
Q("ck7", "check", "Your moped feels unstable. What do you check first?", "Notas el ciclomotor inestable. ¿Qué compruebas primero?",
  [("The pressure and wear of the tyres.", "La presión y el desgaste de los neumáticos."), ("The horn.", "El claxon."), ("The fuel level.", "El nivel de combustible.")],
  "Then the rims, the steering and the shock absorbers.", "Después las llantas, la dirección y los amortiguadores.")
Q("ck8", "check", "Who says how often the oil, the spark plug or the belt must be changed?", "¿Quién indica cada cuánto se cambian el aceite, la bujía o la correa?",
  [("The maker, in the owner’s manual.", "El fabricante, en el manual."), ("The ITV station.", "La estación de ITV."), ("The DGT.", "La DGT.")],
  "By kilometres or by time; keep the receipts.", "Por kilómetros o por tiempo; guarda las facturas.")
Q("ck9", "check", "Your moped falls over in a car park. What do you do?", "Tu ciclomotor se cae en un aparcamiento. ¿Qué haces?",
  [("Check it, and have any damage repaired before riding.", "Revisarlo y hacer reparar cualquier daño antes de circular."), ("Ride on as if nothing happened.", "Seguir como si nada."),
   ("Wait for the next ITV.", "Esperar a la próxima ITV.")],
  "Levers, mirrors, lights and the fork are the first to suffer.", "Las manetas, los espejos, las luces y la horquilla son lo primero que sufre.")
Q("ck10", "check", "Your moped’s engine overheats. Which is a likely cause?", "El motor de tu ciclomotor se calienta en exceso. ¿Cuál es una causa probable?",
  [("Lack of oil or coolant.", "Falta de aceite o de refrigerante."), ("A new tyre.", "Un neumático nuevo."), ("The main beam on.", "La luz de carretera encendida.")],
  "Or dirty fins or fan.", "O aletas o ventilador sucios.")

# ---------------------------------------------------------------- equip
Q("eq1", "equip", "You want to fit a top case. What must it be?", "Quieres montar un baúl. ¿Cómo debe ser?",
  [("Approved, and fitted as the maker says.", "Homologado y montado según el fabricante."), ("Of the same brand as the moped.", "De la misma marca que el ciclomotor."),
   ("Anything: no rule applies to top cases.", "Cualquiera: no hay normas para los baúles.")],
  "Every accessory must be approved.", "Todo accesorio debe estar homologado.")
Q("eq2", "equip", "Which spare parts or equipment must a moped carry?", "¿Qué repuestos o equipamiento debe llevar un ciclomotor?",
  [("None are compulsory.", "Ninguno es obligatorio."), ("A V-16 beacon and a vest.", "Una baliza V-16 y un chaleco."), ("A spare wheel.", "Una rueda de repuesto.")],
  "Tools, fuses, bulbs and a first-aid kit are recommended.", "Se recomiendan herramientas, fusibles, lámparas y un botiquín.")
Q("eq3", "equip", "What is the red cable for?", "¿Para qué sirve el cable rojo?",
  [("To remind you to remove the lock before setting off.", "Para recordarte que quites el antirrobo antes de salir."), ("To charge the battery.", "Para cargar la batería."),
   ("To connect the brake.", "Para conectar el freno.")],
  "A forgotten disc lock throws you off as you set off.", "Un antirrobo olvidado te tira al arrancar.", fig=D.q_disc_lock)
Q("eq4", "equip", "You change your moped so it goes faster than 45 km/h. That is…", "Modificas tu ciclomotor para que supere los 45 km/h. Eso es…",
  [("An illegal modification.", "Una reforma ilegal."), ("Allowed, as long as you ride at 45 km/h.", "Legal, si circulas a 45 km/h."), ("Allowed with an approved exhaust.", "Legal con un escape homologado.")],
  "It no longer matches its certificate and will not pass the ITV.", "Deja de coincidir con su certificado y no pasará la ITV.")
Q("eq5", "equip", "Must a moped carry a V-16 beacon?", "¿Debe llevar un ciclomotor una baliza V-16?",
  [("No, it is not compulsory on a moped.", "No, no es obligatoria en un ciclomotor."), ("Yes, since 1 January 2026.", "Sí, desde el 1 de enero de 2026."), ("Only out of town.", "Solo en vías interurbanas.")],
  "The RGV’s list is for cars, vans and lorries.", "La lista del RGV es para turismos, furgonetas y camiones.")
Q("eq6", "equip", "You ride a moped for work. What must you wear on every road?", "Circulas en ciclomotor por trabajo. ¿Qué debes llevar puesto en todas las vías?",
  [("A high-visibility vest, besides the helmet.", "Un chaleco de alta visibilidad, además del casco."), ("Nothing more than other riders.", "Nada más que los demás."), ("A V-16 beacon on the helmet.", "Una baliza V-16 en el casco.")],
  "Topic 6 covers the rest of the protective gear.", "El Tema 6 trata el resto del equipo de protección.")
Q("eq7", "equip", "What is it a good idea to carry on a moped?", "¿Qué conviene llevar en un ciclomotor?",
  [("Spare fuses and bulbs, a few tools and a first-aid kit.", "Fusibles y lámparas de repuesto, unas herramientas y un botiquín."), ("A spare wheel.", "Una rueda de repuesto."),
   ("A can of petrol under the seat.", "Una lata de gasolina bajo el asiento.")],
  "Recommended, not compulsory.", "Recomendable, no obligatorio.")
Q("eq8", "equip", "You fit a headlight that is not approved. Is it allowed?", "Montas un faro que no está homologado. ¿Está permitido?",
  [("No: lights must be approved.", "No: las luces deben estar homologadas."), ("Yes, if it is brighter.", "Sí, si alumbra más."), ("Yes, in town.", "Sí, en poblado.")],
  "An unapproved light can dazzle and will fail the ITV.", "Una luz no homologada puede deslumbrar y no pasará la ITV.")
Q("eq9", "equip", "How can you protect your moped against theft?", "¿Cómo puedes proteger tu ciclomotor contra el robo?",
  [("Lock the steering and use a disc lock or a chain.", "Bloquear la dirección y usar un antirrobo de disco o una cadena."), ("Leave the key in it so it isn’t forced.", "Dejar la llave puesta para que no lo fuercen."),
   ("Park in dark, quiet places.", "Aparcar en sitios oscuros y solitarios.")],
  "Park in lit, busy places.", "Aparca en sitios iluminados y concurridos.")
Q("eq10", "equip", "Must a light quadricycle carry a V-16 and a spare wheel like a car?", "¿Debe llevar un cuatriciclo ligero una V-16 y una rueda de repuesto como un turismo?",
  [("No: that list leaves out quadricycles.", "No: esa lista excluye a los cuatriciclos."), ("Yes, like a car.", "Sí, como un turismo."), ("Only the V-16.", "Solo la V-16.")],
  "Annex XII of the RGV excludes three-wheelers and quadricycles.", "El anexo XII del RGV excluye a los vehículos de tres ruedas y a los cuatriciclos.")
