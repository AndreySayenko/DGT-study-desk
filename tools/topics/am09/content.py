# -*- coding: utf-8 -*-
"""Category AM, Topic 9 content (documentation: the AM licence, the moped's papers, ITV, insurance, points and
liability), bilingual. Every text is a (EN, ES) pair.

The sections follow the DGT's AM syllabus ("documentación del conductor y del vehículo", "inspecciones técnicas"),
told from the seat of a moped. What is about mopeds — the AM licence and its tests, the novice plate, the moped's
registration certificate, certificate of characteristics and yellow plate, its ITV calendar, the passenger and the
insurance, the rider's points, riders under 18 and riding without a licence — is written here. The rules that are the
same for every driver (validity and renewal, duplicates, the sale deadlines, ITV results, the points tables, the
speeding table, the courses and who is liable) are taken from Category B, Topic 9, so one correction reaches every page.

The rules come from the Ley sobre Tráfico (RDL 6/2015: arts. 63–65 points, 82 liability, 104 immobilisation), the
Reglamento General de Conductores (RD 818/2009: arts. 4, 5 and 12, annex V), the Reglamento General de Vehículos
(RD 2822/1998: arts. 26 and 28, annexes XI and XVIII), the ITV decree (RD 920/2017), the motor-insurance law
(RDL 8/2004), the Penal Code (art. 384) and RD 518/2026, as they stand in December 2026.
"""

from blocks import T, H2, H3, P, E, FIG, TABLE, BOX  # noqa: F401
from ..b09 import content as B9
from ..a09.content import _under, _table, _box
from .diagrams import who_rides, moped_papers, moped_plate, itv_timeline, points_path, insurance_grid

MOP = ("On a moped", "En ciclomotor")


