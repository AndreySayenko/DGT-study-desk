# -*- coding: utf-8 -*-
"""Category AM, Topic 3 content (speed), bilingual. Every text is a (EN, ES) pair.

Written from the seat of a moped or a light quadricycle. The rules come from the Reglamento General de Circulación
(RD 1428/2003), arts. 12.3, 45–50 and 54, as amended by RD 518/2026 (in force since 1 October 2026, new art. 153.4 on
the gap behind cyclists in town), and the Ley sobre Tráfico (RDL 6/2015), arts. 21 and 22, as they stand in December
2026. Four figures are shared with other courses; the rest are original.
"""

from blocks import T, H2, H3, P, E, FIG, TABLE, BOX  # noqa: F401
from .diagrams import moped_band, moped_limits, pedestrian_risk, time_gap, distances, stop_moto


def rows(pairs):
    return [[T(a, b)] for a, b in pairs]


def blocks():
    B = []

    # ---------------------------------------------------------------- how to use
    B.append(BOX("key", "What this topic is really about", "De qué va realmente este tema", [
        ("One number carries most of the topic: <b>45 km/h</b>, the generic maximum for mopeds and light quadricycles. Around it: the <b>minimum of 22.5 km/h</b> (half of 45), "
         "the <b>town limits</b> (20, 30, 50 — and on a moped never more than 45), <b>30 km/h</b> on unpaved roads and <b>40.5 km/h</b> with a trailer.",
         "Un número sostiene casi todo el tema: <b>45 km/h</b>, la máxima genérica de ciclomotores y cuatriciclos ligeros. A su alrededor: la <b>mínima de 22,5 km/h</b> (la mitad de 45), "
         "los <b>límites urbanos</b> (20, 30, 50 — y en ciclomotor nunca más de 45), <b>30 km/h</b> en vías sin pavimentar y <b>40,5 km/h</b> con remolque."),
        ("The other half is <b>judgement</b>: the speed that suits the conditions, the situations where you must slow down, the <b>gap</b> to the vehicle in front and the metres you need to <b>stop</b>.",
         "La otra mitad es <b>criterio</b>: la velocidad adecuada a las circunstancias, las situaciones en que hay que moderarla, la <b>distancia</b> con el de delante y los metros que necesitas para <b>detenerte</b>."),
    ]))

    # ---------------------------------------------------------------- 1. concepts
    B.append(H2("1", "Speed concepts", "Conceptos de velocidad"))
    B.append(FIG(moped_band, "The limits set the allowed range; the adequate speed is the one inside it that fits the conditions at that moment.",
                 "Los límites marcan el margen permitido; la velocidad adecuada es la que, dentro de él, encaja con las circunstancias del momento."))
    B.append(TABLE(
        [T("Term", "Término"), T("Meaning", "Significado")],
        [
            [T("<b>Maximum speed</b> (<i>velocidad máxima</i>)", "<b>Velocidad máxima</b>"),
             T("The <b>upper limit</b> for your vehicle on that road. Going above it is <b>speeding</b> (<i>exceso de velocidad</i>).",
               "El <b>límite superior</b> permitido a tu vehículo en esa vía. Superarlo es circular con <b>exceso de velocidad</b>.")],
            [T("<b>Minimum speed</b> (<i>velocidad mínima</i>)", "<b>Velocidad mínima</b>"),
             T("The <b>lower limit</b>: below it, without a good reason, you hold up the others.", "El <b>límite inferior</b>: por debajo, sin causa justificada, entorpeces a los demás.")],
            [T("<b>Adequate speed</b> (<i>velocidad adecuada</i>)", "<b>Velocidad adecuada</b>"),
             T("The speed that suits the <b>circumstances</b> of each moment — road, weather, traffic, your vehicle, yourself — and lets you <b>stop before any obstacle</b> you can see.",
               "La que se adapta a las <b>circunstancias</b> de cada momento (vía, meteorología, tráfico, vehículo y conductor) y permite <b>detenerse ante cualquier obstáculo</b> que esté a la vista.")],
        ],
        widths=["30%", "70%"],
    ))
    B.append(E(
        "Speeding vs too fast for the conditions", "Exceso de velocidad frente a velocidad excesiva",
        "<b>Exceso de velocidad</b> = above the <b>limit</b>, signed or generic. <b>Velocidad excesiva</b> = above what the <b>circumstances</b> allow, which can happen <b>well inside the limit</b>.",
        "<b>Exceso de velocidad</b> = por encima del <b>límite</b>, señalizado o genérico. <b>Velocidad excesiva</b> = por encima de lo que permiten las <b>circunstancias</b>, y puede darse <b>muy por debajo del límite</b>.",
        tip=("A moped at 40 km/h in thick fog: no exceso de velocidad, but velocidad excesiva.",
             "Un ciclomotor a 40 km/h con niebla densa: no hay exceso de velocidad, pero sí velocidad excesiva.")))

    # ---------------------------------------------------------------- 2. limits
    B.append(H2("2", "Speed limits for mopeds", "Límites de velocidad del ciclomotor"))
    B.append(H3("2.1 Out of town", "2.1 Fuera de poblado"))
    B.append(P(
        "The Reglamento gives one figure for <b>cycles, two- and three-wheeled mopeds and light quadricycles</b>: <b>45 km/h</b> on any road outside a town where they may ride. "
        "For a moped that means <b>ordinary roads</b> (<i>carreteras convencionales</i>): autopistas, autovías and vías para automóviles are closed to it (Topic 2), whatever speed it could reach.",
        "El Reglamento da una sola cifra para <b>ciclos, ciclomotores de dos y tres ruedas y cuatriciclos ligeros</b>: <b>45 km/h</b> en cualquier vía fuera de poblado por la que puedan circular. "
        "Para un ciclomotor eso significa <b>carreteras convencionales</b>: las autopistas, autovías y vías para automóviles le están prohibidas (Tema 2), alcance la velocidad que alcance."))
    B.append(FIG(moped_limits, "The red ring is the generic limit of the road; the amber label is the figure that applies to you on a moped.",
                 "El borde rojo es el límite genérico de la vía; la etiqueta ámbar es la cifra que te corresponde en ciclomotor."))
    B.append(TABLE(
        [T("Vehicle", "Vehículo"), T("Generic maximum out of town", "Máxima genérica fuera de poblado")],
        [
            [T("<b>Moped</b>, two or three wheels", "<b>Ciclomotor</b> de dos o tres ruedas"), T("<b>45 km/h</b>", "<b>45 km/h</b>")],
            [T("<b>Light quadricycle</b> (a four-wheeled moped: ≤ 45 km/h by design, ≤ 425 kg)", "<b>Cuatriciclo ligero</b> (ciclomotor de cuatro ruedas: ≤ 45 km/h por construcción, ≤ 425 kg)"), T("<b>45 km/h</b>", "<b>45 km/h</b>")],
            [T("Cycles", "Ciclos"), T("45 km/h — <b>bicycles</b> may go faster where the road allows it", "45 km/h — las <b>bicicletas</b> pueden superarla donde la vía lo permita")],
            [T("For comparison: three-wheeled vehicles and <b>heavy</b> quadricycles (not AM)", "Para comparar: vehículos de tres ruedas y cuatriciclos <b>pesados</b> (no son AM)"), T("70 km/h", "70 km/h")],
            [T("For comparison: motorcycles", "Para comparar: motocicletas"), T("90 km/h on ordinary roads, 120 on autopistas and autovías", "90 km/h en convencionales, 120 en autopistas y autovías")],
        ],
        widths=["62%", "38%"],
    ))
    B.append(E(
        "Built for 45", "Fabricado para 45",
        "A moped is by definition a vehicle whose <b>design top speed is no more than 45 km/h</b>, so the legal limit and the machine’s own limit match. "
        "<b>Tampering</b> with the engine, the exhaust or the restrictor to go faster is prohibited: the moped stops matching its <b>type approval</b> and its papers.",
        "El ciclomotor es, por definición, un vehículo cuya <b>velocidad máxima por construcción no supera los 45 km/h</b>, así que el límite legal y el de la máquina coinciden. "
        "<b>Manipular</b> el motor, el escape o el limitador para ir más rápido está prohibido: el ciclomotor deja de corresponder a su <b>homologación</b> y a su documentación."))
    B.append(E(
        "Towing a trailer: −10 %", "Con remolque: −10 %",
        "Mopeds (and motorcycles and three-wheeled vehicles) may tow a trailer or semitrailer of <b>no more than 50 %</b> of the moped’s <b>unladen mass</b>, only <b>by day</b> with good visibility, "
        "with <b>nobody</b> in the trailer, and with the generic maximum <b>reduced by 10 %</b>: <b>45 − 4.5 = 40.5 km/h</b>.",
        "Los ciclomotores (y las motocicletas y los vehículos de tres ruedas) pueden arrastrar un remolque o semirremolque de <b>no más del 50 %</b> de la <b>masa en vacío</b> del ciclomotor, solo <b>de día</b> y con buena visibilidad, "
        "<b>sin personas</b> en el remolque y con la máxima genérica <b>reducida un 10 %</b>: <b>45 − 4,5 = 40,5 km/h</b>.",
        pills_=[T("40.5 km/h", "40,5 km/h"), T("−10 %, not −10 km/h", "−10 %, no −10 km/h")]))
    B.append(BOX("key", "Also remember", "Además", [
        ("On roads <b>without a paved surface</b> the maximum for every vehicle is <b>30 km/h</b>.", "En las vías <b>sin pavimentar</b> la máxima para cualquier vehículo es de <b>30 km/h</b>."),
        ("A <b>speed-limit sign</b> (R-301) <b>lower</b> than 45 binds you. A sign <b>higher</b> than 45 does not raise your limit: it is for vehicles that may go faster.",
         "Una <b>señal de velocidad máxima</b> (R-301) <b>inferior</b> a 45 te obliga. Una señal <b>superior</b> a 45 no sube tu límite: es para los vehículos que pueden ir más rápido."),
        ("There is <b>no extra speed for overtaking</b>: the limit is the same during the manoeuvre.", "<b>No hay velocidad extra para adelantar</b>: el límite es el mismo durante la maniobra."),
    ]))

    B.append(H3("2.2 In town", "2.2 En poblado"))
    B.append(P(
        "Inside a town the generic limit depends on the <b>street</b>, not on the vehicle. On a moped you follow it, but you never go above your own <b>45</b>.",
        "Dentro de poblado el límite genérico depende de la <b>calle</b>, no del vehículo. En ciclomotor lo respetas, pero nunca superas tus <b>45</b>."))
    B.append(TABLE(
        [T("Street", "Vía"), T("Generic limit", "Límite genérico"), T("On a moped", "En ciclomotor")],
        [
            [T("<b>Single platform</b>: road and pavement at the same level", "<b>Plataforma única</b> de calzada y acera"), T("20 km/h", "20 km/h"), T("<b>20</b>", "<b>20</b>")],
            [T("<b>One lane per direction</b>", "<b>Un único carril por sentido</b>"), T("30 km/h", "30 km/h"), T("<b>30</b>", "<b>30</b>")],
            [T("<b>Two or more lanes per direction</b> (bus and other reserved lanes don’t count)", "<b>Dos o más carriles por sentido</b> (los carriles bus y reservados no se cuentan)"), T("50 km/h", "50 km/h"), T("<b>45</b>", "<b>45</b>")],
            [T("<b>Travesía</b> (an interurban road through the town)", "<b>Travesía</b>"), T("50 km/h", "50 km/h"), T("<b>45</b>", "<b>45</b>")],
            [T("Urban autopista or autovía", "Autopista o autovía urbana"), T("80 km/h (minimum 60)", "80 km/h (mínima 60)"), T("<b>closed to mopeds</b>", "<b>prohibida al ciclomotor</b>")],
        ],
        widths=["54%", "22%", "24%"],
    ))
    B.append(P(
        "The town council can <b>lower</b> these limits with signs. Exceptionally, a one-lane-per-direction street can be signed up to <b>50 km/h</b> — still 45 for you.",
        "El ayuntamiento puede <b>rebajar</b> estos límites con señales. Excepcionalmente, una calle de un carril por sentido puede señalizarse hasta <b>50 km/h</b>: para ti, igualmente 45."))
    B.append(FIG(pedestrian_risk, "The chance that a pedestrian dies grows very fast with the impact speed. That is why town limits are low.",
                 "La probabilidad de que un peatón muera crece muy deprisa con la velocidad del impacto. Por eso los límites urbanos son bajos."))

    # ---------------------------------------------------------------- 3. adequate speed
    B.append(H2("3", "Speed suited to the circumstances", "Velocidad adecuada a las circunstancias"))
    B.append(P(
        "Respecting the limit is not enough. Every rider also adapts to their own <b>physical and mental condition</b>, the <b>road</b>, the <b>vehicle and its load</b>, the <b>weather</b> and the <b>traffic</b>, "
        "so that they can always <b>stop within what they can see</b> and before any obstacle.",
        "Respetar el límite no basta. Todo conductor debe adaptarse además a sus <b>condiciones físicas y psíquicas</b>, a la <b>vía</b>, al <b>vehículo y su carga</b>, a la <b>meteorología</b> y al <b>tráfico</b>, "
        "de modo que siempre pueda <b>detenerse dentro de su campo de visión</b> y ante cualquier obstáculo."))
    B.append(E(
        "Inadequate and excessive speed", "Velocidad inadecuada y velocidad excesiva",
        "Not adapting to the circumstances is <b>inadequate speed</b>. When it is <b>higher</b> than they allow it is <b>excessive speed</b>, one of the <b>main causes of crashes</b>.",
        "No adaptar la velocidad a las circunstancias es <b>velocidad inadecuada</b>. Cuando es <b>superior</b> a la que permiten, es <b>velocidad excesiva</b>, una de las <b>principales causas de accidente</b>."))
    B.append(H3("3.1 When you must slow down", "3.1 Cuándo hay que moderar la velocidad"))
    B.append(P("Ride at a <b>moderate speed</b> and, if necessary, <b>stop</b>:", "Se circulará a <b>velocidad moderada</b> y, si fuera preciso, se <b>detendrá</b> el vehículo:"))
    B.append(TABLE(
        [T("Group", "Grupo"), T("Situations", "Situaciones")],
        [
            [T("<b>People and animals</b>", "<b>Personas y animales</b>"),
             T("Pedestrians or animals on the road or about to step onto it, above all <b>children, elderly or blind people</b>. Near <b>schools, markets</b> and places with children. "
               "Approaching <b>cyclists</b>, cycle routes and crossings, and <b>pedestrian crossings without lights or agents</b>. Stretches with <b>buildings opening onto the road</b>.",
               "Peatones o animales en la vía o cuando pueda preverse su irrupción, sobre todo <b>niños, ancianos o invidentes</b>. Cerca de <b>centros docentes, mercados</b> y lugares con niños. "
               "Al aproximarse a <b>ciclistas</b>, vías y pasos ciclistas, y a <b>pasos de peatones no regulados</b> por semáforo ni agentes. Tramos con <b>edificios de inmediato acceso</b> a la vía.")],
            [T("<b>Other vehicles</b>", "<b>Otros vehículos</b>"),
             T("A <b>stopped bus</b>, above all a <b>school bus</b>. Out of town: vehicles <b>immobilised</b> on the road, <b>assistance vehicles</b> at work, and <b>cyclists</b>. When you cannot <b>pass oncoming traffic</b> safely.",
               "Un <b>autobús parado</b>, sobre todo de <b>transporte escolar</b>. Fuera de poblado: vehículos <b>inmovilizados</b>, <b>vehículos de auxilio</b> trabajando y <b>ciclistas</b>. Cuando no se pueda <b>cruzar con otro vehículo</b> con seguridad.")],
            [T("<b>The road</b>", "<b>La vía</b>"),
             T("<b>Slippery</b> surface, or when you could <b>splash</b> water or gravel onto others. <b>Level crossings</b>, <b>roundabouts</b>, junctions where you <b>don’t have priority</b>, "
               "places with <b>poor visibility</b> (bends, brows) and <b>narrowings</b>.",
               "<b>Pavimento deslizante</b>, o cuando puedas <b>salpicar</b> agua o gravilla a otros. <b>Pasos a nivel</b>, <b>glorietas</b>, intersecciones <b>sin prioridad</b>, "
               "lugares de <b>visibilidad reducida</b> (curvas, cambios de rasante) y <b>estrechamientos</b>.")],
            [T("<b>Seeing</b>", "<b>Visibilidad</b>"),
             T("<b>Dazzle</b>. Thick <b>fog</b>, heavy <b>rain</b>, <b>snow</b>, clouds of <b>dust or smoke</b>.", "<b>Deslumbramiento</b>. <b>Niebla</b> densa, <b>lluvia</b> intensa, <b>nevada</b>, nubes de <b>polvo o humo</b>.")],
        ],
        widths=["20%", "80%"],
        cls="small",
    ))
    B.append(BOX("key", "Why a moped slows down sooner", "Por qué el ciclomotor modera antes", [
        ("A moped is <b>light and narrow</b>: <b>side wind</b>, ruts, gravel, wet painted lines and manhole covers upset it more than a car.",
         "El ciclomotor es <b>ligero y estrecho</b>: el <b>viento lateral</b>, las rodadas, la gravilla, las marcas viales mojadas y las tapas de alcantarilla le afectan más que a un turismo."),
        ("It is <b>harder to see</b>: others misjudge how fast you come, so leave yourself time to react to their mistakes.",
         "Se <b>ve peor</b>: los demás calculan mal a qué velocidad llegas, así que guarda tiempo para reaccionar a sus errores."),
    ]))
    B.append(E(
        "Racing on public roads", "Competiciones de velocidad",
        "<b>Speed races</b> on public roads are prohibited unless the authority has <b>authorised</b> them and <b>closed off</b> the area. It is a <b>very serious</b> offence.",
        "Se <b>prohíben las competiciones de velocidad</b> en vías públicas salvo que la autoridad las <b>autorice</b> y se <b>acondicione</b> la zona. Es infracción <b>muy grave</b>."))

    # ---------------------------------------------------------------- 4. minimum speed
    B.append(H2("4", "Minimum speed", "Velocidad mínima"))
    B.append(P(
        "Do not <b>hold up</b> others by riding at an <b>abnormally low speed</b> without good reason. Outside autopistas and autovías the minimum is <b>half of the generic maximum</b> for your vehicle "
        "— for a moped on an ordinary road, <b>22.5 km/h</b> — and it applies <b>even when nobody else is on the road</b>.",
        "No se debe <b>entorpecer</b> la marcha de los demás circulando sin causa justificada a <b>velocidad anormalmente reducida</b>. Fuera de autopistas y autovías la mínima es la <b>mitad de la máxima genérica</b> de tu vehículo "
        "(para un ciclomotor en carretera convencional, <b>22,5 km/h</b>) y rige <b>aunque no circule nadie más</b>."))
    B.append(TABLE(
        [T("May ride below the minimum", "Pueden circular por debajo de la mínima")],
        rows([
            ("<b>Cycles</b> and <b>animal-drawn</b> vehicles. Mopeds are <b>not</b> on this list.", "Los <b>ciclos</b> y los vehículos de <b>tracción animal</b>. Los ciclomotores <b>no</b> están en esta lista."),
            ("<b>Special vehicles</b> and vehicles under <b>special-transport</b> rules.", "Los <b>vehículos especiales</b> y los de <b>transporte especial</b>."),
            ("Anyone, when the <b>traffic, the vehicle or the road</b> makes a higher speed unsafe (a steep climb, fog, a jam…).", "Cualquiera, cuando las circunstancias <b>del tráfico, del vehículo o de la vía</b> impidan ir más rápido sin riesgo (una cuesta fuerte, niebla, un atasco…)."),
            ("<b>Escort vehicles</b>, at the speed of the vehicle they protect.", "Los <b>vehículos de acompañamiento</b>, a la velocidad del que protegen."),
        ]),
    ))
    B.append(BOX("key", "When you cannot keep up", "Cuando no puedes mantener la mínima", [
        ("If you <b>cannot reach the minimum</b> and there is a risk of being <b>hit from behind</b>, switch on the <b>hazard warning lights</b>.",
         "Si <b>no puedes alcanzar la mínima</b> y hay peligro de <b>alcance</b>, enciende la <b>señal de emergencia</b> (los cuatro intermitentes)."),
        ("A <b>blue round sign with a figure</b> (R-411) sets a minimum on that stretch. The generic 22.5 needs no sign.",
         "La <b>señal redonda azul con una cifra</b> (R-411) fija una mínima en ese tramo. La mínima genérica de 22,5 no necesita señal."),
    ]))

    # ---------------------------------------------------------------- 5. safety distance
    B.append(H2("5", "Safety distance", "Distancia de seguridad"))
    B.append(P(
        "Behind another vehicle leave enough free space to <b>stop without hitting it if it brakes hard</b>, taking into account your speed, the grip and your brakes. "
        "Out of town, if you are not about to overtake, the gap must also let <b>a vehicle that overtakes you</b> pull in safely in front of you.",
        "Detrás de otro vehículo deja un espacio libre que te permita <b>detenerte sin chocar si frena bruscamente</b>, según tu velocidad, la adherencia y tus frenos. "
        "Fuera de poblado, si no vas a adelantar, la separación debe permitir además que <b>quien te adelante</b> se coloque delante de ti con seguridad."))
    B.append(TABLE(
        [T("The gap to let others pull in is not needed…", "La separación para que otros se coloquen no es necesaria…")],
        rows([
            ("…<b>in town</b>; where <b>overtaking is prohibited</b>; where there is <b>more than one lane</b> in your direction; and when traffic is so <b>dense</b> that nobody can overtake. Enough not to hit the one in front is still always required.",
             "…<b>en poblado</b>; donde esté <b>prohibido adelantar</b>; donde haya <b>más de un carril</b> en tu sentido; y cuando el tráfico esté tan <b>saturado</b> que no se pueda adelantar. La distancia para no chocar con el de delante se exige siempre."),
            ("The fixed <b>50 m</b> you may read about is for vehicles over <b>3,500 kg</b> or <b>longer than 10 m</b> out of town, not for mopeds.",
             "Los <b>50 m</b> fijos que quizá leas son para vehículos de más de <b>3.500 kg</b> o de <b>más de 10 m</b> fuera de poblado, no para ciclomotores."),
        ]),
    ))
    B.append(FIG(time_gap, "Count seconds, not metres: two seconds in town, three on the open road, and at least one more when conditions are worse.",
                 "Cuenta segundos, no metros: dos segundos en ciudad, tres en carretera y al menos uno más cuando las condiciones empeoran."))
    B.append(E(
        "Behind a cyclist in town: 5 metres", "Detrás de un ciclista en poblado: 5 metros",
        "Since 1 October 2026 drivers in town must keep <b>at least 5 m</b> behind a cyclist riding in front of them <b>in the same lane</b>, and take special care when overtaking. Keep that gap on your moped too.",
        "Desde el 1 de octubre de 2026, en poblado hay que dejar <b>al menos 5 m</b> con el ciclista que circula delante <b>en el mismo carril</b> y extremar el cuidado al adelantarlo. Mantén esa distancia también en ciclomotor.",
        pills_=[T("≥ 5 m", "≥ 5 m"), T("same lane, in town", "mismo carril, en poblado")]))
    B.append(FIG(distances, "In tunnels and underpasses: at least 100 m or 4 seconds when you are not overtaking. The 50 m and 150 m rows are for heavy or long vehicles.",
                 "En túneles y pasos inferiores: al menos 100 m o 4 segundos si no vas a adelantar. Las filas de 50 m y 150 m son para vehículos pesados o largos."))
    B.append(BOX("key", "Someone too close behind you", "Alguien demasiado pegado detrás", [
        ("<b>Increase the gap in front</b> by at least a second, <b>signal early</b> and <b>brake gently and progressively</b>, so the driver behind has time too. Never brake sharply to “teach a lesson”.",
         "<b>Aumenta la distancia delantera</b> al menos un segundo, <b>señaliza con antelación</b> y <b>frena con suavidad y progresivamente</b>, para que el de detrás también tenga tiempo. Nunca frenes de golpe «para avisar»."),
        ("If the shoulder is fit to ride on, use it (Topic 2): it lets the vehicle behind overtake you.", "Si el arcén es transitable, úsalo (Tema 2): así el de detrás puede adelantarte."),
    ]))

    # ---------------------------------------------------------------- 6. stopping distance
    B.append(H2("6", "Stopping distance", "Distancia de detención"))
    B.append(FIG(stop_moto, "From seeing the danger to stopping: first the reaction distance at full speed, then the braking distance. Rain doubles the braking distance; snow or ice multiplies it by ten.",
                 "Desde que se ve el peligro hasta que se para: primero la distancia de reacción sin frenar, después la de frenado. La lluvia duplica la distancia de frenado; la nieve o el hielo la multiplican por diez."))
    B.append(TABLE(
        [T("Term", "Concepto"), T("Meaning", "Significado")],
        [
            [T("<b>Reaction time</b>", "<b>Tiempo de reacción</b>"),
             T("From <b>perceiving</b> the danger to <b>starting to brake</b>: usually between half a second and a second, <b>about 0.75 s</b>. It grows with <b>alcohol, drugs</b>, some <b>medicines</b>, <b>fatigue</b>, <b>distractions</b> such as the phone, and <b>age</b>.",
               "Desde que se <b>percibe</b> el peligro hasta que se <b>empieza a frenar</b>: normalmente entre medio y un segundo, <b>unos 0,75 s</b>. Aumenta con el <b>alcohol, las drogas</b>, algunos <b>medicamentos</b>, la <b>fatiga</b>, las <b>distracciones</b> como el móvil y la <b>edad</b>.")],
            [T("<b>Reaction distance</b>", "<b>Distancia de reacción</b>"), T("What you cover <b>during the reaction time</b>, still at full speed.", "Lo que recorres <b>durante el tiempo de reacción</b>, todavía a plena velocidad.")],
            [T("<b>Braking distance</b>", "<b>Distancia de frenado</b>"),
             T("From <b>applying the brakes</b> to <b>stopping</b>. It depends on the <b>speed</b>, the <b>mass</b> (a passenger or load adds metres), the <b>tyres and brakes</b>, the <b>surface</b> and the <b>weather</b>.",
               "Desde que se <b>accionan los frenos</b> hasta que el vehículo <b>se detiene</b>. Depende de la <b>velocidad</b>, la <b>masa</b> (un pasajero o carga añaden metros), los <b>neumáticos y frenos</b>, el <b>firme</b> y la <b>meteorología</b>.")],
            [T("<b>Stopping distance</b>", "<b>Distancia de detención</b>"), T("<b>Reaction distance + braking distance</b>.", "<b>Distancia de reacción + distancia de frenado</b>.")],
        ],
        widths=["24%", "76%"],
    ))
    B.append(BOX("key", "The numbers to know", "Las cifras que hay que saber", [
        ("At <b>45 km/h</b> you cover <b>12.5 m every second</b> (45 ÷ 3.6). With 0.75 s of reaction you ride about <b>9 m</b> before the brakes even start working; at 30 km/h, about 6 m.",
         "A <b>45 km/h</b> recorres <b>12,5 m cada segundo</b> (45 ÷ 3,6). Con 0,75 s de reacción avanzas unos <b>9 m</b> antes de que los frenos empiecen a actuar; a 30 km/h, unos 6 m."),
        ("The reaction distance grows <b>in proportion</b> to speed; the braking distance grows with the <b>square</b> of speed: <b>double the speed, four times the braking distance</b>.",
         "La distancia de reacción crece <b>en proporción</b> a la velocidad; la de frenado, con el <b>cuadrado</b> de la velocidad: <b>el doble de velocidad, cuatro veces la distancia de frenado</b>."),
        ("Braking distance compared with a dry road: <b>rain ×2</b>, <b>snow or ice ×10</b>.", "Distancia de frenado comparada con el firme seco: <b>lluvia ×2</b>, <b>nieve o hielo ×10</b>."),
    ]))

    # ---------------------------------------------------------------- 7. traps
    B.append(H2("7", "Classic exam traps", "Trampas clásicas del examen"))
    B.append(BOX("trap", "Read twice", "Lee dos veces", [
        ("<b>Exceso de velocidad</b> = over the limit. <b>Velocidad excesiva</b> = too fast for the conditions, even inside the limit.",
         "<b>Exceso de velocidad</b> = por encima del límite. <b>Velocidad excesiva</b> = demasiado rápido para las circunstancias, aunque sea dentro del límite."),
        ("Light quadricycle: <b>45</b>, like the moped. The <b>70</b> is for heavy quadricycles and three-wheeled vehicles.", "Cuatriciclo ligero: <b>45</b>, como el ciclomotor. Los <b>70</b> son de los cuatriciclos pesados y los vehículos de tres ruedas."),
        ("A sign of 60 or 80: still <b>45</b> on a moped. A sign of 30: <b>30</b>.", "Una señal de 60 u 80: en ciclomotor, igualmente <b>45</b>. Una señal de 30: <b>30</b>."),
        ("Town street with two lanes each way or a travesía: generic 50, on a moped <b>45</b>.", "Calle con dos carriles por sentido o travesía: genérica 50, en ciclomotor <b>45</b>."),
        ("Trailer: <b>−10 %</b>, so <b>40.5</b> — not 35.", "Remolque: <b>−10 %</b>, es decir <b>40,5</b>, no 35."),
        ("Unpaved road: <b>30</b> for everybody.", "Vía sin pavimentar: <b>30</b> para todos."),
        ("Minimum on an ordinary road: <b>22.5</b>, <b>even with no traffic</b>. Mopeds are not exempt; cycles are.", "Mínima en carretera convencional: <b>22,5</b>, <b>aunque no haya tráfico</b>. El ciclomotor no está exento; los ciclos, sí."),
        ("Can’t reach the minimum and risk of being hit: <b>hazard lights</b>, not the horn.", "No alcanzas la mínima y hay peligro de alcance: <b>señal de emergencia</b>, no el claxon."),
        ("Gap for others to pull in: <b>not</b> needed in town, where overtaking is banned, with two lanes your way or in dense traffic.", "Hueco para que otros se coloquen: <b>no</b> hace falta en poblado, donde esté prohibido adelantar, con dos carriles en tu sentido o con tráfico denso."),
        ("Behind a cyclist in town, same lane: <b>5 m</b>. Tunnels: <b>100 m or 4 s</b>. The 50 m are for heavy vehicles.", "Detrás de un ciclista en poblado, mismo carril: <b>5 m</b>. Túneles: <b>100 m o 4 s</b>. Los 50 m son para pesados."),
        ("Double the speed: braking distance <b>×4</b>, not ×2.", "Doble de velocidad: distancia de frenado <b>×4</b>, no ×2."),
    ]))

    # ---------------------------------------------------------------- 8. numbers
    B.append(H2("8", "Key numbers on one page", "Números clave en una página"))
    B.append(TABLE(
        [T("Item", "Concepto"), T("Number", "Cifra")],
        [
            [T("Moped (2 or 3 wheels), light quadricycle: maximum out of town", "Ciclomotor (2 o 3 ruedas), cuatriciclo ligero: máxima fuera de poblado"), T("45 km/h", "45 km/h")],
            [T("Minimum on an ordinary road", "Mínima en carretera convencional"), T("22.5 km/h (half of 45)", "22,5 km/h (la mitad de 45)")],
            [T("Towing a trailer", "Con remolque"), T("40.5 km/h (−10 %) · trailer ≤ 50 % unladen mass", "40,5 km/h (−10 %) · remolque ≤ 50 % de la masa en vacío")],
            [T("Unpaved roads", "Vías sin pavimentar"), T("30 km/h", "30 km/h")],
            [T("Town: single platform / one lane / two or more lanes, travesía", "Poblado: plataforma única / un carril / dos o más, travesía"), T("20 / 30 / 45 on a moped (generic 50)", "20 / 30 / 45 en ciclomotor (genérica 50)")],
            [T("Time gap: town / open road / bad conditions", "Distancia en tiempo: ciudad / carretera / malas condiciones"), T("2 s / 3 s / +1 s", "2 s / 3 s / +1 s")],
            [T("Behind a cyclist in town, same lane", "Detrás de un ciclista en poblado, mismo carril"), T("≥ 5 m", "≥ 5 m")],
            [T("Tunnels (not overtaking)", "Túneles (sin adelantar)"), T("≥ 100 m or 4 s", "≥ 100 m o 4 s")],
            [T("Reaction time · distance per second at 45 km/h", "Tiempo de reacción · metros por segundo a 45 km/h"), T("≈ 0.75 s · 12.5 m", "≈ 0,75 s · 12,5 m")],
            [T("Braking distance: double speed / rain / snow or ice", "Distancia de frenado: doble velocidad / lluvia / nieve o hielo"), T("×4 / ×2 / ×10", "×4 / ×2 / ×10")],
        ],
        widths=["58%", "42%"],
        cls="small",
    ))
    return B


