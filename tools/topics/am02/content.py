# -*- coding: utf-8 -*-
"""Category AM, Topic 2 content (use of the road), bilingual. Every text is a (EN, ES) pair.

Written from the seat of a moped or a light quadricycle. The rules come from the Reglamento General de Circulación
(RD 1428/2003) as amended by RD 518/2026 (in force since 1 October 2026), the Ley sobre Tráfico (RDL 6/2015) and the
DGT's guidance for moped riders, as they stand in December 2026. Two figures are shared with Category B (road parts)
and Category A1/A2 (islands and roundabouts); the rest are original.
"""

from blocks import T, H2, H3, P, E, FIG, TABLE, BOX  # noqa: F401
from .diagrams import road_parts, island_sides, where_moped, shoulder_rules


def rows(pairs):
    return [[T(a, b)] for a, b in pairs]


def blocks():
    B = []

    # ---------------------------------------------------------------- how to use
    B.append(BOX("key", "What this topic is really about", "De qué va realmente este tema", [
        ("<b>Where a moped may ride</b>: which roads are closed to it, why out of town its place is the <b>right-hand shoulder</b>, why it never rides <b>side by side</b>, "
         "which lanes are not for it, and the rules every rider follows in <b>tunnels</b> and at <b>level crossings</b>. Everything here applies to <b>light quadricycles</b> too: in law they are four-wheeled mopeds.",
         "<b>Por dónde puede circular un ciclomotor</b>: qué vías tiene prohibidas, por qué fuera de poblado su sitio es el <b>arcén derecho</b>, por qué nunca va <b>en paralelo</b>, "
         "qué carriles no son para él y las normas de <b>túneles</b> y <b>pasos a nivel</b>. Todo vale también para los <b>cuatriciclos ligeros</b>: para la ley son ciclomotores de cuatro ruedas."),
        ("New since <b>1 October 2026</b> (RD 518/2026): two-wheeled mopeds may <b>no longer ride two abreast</b> on the shoulder — only bicycles may; <b>pavements</b> are closed to every vehicle; "
         "and <b>motorcycles</b> may use the shoulder in jams on signed stretches, without putting you at risk.",
         "Novedades desde el <b>1 de octubre de 2026</b> (RD 518/2026): los ciclomotores de dos ruedas <b>ya no pueden ir en columna de a dos</b> por el arcén (solo las bicicletas); "
         "las <b>aceras</b> quedan cerradas a todo vehículo; y las <b>motocicletas</b> pueden usar el arcén en atascos en tramos señalizados, sin ponerte en riesgo."),
    ]))

    # ---------------------------------------------------------------- 1. safe use
    B.append(H2("1", "A safe use of public roads", "Un uso seguro de las vías públicas"))
    B.append(P(
        "The road is shared by <b>drivers, pedestrians and animals</b>. Four principles keep it working for everybody:",
        "En la vía conviven <b>conductores, peatones y animales</b>. Cuatro principios hacen que funcione para todos:"))
    B.append(TABLE(
        [T("Principle", "Principio"), T("What it means on a moped", "Qué significa en ciclomotor")],
        [
            [T("<b>Don’t annoy</b>", "<b>No molestar</b>"), T("Keep to the rules and signs and be courteous: no needless noise, no blocking others.", "Respetar normas y señales y ser cortés: sin ruidos innecesarios ni estorbar a los demás.")],
            [T("<b>Don’t surprise</b>", "<b>No sorprender</b>"), T("No sudden swerves or stops. Others must be able to predict what you will do.", "Nada de giros ni frenazos súbitos. Los demás deben poder prever lo que vas a hacer.")],
            [T("<b>Warn</b>", "<b>Advertir</b>"), T("Signal early. <b>Signalling does not give you the right</b> to make the manoeuvre: it must still be safe.", "Señalizar con antelación. <b>Advertir no da derecho</b> a realizar la maniobra: tiene que poder hacerse sin peligro.")],
            [T("<b>Understand</b>", "<b>Comprender</b>"), T("Read others’ signals and forgive their mistakes, without turning aggressive.", "Entender las advertencias de los demás y disculpar sus errores, sin volverse agresivo.")],
        ],
        widths=["24%", "76%"],
    ))
    B.append(H3("1.1 Your duties as a rider", "1.1 Tus obligaciones como conductor"))
    B.append(TABLE(
        [T("Duty", "Obligación")],
        rows([
            ("Ride with <b>care and caution</b>, to avoid harm to yourself or others. Riding <b>negligently or recklessly</b> is prohibited. <b>No weaving</b> between vehicles, least of all in dense traffic.",
             "Conducir con <b>diligencia y precaución</b> para evitar todo daño, propio o ajeno. Prohibido conducir de forma <b>negligente o temeraria</b>. <b>Nada de zigzag</b> entre vehículos, sobre todo con tráfico denso."),
            ("Stay able to <b>control the moped</b> at all times, and take <b>extra care</b> near children, older people, blind people and people with reduced mobility.",
             "Estar siempre en condiciones de <b>controlar el ciclomotor</b> y extremar las precauciones cerca de niños, personas mayores, invidentes y personas con movilidad reducida."),
            ("Keep your <b>freedom of movement</b>, your <b>field of vision</b> and <b>constant attention</b>: a correct position for you and your passenger, and any load well placed.",
             "Mantener la <b>libertad de movimientos</b>, el <b>campo de visión</b> y la <b>atención permanente</b>: posición correcta tuya y del pasajero, y la carga bien colocada."),
        ]),
    ))
    B.append(H3("1.2 Phone, headphones and screens", "1.2 Móvil, auriculares y pantallas"))
    B.append(TABLE(
        [T("Device", "Dispositivo"), T("Rule", "Norma")],
        [
            [T("<b>Mobile phone</b>", "<b>Teléfono móvil</b>"), T("Prohibited while riding — <b>even just held in your hand</b>. Only without using your hands and without headphones.",
                                                                 "Prohibido conduciendo, <b>incluso solo sujetándolo con la mano</b>. Solo se permite sin usar las manos y sin auriculares.")],
            [T("<b>Headphones</b>", "<b>Auriculares</b>"), T("Prohibited when connected to a sound device. <b>Exception</b>: a certified or approved <b>wireless system built into the helmet</b>, used <b>only to talk (intercom) or to navigate</b>.",
                                                           "Prohibidos si están conectados a un aparato de sonido. <b>Excepción</b>: un <b>sistema inalámbrico integrado en el casco</b>, certificado u homologado, usado <b>solo para intercomunicación o navegación</b>.")],
            [T("<b>Screens and GPS</b>", "<b>Pantallas y GPS</b>"), T("Screens with internet, TV or video are incompatible with riding. A <b>GPS</b> is allowed, but <b>not handled while moving</b>.",
                                                                    "Las pantallas con internet, TV o vídeo son incompatibles con la conducción. El <b>GPS</b> se permite, pero <b>sin manipularlo en marcha</b>.")],
        ],
        widths=["22%", "78%"],
    ))
    B.append(BOX("trap", "Helmet intercom: yes. Earphones under the helmet: no", "Intercomunicador del casco: sí. Auriculares bajo el casco: no", [
        ("A wireless system <b>built into the helmet</b> for talking or navigation is allowed. Earphones for music, or a phone wedged inside the helmet, are not.",
         "Un sistema inalámbrico <b>integrado en el casco</b> para hablar o navegar está permitido. Los auriculares con música, o un móvil metido dentro del casco, no."),
    ]))
    B.append(H3("1.3 Other prohibitions", "1.3 Otras prohibiciones"))
    B.append(TABLE(
        [T("Prohibited", "Prohibido"), T("Detail", "Detalle")],
        [
            [T("Hindering or endangering others", "Entorpecer o poner en peligro"), T("Don’t obstruct traffic or cause danger, harm or needless nuisance.", "No entorpecer la circulación ni causar peligro, perjuicios o molestias innecesarias.")],
            [T("Throwing things onto the road", "Arrojar objetos a la vía"), T("Nothing that could cause a <b>fire</b>, pollution or danger — a cigarette end included.", "Nada que pueda causar un <b>incendio</b>, contaminación o peligro, colillas incluidas.")],
            [T("Leaving an obstacle you created", "Dejar un obstáculo creado"), T("If your moped falls or your load drops, <b>signal it and remove it as soon as possible</b>.", "Si se te cae el ciclomotor o la carga, <b>señalízalo y retíralo cuanto antes</b>.")],
            [T("Radar <b>jammers</b> and <b>detectors</b>", "<b>Inhibidores</b> y <b>detectores</b> de radar"), T("Prohibited, and so is warning others about the police. Apps that only say where speed cameras are <b>are allowed</b>.",
                                                                                                    "Prohibidos, igual que avisar a otros de la presencia de agentes. Los avisadores que solo informan de dónde hay radares <b>están permitidos</b>.")],
            [T("Noise and fumes", "Ruidos y gases"), T("Above the limits — above all an <b>open exhaust</b> (<i>escape libre</i>) with no silencer.", "Por encima de los límites, sobre todo el <b>escape libre</b>, sin silenciador.")],
            [T("Refuelling carelessly", "Repostar sin precauciones"), T("Engine <b>stopped</b>, <b>lights off</b>, phone and radio off.", "Con el motor <b>parado</b>, las <b>luces apagadas</b> y el móvil y la radio apagados.")],
        ],
        widths=["30%", "70%"],
    ))

    # ---------------------------------------------------------------- 2. parts and types of road
    B.append(H2("2", "Parts and types of road", "Partes y tipos de vía"))
    B.append(FIG(road_parts, "A dual carriageway in cross-section. Each plataforma is a carriageway plus its two hard shoulders; the median separates them. A moped never rides on a road like this.",
                 "Una autovía en sección. Cada plataforma es una calzada con sus dos arcenes; la mediana las separa. Un ciclomotor nunca circula por una vía así."))
    B.append(TABLE(
        [T("Term", "Término"), T("Meaning", "Significado")],
        [
            [T("<b>Calzada</b> (carriageway)", "<b>Calzada</b>"), T("The part of the road <b>for vehicles</b>.", "Parte de la vía <b>destinada a la circulación de vehículos</b>.")],
            [T("<b>Carril</b> (lane)", "<b>Carril</b>"), T("A strip of the carriageway wide enough for <b>one line of cars</b> (not motorcycles), marked or not.", "Banda de la calzada que permite el paso de <b>una fila de automóviles</b> que no sean motocicletas, delimitada o no.")],
            [T("<b>Arcén</b> (hard shoulder)", "<b>Arcén</b>"), T("Paved strip <b>next to the carriageway</b>, not for automobiles except in exceptional cases. <b>Out of town, your place.</b>",
                                                               "Franja afirmada <b>contigua a la calzada</b>, no destinada a automóviles salvo en casos excepcionales. <b>Fuera de poblado, tu sitio.</b>")],
            [T("<b>Acera</b> (pavement)", "<b>Acera</b>"), T("Strip along the road <b>for pedestrians</b>. No vehicle may ride on it.", "Zona longitudinal <b>para peatones</b>. Ningún vehículo puede circular por ella.")],
            [T("<b>Mediana</b>, <b>isleta</b>, <b>refugio</b>", "<b>Mediana</b>, <b>isleta</b>, <b>refugio</b>"), T("Median between two carriageways · island that channels traffic · pedestrian refuge on the carriageway.",
                                                                                                           "Franja entre dos calzadas · zona que canaliza el tráfico · zona peatonal protegida en la calzada.")],
        ],
        widths=["28%", "72%"],
    ))
    B.append(H3("2.1 Types of road — and which are yours", "2.1 Tipos de vía y cuáles son para ti"))
    B.append(TABLE(
        [T("Road", "Vía"), T("What it is", "Qué es"), T("Moped?", "¿Ciclomotor?")],
        [
            [T("<b>Vía urbana</b>", "<b>Vía urbana</b>"), T("Every road of a town, except travesías.", "Toda vía de una población, salvo las travesías."), T("<b>Yes</b>", "<b>Sí</b>")],
            [T("<b>Travesía</b>", "<b>Travesía</b>"), T("The stretch of a carretera that runs <b>through a town</b>.", "Tramo de <b>carretera</b> que discurre <b>por poblado</b>."), T("<b>Yes</b>", "<b>Sí</b>")],
            [T("<b>Carretera convencional</b>", "<b>Carretera convencional</b>"), T("Any carretera that is not an autopista, autovía or vía para automóviles.", "Toda carretera que no es autopista, autovía ni vía para automóviles."), T("<b>Yes</b>, on the shoulder", "<b>Sí</b>, por el arcén")],
            [T("<b>Autopista</b>", "<b>Autopista</b>"), T("Only for automobiles; separate carriageways; <b>no access</b> from properties; no level crossings.", "Solo para automóviles; calzadas separadas; <b>sin accesos</b> desde las propiedades; sin cruces a nivel."), T("<b>No</b>", "<b>No</b>")],
            [T("<b>Autovía</b>", "<b>Autovía</b>"), T("Separate carriageways; no level crossings; <b>limited access</b> from properties.", "Calzadas separadas; sin cruces a nivel; <b>accesos limitados</b> desde las propiedades."), T("<b>No</b>", "<b>No</b>")],
            [T("<b>Vía para automóviles</b>", "<b>Vía para automóviles</b>"), T("Single carriageway <b>reserved for automobiles</b>, without access to properties.", "Una sola calzada <b>reservada a automóviles</b>, sin accesos a las propiedades."), T("<b>No</b>", "<b>No</b>")],
        ],
        widths=["24%", "56%", "20%"],
    ))
    B.append(FIG(where_moped, "Where a moped (or a light quadricycle) may ride, and where it may not. A tick means allowed; a cross, forbidden.",
                 "Por dónde puede circular un ciclomotor (o un cuatriciclo ligero) y por dónde no. Una marca verde significa permitido; una cruz, prohibido."))
    B.append(BOX("key", "Roads closed to mopeds", "Vías prohibidas a los ciclomotores", [
        ("<b>Autopistas and autovías</b>: closed to mopeds, light quadricycles, vehicles for reduced mobility, cycles, animal-drawn vehicles and VMP (art. 38 RGC). "
         "Cyclists <b>over 14</b> may use the shoulder of an autovía — <b>mopeds never</b>.",
         "<b>Autopistas y autovías</b>: prohibidas a ciclomotores, cuatriciclos ligeros, vehículos para personas de movilidad reducida, ciclos, vehículos de tracción animal y VMP (art. 38 RGC). "
         "Los ciclistas <b>mayores de 14 años</b> pueden usar el arcén de la autovía; los <b>ciclomotores, nunca</b>."),
        ("<b>Vías para automóviles</b>: reserved for automóviles, and a moped is not one (Topic 1: it is not even a motor vehicle in law).",
         "<b>Vías para automóviles</b>: reservadas a los automóviles, y el ciclomotor no lo es (Tema 1: para la ley ni siquiera es vehículo de motor)."),
        ("Any road with the <b>no-mopeds sign</b> (R-105), which also bans vehicles for reduced mobility. Where a <b>track for mopeds</b> is signed (R-407b), you <b>must</b> use it.",
         "Cualquier vía con la señal de <b>entrada prohibida a ciclomotores</b> (R-105), que prohíbe también los vehículos de movilidad reducida. Si hay una <b>vía para ciclomotores</b> señalizada (R-407b), es <b>obligatorio</b> usarla."),
    ]))

    # ---------------------------------------------------------------- 3. the hard shoulder
    B.append(H2("3", "The hard shoulder: your place out of town", "El arcén: tu sitio fuera de poblado"))
    B.append(P(
        "Mopeds, cycles, vehicles for reduced mobility, animal-drawn vehicles and light special vehicles, when there is <b>no road or lane meant for them</b>, ride on the <b>right-hand shoulder</b> "
        "if it is <b>passable and wide enough</b> for that vehicle. If it is not, they use <b>only the part of the carriageway they need</b> (art. 36 RGC).",
        "Los ciclomotores, ciclos, vehículos para personas de movilidad reducida, de tracción animal y especiales ligeros, si <b>no existe vía o parte de ella destinada a ellos</b>, circulan por el <b>arcén de su derecha</b> "
        "si es <b>transitable y suficiente</b> para ese vehículo. Si no lo es, usan <b>la parte imprescindible de la calzada</b> (art. 36 RGC)."))
    B.append(FIG(shoulder_rules, "On a passable shoulder, ride on it. Two mopeds go one behind the other. If the shoulder is not fit to ride on, use only the edge of the carriageway that you need.",
                 "Con arcén transitable, se circula por él. Dos ciclomotores van uno detrás de otro. Si el arcén no es transitable, se usa solo el borde imprescindible de la calzada."))
    B.append(TABLE(
        [T("Situation", "Situación"), T("Rule", "Norma")],
        [
            [T("Shoulder <b>passable and wide enough</b>", "Arcén <b>transitable y suficiente</b>"), T("Ride <b>on the shoulder</b>, not in the lane.", "Circular <b>por el arcén</b>, no por el carril.")],
            [T("Shoulder with gravel, holes, works or obstacles, or too narrow", "Arcén con gravilla, baches, obras u obstáculos, o demasiado estrecho"), T("Use <b>only the part of the carriageway you need</b>, close to its right-hand edge.", "Usar <b>la parte imprescindible de la calzada</b>, junto a su borde derecho.")],
            [T("<b>Light quadricycle</b>", "<b>Cuatriciclo ligero</b>"), T("The same rule: the shoulder must be <b>wide enough for it</b>. If it is narrower than the vehicle, use the part of the carriageway it needs.",
                                                                          "La misma norma: el arcén debe ser <b>suficiente para él</b>. Si es más estrecho que el vehículo, usa la parte imprescindible de la calzada.")],
            [T("A road or lane <b>meant for mopeds</b>", "Vía o carril <b>destinado a ciclomotores</b>"), T("Use it (sign R-407b: compulsory for mopeds, closed to everyone else).", "Usarlo (señal R-407b: obligatoria para ciclomotores y prohibida a los demás).")],
            [T("<b>Side by side</b>", "<b>En paralelo</b>"), T("<b>Prohibited.</b> Of the vehicles that must use the shoulder, only <b>bicycles</b> may ride two abreast.", "<b>Prohibido.</b> De los vehículos obligados a usar el arcén, solo las <b>bicicletas</b> pueden ir en columna de a dos.")],
            [T("<b>Overtaking</b> another vehicle that uses the shoulder", "<b>Adelantar</b> a otro que usa el arcén"), T("Allowed only if you ride alongside it for no more than <b>15 seconds</b> or <b>200 metres</b>. Breaking this is a <b>serious</b> offence.",
                                                                                                                 "Solo si la marcha en paralelo no supera <b>15 segundos</b> ni <b>200 metros</b>. Incumplirlo es infracción <b>grave</b>.")],
        ],
        widths=["36%", "64%"],
    ))
    B.append(BOX("trap", "Two abreast: gone since October 2026", "En columna de a dos: se acabó en octubre de 2026", [
        ("Older books — and the DGT’s own moped page, last updated in 2022 — say two-wheeled mopeds may ride <b>two abreast</b> on a wide shoulder. "
         "RD 518/2026 rewrote article 36: since <b>1 October 2026</b> only <b>bicycles</b> may. On a moped, always <b>single file</b>.",
         "Los libros antiguos, y la propia página de la DGT sobre ciclomotores (actualizada en 2022), dicen que los ciclomotores de dos ruedas pueden ir <b>en columna de a dos</b> por un arcén amplio. "
         "El RD 518/2026 reescribió el artículo 36: desde el <b>1 de octubre de 2026</b> solo pueden las <b>bicicletas</b>. En ciclomotor, siempre <b>en hilera</b>."),
    ]))
    B.append(E(
        "Motorcycles on the shoulder in a jam (since 1 October 2026)", "Motocicletas por el arcén en atascos (desde el 1 de octubre de 2026)",
        "On <b>signed stretches</b>, when traffic in the lanes is <b>stopped by congestion</b>, <b>motorcycles</b> may use the right-hand shoulder at up to <b>30 km/h</b>, in single file. "
        "It is their rule, not yours: you were already on the shoulder. They must <b>not put at risk</b> those obliged to ride there — you — and must <b>leave the shoulder</b> if necessary.",
        "En <b>tramos señalizados</b>, con la circulación de los carriles <b>detenida por congestión</b>, las <b>motocicletas</b> pueden usar el arcén derecho a <b>30 km/h</b> como máximo, en columna de a uno. "
        "Es su norma, no la tuya: tú ya ibas por el arcén. No deben <b>poner en riesgo</b> a quienes están obligados a circular por él (tú) y deben <b>abandonar el arcén</b> si es preciso.",
        pills_=[T("motorcycles only", "solo motocicletas"), T("≤ 30 km/h", "≤ 30 km/h"), T("they give way to you", "deben respetarte")]))
    B.append(P(
        "You share the shoulder with people on foot. <b>Pedestrians</b> without a pavement walk on the <b>left</b> of their direction — so on your shoulder they come <b>towards you</b>. "
        "Someone <b>pushing a two-wheeled moped</b> is a pedestrian, but must walk on the <b>right</b>, with the traffic.",
        "Compartes el arcén con quien va a pie. Los <b>peatones</b> sin acera circulan por la <b>izquierda</b> de su sentido, así que por tu arcén vienen <b>de frente</b>. "
        "Quien <b>empuja un ciclomotor de dos ruedas</b> es peatón, pero debe ir por la <b>derecha</b>, en el sentido de la circulación."))

    # ---------------------------------------------------------------- 4. on the carriageway
    B.append(H2("4", "On the carriageway", "Por la calzada"))
    B.append(P(
        "In town there is usually no shoulder, and out of town the shoulder is sometimes not fit to ride on. On the carriageway, keep <b>to the right, as close to the edge as is sensible</b>; "
        "on <b>bends and brows with poor visibility</b> leave the opposite half <b>completely free</b>.",
        "En poblado no suele haber arcén, y fuera de poblado a veces no es transitable. Por la calzada, circula <b>por la derecha y lo más cerca posible del borde</b> que sea prudente; "
        "en <b>curvas y cambios de rasante de visibilidad reducida</b>, deja <b>completamente libre</b> la mitad contraria."))
    B.append(TABLE(
        [T("Road", "Vía"), T("Where you ride", "Por dónde circulas")],
        [
            [T("Street with <b>one lane</b> each way", "Calle con <b>un carril</b> por sentido"), T("On the right, near the edge, leaving room to pass oncoming traffic safely.", "Por la derecha, cerca del borde, con separación suficiente para cruzarte con seguridad.")],
            [T("Two-way street with <b>two or more lanes</b> each way", "Calle de doble sentido con <b>dos o más carriles</b> por sentido"), T("The <b>right-hand lane</b> (DGT guidance for mopeds), unless there is a lane meant for mopeds.", "El <b>carril derecho</b> (criterio de la DGT para ciclomotores), salvo que haya uno destinado a ciclomotores.")],
            [T("Road with <b>two carriageways</b>", "Vía con <b>dos calzadas</b>"), T("The carriageway on the <b>right</b>.", "La calzada de la <b>derecha</b>.")],
            [T("<b>Island</b> between two directions", "<b>Isleta</b> entre dos sentidos"), T("Keep it on your <b>left</b>. On a <b>one-way</b> road: either side.", "Se deja a la <b>izquierda</b>. En <b>sentido único</b>: por cualquier lado.")],
            [T("<b>Roundabout</b>", "<b>Glorieta</b>"), T("Go round with the <b>centre on your left</b> (anticlockwise).", "Se circula dejando el <b>centro a la izquierda</b> (en sentido contrario a las agujas del reloj).")],
        ],
        widths=["40%", "60%"],
    ))
    B.append(FIG(island_sides, "An island between two directions stays on your left; on a one-way road you may pass either side. In a roundabout, the centre stays on your left.",
                 "Una isleta entre dos sentidos se deja a la izquierda; en sentido único se puede pasar por cualquier lado. En una glorieta, el centro queda a la izquierda."))
    B.append(BOX("trap", "No weaving", "Nada de zigzag", [
        ("In a town jam, <b>zigzagging between the lanes</b> to get ahead is prohibited — on a moped as in any vehicle.",
         "En un atasco urbano, <b>zigzaguear entre los carriles</b> para avanzar está prohibido, en ciclomotor como en cualquier vehículo."),
    ]))

    # ---------------------------------------------------------------- 5. lanes and areas
    B.append(H2("5", "Lanes and areas that are not for you", "Carriles y zonas que no son para ti"))
    B.append(TABLE(
        [T("Lane or area", "Carril o zona"), T("Moped", "Ciclomotor")],
        [
            [T("<b>VAO</b> (high-occupancy) lane", "Carril <b>VAO</b>"), T("<b>Prohibited</b> by name to mopeds, cycles, VMP and pedestrians. Motorcycles may use it, even alone.", "<b>Prohibido</b> expresamente a ciclomotores, ciclos, VMP y peatones. Las motocicletas sí pueden, aunque vayan solas.")],
            [T("<b>Bus lane</b>", "<b>Carril bus</b>"), T("Only for buses and the vehicles its signs allow. Not for you.", "Solo para autobuses y los vehículos que indique su señalización. No para ti.")],
            [T("<b>Cycle routes</b> (carril bici, pista bici, acera bici…)", "<b>Vías ciclistas</b> (carril bici, pista bici, acera bici…)"), T("For cycles. Other vehicles only where the authority allows it and signs say so.", "Para ciclos. Otros vehículos solo si lo autoriza la autoridad y lo indica la señalización.")],
            [T("<b>Pavements</b>", "<b>Aceras</b>"), T("<b>No vehicle may ride on them</b> (art. 152). A council may let two-wheelers <b>park</b> on pavements only if pedestrians are not hindered.",
                                                     "<b>Prohibida la circulación de cualquier vehículo</b> (art. 152). Un ayuntamiento puede permitir <b>estacionar</b> vehículos de dos ruedas en la acera solo si no se entorpece a los peatones.")],
            [T("Other <b>pedestrian zones</b>", "Otras <b>zonas peatonales</b>"), T("A council may let cyclists and VMP share them with pedestrians — not mopeds.", "El ayuntamiento puede permitir en ellas ciclistas y VMP junto a los peatones; ciclomotores, no.")],
            [T("Lane opened <b>against the usual direction</b> to ease traffic", "Carril en <b>sentido contrario al habitual</b> por fluidez"), T("Only <b>motorcycles and cars</b> without a trailer. Not mopeds.", "Solo <b>motocicletas y turismos</b> sin remolque. Ciclomotores, no.")],
            [T("<b>Low-emission zones</b>", "<b>Zonas de bajas emisiones</b>"), T("Councils may restrict entry by environmental label — mopeds included.", "Los ayuntamientos pueden restringir la entrada según el distintivo ambiental, también a los ciclomotores.")],
        ],
        widths=["34%", "66%"],
    ))
    B.append(BOX("trap", "Motorcycle ≠ moped", "Motocicleta ≠ ciclomotor", [
        ("The VAO lane and the contraflow lane admit <b>motorcycles</b>. Exam questions swap the two words: a <b>moped</b> may use neither.",
         "El carril VAO y el de sentido contrario admiten <b>motocicletas</b>. Las preguntas del examen cambian una palabra por otra: el <b>ciclomotor</b> no puede usar ninguno."),
    ]))

    # ---------------------------------------------------------------- 6. tunnels and level crossings
    B.append(H2("6", "Tunnels and level crossings", "Túneles y pasos a nivel"))
    B.append(H3("6.1 Tunnels and underpasses", "6.1 Túneles y pasos inferiores"))
    B.append(TABLE(
        [T("Rule", "Norma"), T("Detail", "Detalle")],
        [
            [T("<b>Signs</b>", "<b>Señalización</b>"), T("Tunnels of <b>any length</b>, and underpasses <b>over 200 m</b>, are signed.", "Los túneles de <b>cualquier longitud</b> y los pasos inferiores de <b>más de 200 m</b> están señalizados.")],
            [T("<b>Instructions</b>", "<b>Indicaciones</b>"), T("Obey the <b>traffic lights</b> (don’t enter on red), the <b>variable-message panels</b> and instructions over <b>loudspeakers</b>.", "Obedecer los <b>semáforos</b> (no entrar si no lo permiten), los <b>paneles de mensaje variable</b> y las instrucciones por <b>megafonía</b>.")],
            [T("<b>Forbidden</b>", "<b>Prohibido</b>"), T("<b>Stopping, parking, turning round and reversing.</b> Use the lights required (Topic 7).", "<b>Parar, estacionar, cambiar de sentido y marchar hacia atrás.</b> Usar el alumbrado correspondiente (Tema 7).")],
            [T("<b>Overtaking</b>", "<b>Adelantamiento</b>"), T("<b>Forbidden</b> in two-way tunnels, unless there is <b>more than one lane for your direction</b>.", "<b>Prohibido</b> en túneles de doble sentido, salvo que haya <b>más de un carril para tu sentido</b>.")],
            [T("<b>Distance</b> (not overtaking)", "<b>Distancia</b> (sin adelantar)"), T("At least <b>100 m or 4 seconds</b> from the vehicle in front.", "Al menos <b>100 m o 4 segundos</b> con el vehículo de delante.")],
            [T("<b>Held up</b> more than 2 minutes", "<b>Detenido</b> más de 2 minutos"), T("Switch the <b>engine off</b>, keeping the position lights on.", "Parar el <b>motor</b>, manteniendo encendidas las luces de posición.")],
        ],
        widths=["28%", "72%"],
    ))
    B.append(H3("6.2 Level crossings", "6.2 Pasos a nivel"))
    B.append(TABLE(
        [T("Situation", "Situación"), T("Rule", "Norma")],
        [
            [T("<b>Approaching</b>", "<b>Al aproximarse</b>"), T("Extreme care, and <b>slow down below</b> the maximum allowed.", "<b>Extremar la prudencia</b> y <b>reducir la velocidad por debajo</b> de la máxima permitida.")],
            [T("Barriers or half-barriers <b>down or moving</b>, or <b>red lights</b>", "Barreras o semibarreras <b>bajadas o en movimiento</b>, o <b>semáforo</b> en rojo"), T("<b>Do not enter.</b> Wait one behind another until the way is clear.", "<b>No entrar.</b> Esperar uno detrás de otro hasta tener paso libre.")],
            [T("<b>No barriers</b> and no lights", "<b>Sin barreras</b> ni semáforos"), T("Make sure <b>no train is coming</b>. You need not stop to look, unless a STOP sign says so.", "Asegurarse de que <b>no viene ningún tren</b>. No es obligatorio detenerse, salvo que lo exija una señal de STOP.")],
            [T("<b>Crossing</b>", "<b>El cruce</b>"), T("<b>Without delay</b>, and only if you will <b>not get stuck</b> inside.", "<b>Sin demora</b> y solo si no hay riesgo de <b>quedar inmovilizado</b> dentro.")],
            [T("Your moped <b>stalls</b> on the crossing", "El ciclomotor <b>se queda parado</b> en el paso"), T("Get off and <b>push it clear</b> at once. If you can’t, do everything possible to <b>warn the train driver</b> and other road users in time.",
                                                                                                         "Bajar y <b>sacarlo empujando</b> de inmediato. Si no se puede, hacer todo lo posible para <b>avisar al maquinista</b> y a los demás usuarios con antelación.")],
        ],
        widths=["34%", "66%"],
    ))
    B.append(P(
        "<b>Trains</b> always have priority. <b>Trams</b> have priority from the right and from the left, except over priority vehicles on urgent service. "
        "Since October 2026, overtaking <b>on a level crossing</b> is forbidden with no exceptions (Topic 5).",
        "Los <b>trenes</b> tienen siempre prioridad. Los <b>tranvías</b>, por la derecha y por la izquierda, salvo frente a vehículos prioritarios en servicio de urgencia. "
        "Desde octubre de 2026, adelantar <b>en un paso a nivel</b> está prohibido sin excepciones (Tema 5)."))

    # ---------------------------------------------------------------- 7. traps
    B.append(H2("7", "Classic exam traps", "Trampas clásicas del examen"))
    B.append(BOX("trap", "Read twice", "Lee dos veces", [
        ("Autopista, autovía, vía para automóviles: <b>never</b> on a moped or a light quadricycle. The autovía shoulder is for cyclists over 14, <b>not for mopeds</b>.",
         "Autopista, autovía, vía para automóviles: <b>nunca</b> en ciclomotor ni en cuatriciclo ligero. El arcén de la autovía es para ciclistas mayores de 14 años, <b>no para ciclomotores</b>."),
        ("Out of town: the shoulder <b>if passable and wide enough</b>; if not, <b>only the part of the carriageway you need</b> — not the middle of the lane.",
         "Fuera de poblado: el arcén <b>si es transitable y suficiente</b>; si no, <b>la parte imprescindible de la calzada</b>, no el centro del carril."),
        ("Side by side on the shoulder: <b>bicycles only</b>. Two mopeds: one behind the other (since October 2026).", "En paralelo por el arcén: <b>solo bicicletas</b>. Dos ciclomotores: uno detrás de otro (desde octubre de 2026)."),
        ("Overtaking on the shoulder: alongside for no more than <b>15 s or 200 m</b>.", "Adelantar por el arcén: en paralelo no más de <b>15 s o 200 m</b>."),
        ("VAO, contraflow lane: <b>motorcycles</b> yes, <b>mopeds</b> no. Bus lane and cycle lane: no.", "VAO y carril en sentido contrario: <b>motocicletas</b> sí, <b>ciclomotores</b> no. Carril bus y carril bici: no."),
        ("Pavement: no vehicle rides on it. Parking a two-wheeler there: only if the council allows it.", "Acera: ningún vehículo circula por ella. Estacionar un vehículo de dos ruedas: solo si el ayuntamiento lo permite."),
        ("Phone: prohibited <b>even just held</b>. Helmet intercom or navigation: allowed. Earphones with music: prohibited.", "Móvil: prohibido <b>incluso solo sujeto</b>. Intercomunicador o navegador del casco: permitido. Auriculares con música: prohibido."),
        ("Signalling a manoeuvre <b>does not give you the right</b> to make it.", "Señalizar una maniobra <b>no da derecho</b> a realizarla."),
        ("Tunnel: <b>100 m or 4 s</b>; no stopping, parking, turning round or reversing; more than 2 minutes held up: engine off.", "Túnel: <b>100 m o 4 s</b>; prohibido parar, estacionar, cambiar de sentido y marcha atrás; detenido más de 2 minutos: motor apagado."),
        ("Level crossing without barriers: no need to stop (unless STOP), but make sure no train is coming. Barriers <b>moving</b>: don’t enter.", "Paso a nivel sin barreras: no es obligatorio parar (salvo STOP), pero asegúrate de que no viene un tren. Barreras <b>en movimiento</b>: no entrar."),
    ]))

    # ---------------------------------------------------------------- 8. numbers
    B.append(H2("8", "Key numbers on one page", "Números clave en una página"))
    B.append(TABLE(
        [T("Item", "Concepto"), T("Number", "Cifra")],
        [
            [T("Overtaking between vehicles on the shoulder: side by side for no more than", "Adelantamiento entre vehículos del arcén: en paralelo no más de"), T("15 s or 200 m", "15 s o 200 m")],
            [T("Cyclists allowed on an autovía shoulder", "Ciclistas en el arcén de la autovía"), T("over 14 (mopeds: never)", "mayores de 14 años (ciclomotores: nunca)")],
            [T("Motorcycles on the shoulder in a jam", "Motocicletas por el arcén en atascos"), T("≤ 30 km/h, single file", "≤ 30 km/h, en columna de a uno")],
            [T("Tunnels: distance when not overtaking", "Túneles: distancia sin adelantar"), T("≥ 100 m or 4 s", "≥ 100 m o 4 s")],
            [T("Tunnels: held up, engine off after", "Túneles: detenido, motor apagado a partir de"), T("2 minutes", "2 minutos")],
            [T("Underpasses signed from", "Pasos inferiores señalizados desde"), T("200 m (tunnels: any length)", "200 m (túneles: cualquier longitud)")],
        ],
        widths=["60%", "40%"],
        cls="small",
    ))
    return B