def blocks():
    b9 = B9.blocks()
    B = []

    # ---------------------------------------------------------------- how to use
    B.append(BOX("key", "What this topic is really about", "De qué va realmente este tema", [
        ("Three families of papers: the <b>rider’s</b> (the AM licence and its points), the <b>moped’s</b> (registration certificate, certificate of characteristics or ITV card, insurance), "
         "and what happens when rules are broken (<b>points</b>, <b>who pays the fine</b> and <b>riding without a licence</b>).",
         "Tres familias de documentos: los del <b>conductor</b> (el permiso AM y sus puntos), los del <b>ciclomotor</b> (licencia o permiso de circulación, certificado de características o tarjeta ITV, seguro) "
         "y lo que ocurre al incumplir (<b>puntos</b>, <b>quién paga la multa</b> y <b>conducir sin permiso</b>)."),
        ("The exam loves <b>numbers</b>: <b>15</b> years for the AM, <b>10</b> years of validity, the <b>“L” for 1 year</b>, <b>8, 12 and 15</b> points, the first ITV at <b>3 or 4 years</b> and then every <b>2</b>, "
         "and the deadlines of <b>10, 15 and 30 days</b>.",
         "El examen pregunta sobre todo <b>cifras</b>: <b>15</b> años para el AM, <b>10</b> años de vigencia, la <b>«L» durante 1 año</b>, <b>8, 12 y 15</b> puntos, la primera ITV a los <b>3 o 4 años</b> y después cada <b>2</b>, "
         "y los plazos de <b>10, 15 y 30 días</b>."),
        ("The rules that are the same for every driver come from <b>Category B, Topic 9</b>, which also covers the car licences. What is special about a moped is flagged <b>“On a moped”</b>. "
         "Spanish exam terms are in <i>italics</i>, and a glossary closes the topic.",
         "Las normas iguales para todos los conductores proceden del <b>Tema 9 del permiso B</b>, que trata además los permisos de turismo. Lo propio del ciclomotor va marcado como <b>«En ciclomotor»</b>. "
         "Al final hay un glosario español–inglés."),
    ]))

    # ---------------------------------------------------------------- 1. rider
    B.append(H2("1", "The rider’s documents", "Documentación del conductor"))
    B.append(P(
        "You must carry your <b>driving licence</b> and the <b>moped’s documents</b>, <b>valid and in force</b>, and <b>show them</b> to the authorities or their agents when asked: the <b>physical original</b>, "
        "a <b>certified photocopy</b>, or the <b>digital</b> version in the DGT’s <b>miDGT</b> app. The app is as valid as paper for traffic purposes, but <b>only in Spain</b>: if you ride abroad, take the physical documents.",
        "Debes llevar tu <b>permiso de conducción</b> y la <b>documentación del ciclomotor</b>, <b>válidos y vigentes</b>, y <b>mostrarlos</b> a la autoridad o a sus agentes cuando lo soliciten: el <b>original</b>, "
        "una <b>fotocopia compulsada</b> o la versión <b>digital</b> de la app <b>miDGT</b>. La app vale lo mismo que el papel a efectos de tráfico, pero <b>solo en España</b>: si sales al extranjero, lleva los documentos físicos."))
    B.append(P("Nobody may hold <b>more than one</b> driving licence issued by an EU member state. All your classes (AM, A1, B…) go on <b>one single licence</b>.",
               "Nadie puede ser titular de <b>más de un</b> permiso expedido por un Estado miembro de la UE. Todas tus clases (AM, A1, B…) constan en <b>un único permiso</b>."))
    B.append(_table(b9, "The driver’s documents", "To get a driving licence"))
    B.append(BOX("trap", "When your fitness changes", "Si cambian tus aptitudes", [
        ("If illness, injury or anything else takes away the required fitness, you may <b>not ride until you recover it</b>, even though your licence is still in force.",
         "Si por enfermedad, lesión u otra circunstancia pierdes las aptitudes requeridas, <b>no puedes conducir hasta recuperarlas</b>, aunque el permiso siga en vigor."),
        ("If your physical condition changes and the vehicle has to be <b>adapted</b>, tell the Provincial Traffic Office, even though the licence is in force.",
         "Si cambian tus condiciones físicas y hay que <b>adaptar</b> el vehículo, comunícalo a la Jefatura de Tráfico, aunque el permiso esté en vigor."),
    ]))

    # 1.1 the AM licence
    B.append(H3("1.1 The AM licence", "1.1 El permiso AM"))
    B.append(FIG(who_rides, "The AM covers every moped and light quadricycle; with code 79.02, only the three-wheeled ones and the quadricycles. Motorcycles need at least an A1.",
                 "El AM cubre todos los ciclomotores y cuatriciclos ligeros; con el código 79.02, solo los de tres ruedas y los cuatriciclos. Las motocicletas exigen al menos el A1."))
    B.append(TABLE(
        [T("Question", "Pregunta"), T("The AM licence", "El permiso AM")],
        [
            [T("What does it let you drive?", "¿Qué permite conducir?"),
             T("Two- and three-wheel <b>mopeds</b>, <b>light quadricycles</b> and vehicles for people with <b>reduced mobility</b>.",
               "<b>Ciclomotores</b> de dos o tres ruedas, <b>cuatriciclos ligeros</b> y vehículos para personas de <b>movilidad reducida</b>.")],
            [T("Minimum age", "Edad mínima"), T("<b>15</b> years.", "<b>15</b> años cumplidos.")],
            [T("Which tests?", "¿Qué pruebas?"),
             T("A <b>medical check</b> of physical and mental fitness at a drivers’ medical centre; the AM’s own <b>theory test</b> (20 questions, pass with 2 mistakes or fewer); "
               "and a <b>closed-circuit test</b>: a slalom between poles at low speed and riding along a narrow strip. There is <b>no test on open roads</b>.",
               "Un <b>reconocimiento</b> de aptitudes psicofísicas en un centro de reconocimiento de conductores; la <b>prueba teórica</b> propia del AM (20 preguntas, aprobado con 2 fallos o menos); "
               "y una <b>prueba en circuito cerrado</b>: zigzag entre jalones a velocidad reducida y circular sobre una franja de anchura limitada. <b>No hay prueba en vías abiertas</b>.")],
            [T("Limited AM", "AM limitado"),
             T("Passed on a three-wheel moped or a light quadricycle (with other circuit manoeuvres, such as parking), it may be limited to those vehicles: code <b>79.02</b>. Then no two-wheel moped.",
               "Si se obtiene con un ciclomotor de tres ruedas o un cuatriciclo ligero (con otras maniobras en el circuito, como estacionar), puede quedar limitado a esos vehículos: código <b>79.02</b>. Entonces, nada de ciclomotores de dos ruedas.")],
            [T("Where is it valid?", "¿Dónde vale?"),
             T("It is an <b>EU category</b>: valid in every member state. The old <b>moped licence</b> (<i>licencia de conducción de ciclomotores</i>) now counts as an <b>AM</b>.",
               "Es una <b>categoría europea</b>: vale en todos los Estados miembros. La antigua <b>licencia de conducción de ciclomotores</b> equivale hoy al <b>AM</b>.")],
        ],
        widths=["26%", "74%"],
    ))
    B.append(BOX("key", "Other licences that cover a moped", "Otros permisos que permiten conducir un ciclomotor", [
        ("<b>A1</b> (from 16) includes the AM, and so do <b>A2</b> and <b>A</b>. The <b>B</b> (from 18) also lets you drive mopeds and light quadricycles.",
         "El <b>A1</b> (desde los 16) lleva incluido el AM, y por tanto también el <b>A2</b> y el <b>A</b>. El <b>B</b> (desde los 18) también permite conducir ciclomotores y cuatriciclos ligeros."),
        ("The AM does <b>not</b> let you ride a <b>motorcycle</b>, not even a 125 cc one. Riding a vehicle your licence does not cover costs <b>4 points</b>.",
         "El AM <b>no</b> permite conducir una <b>motocicleta</b>, ni siquiera de 125 c.c. Conducir un vehículo que tu permiso no autoriza cuesta <b>4 puntos</b>."),
    ]))

    # 1.2 validity
    B.append(H3("1.2 Validity and renewal", "1.2 Vigencia y prórroga"))
    B += _under(b9, "1.4 Validity")
    B.append(P("If you got your AM at <b>15</b>, you renew it at <b>25</b>. You may apply up to <b>three months</b> before it expires, and the new period counts from the expiry date.",
               "Si obtuviste el AM a los <b>15</b> años, lo renuevas a los <b>25</b>. Puedes pedir la prórroga hasta <b>tres meses</b> antes de que caduque, y el nuevo periodo se cuenta desde la fecha de caducidad."))
    # 1.3 changes
    B.append(H3("1.3 Changes of details and duplicates", "1.3 Cambio de datos y duplicados"))
    B += _under(b9, "1.5 Changes")
    # 1.4 new riders
    B.append(H3("1.4 New riders", "1.4 Conductores noveles"))
    B.append(E(
        "The novice plate V-13 (“L”) on a moped", "La señal V-13 («L») en el ciclomotor",
        "Whoever gets a driving licence <b>for the first time</b> must display the <b>V-13</b> during its <b>first year</b>: <b>retroreflective, green with a white “L”</b>. The AM <b>is</b> a driving licence, "
        "so a 15-year-old with a new AM carries it. On a moped it goes <b>somewhere visible at the rear</b> (on a car, and on a four-wheeled quadricycle, at the rear left), on the <b>small plate</b> of 10 × 13 cm. "
        "If the licence is <b>withdrawn or suspended</b> during that year, the count stops and the year is completed later.",
        "Quien obtenga <b>por primera vez</b> un permiso de conducción debe llevar la <b>V-13</b> durante su <b>primer año</b>: <b>reflectante, de fondo verde con la «L» en blanco</b>. El AM <b>es</b> un permiso de conducción, "
        "así que quien lo saca con 15 años la lleva. En el ciclomotor va en un <b>sitio visible de la parte posterior</b> (en un turismo, y en un cuatriciclo, detrás a la izquierda), en la <b>placa pequeña</b> de 10 × 13 cm. "
        "Si el permiso se <b>interviene o suspende</b> durante ese año, el cómputo se detiene y el año se completa después.",
        pills_=[T("first year", "primer año"), T("rear, visible", "detrás, visible")]))
    B.append(BOX("trap", f"{MOP[0]}: your first licence counts", f"{MOP[1]}: tu primer permiso cuenta", [
        ("You do <b>not</b> count as a first-time holder if you have held <b>another licence of any class for at least a year</b>. Someone who got the AM at 15 and the A1 or B later has already done the novice year.",
         "<b>No</b> se considera que obtienes el permiso por primera vez si ya has sido titular de <b>otro permiso de cualquier clase durante al menos un año</b>. Quien sacó el AM a los 15 y después el A1 o el B ya ha cumplido el año de novel."),
        ("A driver with a B for years who rides a moped does <b>not</b> wear the “L”: the plate is about the <b>driver</b>, not the vehicle.",
         "Quien tiene el B desde hace años y conduce un ciclomotor <b>no</b> lleva la «L»: la señal depende del <b>conductor</b>, no del vehículo."),
    ]))
    # 1.5 nullity
    B.append(H3("1.5 Nullity, loss of validity and suspension", "1.5 Nulidad o lesividad y pérdida de vigencia"))
    B += _under(b9, "1.7 Nullity")

    # ---------------------------------------------------------------- 2. moped
    B.append(H2("2", "The moped’s documents", "Documentación del ciclomotor"))
    B.append(P(
        "To ride on public roads the moped must carry the <b>originals or duly certified photocopies</b> of: the <b>registration certificate</b> (for mopeds the Reglamento calls it <i>licencia de circulación</i>); "
        "and the <b>certificate of characteristics</b> (<i>certificado de características</i>) or the ITV card, plus the <b>last inspection report</b> once it has been to the ITV. "
        "The insurance is checked by the agents in the insured-vehicles database.",
        "Para circular, en el ciclomotor deben llevarse los <b>originales o fotocopias debidamente cotejadas</b> de: la <b>licencia de circulación</b> (o permiso de circulación); "
        "y el <b>certificado de características</b> o la tarjeta ITV, más el <b>último informe de inspección</b> cuando ya haya pasado la ITV. "
        "El seguro lo comprueban los agentes en el fichero de vehículos asegurados."))
    B.append(FIG(moped_papers, "One licence for you, three papers for the moped. A certified copy or the app saves space under the seat.",
                 "Un permiso para ti y tres documentos para el ciclomotor. La fotocopia cotejada o la app ahorran sitio bajo el asiento."))
    B.append(H3("2.1 The registration certificate", "2.1 La licencia o permiso de circulación"))
    B.append(P(
        "Mopeds are <b>registered</b> at the Traffic Office of the owner’s address, which issues the certificate that <b>authorises the moped to circulate</b>. It shows the <b>plate number</b>, the <b>owner</b>, "
        "and the <b>make and model</b>, among other data. The <b>certificate of characteristics</b>, issued by the manufacturer or the regional industry office, proves that the moped matches an <b>approved type</b>.",
        "Los ciclomotores se <b>matriculan</b> en la Jefatura de Tráfico del domicilio del titular, que expide el documento que <b>autoriza su circulación</b>. En él figuran la <b>matrícula</b>, el <b>titular</b> "
        "y la <b>marca y modelo</b>, entre otros datos. El <b>certificado de características</b>, que expide el fabricante o el órgano de Industria de la comunidad autónoma, acredita que el ciclomotor corresponde a un <b>tipo homologado</b>."))
    B.append(_table(b9, "2.1 The registration", "Change"))
    B.append(FIG(moped_plate, "Yellow and black, one plate at the back. Nothing may cover it: not a bag, not a box, not mud.",
                 "Amarilla y negra, una sola placa detrás. Nada puede taparla: ni una bolsa, ni un baúl, ni el barro."))
    # 2.2 ITV
    B.append(H3("2.2 The ITV", "2.2 La inspección técnica (ITV)"))
    B.append(P(
        "Mopeds pass the <b>ITV</b> too. The age of the moped counts from the <b>registration date</b>; for the 2nd and later inspections, check the last report or the <b>V-19</b> sticker. "
        "At the ITV the station checks, among other things, the <b>brakes</b>, <b>lights</b>, <b>tyres</b>, <b>noise</b> and <b>emissions</b>, and that the moped still matches its certificate.",
        "Los ciclomotores también pasan la <b>ITV</b>. La antigüedad se cuenta desde la <b>fecha de matriculación</b>; para la 2.ª ITV y siguientes, se consulta el último informe o el distintivo <b>V-19</b>. "
        "En la ITV se revisan, entre otras cosas, los <b>frenos</b>, el <b>alumbrado</b>, los <b>neumáticos</b>, el <b>ruido</b> y las <b>emisiones</b>, y que el ciclomotor siga coincidiendo con su certificado."))
    B.append(FIG(itv_timeline, "A two-wheel moped first goes at 3 years; a three-wheel moped or a light quadricycle at 4. After that, every 2 years.",
                 "El ciclomotor de dos ruedas va por primera vez a los 3 años; el de tres ruedas o el cuatriciclo ligero, a los 4. Después, cada 2 años."))
    B.append(TABLE(
        [T("Vehicle", "Vehículo"), T("Frequency", "Frecuencia")],
        [
            [T("Two-wheel <b>moped</b>", "<b>Ciclomotor</b> de dos ruedas"), T("Exempt up to <b>3 years</b>; then every <b>2 years</b>.", "Exento hasta <b>3 años</b>; después, cada <b>2 años</b> (bienal).")],
            [T("Three-wheel moped, <b>light quadricycle</b>", "Ciclomotor de tres ruedas, <b>cuatriciclo ligero</b>"), T("Exempt up to <b>4 years</b>; then every <b>2 years</b>.", "Exento hasta <b>4 años</b>; después, cada <b>2 años</b> (bienal).")],
        ],
        widths=["50%", "50%"],
    ))
    B.append(BOX("key", f"{MOP[0]}: the V-19 sticker", f"{MOP[1]}: el distintivo V-19", [
        ("A favourable ITV gives the <b>V-19</b>, which shows the date of the next inspection. A moped <b>without a windscreen</b>: somewhere <b>clearly visible</b>. "
         "A light quadricycle <b>with a windscreen</b>: in its <b>top right corner</b>, on the inside.",
         "La ITV favorable da el <b>V-19</b>, que indica la fecha de la próxima inspección. Ciclomotor <b>sin parabrisas</b>: en un <b>sitio bien visible</b>. "
         "Cuatriciclo ligero <b>con parabrisas</b>: en su <b>ángulo superior derecho</b>, por la cara interior."),
        ("You may pass the ITV <b>up to 30 days early</b> without losing time: the next date counts from the one you were due.",
         "Se puede pasar la ITV <b>hasta 30 días antes</b> sin perder tiempo: la fecha siguiente se cuenta desde la que tocaba."),
    ]))
    B.append(_box(b9, "How often", "Major changes"))
    B.append(_table(b9, "How often", "Result of the periodic ITV"))
    B.append(next(b for b in _under(b9, "How often", ("p",)) if b[1]["en"].startswith("After an unfavourable")))
    B.append(BOX("trap", f"{MOP[0]}: a “tuned” moped", f"{MOP[1]}: el ciclomotor «trucado»", [
        ("Changing the exhaust or the engine so the moped goes <b>faster than 45 km/h</b> is a modification: it <b>no longer matches its certificate</b> and it will not pass the ITV.",
         "Cambiar el escape o el motor para que el ciclomotor supere los <b>45 km/h</b> es una reforma: deja de <b>coincidir con su certificado</b> y no pasará la ITV."),
        ("If agents find that its <b>noise or emissions</b> exceed the limits, they may <b>immobilise</b> it, and the immobilisation is only lifted when a <b>workshop certifies</b> that the fault has gone.",
         "Si los agentes comprueban que su <b>ruido o sus emisiones</b> superan los límites, pueden <b>inmovilizarlo</b>, y la inmovilización solo se levanta cuando un <b>taller certifica</b> que el defecto ha desaparecido."),
    ]))
    # 2.3 insurance
    B.append(H3("2.3 Compulsory insurance", "2.3 Seguro obligatorio"))
    B.append(P(
        "The compulsory <b>third-party liability</b> insurance covers, within certain limits, the <b>rider’s civil liability</b> for <b>injuries to people</b> and <b>damage to property</b> caused in road traffic. "
        "The <b>owner</b> must take it out, <b>even if the moped is parked and not being ridden</b>; whoever signs it is the <b>policyholder</b> (<i>tomador</i>). Agents may <b>immobilise</b> an uninsured moped.",
        "El seguro de responsabilidad civil de suscripción obligatoria cubre, dentro de ciertos límites, la <b>responsabilidad civil del conductor</b> por <b>daños a las personas</b> <b>o a los bienes</b> causados con motivo de la circulación. "
        "Debe concertarlo el <b>propietario</b>, <b>aunque el ciclomotor esté aparcado y no circule</b>; quien lo contrata es el <b>tomador</b>. Los agentes pueden <b>inmovilizar</b> un ciclomotor sin seguro."))
    B.append(FIG(insurance_grid, "The guilty rider’s own injuries and own moped are never paid by the compulsory insurance; other people’s injuries are, including the passenger’s.",
                 "Las lesiones del propio conductor culpable y su ciclomotor nunca las paga el seguro obligatorio; las lesiones de los demás, sí, también las del pasajero."))
    B.append(_table(b9, "2.3 Compulsory", "Covered"))
    B.append(BOX("key", f"{MOP[0]}: your passenger and your gear", f"{MOP[1]}: tu pasajero y tu equipo", [
        ("Your <b>passenger’s injuries</b> are covered by your compulsory insurance, <b>even if the passenger is your friend or a relative</b>: the exclusion for relatives is only for their <b>property</b>.",
         "Las <b>lesiones de tu pasajero</b> las cubre tu seguro obligatorio, <b>aunque sea un amigo o un familiar</b>: la exclusión de los parientes es solo para sus <b>bienes</b>."),
        ("Your <b>own injuries</b>, your <b>moped</b>, your <b>helmet and clothing</b> and what you carry are <b>not</b> covered by the compulsory insurance. Cover for them has to be added voluntarily.",
         "Tus <b>propias lesiones</b>, tu <b>ciclomotor</b>, tu <b>casco y tu ropa</b> y lo que transportas <b>no</b> los cubre el seguro obligatorio. Para eso hay que contratar coberturas voluntarias."),
    ]))
    B.append(_box(b9, "2.3 Compulsory", "Good to know"))
    B.append(_table(b9, "2.3 Compulsory", "Topic"))

    # ---------------------------------------------------------------- 3. points
    B.append(H2("3", "The points licence", "Permiso por puntos"))
    B.append(H3("3.1 How many points do I have?", "3.1 ¿Cuántos puntos tengo?"))
    B.append(TABLE(
        [T("Situation", "Situación"), T("Points", "Puntos")],
        [
            [T("A <b>new licence</b> (up to three years old), such as your first AM", "Un <b>permiso nuevo</b> (de hasta tres años de antigüedad), como tu primer AM"), T("<b>8</b>", "<b>8</b>")],
            [T("After <b>2 years</b> without a firm sanction that takes points", "Tras <b>2 años</b> sin sanción firme que reste puntos"), T("<b>12</b>", "<b>12</b>")],
            [T("Bonus for a clean record: <b>+2</b> after 3 years, then <b>+1</b> after 3 more", "Bonificación sin sanciones: <b>+2</b> a los 3 años y <b>+1</b> a los 3 siguientes"), T("up to <b>15</b>", "hasta <b>15</b>")],
            [T("Licence obtained again after losing all the points", "Permiso obtenido de nuevo tras perder todos los puntos"), T("<b>8</b>", "<b>8</b>")],
        ],
        widths=["80%", "20%"],
    ))
    B.append(FIG(points_path, "A new rider with a clean record: 8 points, 12 after two years, then up to 15.",
                 "Un conductor novel sin sanciones: 8 puntos, 12 a los dos años y después hasta 15."))
    B.append(_table(b9, "3.1 How many", "Rule"))
    B.append(BOX("trap", f"{MOP[0]}: one balance for all your licences", f"{MOP[1]}: un solo saldo para todos tus permisos", [
        ("Points lost on a moped come off the <b>same balance</b> that will one day let you drive a car. Getting the A1 or the B later does <b>not</b> give you a fresh balance.",
         "Los puntos que pierdes en ciclomotor salen del <b>mismo saldo</b> que un día te permitirá conducir un turismo. Sacar después el A1 o el B <b>no</b> te da un saldo nuevo."),
        ("Lose all your points and the AM <b>loses its validity</b>: no moped, and no other licence either, until you get it back.",
         "Si pierdes todos los puntos, el AM <b>pierde su vigencia</b>: ni ciclomotor ni ningún otro permiso hasta recuperarlo."),
    ]))
    B.append(H3("3.2 Offences and points", "3.2 Infracciones y pérdida de puntos"))
    B += _under(b9, "3.2 Offences")
    B.append(BOX("key", f"{MOP[0]}: helmet, gloves and devices", f"{MOP[1]}: casco, guantes y dispositivos", [
        ("Riding <b>without a helmet</b>, or with it unfastened: <b>4 points</b>, and agents may <b>immobilise</b> the moped. If it is the <b>passenger</b> who has no helmet, the <b>rider</b> answers for it.",
         "Circular <b>sin casco</b>, o sin abrocharlo: <b>4 puntos</b>, y los agentes pueden <b>inmovilizar</b> el ciclomotor. Si quien no lo lleva es el <b>pasajero</b>, responde el <b>conductor</b>."),
        ("Since <b>1 October 2026</b> riders and passengers also need <b>protective gloves out of town</b> and <b>closed shoes</b> on every road: a <b>serious offence, 200 €</b>. Whether they also cost points has not been made clear.",
         "Desde el <b>1 de octubre de 2026</b> conductor y pasajero necesitan además <b>guantes de protección en vías interurbanas</b> y <b>calzado cerrado</b> en todas las vías: <b>infracción grave, 200 €</b>. No se ha aclarado si también restan puntos."),
        ("A <b>phone held between helmet and head</b>, or headphones connected to a sound device: <b>3 points</b>. Holding the <b>phone in your hand</b>: <b>6 points</b>. "
         "<b>Certified wireless devices built into the helmet</b> are allowed, for <b>intercom or navigation</b> only.",
         "Llevar el <b>móvil sujeto entre el casco y la cabeza</b>, o auriculares conectados a un aparato de sonido: <b>3 puntos</b>. <b>Sujetar el móvil con la mano</b>: <b>6 puntos</b>. "
         "Los <b>dispositivos inalámbricos certificados u homologados integrados en el casco</b> están permitidos, solo para <b>intercomunicación o navegación</b>."),
    ]))
    B.append(H3("Speeding: fine and points", "Exceso de velocidad: multa y puntos"))
    B += _under(b9, "Speeding")
    B.append(H3("3.3 Road-safety courses", "3.3 Cursos de sensibilización y reeducación vial"))
    B += _under(b9, "3.3 Road-safety")

    # ---------------------------------------------------------------- 4. liability
    B.append(H2("4", "Who is liable for an offence", "Responsabilidad de las infracciones"))
    B += _under(b9, "Who is liable")
    B.append(BOX("key", f"{MOP[0]}: if you are under 18", f"{MOP[1]}: si tienes menos de 18 años", [
        ("The offence is <b>yours</b> and so are the <b>points</b>; your <b>parents or guardians</b> (and, if there are none, whoever has your legal or actual custody) are <b>jointly liable</b> for paying the <b>fine</b>.",
         "La infracción es <b>tuya</b> y los <b>puntos</b> también; tus <b>padres o tutores</b> (o, en su defecto, quienes tengan tu guarda legal o de hecho) <b>responden solidariamente</b> del pago de la <b>multa</b>."),
        ("If a parent <b>without a driving licence</b> registers the moped in their name, they must name a <b>habitual driver</b> (you) with the DGT.",
         "Si un padre o una madre <b>sin permiso de conducción</b> matricula el ciclomotor a su nombre, debe designar ante la DGT un <b>conductor habitual</b> (tú)."),
    ]))
    B.append(H3("4.1 Riding without a licence", "4.1 Conducir sin permiso"))
    B.append(TABLE(
        [T("Case", "Caso"), T("What it is", "Qué es")],
        [
            [T("Riding a moped <b>without ever having obtained</b> a licence (for example, at 14)", "Conducir un ciclomotor <b>sin haber obtenido nunca</b> permiso (por ejemplo, con 14 años)"),
             T("A <b>crime</b> (Penal Code, art. 384): prison of 3–6 months, or a fine of 12–24 months, or 31–90 days of community work.",
               "Un <b>delito</b> (Código Penal, art. 384): prisión de 3 a 6 meses, o multa de 12 a 24 meses, o trabajos en beneficio de la comunidad de 31 a 90 días.")],
            [T("Riding after losing <b>all the points</b>, or during a <b>court ban</b>", "Conducir tras perder <b>todos los puntos</b> o con una <b>privación judicial</b>"),
             T("The <b>same crime</b>, with the same penalties.", "El <b>mismo delito</b>, con las mismas penas.")],
            [T("Riding a vehicle your licence <b>does not cover</b> (an AM on a 125 cc motorcycle)", "Conducir un vehículo que tu permiso <b>no autoriza</b> (con el AM, una moto de 125 c.c.)"),
             T("An <b>administrative offence</b> that costs <b>4 points</b>.", "Una <b>infracción administrativa</b> que cuesta <b>4 puntos</b>.")],
        ],
        widths=["46%", "54%"],
    ))

    # ---------------------------------------------------------------- 5. traps
    B.append(H2("5", "Classic exam traps", "Trampas clásicas del examen"))
    B.append(BOX("trap", "Read twice", "Lee dos veces", [
        ("AM: from <b>15</b>; mopeds of two and three wheels and light quadricycles. <b>Not</b> motorcycles, not even 125 cc.", "AM: desde los <b>15</b>; ciclomotores de dos y tres ruedas y cuatriciclos ligeros. <b>No</b> motocicletas, ni de 125 c.c."),
        ("Code <b>79.02</b>: three-wheel mopeds and light quadricycles <b>only</b>.", "Código <b>79.02</b>: <b>solo</b> ciclomotores de tres ruedas y cuatriciclos ligeros."),
        ("A1, A2, A and B all let you ride a moped. The old moped licence counts as an AM.", "A1, A2, A y B permiten conducir un ciclomotor. La antigua licencia de ciclomotores equivale al AM."),
        ("Renewal: every <b>10 years</b>, every <b>5</b> from age 65. An expired licence is <b>withdrawn on the spot</b>.", "Renovación: cada <b>10 años</b>; cada <b>5</b> desde los 65. Un permiso caducado se <b>interviene en el acto</b>."),
        ("V-13 “L”: <b>first year</b> of your <b>first</b> licence, AM included; on a moped, <b>visible at the rear</b>.", "V-13 «L»: <b>primer año</b> del <b>primer</b> permiso, AM incluido; en ciclomotor, <b>visible detrás</b>."),
        ("Plate: <b>yellow</b>, black characters, <b>one, at the rear</b>. The rider keeps it readable.", "Placa: <b>amarilla</b>, caracteres negros, <b>una, detrás</b>. El conductor la mantiene legible."),
        ("Deadlines: licence data <b>15 days</b>; owner’s address <b>15 days</b>; seller <b>10 days</b>; buyer <b>30 days</b>; overdue ITV slip <b>10 days</b>.", "Plazos: datos del permiso <b>15 días</b>; domicilio del titular <b>15 días</b>; vendedor <b>10 días</b>; comprador <b>30 días</b>; volante de ITV <b>10 días</b>."),
        ("ITV: two-wheel moped from <b>3 years</b>, three-wheel moped and light quadricycle from <b>4</b>, then <b>every 2 years</b>.", "ITV: ciclomotor de dos ruedas desde los <b>3 años</b>, de tres ruedas y cuatriciclo ligero desde los <b>4</b>, después <b>cada 2 años</b>."),
        ("The compulsory insurance pays your <b>passenger’s injuries</b>, never <b>yours</b> nor your moped. A parked moped must be insured too.", "El seguro obligatorio paga las <b>lesiones de tu pasajero</b>, nunca las <b>tuyas</b> ni tu ciclomotor. Un ciclomotor aparcado también debe estar asegurado."),
        ("New licence: <b>8 points</b>; <b>12</b> after 2 years without losing any. One balance for all your licences.", "Permiso nuevo: <b>8 puntos</b>; <b>12</b> tras 2 años sin perder ninguno. Un solo saldo para todos tus permisos."),
        ("Passenger without a helmet: the <b>rider</b> is liable. Rider under 18: <b>parents jointly liable</b> for the fine.", "Pasajero sin casco: responde el <b>conductor</b>. Conductor menor de 18: los <b>padres responden solidariamente</b> de la multa."),
        ("Never had a licence and riding a moped: a <b>crime</b>, not just a fine.", "Conducir un ciclomotor sin haber tenido nunca permiso: <b>delito</b>, no solo multa."),
    ]))

    # ---------------------------------------------------------------- 6. numbers
    B.append(H2("6", "Key numbers on one page", "Números clave en una página"))
    B.append(TABLE(
        [T("Item", "Concepto"), T("Number", "Cifra")],
        [
            [T("Minimum age AM / A1 / B", "Edad mínima AM / A1 / B"), T("15 / 16 / 18", "15 / 16 / 18")],
            [T("AM theory test", "Prueba teórica AM"), T("20 questions; pass with ≤ 2 mistakes", "20 preguntas; aprobado con ≤ 2 fallos")],
            [T("Validity of the AM", "Vigencia del AM"), T("10 years; 5 years from 65", "10 años; 5 años desde los 65")],
            [T("Renewal can be asked", "La prórroga se puede pedir"), T("up to 3 months before expiry", "hasta 3 meses antes de caducar")],
            [T("Novice “L” plate", "Señal «L»"), T("first year; small plate 10 × 13 cm", "primer año; placa pequeña de 10 × 13 cm")],
            [T("Change of licence data / owner’s address", "Cambio de datos del permiso / domicilio del titular"), T("15 days", "15 días")],
            [T("Sale: seller / buyer", "Venta: vendedor / comprador"), T("10 days / 30 days", "10 días / 30 días")],
            [T("First ITV: two-wheel moped / three-wheel moped, light quadricycle", "Primera ITV: ciclomotor de dos ruedas / de tres ruedas, cuatriciclo ligero"), T("3 years / 4 years, then every 2", "3 años / 4 años, después cada 2")],
            [T("ITV early / overdue slip / repairs", "ITV adelantada / volante / reparación"), T("up to 30 days / 10 days / up to 2 months", "hasta 30 días / 10 días / hasta 2 meses")],
            [T("Points: new licence / standard / maximum", "Puntos: permiso nuevo / normal / máximo"), T("8 / 12 / 15", "8 / 12 / 15")],
            [T("Most points lost in one day", "Máximo de puntos perdidos en un día"), T("8 (unless a very serious offence)", "8 (salvo infracción muy grave)")],
            [T("No helmet / phone in hand / phone in helmet", "Sin casco / móvil en la mano / móvil en el casco"), T("4 / 6 / 3 points", "4 / 6 / 3 puntos")],
            [T("Courses: partial / licence", "Cursos: parcial / recuperación del permiso"), T("10 h, up to 4 points / 20 h + test, 8 points", "10 h, hasta 4 puntos / 20 h + test, 8 puntos")],
            [T("Gloves out of town, closed shoes (since 1-10-2026)", "Guantes en interurbanas, calzado cerrado (desde 1-10-2026)"), T("200 € fine", "200 € de multa")],
        ],
        widths=["56%", "44%"],
        cls="small",
    ))
    return B