# ------------------------------------------------------------------------------------------
QUIZ_IDS = ["co3", "lm1", "lm4", "lm8", "ur2", "ur4", "ad3", "mn1", "ds2", "ds6", "st2", "st5"]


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
    ("Reglamento General de Circulación (RD 1428/2003), arts. 12.3 (trailers), 45–50 (speed) and 54 (safety distance) — consolidated text", "https://www.boe.es/buscar/act.php?id=BOE-A-2003-23514"),
    ("Real Decreto 518/2026 (BOE 26-06-2026): new art. 12.3 on trailers and art. 153.4 (5 m behind cyclists in town), in force 1 October 2026", "https://www.boe.es/boe/dias/2026/06/26/pdfs/BOE-A-2026-13889.pdf"),
    ("Ley sobre Tráfico (RDL 6/2015), arts. 21 (limits; who may ride below the minimum) and 22 (distances)", "https://www.boe.es/buscar/act.php?id=BOE-A-2015-11722"),
    ("DGT, “En ciclomotor”: the moped’s 45 km/h and the roads closed to it", "https://www.dgt.es/muevete-con-seguridad/viaja-seguro/en-ciclomotor/"),
    ("DGT, Fichas de seguimiento de la enseñanza de la conducción, Permiso AM (2023): the AM theory syllabus", "https://www.dgt.es/export/sites/web-DGT/.galleries/downloads/nuestros_servicios/para-colaboradores-y-empresas/autoescuelas/CUADERNILLO-FORMACION-DGT-AM.pdf"),
]

GLOSSARY = [
    ("velocidad máxima · mínima", "maximum · minimum speed"),
    ("velocidad adecuada · inadecuada", "adequate · inadequate speed"),
    ("exceso de velocidad", "speeding (over the limit)"),
    ("velocidad excesiva", "too fast for the conditions"),
    ("velocidad anormalmente reducida", "abnormally low speed"),
    ("velocidad máxima por construcción", "design top speed"),
    ("límite genérico", "generic (default) limit"),
    ("vía sin pavimentar", "unpaved road"),
    ("plataforma única de calzada y acera", "single platform (road and pavement level)"),
    ("travesía", "stretch of an interurban road through a town"),
    ("remolque · semirremolque · masa en vacío", "trailer · semitrailer · unladen mass"),
    ("moderar la velocidad", "to slow down"),
    ("competición de velocidad", "speed race"),
    ("entorpecer", "to hold up (other traffic)"),
    ("señal de emergencia (intermitentes)", "hazard warning lights"),
    ("distancia de seguridad", "safety (following) distance"),
    ("tiempo · distancia de reacción", "reaction time · distance"),
    ("distancia de frenado · de detención", "braking · stopping distance"),
    ("adherencia", "grip"),
    ("alcance", "rear-end collision"),
]
