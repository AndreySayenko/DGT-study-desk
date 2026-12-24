# -*- coding: utf-8 -*-
"""Category AM, Topic 8 content (signs), bilingual. Every text is a (EN, ES) pair.

A sign means the same whatever you ride, so, like the A1/A2 page, this page takes the whole catalogue (general rules,
agents, beaconing, traffic lights, vertical signs and road markings) from Category B, Topic 8 — one source of truth for
every sign — and adds what concerns a moped: the no-entry signs that stop it or let it through, the moped track, the
advanced stop box, the hatched area and the 1.5 m gap others owe you. Those additions are marked "On a moped" and
collected in section 9. Section 10 adds the signs carried on vehicles (Reglamento General de Vehículos, annex XI), which
the DGT AM syllabus puts in this topic.

The rules come from the Reglamento General de Circulación (RD 1428/2003, Título IV, Título V and Anexo I) with the
official sign catalogue approved by RD 465/2025 and the reform made by RD 518/2026, the definitions of the Ley sobre
Tráfico (RDL 6/2015, Anexo I) and the Reglamento General de Vehículos (RD 2822/1998, annexes XI and XII), as they stand
in December 2026.
"""

from blocks import T, H2, H3, P, E, FIG, TABLE, BOX  # noqa: F401
from ..b08 import content as B8
from ..b08.signs import ICON
from ..a08.content import _after_table
from .diagrams import entry_matrix, advance_box, guide_marks, moto_plates

ON = ("On a moped", "En ciclomotor")


def _row(code, en, es, v_en, v_es, icon=None):
    """A row of the section 9 table: the drawing with its code and short name, then what it means on a moped."""
    ic = ICON[icon or code]
    head = f"<b>{B8.nw(code)}</b><br>" if code[:2] in ("R-", "S-") else ""
    cell = '<div style="text-align:center;font-size:.9em;line-height:1.3">%s%s</div>'
    return [T(ic + cell % (head, en), ic + cell % (head, es)), T(v_en, v_es)]