# ------------------------------------------------------------------------------------------
# The PDF self-test reuses twelve questions from the page's question bank. The correct option is placed in
# turn at A, B and C so the answer key is not always the same letter.
QUIZ_IDS = ["lc1", "lc5", "vl2", "nv1", "md2", "pl2", "it1", "it5", "in2", "pt2", "lb2", "nl1"]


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


SOURCES = [s for s in B9.SOURCES if "VMP" not in s[0]] + [
    ("Reglamento General de Vehículos (RD 2822/1998), art. 26 and annex XVIII: a moped’s documents and its yellow plate; annex XI: V-13 and V-19", "https://www.boe.es/buscar/act.php?id=BOE-A-1999-1826"),
    ("DGT, Fichas de seguimiento de la enseñanza de la conducción, Permiso AM (2023): the AM theory syllabus", "https://www.dgt.es/export/sites/web-DGT/.galleries/downloads/nuestros_servicios/para-colaboradores-y-empresas/autoescuelas/CUADERNILLO-FORMACION-DGT-AM.pdf"),
]

GLOSSARY = B9.GLOSSARY + [
    ("permiso AM", "AM licence (mopeds and light quadricycles)"),
    ("licencia de conducción de ciclomotores", "old moped licence (now counts as AM)"),
    ("centro de reconocimiento de conductores", "drivers’ medical centre"),
    ("licencia de circulación", "a moped’s registration certificate"),
    ("certificado de características", "certificate of (technical) characteristics"),
    ("fichero FIVA", "insured-vehicles database"),
    ("ciclomotor trucado", "tuned (illegally modified) moped"),
    ("inmovilización", "immobilisation (the vehicle may not move)"),
    ("guantes de protección · calzado cerrado", "protective gloves · closed shoes"),
    ("intercomunicador del casco", "helmet intercom"),
]