# ------------------------------------------------------------------------------------------
QUIZ_IDS = ["sf2", "rd1", "rd7", "sh2", "sh4", "sh6", "cw2", "cw4", "ln1", "ln5", "tn1", "lc1"]


def quiz():
    from .bank import BANK
    by_id = {q["id"]: q for q in BANK}
    out = []
    for i, qid in enumerate(QUIZ_IDS):
        q = by_id[qid]
        opts = [T(o["en"], o["es"]) for o in q["o"]]
        k = i % 3
        order = opts[1:]
        order.insert(k, opts[0])
        out.append((T(q["q"]["en"], q["q"]["es"]), order, k, T(q["why"]["en"], q["why"]["es"]), q.get("fig")))
    return out


SOURCES = [
    ("Reglamento General de Circulación (RD 1428/2003), arts. 3, 18, 29–41, 122 and 152–157 — consolidated text", "https://www.boe.es/buscar/act.php?id=BOE-A-2003-23514"),
    ("Real Decreto 518/2026 (BOE 26-06-2026): new art. 36 (shoulder; two abreast only for bicycles; motorcycles in jams), VAO lanes, pavements and urban rules (title VI), in force 1 October 2026", "https://www.boe.es/boe/dias/2026/06/26/pdfs/BOE-A-2026-13889.pdf"),
    ("Ley sobre Tráfico (RDL 6/2015), arts. 13, 16 and 17: phones and headphones, use of lanes and of the shoulder", "https://www.boe.es/buscar/act.php?id=BOE-A-2015-11722"),
    ("DGT, “En ciclomotor” (updated 30-11-2022): roads closed to mopeds, the shoulder, lanes in town — its two-abreast rule predates RD 518/2026", "https://www.dgt.es/muevete-con-seguridad/viaja-seguro/en-ciclomotor/"),
    ("DGT, Fichas de seguimiento de la enseñanza de la conducción, Permiso AM (2023): the AM theory syllabus", "https://www.dgt.es/export/sites/web-DGT/.galleries/downloads/nuestros_servicios/para-colaboradores-y-empresas/autoescuelas/CUADERNILLO-FORMACION-DGT-AM.pdf"),
]