def blocks():
    src = B8.blocks()
    assert src[0][0] == "box", "Topic B8 should open with its ‘what this topic is about’ box"
    end = next(i for i, b in enumerate(src) if b[0] == "h2" and b[1] == "9")
    B = src[1:end]
    closing = src[end:]
    traps_b8 = next(b for b in closing if b[0] == "box")
    numbers_b8 = next(b for b in closing if b[0] == "table")

    # ---------------------------------------------------------------- how to use
    intro = ("box", "key", T("What this topic is really about", "De qué va realmente este tema"), list(src[0][3][:2]) + [
        T("A sign means the same whatever you ride, so sections <b>1 to 8</b> are the <b>same catalogue</b> as Category B, Topic 8. "
          "The sign drawings are our own simplified versions of the official catalogue (RD 465/2025, in force since 1 July 2025).",
          "Una señal significa lo mismo conduzcas lo que conduzcas, así que los apartados <b>1 a 8</b> son el <b>mismo catálogo</b> que el Tema 8 del permiso B. "
          "Los dibujos de las señales son versiones simplificadas propias del catálogo oficial (RD 465/2025, vigente desde el 1 de julio de 2025)."),
        T("What changes on a moped is flagged <b>“On a moped”</b> and collected in <b>section 9</b>: a moped is <b>not a motor vehicle</b> in the Traffic Law, so some no-entry signs "
          "do not stop it, and some lanes and tracks are or are not for it. <b>Section 10</b> covers the <b>signs on vehicles</b> (V-1, V-2, V-13 “L”, V-16, V-20…). "
          "Spanish exam terms are in <i>italics</i>, and a glossary closes the topic.",
          "Lo que cambia en ciclomotor va marcado como <b>«En ciclomotor»</b> y reunido en el <b>apartado 9</b>: el ciclomotor <b>no es vehículo de motor</b> en la Ley de Tráfico, así que algunas señales de prohibición de entrada "
          "no lo detienen, y algunos carriles y vías son o no son para él. El <b>apartado 10</b> trata las <b>señales en los vehículos</b> (V-1, V-2, V-13 «L», V-16, V-20…). "
          "Al final hay un glosario español–inglés."),
    ])
    B.insert(0, intro)

    # ---------------------------------------------------------------- 6.3 no-entry signs
    _after_table(B, "6.3 ", [
        FIG(entry_matrix, "Read the pictogram, not the red ring: a moped is not a “motor vehicle” in law, so only R-100, R-101 and R-105 stop it.",
            "Fíjate en el pictograma, no en el borde rojo: el ciclomotor no es «vehículo de motor» en la ley, así que solo lo detienen la R-100, la R-101 y la R-105."),
        BOX("trap", f"{ON[0]}: which red rings stop you?", f"{ON[1]}: ¿qué señales de prohibición te detienen?", [
            ("The Traffic Law’s definition of <b>motor vehicle</b> (<i>vehículo de motor</i>) <b>leaves out mopeds</b>. So <b>R-102</b> and <b>R-103</b>, which ban “motor vehicles”, do <b>not</b> stop you, "
             "and <b>R-104</b> bans motorcycles, which you are not.",
             "La definición de <b>vehículo de motor</b> de la Ley de Tráfico <b>excluye a los ciclomotores</b>. Por eso la <b>R-102</b> y la <b>R-103</b>, que prohíben «vehículos de motor», <b>no</b> te detienen, "
             "y la <b>R-104</b> prohíbe las motocicletas, que no es tu caso."),
            ("The sign that stops a moped is <b>R-105</b> (moped in a red ring), which also bans vehicles for people with <b>reduced mobility</b>. "
             "<b>R-100</b> and <b>R-101</b> stop everybody.",
             "La señal que detiene al ciclomotor es la <b>R-105</b> (ciclomotor en un círculo rojo), que también prohíbe los vehículos para personas de <b>movilidad reducida</b>. "
             "La <b>R-100</b> y la <b>R-101</b> detienen a todos."),
        ]),
    ])

    # ---------------------------------------------------------------- 6.5 other prohibitions
    _after_table(B, "6.5 ", [
        BOX("key", f"{ON[0]}: overtaking and parking signs", f"{ON[1]}: señales de adelantamiento y de estacionamiento", [
            ("<b>R-305</b> bans overtaking <b>motor vehicles</b> when that means using the oncoming side. It binds you when <b>you</b> overtake a car. "
             "A moped is not a motor vehicle, so the sign itself does not stop others overtaking <b>you</b> — they still need room, visibility and the <b>1.5 m</b> gap (Topic 5).",
             "La <b>R-305</b> prohíbe adelantar a <b>vehículos de motor</b> cuando haya que invadir el sentido contrario. Te obliga cuando <b>tú</b> adelantas a un turismo. "
             "El ciclomotor no es vehículo de motor, así que la señal por sí sola no impide que <b>te</b> adelanten; aun así necesitan espacio, visibilidad y los <b>1,5 m</b> de separación (Tema 5)."),
            ("The stopping and parking signs (<b>R-307</b>, <b>R-308</b> and their variants) apply to a moped as to any other vehicle.",
             "Las señales de parada y estacionamiento (<b>R-307</b>, <b>R-308</b> y sus variantes) se aplican al ciclomotor como a cualquier otro vehículo."),
        ]),
    ])

    # ---------------------------------------------------------------- 6.6 obligation signs
    _after_table(B, "6.6 ", [
        BOX("key", f"{ON[0]}: the blue signs that concern you", f"{ON[1]}: las señales azules que te afectan", [
            ("<b>R-407b</b> (white moped) marks a track <b>reserved and compulsory for mopeds</b>: where there is one, you <b>must</b> use it. "
             "The tracks for cycles and VMP (<b>R-407a</b>, <b>R-420</b>, <b>R-421</b>) are <b>closed</b> to you.",
             "La <b>R-407b</b> (ciclomotor blanco) señala una vía <b>reservada y obligatoria para ciclomotores</b>: donde la haya, <b>debes</b> usarla. "
             "Las vías para ciclos y VMP (<b>R-407a</b>, <b>R-420</b>, <b>R-421</b>) están <b>cerradas</b> para ti."),
            ("<b>R-404</b> (car) and <b>R-405</b> (motorcycle) oblige automobiles and motorcycles to use a carriageway; a moped is neither.",
             "La <b>R-404</b> (turismo) y la <b>R-405</b> (motocicleta) obligan a automóviles y motocicletas a usar una calzada; el ciclomotor no es ninguno de ellos."),
            ("<b>R-413</b> makes the <b>dipped beam</b> compulsory for <b>everyone</b> on that stretch, mopeds included, by day too (Topic 7).",
             "La <b>R-413</b> obliga a <b>todos</b>, ciclomotores incluidos, a llevar la <b>luz de cruce</b> en ese tramo, también de día (Tema 7)."),
        ]),
    ])

    # ---------------------------------------------------------------- 7.1 general indications
    _after_table(B, "7.1 ", [
        BOX("key", f"{ON[0]}: types of road and zones", f"{ON[1]}: tipos de vía y zonas", [
            ("<b>S-1</b> (autopista) and <b>S-1a</b> (autovía): <b>no mopeds</b>. Turn off before the sign (Topic 2).",
             "<b>S-1</b> (autopista) y <b>S-1a</b> (autovía): <b>prohibidas al ciclomotor</b>. Desvíate antes de la señal (Tema 2)."),
            ("<b>S-49</b> announces an <b>advanced stop box</b>. Its motorcycle pictogram stands for motorcycles, three-wheelers and <b>mopeds</b>.",
             "La <b>S-49</b> anuncia una <b>zona de espera adelantada</b>. Su pictograma de motocicleta representa a motocicletas, vehículos de tres ruedas y <b>ciclomotores</b>."),
            ("In the zones signed <b>S-28</b> (10 km/h) and <b>S-47</b> (20 km/h) the limit binds you too, and pedestrians may use the whole zone.",
             "En las zonas señalizadas con <b>S-28</b> (10 km/h) y <b>S-47</b> (20 km/h) el límite también te obliga, y los peatones pueden usar toda la zona."),
        ]),
    ])

    # ---------------------------------------------------------------- 7.2 lane signs
    _after_table(B, "7.2 ", [
        BOX("key", f"{ON[0]}: reserved lanes", f"{ON[1]}: carriles reservados", [
            ("A lane signed <b>S-51</b> is only for the vehicles <b>drawn on the sign</b>. A moped may use a bus or taxi lane only when the sign admits it.",
             "Un carril señalizado con <b>S-51</b> es solo para los vehículos <b>dibujados en la señal</b>. El ciclomotor solo puede usar un carril bus o taxi si la señal lo admite."),
            ("Where the lane’s line is <b>broken</b> you may cross it only for a manoeuvre that is <b>not stopping, parking, turning round or overtaking</b>, giving way to the vehicles the lane is for.",
             "Donde la marca del carril es <b>discontinua</b> solo puedes cruzarla para una maniobra que <b>no sea parar, estacionar, cambiar de sentido o adelantar</b>, cediendo el paso a los vehículos autorizados."),
        ]),
    ])

    # ---------------------------------------------------------------- 8.4 other white markings
    _after_table(B, "8.4 Other", [
        FIG(advance_box, "On red, the box between the two lines is only for the vehicles painted in it; everyone else stops at the first line they reach.",
            "Con el semáforo en rojo, el espacio entre las dos líneas es solo para los vehículos pintados en él; los demás se detienen ante la primera línea que encuentran."),
        BOX("key", f"{ON[0]}: the advanced stop box and the hatched area", f"{ON[1]}: el avanza-motos y el cebreado", [
            ("The <b>avanza-motos</b> is the space between <b>two continuous lines across the road, 4 m apart</b>, before a junction or crossing <b>with traffic lights</b>. "
             "On <b>red</b>, only the vehicles painted in it may wait there — with a <b>motorcycle</b> pictogram that includes <b>mopeds</b>. A box with <b>only a bicycle</b> is not for you.",
             "El <b>avanza-motos</b> es el espacio entre <b>dos marcas transversales continuas separadas 4 m</b>, antes de una intersección o paso <b>con semáforo</b>. "
             "En <b>rojo</b>, solo pueden esperar en él los vehículos pintados; con pictograma de <b>motocicleta</b> se incluye a los <b>ciclomotores</b>. Un espacio <b>solo con bicicleta</b> no es para ti."),
            ("<b>Hatched area</b> (<i>cebreado</i>): nobody may enter it <b>except those obliged to use the shoulder</b>, and a moped is one of them.",
             "<b>Cebreado</b>: nadie debe entrar <b>excepto los obligados a circular por el arcén</b>, y el ciclomotor es uno de ellos."),
        ]),
    ])

    # ---------------------------------------------------------------- 8.4.1 markings that calm traffic
    _after_table(B, "8.4.1 ", [
        FIG(guide_marks, "The marks announce a bend of special risk and show the strip of the lane it is better not to ride on.",
            "Las marcas anuncian una curva de especial riesgo y señalan la franja del carril que se recomienda no pisar."),
    ])

    # ---------------------------------------------------------------- 9. on a moped
    B.append(H2("9", "On a moped: the signs that single you out", "En ciclomotor: las señales que te distinguen"))
    B.append(P(
        "Almost every sign binds you exactly as it binds a car driver. The few that tell vehicles apart do it with a <b>pictogram</b> or with the words “motor vehicle”, "
        "and in the Traffic Law the <b>moped</b> (<i>ciclomotor</i>) is <b>not a motor vehicle</b>.",
        "Casi todas las señales te obligan igual que al conductor de un turismo. Las pocas que distinguen entre vehículos lo hacen con un <b>pictograma</b> o con las palabras «vehículo de motor», "
        "y en la Ley de Tráfico el <b>ciclomotor</b> <b>no es vehículo de motor</b>."))
    B.append(TABLE(
        [T("Sign or marking", "Señal o marca"), T("On a moped", "En ciclomotor")],
        [
            _row("R-102", "No motor vehicles", "Prohibida a vehículos de motor", "<b>You may enter</b>: a moped is not a motor vehicle.", "<b>Puedes entrar</b>: el ciclomotor no es vehículo de motor."),
            _row("R-103", "No motor vehicles, except two-wheeled motorcycles", "Prohibida a vehículos de motor, excepto motos de dos ruedas", "<b>You may enter.</b>", "<b>Puedes entrar.</b>"),
            _row("R-104", "No motorcycles", "Prohibida a motocicletas", "<b>You may enter</b>: it is for motorcycles.", "<b>Puedes entrar</b>: se dirige a las motocicletas."),
            _row("R-105", "No mopeds", "Prohibida a ciclomotores", "<b>No entry.</b>", "<b>No puedes entrar.</b>"),
            _row("R-407b", "Moped track", "Vía para ciclomotores", "<b>You must use it.</b>", "<b>Debes usarla.</b>"),
            _row("R-407a", "Cycle track", "Vía para ciclos", "<b>Closed to you.</b>", "<b>Cerrada para ti.</b>"),
            _row("R-413", "Dipped beam compulsory", "Luz de cruce obligatoria", "<b>Dipped beam on</b>, by day too.", "<b>Luz de cruce encendida</b>, también de día."),
            _row("S-1 · S-1a", "Motorway, autovía", "Autopista, autovía", "<b>Forbidden</b> (Topic 2).", "<b>Prohibido</b> (Tema 2).", icon="S-1"),
            _row("S-51", "Reserved lane", "Carril reservado", "Only if the sign admits mopeds.", "Solo si la señal admite ciclomotores.", icon="S-51a"),
            _row("S-49", "Advanced stop box", "Avanza moto o bici", "On red, you may wait in the box when the <b>motorcycle</b> is painted in it.", "En rojo, puedes esperar en la zona si lleva pintada la <b>motocicleta</b>."),
            _row("mk-hatch", "Hatched area", "Cebreado", "You may enter, as a vehicle <b>obliged to use the shoulder</b>.", "Puedes entrar, como vehículo <b>obligado a circular por el arcén</b>."),
            _row("S-891", "Side gap: 1.5 m", "Distancia lateral: 1,5 m", "Reminds those who overtake <b>you</b> of the 1.5 m they owe you.", "Recuerda a quien <b>te</b> adelanta los 1,5 m que debe dejarte."),
        ],
        widths=["34%", "66%"], cls="small",
    ))
    B.append(BOX("key", "Signs that matter most on two wheels", "Las señales que más importan sobre dos ruedas", [
        ("The warning signs about <b>grip and balance</b>: <b>P-19</b> slippery road, <b>P-28</b> loose chippings, <b>P-29</b> crosswind (it never says from which side), "
         "<b>P-15</b> uneven road and <b>P-34</b> ice or snow.",
         "Las señales de peligro de <b>adherencia y equilibrio</b>: <b>P-19</b> pavimento deslizante, <b>P-28</b> proyección de gravilla, <b>P-29</b> viento transversal (nunca indica de qué lado), "
         "<b>P-15</b> perfil irregular y <b>P-34</b> hielo o nieve."),
        ("Riding tip, not a sign rule: <b>painted markings</b> grip less than bare asphalt, above all when wet. Cross them upright, without braking or accelerating hard.",
         "Consejo de conducción, no norma de señalización: las <b>marcas pintadas</b> agarran menos que el asfalto, sobre todo mojadas. Písalas con el ciclomotor recto, sin frenar ni acelerar con fuerza."),
    ]))

    # ---------------------------------------------------------------- 10. signs on vehicles
    B.append(H2("10", "Signs on vehicles", "Señales en los vehículos"))
    B.append(P("These signs tell other road users something about the vehicle, the service it provides, its load or its driver, so they can take the right precautions.",
               "Estas señales informan a los demás usuarios de circunstancias o características del vehículo, del servicio que presta, de su carga o de su conductor, para que adopten las precauciones necesarias."))
    B.append(FIG(moto_plates, "Simplified drawings of the vehicle signs in your course.", "Dibujos simplificados de las señales en los vehículos de tu curso."))
    B.append(TABLE(
        [T("Sign", "Señal"), T("What it means · where it goes", "Qué indica · dónde se coloca")],
        [
            [T("<b>V-1</b> Priority vehicle", "<b>V-1</b> Vehículo prioritario"),
             T("Police, fire, civil protection and rescue, or medical assistance on <b>urgent service</b>. One or more <b>blue</b> lights, often with a siren: give way and let it through.",
               "Policía, extinción de incendios, protección civil y salvamento o asistencia sanitaria en <b>servicio urgente</b>. Una o varias luces <b>azules</b>, a menudo con sirena: cédele el paso y facilítale la marcha.")],
            [T("<b>V-2</b> Vehicle-obstacle", "<b>V-2</b> Vehículo-obstáculo en la vía"),
             T("<b>Amber</b> light(s): a vehicle doing a service or work on or by the road, <b>stopped, parked</b> or at <b>40 km/h or less</b>; also special transport and the escorts of events and cycling marches.",
               "Luz o luces <b>amarillo auto</b>: vehículo que presta un servicio o trabajo en la vía o junto a ella, <b>parado, estacionado</b> o a <b>40 km/h o menos</b>; también el transporte especial y el acompañamiento de pruebas y marchas ciclistas.")],
            [T("<b>V-6</b> Long vehicle", "<b>V-6</b> Vehículo largo"), T("Vehicle or combination longer than <b>12 m</b>: take it into account when overtaking.", "Vehículo o conjunto de más de <b>12 m</b>: tenlo en cuenta al adelantar.")],
            [T("<b>V-13</b> Novice driver (“L”)", "<b>V-13</b> Conductor novel («L»)"),
             T("Green with a white <b>L</b>: a licence held for <b>less than a year</b>. The <b>AM</b> is a driving licence, so if it is your <b>first</b> one, you carry the L on your moped during that year, at the rear, where it can be seen. "
               "Two-wheelers, three-wheelers and quadricycles use the small plate (10 × 13 cm).",
               "Verde con una <b>L</b> blanca: permiso con <b>menos de un año</b>. El <b>AM</b> es un permiso de conducción, así que si es tu <b>primer</b> permiso llevas la L en el ciclomotor durante ese año, detrás y en sitio visible. "
               "Motos, vehículos de tres ruedas y cuadriciclos usan la placa pequeña (10 × 13 cm).")],
            [T("<b>V-16</b> Warning light", "<b>V-16</b> Dispositivo de preseñalización de peligro"),
             T("The vehicle is <b>immobilised on the carriageway</b>, or its load has fallen onto it. Since <b>1 January 2026</b> only the connected V-16 counts on cars, vans, buses and lorries (no more triangles). "
               "It is <b>not compulsory</b> on mopeds or light quadricycles.",
               "El vehículo ha quedado <b>inmovilizado en la calzada</b> o su carga ha caído sobre ella. Desde el <b>1 de enero de 2026</b> en turismos, furgonetas, autobuses y camiones solo vale la V-16 conectada (ya no los triángulos). "
               "<b>No es obligatoria</b> en ciclomotores ni en cuadriciclos ligeros.")],
            [T("<b>V-19</b> ITV badge", "<b>V-19</b> Distintivo de ITV"), T("The vehicle has passed its periodic <b>inspection</b>; it shows when the next one is due. Without a windscreen, somewhere clearly visible.",
                                                                            "Ha superado la <b>inspección técnica periódica</b>; indica la fecha de la próxima. Sin parabrisas, en un sitio bien visible.")],
            [T("<b>V-20</b> Overhanging load panel", "<b>V-20</b> Panel para cargas que sobresalen"), T("The load sticks out <b>at the rear</b>. Not used on vehicles <b>under 1 m wide</b>, such as a two-wheeled moped (Topic 6).",
                                                                                                    "La carga <b>sobresale por detrás</b>. No se usa en vehículos de <b>menos de 1 m de ancho</b>, como el ciclomotor de dos ruedas (Tema 6).")],
            [T("<b>V-25</b> Environmental label", "<b>V-25</b> Distintivo ambiental"), T("<b>0 emisiones, ECO, C or B</b>, as registered. Without a windscreen, somewhere clearly visible; town bylaws may require it to enter low-emission zones.",
                                                                                    "<b>0 emisiones, ECO, C o B</b>, según el registro. Sin parabrisas, en un sitio bien visible; las ordenanzas municipales pueden exigirlo para entrar en zonas de bajas emisiones.")],
            [T("<b>V-26</b> Shared use", "<b>V-26</b> Distintivo de uso compartido"), T("Rental vehicle used one after another by many users in a set area — like many shared mopeds.",
                                                                                    "Vehículo de alquiler de uso concatenado por muchos usuarios en una zona delimitada, como muchos ciclomotores compartidos.")],
            [T("<b>VEH 21/05</b> Blind-spot sticker", "<b>VEH 21/05</b> Advertencia de ángulos muertos"), T("<b>Voluntary</b> sticker on large vehicles warning <b>vulnerable users</b> — you among them — of their blind spots. Never wait beside a lorry’s front corner.",
                                                                                                     "Señal adhesiva <b>voluntaria</b> en vehículos grandes que advierte a los <b>usuarios vulnerables</b> —tú entre ellos— de sus ángulos muertos. Nunca esperes junto a la esquina delantera de un camión.")],
        ],
        widths=["28%", "72%"],
        cls="small",
    ))

    # ---------------------------------------------------------------- 11. traps
    B.append(H2("11", "Classic exam traps", "Trampas clásicas del examen"))
    moped_traps = [
        T("<b>R-102</b>, <b>R-103</b> and <b>R-104</b> do <b>not</b> stop a moped; <b>R-105</b> does (and vehicles for <b>reduced mobility</b>). R-100 and R-101 stop everyone.",
          "La <b>R-102</b>, la <b>R-103</b> y la <b>R-104</b> <b>no</b> detienen al ciclomotor; la <b>R-105</b> sí (y a los vehículos para <b>movilidad reducida</b>). La R-100 y la R-101 detienen a todos."),
        T("<b>R-407b</b> is compulsory for mopeds and closed to everyone else; cycle and VMP tracks are closed to mopeds.",
          "La <b>R-407b</b> es obligatoria para ciclomotores y está cerrada a los demás; las vías para ciclos y VMP están cerradas al ciclomotor."),
        T("Advanced stop box: <b>two continuous lines 4 m apart</b>, only <b>on red</b>, only the vehicles <b>painted in it</b> — the motorcycle pictogram includes mopeds.",
          "Avanza-motos: <b>dos líneas continuas separadas 4 m</b>, solo <b>en rojo</b>, solo los vehículos <b>pintados</b>; el pictograma de motocicleta incluye al ciclomotor."),
        T("Hatched area: only those <b>obliged to use the shoulder</b> — a moped is one of them.", "Cebreado: solo los <b>obligados a circular por el arcén</b>; el ciclomotor es uno de ellos."),
        T("V-13 “L”: your <b>first</b> licence, AM included, for <b>one year</b>. V-16: <b>not compulsory</b> on a moped.", "V-13 «L»: tu <b>primer</b> permiso, también el AM, durante <b>un año</b>. V-16: <b>no obligatoria</b> en ciclomotor."),
        T("V-1 blue = priority vehicle on urgent service; V-2 amber = obstacle or slow work vehicle (40 km/h or less).", "V-1 azul = prioritario en servicio urgente; V-2 amarillo auto = obstáculo o vehículo de trabajo lento (40 km/h o menos)."),
    ]
    shared = [it for it in traps_b8[3] if not it["en"].startswith("R-103 lets")]
    assert len(shared) == len(traps_b8[3]) - 1
    B.append(("box", "trap", T("Read twice", "Lee dos veces"), moped_traps + shared))

    # ---------------------------------------------------------------- 12. numbers
    B.append(H2("12", "Key numbers on one page", "Números clave en una página"))
    B.append(numbers_b8)
    return B


# ------------------------------------------------------------------------------------------
QUIZ_IDS = ["or1", "ag2", "tl2", "wn1", "ne1", "ne3", "ob2", "in1", "mk3", "mp2", "vs1", "vs3"]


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


SOURCES = list(B8.SOURCES) + [
    ("Reglamento General de Vehículos (RD 2822/1998), annex XI (signs on vehicles) and annex XII (V-16 for motor vehicles)", "https://www.boe.es/buscar/act.php?id=BOE-A-1999-1826"),
]

GLOSSARY = list(B8.GLOSSARY) + [
    ("vehículo de motor · ciclomotor", "motor vehicle · moped (not a motor vehicle in the Traffic Law)"),
    ("vía reservada para ciclomotores", "moped track"),
    ("carril reservado", "reserved lane"),
    ("zona de espera adelantada · avanza-motos", "advanced stop box"),
    ("cebreado", "hatched area"),
    ("señales en los vehículos", "signs on vehicles"),
    ("conductor novel", "novice driver"),
    ("vehículo prioritario", "priority vehicle"),
    ("distintivo ambiental", "environmental label"),
]
