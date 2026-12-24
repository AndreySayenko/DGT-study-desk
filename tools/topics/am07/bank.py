# -*- coding: utf-8 -*-
"""Question bank for Category AM, Topic 7 (lights). In every question the FIRST option is the correct one (the page
shuffles options when it shows them). Ids must be unique and must not start with "ai".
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
    "equip": dict(sec=2, en="The lights of a moped", es="Las luces del ciclomotor",
        recap=[("Two-wheeled moped, compulsory: dipped beam, rear position light, brake light, reflectors.", "Ciclomotor de dos ruedas, obligatorias: cruce, posición trasera, freno, catadióptricos."),
               ("Optional: main beam, indicators, front position light, plate light.", "Opcionales: carretera, intermitentes, posición delantera, luz de matrícula."),
               ("Light quadricycle: front position light too; indicators if the body is closed.", "Cuatriciclo ligero: también posición delantera; intermitentes si la carrocería es cerrada."),
               ("White to the front, red to the rear, amber for indicators.", "Blanco delante, rojo detrás, ámbar en intermitentes.")],
        trap=("Thinking every moped must have a main beam and indicators.", "Pensar que todo ciclomotor debe llevar luz de carretera e intermitentes.")),
    "night": dict(sec=3, en="At night and in tunnels", es="De noche y en túneles",
        recap=[("Sunset to sunrise and tunnels at any hour: position lights on.", "De la puesta a la salida del sol y en túneles a cualquier hora: luces de posición."),
               ("Town, lit or not: dipped beam.", "Poblado, iluminado o no: luz de cruce."),
               ("Well-lit interurban road or tunnel: dipped beam.", "Interurbana o túnel bien iluminados: luz de cruce."),
               ("The plate is lit whenever position lights are compulsory.", "La placa va iluminada siempre que las luces de posición sean obligatorias.")],
        trap=("Riding through a tunnel at midday with no lights.", "Atravesar un túnel a mediodía sin luces.")),
    "main": dict(sec=3, en="Main beam", es="Luz de carretera",
        recap=[("Night, out of town, poorly lit road, above 40 km/h: main beam if fitted.", "De noche, fuera de poblado, vía mal iluminada, a más de 40 km/h: carretera si la tiene."),
               ("No main beam, 40 km/h or less, or risk of dazzle: dipped beam.", "Sin luz de carretera, a 40 km/h o menos, o con riesgo de deslumbrar: cruce."),
               ("Never with the vehicle stopped or parked.", "Nunca con el vehículo parado o estacionado."),
               ("Flashes only as a warning, very short, without dazzling.", "Ráfagas solo como advertencia, muy cortas y sin deslumbrar.")],
        trap=("Thinking the main beam is compulsory at any speed.", "Pensar que la luz de carretera es obligatoria a cualquier velocidad.")),
    "day": dict(sec=3, en="Lights by day", es="Luces de día",
        recap=[("Motorcycles: dipped beam by day on every road.", "Motocicletas: cruce de día en todas las vías."),
               ("Mopeds: not compulsory by day, but strongly advised.", "Ciclomotores: no obligatoria de día, pero muy recomendable."),
               ("Every vehicle: dipped beam on reversible, temporary extra and contraflow lanes.", "Todos: cruce en carriles reversibles, adicionales circunstanciales y en sentido contrario."),
               ("Tunnels and bad weather: lights by day too.", "Túneles y mal tiempo: luces también de día.")],
        trap=("Mixing up the motorcycle rule with the moped rule.", "Confundir la norma de la motocicleta con la del ciclomotor.")),
    "fog": dict(sec=3, en="Fog, rain, snow, smoke", es="Niebla, lluvia, nieve, humo",
        recap=[("Visibility noticeably reduced: lights compulsory by day too.", "Visibilidad sensiblemente reducida: luces también de día."),
               ("Front fog or dipped or main beam; on a moped, the dipped beam.", "Antiniebla delantera, cruce o carretera; en ciclomotor, la de cruce."),
               ("Rear fog light only in especially bad conditions.", "Antiniebla trasera solo con condiciones especialmente desfavorables."),
               ("Front fog light also on narrow roads (≤ 6.50 m) signed with bends.", "Antiniebla delantera también en vías estrechas (≤ 6,50 m) con señal de curvas.")],
        trap=("Using the main beam in thick fog.", "Usar la luz de carretera con niebla espesa.")),
    "dazzle": dict(sec=3, en="Dazzle", es="Deslumbramiento",
        recap=[("Dip for oncoming drivers, even if they don’t; back to main beam after passing them.", "Cruce ante quien viene de frente, aunque no lo haga; carretera tras rebasarlo."),
               ("Dip when following a vehicle (mirror dazzle).", "Cruce al seguir a un vehículo (deslumbramiento por el retrovisor)."),
               ("Dazzled: slow down, even stop; look to the right edge.", "Deslumbrado: reduce, incluso detente; mira al borde derecho."),
               ("Passenger or load raises the beam: adjust the headlamp.", "Pasajero o carga levantan el haz: regula el faro.")],
        trap=("Answering a dazzling driver with flashes.", "Responder con ráfagas a quien te deslumbra.")),
    "stop": dict(sec=4, en="Stopped, parked or broken down", es="Parado, estacionado o averiado",
        recap=[("Immobilised on carriageway or shoulder at night or in poor visibility: position lights.", "Inmovilizado en calzada o arcén de noche o con poca visibilidad: posición."),
               ("Poorly lit travesía at night: position (or parking) lights.", "Travesía mal iluminada de noche: posición (o estacionamiento)."),
               ("Well-lit town street: not compulsory.", "Calle de poblado bien iluminada: no obligatorias."),
               ("Hazard lights in poor visibility, if fitted.", "Luz de emergencia con poca visibilidad, si la tiene.")],
        trap=("Leaving the main beam on while stopped.", "Dejar la luz de carretera encendida estando parado.")),
    "fail": dict(sec=5, en="Failures and offences", es="Averías e infracciones",
        recap=[("Weaker light: a speed that lets you stop within the lit area.", "Luz más débil: velocidad que permita detenerse en la zona iluminada."),
               ("Unlit in poor visibility: serious offence.", "Sin luces con poca visibilidad: infracción grave."),
               ("Dazzling: serious offence.", "Deslumbrar: infracción grave."),
               ("Check your lights before setting off.", "Comprueba las luces antes de salir.")],
        trap=("Keeping your usual speed with a failed headlamp.", "Mantener la velocidad habitual con el faro averiado.")),
}

# ---------------------------------------------------------------- equip
Q("eq1", "equip", "Which of these lights must a two-wheeled moped have?", "¿Cuál de estas luces debe llevar obligatoriamente un ciclomotor de dos ruedas?",
  [("The dipped beam.", "La luz de cruce."), ("The main beam.", "La luz de carretera."), ("A rear fog light.", "Una luz antiniebla trasera.")],
  "The main beam is optional on a moped and fog lights are not on its list.", "La luz de carretera es opcional en el ciclomotor y las antiniebla no figuran en su lista.")
Q("eq2", "equip", "Is a main beam compulsory on a two-wheeled moped?", "¿Es obligatoria la luz de carretera en un ciclomotor de dos ruedas?",
  [("No, it is optional.", "No, es opcional."), ("Yes, always.", "Sí, siempre."), ("Only if it rides on interurban roads.", "Solo si circula por vías interurbanas.")],
  "Compulsory: dipped beam, rear position light, brake light and reflectors.", "Obligatorias: cruce, posición trasera, freno y catadióptricos.")
Q("eq3", "equip", "Must a two-wheeled moped have indicators?", "¿Debe llevar intermitentes un ciclomotor de dos ruedas?",
  [("No, they are optional; without them you signal with your arm.", "No, son opcionales; sin ellos se señaliza con el brazo."), ("Yes, front and rear.", "Sí, delante y detrás."), ("Only at the rear.", "Solo detrás.")],
  "Many mopeds have them, but the rules list them as optional for two-wheelers.", "Muchos los traen, pero la norma los considera opcionales en el de dos ruedas.")
Q("eq4", "equip", "Which light must a two-wheeled moped have at the rear?", "¿Qué luz debe llevar detrás un ciclomotor de dos ruedas?",
  [("A red position light and a brake light.", "Una luz de posición roja y una de freno."), ("A white reversing light.", "Una luz blanca de marcha atrás."), ("A rear fog light.", "Una antiniebla trasera.")],
  "Plus a red rear reflector that is not triangular.", "Además de un catadióptrico trasero rojo no triangular.")
Q("eq5", "equip", "What colour is the rear reflector of a moped?", "¿De qué color es el catadióptrico trasero de un ciclomotor?",
  [("Red, and not triangular.", "Rojo y no triangular."), ("Amber and triangular.", "Ámbar y triangular."), ("White.", "Blanco.")],
  "Triangular reflectors are for trailers.", "Los catadióptricos triangulares son de los remolques.")
Q("eq6", "equip", "What colour are a moped’s side reflectors?", "¿De qué color son los catadióptricos laterales de un ciclomotor?",
  [("Amber.", "Ámbar."), ("Red.", "Rojos."), ("Blue.", "Azules.")],
  "Side reflectors are amber; rear ones red; front ones white.", "Los laterales son ámbar; los traseros, rojos; los delanteros, blancos.")
Q("eq7", "equip", "A light quadricycle with a closed body. Must it have indicators?", "Un cuatriciclo ligero con carrocería cerrada. ¿Debe llevar intermitentes?",
  [("Yes.", "Sí."), ("No, they are always optional.", "No, siempre son opcionales."), ("Only if it carries passengers.", "Solo si lleva pasajeros.")],
  "With a closed body you cannot signal with your arm, so indicators are compulsory.", "Con carrocería cerrada no puedes señalizar con el brazo, así que son obligatorios.")
Q("eq8", "equip", "Which of these must a light quadricycle have, but a two-wheeled moped need not?", "¿Cuál de estas debe llevar un cuatriciclo ligero pero no necesariamente un ciclomotor de dos ruedas?",
  [("A front position light.", "Luz de posición delantera."), ("A brake light.", "Luz de freno."), ("A dipped beam.", "Luz de cruce.")],
  "Brake light and dipped beam are compulsory on both.", "La de freno y la de cruce son obligatorias en ambos.")
Q("eq9", "equip", "How many rear reflectors must a light quadricycle wider than 1,000 mm have?", "¿Cuántos catadióptricos traseros debe llevar un cuatriciclo ligero de más de 1.000 mm de ancho?",
  [("Two.", "Dos."), ("One.", "Uno."), ("Four.", "Cuatro.")],
  "One up to 1,000 mm wide; two if wider.", "Uno hasta 1.000 mm de ancho; dos si es más ancho.")
Q("eq10", "equip", "Your moped has pedals that don’t fold away. What must they carry?", "Tu ciclomotor tiene pedales no retráctiles. ¿Qué deben llevar?",
  [("Reflectors.", "Catadióptricos."), ("Small lights.", "Pequeñas luces."), ("Nothing.", "Nada.")],
  "Pedal reflectors are compulsory when the pedals exist and are not retractable.", "Los catadióptricos en los pedales son obligatorios si existen y no son retráctiles.")
Q("eq11", "equip", "May a two-wheeled moped have a light for the rear number plate?", "¿Puede llevar un ciclomotor de dos ruedas luz en la placa de matrícula?",
  [("Yes, it is optional.", "Sí, es opcional."), ("No, it is forbidden.", "No, está prohibida."), ("Yes, and it must be blue.", "Sí, y debe ser azul.")],
  "If fitted, it must be lit whenever the position lights are compulsory.", "Si la lleva, debe ir encendida siempre que lo sean las de posición.")
Q("eq12", "equip", "What colour must the lights at the front of a moped be?", "¿De qué color deben ser las luces delanteras de un ciclomotor?",
  [("White (indicators amber).", "Blancas (los intermitentes, ámbar)."), ("Red.", "Rojas."), ("Any colour, if approved.", "De cualquier color, si están homologadas.")],
  "White to the front, red to the rear.", "Blanco hacia delante, rojo hacia atrás.")

# ---------------------------------------------------------------- night
Q("nt1", "night", "Between sunset and sunrise, which lights must every vehicle have on while moving?", "Entre la puesta y la salida del sol, ¿qué luces debe llevar encendidas todo vehículo en marcha?",
  [("The position lights.", "Las de posición."), ("The hazard lights.", "La de emergencia."), ("The fog lights.", "Las antiniebla.")],
  "Motor vehicles and mopeds add the dipped or main beam.", "Los vehículos de motor y ciclomotores añaden la de cruce o la de carretera.")
Q("nt2", "night", "At night on this street, which light do you use?", "De noche por esta calle, ¿qué luz utilizas?",
  [("Dipped beam.", "La de cruce."), ("Main beam.", "La de carretera."), ("Position lights only.", "Solo las de posición.")],
  "In town, lit or not, the dipped beam together with the position lights.", "En poblado, iluminado o no, la de cruce junto con las de posición.", fig=D.q_town_night)
Q("nt3", "night", "At night, in a town street with poor lighting, which light should your moped use?", "De noche, en una calle de poblado mal iluminada, ¿qué luz debe llevar tu ciclomotor?",
  [("Dipped beam.", "La de cruce."), ("Main beam.", "La de carretera."), ("None, the street lamps are enough.", "Ninguna, bastan las farolas.")],
  "In towns, the dipped beam even when the street is poorly lit.", "En poblado, la de cruce aunque la vía esté mal iluminada.")
Q("nt4", "night", "Must you switch on your lights here at midday?", "¿Debes encender las luces aquí a mediodía?",
  [("Yes, in tunnels at any hour.", "Sí, en los túneles a cualquier hora."), ("Only if the tunnel is long.", "Solo si el túnel es largo."), ("No, it is daytime.", "No, es de día.")],
  "The Tunnel sign (S-5) means lights on, whatever the time.", "La señal de túnel (S-5) obliga a encender las luces sea la hora que sea.", fig=D.q_tunnel)
Q("nt5", "night", "In a well-lit tunnel, which light does a moped use?", "En un túnel bien iluminado, ¿qué luz lleva un ciclomotor?",
  [("Position lights and dipped beam.", "Posición y cruce."), ("Position lights only.", "Solo posición."), ("Main beam.", "Carretera.")],
  "Well lit: dipped. Poorly lit and above 40 km/h: main beam if fitted.", "Bien iluminado: cruce. Mal iluminado y a más de 40 km/h: carretera si la tiene.")
Q("nt6", "night", "At night on a well-lit interurban road, which light do you use?", "De noche por una vía interurbana suficientemente iluminada, ¿qué luz utilizas?",
  [("Dipped beam.", "La de cruce."), ("Main beam.", "La de carretera."), ("Position lights only.", "Solo las de posición.")],
  "On well-lit roads the dipped beam, in town or out of it.", "En vías bien iluminadas, la de cruce, en poblado o fuera.")
Q("nt7", "night", "When is a road considered poorly lit?", "¿Cuándo se considera insuficientemente iluminada una vía?",
  [("When at some point you can’t read a number plate at 10 m or see a dark vehicle at 50 m.", "Cuando en algún punto no se lee una matrícula a 10 m o no se ve un vehículo oscuro a 50 m."),
   ("When there are no street lamps at all.", "Cuando no tiene ninguna farola."), ("When it is out of town.", "Cuando está fuera de poblado.")],
  "The test is what you can see, not whether there are lamps.", "La medida es lo que se ve, no si hay farolas.")
Q("nt8", "night", "Whenever the position lights are compulsory, what else must be lit?", "Siempre que sean obligatorias las luces de posición, ¿qué más debe ir iluminado?",
  [("The rear number plate.", "La placa posterior de matrícula."), ("The speedometer only.", "Solo el velocímetro."), ("Nothing else.", "Nada más.")],
  "On a moped that has a plate light.", "En el ciclomotor que tenga luz de matrícula.")
Q("nt9", "night", "Does the rule on lights in tunnels also apply to underpasses?", "La norma de luces en los túneles, ¿se aplica también a los pasos inferiores?",
  [("Yes.", "Sí."), ("No, only to tunnels over 200 m.", "No, solo a túneles de más de 200 m."), ("Only at night.", "Solo de noche.")],
  "Tunnels, underpasses and stretches marked with the Tunnel sign.", "Túneles, pasos inferiores y tramos con la señal de túnel.")
Q("nt10", "night", "Riding at dusk, from what moment must your lights be on?", "Circulando al atardecer, ¿a partir de qué momento deben ir encendidas tus luces?",
  [("From sunset.", "Desde la puesta del sol."), ("When the street lamps come on.", "Cuando se encienden las farolas."), ("From 22:00.", "Desde las 22:00.")],
  "From sunset to sunrise.", "De la puesta a la salida del sol.")
Q("nt11", "night", "Riding without lights at night is…", "Circular de noche sin luces es…",
  [("A serious offence.", "Una infracción grave."), ("A minor offence.", "Una infracción leve."), ("Allowed on a moped.", "Permitido en ciclomotor.")],
  "Riding unlit when lights are needed is a serious offence (200 €).", "Circular sin alumbrado cuando es necesario es infracción grave (200 €).")

# ---------------------------------------------------------------- main beam
Q("mb1", "main", "Your moped has a main beam. Which light should you use here, at 45 km/h?", "Tu ciclomotor tiene luz de carretera. ¿Qué luz debes usar aquí, a 45 km/h?",
  [("Main beam.", "La de carretera."), ("Dipped beam.", "La de cruce."), ("Position lights only.", "Solo las de posición.")],
  "Night, out of town, poorly lit, above 40 km/h and nobody to dazzle: main beam.", "De noche, fuera de poblado, mal iluminada, a más de 40 km/h y sin nadie a quien deslumbrar: carretera.", fig=D.q_night_dark)
Q("mb2", "main", "At night on a poorly lit interurban road at 35 km/h, which light must you use as a minimum?", "De noche por una interurbana mal iluminada a 35 km/h, ¿qué luz debes llevar como mínimo?",
  [("Dipped beam.", "La de cruce."), ("Main beam.", "La de carretera."), ("Position lights only.", "Solo las de posición.")],
  "The main beam is compulsory only above 40 km/h.", "La de carretera solo es obligatoria a más de 40 km/h.")
Q("mb3", "main", "Your moped has no main beam. At night on a poorly lit interurban road, you use…", "Tu ciclomotor no tiene luz de carretera. De noche por una interurbana mal iluminada, llevas…",
  [("The dipped beam.", "La de cruce."), ("The hazard lights.", "La de emergencia."), ("The position lights only.", "Solo las de posición.")],
  "Without a main beam, the dipped beam is compulsory.", "Sin luz de carretera, es obligatoria la de cruce.")
Q("mb4", "main", "May you have the main beam on with the vehicle stopped?", "¿Puedes llevar encendida la luz de carretera con el vehículo parado?",
  [("No, never.", "No, nunca."), ("Yes, at night.", "Sí, de noche."), ("Yes, if nobody is coming.", "Sí, si no viene nadie.")],
  "The main beam is forbidden whenever the vehicle is stopped or parked.", "Está prohibida siempre que el vehículo esté parado o estacionado.")
Q("mb5", "main", "May the main beam be used together with the dipped beam?", "¿Puede usarse la luz de carretera junto con la de cruce?",
  [("Yes, alone or together.", "Sí, sola o junto a ella."), ("No, never together.", "No, nunca juntas."), ("Only in tunnels.", "Solo en túneles.")],
  "The rules allow both ways.", "La norma permite las dos formas.")
Q("mb6", "main", "May you warn others by flashing between main and dipped beam?", "¿Puedes advertir alternando ráfagas de carretera y de cruce?",
  [("Yes, as a warning instead of the horn, in very short flashes without dazzling.", "Sí, como advertencia en lugar del claxon, a intervalos muy cortos y sin deslumbrar."),
   ("No, never.", "No, nunca."), ("Yes, to greet other riders.", "Sí, para saludar a otros conductores.")],
  "Flashes for any other purpose are forbidden.", "Las ráfagas con otra finalidad están prohibidas.")
Q("mb7", "main", "May you warn with headlight flashes in town?", "¿Puedes advertir con ráfagas de luz en poblado?",
  [("Yes, instead of the horn.", "Sí, en sustitución del claxon."), ("No, only out of town.", "No, solo fuera de poblado."), ("Only at night.", "Solo de noche.")],
  "Light warnings may replace the horn even in town.", "Las advertencias luminosas pueden sustituir al claxon incluso en poblado.")
Q("mb8", "main", "Above what speed does the main beam become compulsory at night on a poorly lit interurban road?", "¿A partir de qué velocidad es obligatoria la luz de carretera de noche en una interurbana mal iluminada?",
  [("More than 40 km/h.", "Más de 40 km/h."), ("More than 45 km/h.", "Más de 45 km/h."), ("More than 30 km/h.", "Más de 30 km/h.")],
  "Only for vehicles that have one, and unless it could dazzle.", "Solo para los vehículos que la tengan y salvo que pueda deslumbrar.")
Q("mb9", "main", "In a poorly lit tunnel, at 45 km/h, which light does a moped with a main beam use?", "En un túnel mal iluminado, a 45 km/h, ¿qué luz usa un ciclomotor con luz de carretera?",
  [("Main beam, unless it could dazzle.", "La de carretera, salvo que pueda deslumbrar."), ("Position lights only.", "Solo las de posición."), ("Fog lights.", "Las antiniebla.")],
  "Same rule as a poorly lit road at night.", "La misma regla que en una vía mal iluminada de noche.")

# ---------------------------------------------------------------- day
Q("dy1", "day", "By day in good weather, must you ride your moped with the dipped beam on?", "De día y con buen tiempo, ¿debes circular en ciclomotor con la luz de cruce encendida?",
  [("It isn’t compulsory, but it is advisable.", "No es obligatorio, pero sí recomendable."), ("Yes, on every road.", "Sí, en todas las vías."), ("Only in town.", "Solo en poblado.")],
  "The daytime obligation is for motorcycles, not mopeds.", "La obligación de día es para las motocicletas, no para los ciclomotores.", fig=D.q_day)
Q("dy2", "day", "Which vehicles must use the dipped beam by day on every road?", "¿Qué vehículos deben llevar la luz de cruce de día en todas las vías?",
  [("Motorcycles.", "Las motocicletas."), ("Mopeds.", "Los ciclomotores."), ("Light quadricycles.", "Los cuatriciclos ligeros.")],
  "Mopeds and quadricycles are not obliged, except on special lanes.", "Ciclomotores y cuatriciclos no lo están, salvo en carriles especiales.")
Q("dy3", "day", "By day, these signals open a lane against the normal direction. Which light must you use on it?", "De día, estas señales abren un carril en sentido contrario al habitual. ¿Qué luz debes llevar en él?",
  [("Dipped beam.", "La de cruce."), ("None: it is daytime.", "Ninguna: es de día."), ("Hazard lights.", "La de emergencia.")],
  "On reversible, temporary extra and contraflow lanes, every vehicle uses the dipped beam by day.", "En carriles reversibles, adicionales circunstanciales y en sentido contrario, todos llevan la de cruce de día.", fig=D.q_reversible)
Q("dy4", "day", "On a reversible lane by day, must a moped use the dipped beam?", "Por un carril reversible de día, ¿debe llevar un ciclomotor la luz de cruce?",
  [("Yes, like every vehicle.", "Sí, como todos los vehículos."), ("No, only motorcycles.", "No, solo las motocicletas."), ("Only if it is raining.", "Solo si llueve.")],
  "This rule applies to all vehicles.", "Esta norma es para todos los vehículos.")
Q("dy5", "day", "Why is it advisable to ride a moped with the dipped beam on by day?", "¿Por qué es recomendable circular en ciclomotor con la luz de cruce de día?",
  [("Others see you sooner.", "Te ven antes."), ("You see the road better.", "Ves mejor la vía."), ("It saves fuel.", "Ahorra combustible.")],
  "By day it is about being seen, not about seeing.", "De día se trata de ser visto, no de ver.")
Q("dy6", "day", "By day, which of these situations requires lights on a moped?", "De día, ¿cuál de estas situaciones exige luces en un ciclomotor?",
  [("Passing through a tunnel.", "Atravesar un túnel."), ("Riding in town.", "Circular en poblado."), ("Riding with a passenger.", "Llevar pasajero.")],
  "Tunnels, poor visibility and special lanes require lights by day.", "Túneles, poca visibilidad y carriles especiales exigen luces de día.")
Q("dy7", "day", "A motorcyclist rides by day with the lights off in good weather. Is that correct?", "Un motorista circula de día sin luces con buen tiempo. ¿Es correcto?",
  [("No, motorcycles must use the dipped beam by day.", "No, las motocicletas deben llevar la de cruce de día."), ("Yes, in good weather.", "Sí, con buen tiempo."), ("Yes, in town.", "Sí, en poblado.")],
  "For motorcycles the daytime dipped beam is compulsory on every road.", "Para la motocicleta la luz de cruce de día es obligatoria en todas las vías.")

# ---------------------------------------------------------------- fog
Q("fg1", "fog", "In this situation, which light should your moped use?", "En esta situación, ¿qué luz debe llevar tu ciclomotor?",
  [("Dipped beam.", "La de cruce."), ("Main beam.", "La de carretera."), ("None: it is daytime.", "Ninguna: es de día.")],
  "In fog, lights by day too; the main beam bounces off the fog and blinds you.", "Con niebla, luces también de día; la de carretera rebota en la niebla y te ciega.", fig=D.q_fog)
Q("fg2", "fog", "In heavy rain by day, are lights compulsory?", "Con lluvia intensa de día, ¿son obligatorias las luces?",
  [("Yes.", "Sí."), ("No, only at night.", "No, solo de noche."), ("Only on motorways.", "Solo en autopistas.")],
  "Fog, heavy rain, snow, smoke or dust: lights at any hour.", "Niebla, lluvia intensa, nieve, humo o polvo: luces a cualquier hora.")
Q("fg3", "fog", "When visibility drops noticeably, which lights may meet the rule?", "Cuando la visibilidad disminuye sensiblemente, ¿qué luces cumplen la norma?",
  [("Front fog light, dipped beam or main beam.", "Antiniebla delantera, cruce o carretera."), ("Position lights only.", "Solo las de posición."), ("Hazard lights only.", "Solo la de emergencia.")],
  "Plus the position lights. A moped has no fog lights: it uses the dipped beam.", "Además de las de posición. El ciclomotor no tiene antiniebla: usa la de cruce.")
Q("fg4", "fog", "When may a car switch on its rear fog light?", "¿Cuándo puede encender un turismo la antiniebla trasera?",
  [("Only when conditions are especially bad, such as thick fog.", "Solo con condiciones especialmente desfavorables, como niebla espesa."),
   ("Whenever it rains.", "Siempre que llueva."), ("At night on any road.", "De noche en cualquier vía.")],
  "A rear fog light in light rain dazzles the rider behind.", "Una antiniebla trasera con lluvia débil deslumbra al que va detrás.")
Q("fg5", "fog", "Clear weather on this road, 5 m wide. May a car that has fog lights switch them on?", "Buen tiempo en esta vía de 5 m de ancho. ¿Puede encender sus antiniebla un turismo que las lleve?",
  [("Only the front ones.", "Solo las delanteras."), ("The front and the rear ones.", "Las delanteras y la trasera."), ("No, never in clear weather.", "No, nunca con buen tiempo.")],
  "Narrow road (6.50 m or less) signed with a series of bends: front fog lights allowed; the rear one only in especially bad weather.",
  "Vía estrecha (6,50 m o menos) con señal de sucesión de curvas: se permiten las antiniebla delanteras; la trasera, solo con condiciones especialmente desfavorables.", fig=D.q_bends)
Q("fg6", "fog", "In clear weather, on which road may a vehicle use its front fog lights?", "Con buen tiempo, ¿en qué vía puede un vehículo usar sus antiniebla delanteras?",
  [("A road 6.50 m wide or less, signed with a series of bends.", "Una vía de 6,50 m de ancho o menos señalizada con sucesión de curvas."),
   ("Any interurban road at night.", "Cualquier interurbana de noche."), ("In town.", "En poblado.")],
  "Outside bad weather, only narrow, winding, signed roads.", "Fuera del mal tiempo, solo vías estrechas con curvas señalizadas.")
Q("fg7", "fog", "Thick fog on an interurban road. Your moped has a main beam. Which light is best?", "Niebla espesa en una interurbana. Tu ciclomotor tiene luz de carretera. ¿Qué luz es mejor?",
  [("Dipped beam.", "La de cruce."), ("Main beam, to see further.", "La de carretera, para ver más lejos."), ("Position lights only.", "Solo las de posición.")],
  "The main beam lights up the fog in front of you like a wall.", "La de carretera ilumina la niebla delante de ti como una pared.")
Q("fg8", "fog", "In a dense cloud of smoke from a fire next to the road, by day, you must…", "En una nube densa de humo de un incendio junto a la vía, de día, debes…",
  [("Switch on your lights and slow down.", "Encender las luces y reducir la velocidad."), ("Switch on the hazard lights and keep going.", "Encender la de emergencia y seguir igual."), ("Nothing: it is daytime.", "Nada: es de día.")],
  "Smoke and dust count like fog.", "El humo y el polvo cuentan como la niebla.")
Q("fg9", "fog", "Snow is falling heavily by day. Which lights must your moped have on?", "Nieva con fuerza de día. ¿Qué luces debe llevar encendidas tu ciclomotor?",
  [("Position lights and dipped beam.", "Posición y cruce."), ("None.", "Ninguna."), ("Only the brake light.", "Solo la de freno.")],
  "Heavy snow reduces visibility: lights at any hour.", "La nieve intensa reduce la visibilidad: luces a cualquier hora.")

# ---------------------------------------------------------------- dazzle
Q("dz1", "dazzle", "You are riding with the main beam. What should you do now?", "Circulas con la luz de carretera. ¿Qué debes hacer ahora?",
  [("Switch to the dipped beam.", "Cambiar a la de cruce."), ("Keep the main beam.", "Mantener la de carretera."), ("Switch off all lights.", "Apagar todas las luces.")],
  "Dip as soon as you could dazzle the oncoming driver.", "Cruza en cuanto puedas deslumbrar a quien viene de frente.", fig=D.q_oncoming)
Q("dz2", "dazzle", "The oncoming driver doesn’t dip their main beam. What do you do?", "El conductor que viene de frente no cambia a la de cruce. ¿Qué haces?",
  [("Dip anyway.", "Cruzas igualmente."), ("Keep the main beam until they dip.", "Mantienes la de carretera hasta que él cruce."), ("Flash them repeatedly.", "Le das ráfagas repetidas.")],
  "You must dip even if the other driver doesn’t.", "Debes cruzar aunque el otro no lo haga.")
Q("dz3", "dazzle", "After dipping for an oncoming vehicle, when may you switch back to the main beam?", "Tras cruzar ante un vehículo que viene de frente, ¿cuándo puedes volver a la luz de carretera?",
  [("Once you have passed it.", "Una vez lo hayas rebasado."), ("When it is 50 m away.", "Cuando esté a 50 m."), ("As soon as it dips.", "En cuanto él cruce.")],
  "Not before passing its position.", "No antes de rebasar su posición.")
Q("dz4", "dazzle", "You follow this car at night. Which light do you use?", "Sigues a este turismo de noche. ¿Qué luz usas?",
  [("Dipped beam.", "La de cruce."), ("Main beam.", "La de carretera."), ("Position lights only.", "Solo las de posición.")],
  "The main beam would dazzle the driver through the mirrors.", "La de carretera deslumbraría al conductor por los retrovisores.", fig=D.q_follow)
Q("dz5", "dazzle", "You are dazzled by an oncoming vehicle. What should you do?", "Te deslumbra un vehículo que viene de frente. ¿Qué debes hacer?",
  [("Slow down as needed, even to a stop.", "Reducir lo necesario, incluso hasta detenerte."), ("Flash your main beam at it.", "Darle ráfagas con la de carretera."), ("Speed up to pass it quickly.", "Acelerar para cruzarte antes.")],
  "Slowing down avoids running into anyone ahead you can no longer see.", "Reducir evita alcanzar a alguien delante que ya no ves.", fig=D.q_dazzled)
Q("dz6", "dazzle", "When dazzled at night, where should you look?", "Cuando te deslumbran de noche, ¿hacia dónde debes mirar?",
  [("To the right-hand edge of the road.", "Al borde derecho de la vía."), ("Straight at the lights.", "Directamente a las luces."), ("At the centre line.", "A la línea central.")],
  "The right edge keeps you on course without the glare.", "El borde derecho te mantiene en tu trayectoria sin el reflejo.")
Q("dz7", "dazzle", "You overtake a car at night. When may you switch to the main beam?", "Adelantas a un turismo de noche. ¿Cuándo puedes poner la luz de carretera?",
  [("When you are level with it.", "Cuando estés a su altura."), ("While still behind it.", "Mientras sigues detrás."), ("Never during an overtake.", "Nunca durante un adelantamiento.")],
  "Behind it, the main beam would dazzle through the mirrors.", "Detrás, la de carretera deslumbraría por los retrovisores.")
Q("dz8", "dazzle", "A road runs parallel to yours, separated by a low fence. At night…", "Una vía discurre paralela a la tuya, separada por una valla baja. De noche…",
  [("Dip if you could dazzle its users.", "Cruzas si puedes deslumbrar a sus usuarios."), ("You only dip for your own road.", "Solo cruzas por los de tu vía."), ("You use fog lights.", "Usas antiniebla.")],
  "Dazzle includes users of any other road or railway.", "El deslumbramiento incluye a usuarios de cualquier otra vía o ferrocarril.")
Q("dz9", "dazzle", "What problem does this picture show?", "¿Qué problema muestra esta imagen?",
  [("The weight behind raises the headlamp and it dazzles.", "El peso detrás levanta el faro y deslumbra."), ("Nothing: the light is correct.", "Ninguno: la luz es correcta."), ("The moped has no main beam.", "El ciclomotor no tiene luz de carretera.")],
  "With a passenger or load, adjust the headlamp.", "Con pasajero o carga, regula el faro.", fig=D.q_passenger_beam)
Q("dz10", "dazzle", "Dazzling other road users is…", "Deslumbrar a otros usuarios de la vía es…",
  [("A serious offence.", "Una infracción grave."), ("Not an offence.", "No es infracción."), ("A minor offence.", "Una infracción leve.")],
  "Fine of 200 €.", "Multa de 200 €.")
Q("dz11", "dazzle", "You carry a passenger at night. What should you check?", "Llevas pasajero de noche. ¿Qué debes comprobar?",
  [("That the headlamp doesn’t point too high.", "Que el faro no apunte demasiado alto."), ("That the passenger has a torch.", "Que el pasajero lleve linterna."), ("Nothing.", "Nada.")],
  "The extra weight behind lifts the front.", "El peso añadido detrás levanta la parte delantera.")

# ---------------------------------------------------------------- stop
Q("st1", "stop", "Your moped breaks down at night and you must leave it on the shoulder. Which lights must it have on?", "Tu ciclomotor se avería de noche y debes dejarlo en el arcén. ¿Qué luces debe llevar encendidas?",
  [("Position lights.", "Las de posición."), ("Main beam.", "La de carretera."), ("None, if it is on the shoulder.", "Ninguna, si está en el arcén.")],
  "Immobilised on carriageway or shoulder at night or in poor visibility: position lights.", "Inmovilizado en calzada o arcén de noche o con poca visibilidad: posición.", fig=D.q_shoulder_night)
Q("st2", "stop", "You park at night on a poorly lit travesía. Which lights must you leave on?", "Estacionas de noche en una travesía mal iluminada. ¿Qué luces debes dejar encendidas?",
  [("Position lights (or parking lights).", "Las de posición (o de estacionamiento)."), ("None.", "Ninguna."), ("Dipped beam.", "La de cruce.")],
  "A travesía is a road through a town: it needs them if poorly lit.", "La travesía atraviesa un poblado: si está mal iluminada, hacen falta.")
Q("st3", "stop", "Parked at night in a well-lit town street that is not a travesía, are position lights compulsory?", "Estacionado de noche en una calle de poblado bien iluminada que no es travesía, ¿son obligatorias las de posición?",
  [("No, if the lighting lets others see you in time.", "No, si la iluminación permite verte a tiempo."), ("Yes, always.", "Sí, siempre."), ("Only for mopeds.", "Solo para ciclomotores.")],
  "The street lamps do the job.", "Las farolas cumplen esa función.")
Q("st4", "stop", "You stop because of thick fog. Your moped has hazard lights. Should you use them?", "Te detienes por niebla espesa. Tu ciclomotor tiene luz de emergencia. ¿Debes usarla?",
  [("Yes, with the position lights.", "Sí, junto con las de posición."), ("No, only on motorways.", "No, solo en autopistas."), ("No, hazard lights are only for cars.", "No, la de emergencia es solo para turismos.")],
  "Immobilised in poor visibility: hazard lights if fitted.", "Inmovilizado con poca visibilidad: luz de emergencia si la tiene.")
Q("st5", "stop", "How do you warn that you are going to brake hard?", "¿Cómo adviertes que vas a frenar con fuerza?",
  [("Touching the brake repeatedly so the brake light flashes, or moving your arm up and down.", "Tocando el freno varias veces para que parpadee la luz de freno, o moviendo el brazo de arriba abajo."),
   ("With the horn.", "Con el claxon."), ("With the main beam.", "Con la luz de carretera.")],
  "Whenever possible, warn before braking hard.", "Siempre que sea posible, avisa antes de frenar fuerte.")
Q("st6", "stop", "Is it correct to leave the main beam on while stopped at night?", "¿Es correcto dejar la luz de carretera encendida parado de noche?",
  [("No, it is forbidden.", "No, está prohibido."), ("Yes, to be seen.", "Sí, para ser visto."), ("Yes, for less than 2 minutes.", "Sí, menos de 2 minutos.")],
  "Stopped: position lights, never main beam.", "Parado: posición, nunca carretera.")

# ---------------------------------------------------------------- fail
Q("fl1", "fail", "Your headlamp fails on the way and only a weaker light works. How fast may you go on?", "Se te avería el faro en ruta y solo funciona una luz más débil. ¿A qué velocidad puedes seguir?",
  [("Slow enough to stop within the lit area.", "Lo bastante despacio para detenerte dentro de la zona iluminada."), ("At your usual speed.", "A tu velocidad habitual."), ("At 20 km/h exactly.", "A 20 km/h exactos.")],
  "Never ride faster than what you can see.", "Nunca circules más rápido de lo que ves.", fig=D.q_weak_light)
Q("fl2", "fail", "Your rear light doesn’t work. What should you do?", "No te funciona la luz trasera. ¿Qué debes hacer?",
  [("Have it repaired before riding at night.", "Repararla antes de circular de noche."), ("Ride faster to spend less time on the road.", "Circular más deprisa para estar menos tiempo."), ("Nothing: the brake light is enough.", "Nada: basta la de freno.")],
  "Without it, nobody sees you from behind at night.", "Sin ella, de noche nadie te ve por detrás.")
Q("fl3", "fail", "When should you check that all your lights work?", "¿Cuándo conviene comprobar que funcionan todas las luces?",
  [("Before setting off.", "Antes de salir."), ("Only at the ITV.", "Solo en la ITV."), ("Only at night.", "Solo de noche.")],
  "A quick look at the front and rear before each ride.", "Un vistazo delante y detrás antes de cada viaje.")
Q("fl4", "fail", "Leaving your moped immobilised on the shoulder at night without lights is…", "Dejar el ciclomotor inmovilizado en el arcén de noche sin luces es…",
  [("A serious offence.", "Una infracción grave."), ("Allowed on the shoulder.", "Permitido en el arcén."), ("A minor offence.", "Una infracción leve.")],
  "Immobilised without lights in poor visibility: serious offence.", "Inmovilizado sin luces con poca visibilidad: infracción grave.")
Q("fl5", "fail", "Is the brake light compulsory on a moped?", "¿Es obligatoria la luz de freno en un ciclomotor?",
  [("Yes.", "Sí."), ("No, only on motorcycles.", "No, solo en motocicletas."), ("Only if it carries a passenger.", "Solo si lleva pasajero.")],
  "It is on the compulsory list of every moped.", "Figura en la lista de obligatorias de todo ciclomotor.")
Q("fl6", "fail", "Dirt covers your headlamp. What happens?", "La suciedad cubre tu faro. ¿Qué ocurre?",
  [("It lights less and can scatter the light.", "Alumbra menos y puede dispersar la luz."), ("Nothing.", "Nada."), ("It lights more.", "Alumbra más.")],
  "Keep the lenses clean.", "Mantén limpios los cristales.")