GLOSSARY = [
    ("vía pública", "public road"),
    ("no molestar · no sorprender · advertir · comprender", "don’t annoy · don’t surprise · warn · understand"),
    ("conducción negligente / temeraria", "careless / reckless riding"),
    ("zigzaguear", "to weave between vehicles"),
    ("dispositivo inalámbrico integrado en el casco", "helmet-integrated wireless device (intercom)"),
    ("inhibidor · detector de radar", "radar jammer · radar detector"),
    ("escape libre", "open exhaust (no silencer)"),
    ("calzada · carril · arcén · acera", "carriageway · lane · hard shoulder · pavement"),
    ("arcén transitable y suficiente", "shoulder fit to ride on and wide enough"),
    ("la parte imprescindible de la calzada", "only the part of the carriageway you need"),
    ("en posición paralela · en columna de a dos · en hilera", "side by side · two abreast · in single file"),
    ("vía urbana · travesía · vía interurbana", "town road · travesía (road through a town) · road outside towns"),
    ("autopista · autovía · vía para automóviles", "motorway · dual carriageway · road for automobiles only"),
    ("carretera convencional", "ordinary road"),
    ("isleta · glorieta", "traffic island · roundabout"),
    ("carril VAO", "high-occupancy vehicle lane"),
    ("carril bus · vía ciclista · carril bici", "bus lane · cycle route · cycle lane"),
    ("zona peatonal", "pedestrian zone"),
    ("zona de bajas emisiones", "low-emission zone"),
    ("carril en sentido contrario al habitual", "contraflow lane"),
    ("túnel · paso inferior", "tunnel · underpass"),
    ("paso a nivel · barrera · semibarrera", "level crossing · barrier · half-barrier"),
    ("maquinista", "train driver"),
]
