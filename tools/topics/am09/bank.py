# -*- coding: utf-8 -*-
"""Question bank for Category AM, Topic 9 (documentation). In every question the FIRST option is the correct one (the
page shuffles options when it shows them). Ids must be unique and must not start with "ai".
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
    "docs": dict(sec=1, en="Carrying your documents", es="Llevar la documentación",
        recap=[("Licence and the moped’s papers, valid and in force, shown when agents ask.", "Permiso y documentos del ciclomotor, válidos y vigentes, a disposición de los agentes."),
               ("Original, certified photocopy or the miDGT app (the app only in Spain).", "Original, fotocopia compulsada o la app miDGT (la app, solo en España)."),
               ("One single licence with all your classes.", "Un único permiso con todas tus clases."),
               ("Without the required fitness, no riding, even with a valid licence.", "Sin las aptitudes exigidas no se conduce, aunque el permiso esté vigente.")],
        trap=("Thinking the app is valid abroad.", "Creer que la app vale en el extranjero.")),
    "licence": dict(sec=1, en="The AM licence", es="El permiso AM",
        recap=[("AM from 15: two- and three-wheel mopeds and light quadricycles.", "AM desde los 15: ciclomotores de dos y tres ruedas y cuatriciclos ligeros."),
               ("Code 79.02: only three-wheel mopeds and light quadricycles.", "Código 79.02: solo ciclomotores de tres ruedas y cuatriciclos ligeros."),
               ("Tests: medical check, theory test (20 questions, ≤ 2 mistakes) and closed circuit.", "Pruebas: reconocimiento, teórica (20 preguntas, ≤ 2 fallos) y circuito cerrado."),
               ("A1, A2, A and B also cover mopeds; the old moped licence counts as AM.", "A1, A2, A y B también permiten ciclomotores; la antigua licencia equivale al AM.")],
        trap=("Thinking the AM covers 125 cc motorcycles.", "Creer que el AM permite motos de 125 c.c.")),
    "valid": dict(sec=1, en="Validity, changes and loss", es="Vigencia, cambios y pérdida",
        recap=[("10 years; 5 years from age 65.", "10 años; 5 años desde los 65."),
               ("Renewal can be asked up to 3 months before expiry.", "La prórroga se puede pedir hasta 3 meses antes de caducar."),
               ("Change of details or a lost licence: Traffic Office, duplicate, within 15 days for changes.", "Cambio de datos o pérdida: Jefatura, duplicado; los cambios, en 15 días."),
               ("Expired licence: no riding; it is withdrawn on the spot.", "Permiso caducado: no se conduce; se interviene en el acto.")],
        trap=("Believing there is a grace period after expiry.", "Creer que hay un plazo de gracia tras caducar.")),
    "novice": dict(sec=1, en="New riders and the “L”", es="Noveles y la «L»",
        recap=[("V-13: first year of your first licence, AM included.", "V-13: primer año del primer permiso, AM incluido."),
               ("Green with a white “L”, retroreflective; on a moped, visible at the rear.", "Verde con «L» blanca, reflectante; en ciclomotor, visible detrás."),
               ("Not needed if you held another licence for at least a year.", "No hace falta si has tenido otro permiso al menos un año."),
               ("Suspension during that year stops the count.", "Una suspensión durante ese año detiene el cómputo.")],
        trap=("Thinking the “L” is only for cars.", "Creer que la «L» es solo para turismos.")),
    "moped": dict(sec=2, en="The moped’s papers", es="Los documentos del ciclomotor",
        recap=[("Registration certificate: for mopeds, the licencia de circulación.", "Licencia de circulación (o permiso de circulación) del ciclomotor."),
               ("Certificate of characteristics: the moped matches an approved type.", "Certificado de características: el ciclomotor corresponde a un tipo homologado."),
               ("Registered at the Traffic Office of the owner’s address.", "Se matricula en la Jefatura del domicilio del titular."),
               ("Sale: seller 10 days, buyer 30 days.", "Venta: vendedor 10 días, comprador 30 días.")],
        trap=("Mixing up the seller’s 10 days and the buyer’s 30.", "Confundir los 10 días del vendedor con los 30 del comprador.")),
    "plate": dict(sec=2, en="The number plate", es="La placa de matrícula",
        recap=[("Yellow, retroreflective, black characters.", "Amarilla, reflectante, caracteres negros."),
               ("C + four digits + three letters.", "C + cuatro cifras + tres letras."),
               ("One plate, at the rear; a light quadricycle may add one in front.", "Una placa, detrás; el cuatriciclo ligero puede llevar otra delante."),
               ("The rider keeps it readable.", "El conductor la mantiene legible.")],
        trap=("Thinking a moped carries a white plate like a car.", "Creer que el ciclomotor lleva placa blanca como un turismo.")),
    "itv": dict(sec=2, en="The ITV", es="La ITV",
        recap=[("Two-wheel moped: first at 3 years, then every 2.", "Ciclomotor de dos ruedas: primera a los 3 años, después cada 2."),
               ("Three-wheel moped and light quadricycle: first at 4, then every 2.", "De tres ruedas y cuatriciclo ligero: primera a los 4, después cada 2."),
               ("V-19: visible without a windscreen; top right of the windscreen, inside.", "V-19: visible si no hay parabrisas; arriba a la derecha del parabrisas, por dentro."),
               ("Unfavourable: ride only to the workshop; negative: tow truck.", "Desfavorable: solo al taller; negativa: en grúa.")],
        trap=("Thinking mopeds never go to the ITV.", "Creer que los ciclomotores no pasan la ITV.")),
    "insure": dict(sec=2, en="Compulsory insurance", es="Seguro obligatorio",
        recap=[("The owner insures the moped, even when parked and unused.", "El propietario asegura el ciclomotor, aunque esté aparcado y sin usar."),
               ("It pays other people’s injuries, the passenger’s included.", "Paga las lesiones de los demás, también las del pasajero."),
               ("Never the guilty rider’s own injuries or moped.", "Nunca las lesiones del conductor culpable ni su ciclomotor."),
               ("Uninsured: immobilised and fined. Agents check the FIVA.", "Sin seguro: inmovilización y multa. Los agentes consultan el FIVA.")],
        trap=("Thinking a passenger who is a relative is not covered.", "Creer que un pasajero familiar no está cubierto.")),
    "points": dict(sec=3, en="The points balance", es="El saldo de puntos",
        recap=[("New licence: 8 points; 12 after 2 years without a sanction that takes points.", "Permiso nuevo: 8 puntos; 12 tras 2 años sin sanción que reste puntos."),
               ("Bonus up to 15 with a clean record.", "Bonificación hasta 15 sin sanciones."),
               ("One balance for all your licences; at most 8 points a day.", "Un solo saldo para todos tus permisos; como máximo 8 puntos al día."),
               ("Partial course: up to 4 points, once every 2 years.", "Curso parcial: hasta 4 puntos, una vez cada 2 años.")],
        trap=("Thinking each licence has its own points.", "Creer que cada permiso tiene sus propios puntos.")),
    "offence": dict(sec=3, en="Offences on a moped", es="Infracciones en ciclomotor",
        recap=[("No helmet: 4 points and the moped can be immobilised.", "Sin casco: 4 puntos y el ciclomotor puede inmovilizarse."),
               ("Phone in hand: 6 points; inside the helmet or headphones: 3.", "Móvil en la mano: 6 puntos; dentro del casco o auriculares: 3."),
               ("Certified helmet intercoms are allowed.", "Los intercomunicadores certificados integrados en el casco están permitidos."),
               ("Gloves out of town and closed shoes: 200 € since 1-10-2026.", "Guantes en interurbanas y calzado cerrado: 200 € desde el 1-10-2026.")],
        trap=("Thinking a phone tucked in the helmet counts as hands-free.", "Creer que el móvil metido en el casco cuenta como manos libres.")),
    "liable": dict(sec=4, en="Who is liable", es="Quién responde",
        recap=[("Passenger without a helmet or under age: the rider.", "Pasajero sin casco o sin la edad mínima: el conductor."),
               ("Rider under 18: parents or guardians jointly liable for the fine.", "Conductor menor de 18: padres o tutores responden solidariamente de la multa."),
               ("Papers, ITV and condition of the moped: the owner.", "Documentación, ITV y estado del ciclomotor: el titular."),
               ("Owner without a licence: must name a habitual driver.", "Titular sin permiso: debe designar un conductor habitual.")],
        trap=("Thinking minors cannot be fined.", "Creer que a los menores no se les multa.")),
    "nolic": dict(sec=4, en="Riding without a licence", es="Conducir sin permiso",
        recap=[("Never had a licence: a crime (Penal Code, art. 384).", "Sin haber tenido nunca permiso: delito (Código Penal, art. 384)."),
               ("Same crime after losing all points or during a court ban.", "El mismo delito tras perder todos los puntos o con privación judicial."),
               ("Penalty: prison 3–6 months, or fine 12–24 months, or community work 31–90 days.", "Pena: prisión de 3 a 6 meses, o multa de 12 a 24 meses, o trabajos de 31 a 90 días."),
               ("A licence of another class: administrative offence, 4 points.", "Permiso de otra clase: infracción administrativa, 4 puntos.")],
        trap=("Thinking riding a moped without a licence is only a fine.", "Creer que conducir un ciclomotor sin permiso es solo una multa.")),
}

# ---------------------------------------------------------------- docs
Q("dc1", "docs", "Which documents must you carry when riding a moped?", "¿Qué documentos debes llevar al conducir un ciclomotor?",
  [("Your licence, the registration certificate and the certificate of characteristics (or ITV card).", "Tu permiso, la licencia de circulación y el certificado de características (o tarjeta ITV)."),
   ("Only your identity card.", "Solo el documento de identidad."), ("Only the insurance receipt.", "Solo el recibo del seguro.")],
  "The rider’s licence and the moped’s papers, valid and in force.", "El permiso del conductor y los documentos del ciclomotor, válidos y vigentes.")
Q("dc2", "docs", "May you show your licence in the DGT’s miDGT app?", "¿Puedes mostrar tu permiso en la app miDGT de la DGT?",
  [("Yes, in Spain; abroad, take the physical document.", "Sí, en España; en el extranjero, lleva el documento físico."), ("No, only the original card.", "No, solo la tarjeta original."),
   ("Yes, in any country.", "Sí, en cualquier país.")],
  "The app is as valid as paper for traffic purposes, but only in Spain.", "La app vale como el papel a efectos de tráfico, pero solo en España.")
Q("dc3", "docs", "How many driving licences issued by EU countries may one person hold?", "¿Cuántos permisos de conducción expedidos por países de la UE puede tener una persona?",
  [("One, with all their classes on it.", "Uno, con todas sus clases."), ("One per class.", "Uno por cada clase."), ("Two at most.", "Dos como máximo.")],
  "All your classes (AM, A1, B…) go on one single licence.", "Todas tus clases (AM, A1, B…) constan en un único permiso.")
Q("dc4", "docs", "An illness takes away the fitness you need to ride, but your licence is still in force. May you ride?", "Una enfermedad te quita las aptitudes necesarias para conducir, pero tu permiso sigue vigente. ¿Puedes conducir?",
  [("No, not until you recover the fitness.", "No, hasta que recuperes las aptitudes."), ("Yes, while the licence is in force.", "Sí, mientras el permiso esté vigente."), ("Only in town.", "Solo en poblado.")],
  "Without the required fitness you may not ride, whatever the licence says.", "Sin las aptitudes exigidas no se puede conducir, diga lo que diga el permiso.")
Q("dc5", "docs", "Which of these documents belongs to the rider, not to the moped?", "¿Cuál de estos documentos es del conductor y no del ciclomotor?",
  [("Number 1.", "El número 1."), ("Number 2.", "El número 2."), ("Number 4.", "El número 4.")],
  "The licence is yours; the registration certificate, certificate of characteristics and insurance belong to the moped.", "El permiso es tuyo; la licencia de circulación, el certificado y el seguro son del ciclomotor.", fig=D.q_docs)
Q("dc6", "docs", "Which of these can agents check in the insured-vehicles database (FIVA)?", "¿Cuál de estos pueden consultar los agentes en el fichero de vehículos asegurados (FIVA)?",
  [("Number 4.", "El número 4."), ("Number 1.", "El número 1."), ("Number 3.", "El número 3.")],
  "Agents check the insurance in the FIVA; if they cannot, you show the receipt.", "Los agentes comprueban el seguro en el FIVA; si no pueden, muestras el recibo.", fig=D.q_docs)

# ---------------------------------------------------------------- licence
Q("lc1", "licence", "From what age can you get the AM licence?", "¿Desde qué edad se puede obtener el permiso AM?",
  [("15.", "15 años."), ("14.", "14 años."), ("16.", "16 años.")],
  "AM: 15 years.", "AM: 15 años cumplidos.")
Q("lc2", "licence", "Which vehicles does the AM licence let you drive?", "¿Qué vehículos permite conducir el permiso AM?",
  [("Two- and three-wheel mopeds and light quadricycles.", "Ciclomotores de dos y tres ruedas y cuatriciclos ligeros."), ("Motorcycles up to 125 cc.", "Motocicletas de hasta 125 c.c."),
   ("Only two-wheel mopeds.", "Solo ciclomotores de dos ruedas.")],
  "Also vehicles for people with reduced mobility.", "También vehículos para personas de movilidad reducida.")
Q("lc3", "licence", "Your licence shows AM with code 79.02. Which vehicle may you drive?", "Tu permiso muestra AM con el código 79.02. ¿Qué vehículo puedes conducir?",
  [("A light quadricycle.", "Un cuatriciclo ligero."), ("A two-wheel moped.", "Un ciclomotor de dos ruedas."), ("A 125 cc motorcycle.", "Una motocicleta de 125 c.c.")],
  "79.02 limits the AM to three-wheel mopeds and light quadricycles.", "El 79.02 limita el AM a ciclomotores de tres ruedas y cuatriciclos ligeros.", fig=D.q_card_7902)
Q("lc4", "licence", "Which tests do you take for the AM?", "¿Qué pruebas se hacen para el AM?",
  [("A medical check, a theory test and a closed-circuit test.", "Un reconocimiento, una prueba teórica y una prueba en circuito cerrado."), ("Only the theory test.", "Solo la prueba teórica."),
   ("Theory, closed circuit and a test in open traffic.", "Teórica, circuito cerrado y una prueba en vías abiertas.")],
  "The AM has no test in open traffic.", "El AM no tiene prueba en vías abiertas.")
Q("lc5", "licence", "Does the A1 licence let you ride a moped?", "¿El permiso A1 permite conducir un ciclomotor?",
  [("Yes, the A1 includes the AM.", "Sí, el A1 incluye el AM."), ("No, you need the AM as well.", "No, hace falta también el AM."), ("Only after two years.", "Solo tras dos años.")],
  "Getting the A1 grants the AM.", "La obtención del A1 implica la del AM.")
Q("lc6", "licence", "With a B licence, may you drive a light quadricycle?", "Con el permiso B, ¿puedes conducir un cuatriciclo ligero?",
  [("Yes.", "Sí."), ("No, you need the AM.", "No, necesitas el AM."), ("Only with code 79.02.", "Solo con el código 79.02.")],
  "The B covers mopeds and quadricycles.", "El B autoriza ciclomotores y cuatriciclos.")
Q("lc7", "licence", "Does the AM let you ride a 125 cc motorcycle?", "¿El AM permite conducir una motocicleta de 125 c.c.?",
  [("No, motorcycles need at least the A1.", "No, las motocicletas exigen al menos el A1."), ("Yes, up to 125 cc.", "Sí, hasta 125 c.c."), ("Yes, but only in Spain.", "Sí, pero solo en España.")],
  "The AM covers mopeds and light quadricycles only.", "El AM solo cubre ciclomotores y cuatriciclos ligeros.")
Q("lc8", "licence", "Is the AM licence valid in other EU countries?", "¿El permiso AM vale en otros países de la UE?",
  [("Yes, it is an EU category.", "Sí, es una categoría europea."), ("No, only in Spain.", "No, solo en España."), ("Only in neighbouring countries.", "Solo en los países vecinos.")],
  "Unlike the old moped licence, the AM is recognised across the EU.", "A diferencia de la antigua licencia de ciclomotores, el AM se reconoce en toda la UE.")
Q("lc9", "licence", "What is the old moped licence (licencia de conducción de ciclomotores) worth today?", "¿Qué vale hoy la antigua licencia de conducción de ciclomotores?",
  [("The same as an AM.", "Lo mismo que un AM."), ("Nothing: it has lapsed.", "Nada: ha caducado."), ("The same as an A1.", "Lo mismo que un A1.")],
  "The regulation makes it equivalent to the AM.", "El reglamento la hace equivalente al AM.")
Q("lc10", "licence", "How many questions does the AM theory test have, and how many mistakes are allowed?", "¿Cuántas preguntas tiene la prueba teórica del AM y cuántos fallos se permiten?",
  [("20 questions, at most 2 mistakes.", "20 preguntas, como máximo 2 fallos."), ("30 questions, at most 3 mistakes.", "30 preguntas, como máximo 3 fallos."),
   ("40 questions, at most 4 mistakes.", "40 preguntas, como máximo 4 fallos.")],
  "The AM has its own, shorter theory test.", "El AM tiene su propia prueba teórica, más corta.")
Q("lc11", "licence", "Is there a test in open traffic to get the AM?", "¿Hay una prueba en vías abiertas para obtener el AM?",
  [("No, only the closed-circuit test.", "No, solo la prueba en circuito cerrado."), ("Yes, always.", "Sí, siempre."), ("Only for light quadricycles.", "Solo para cuatriciclos ligeros.")],
  "AM: slalom at low speed and a narrow strip, in a closed circuit.", "AM: zigzag a velocidad reducida y franja estrecha, en circuito cerrado.")

# ---------------------------------------------------------------- valid
Q("vl1", "valid", "How long is the AM licence valid while you are under 65?", "¿Cuánto tiempo es válido el permiso AM mientras tienes menos de 65 años?",
  [("10 years.", "10 años."), ("5 years.", "5 años."), ("For life.", "De por vida.")],
  "AM, A1, A2, A, B: 10 years; 5 from age 65.", "AM, A1, A2, A, B: 10 años; 5 desde los 65.")
Q("vl2", "valid", "It is December 2026. May you ride a moped with this licence?", "Es diciembre de 2026. ¿Puedes conducir un ciclomotor con este permiso?",
  [("No: it has expired, and if you use it, it is withdrawn on the spot.", "No: ha caducado y, si lo usas, se interviene en el acto."), ("Yes, there is a six-month grace period.", "Sí, hay seis meses de margen."),
   ("Yes, but only in town.", "Sí, pero solo en poblado.")],
  "An expired licence does not let you drive.", "Un permiso caducado no autoriza a conducir.", fig=D.q_card_expired)
Q("vl3", "valid", "From what age is the licence renewed every 5 years?", "¿Desde qué edad se renueva el permiso cada 5 años?",
  [("65.", "65 años."), ("70.", "70 años."), ("60.", "60 años.")],
  "Under 65: every 10 years; from 65: every 5.", "Hasta los 65: cada 10 años; desde los 65: cada 5.")
Q("vl4", "valid", "How long before it expires can you ask to renew your licence?", "¿Con cuánta antelación puedes pedir la prórroga del permiso?",
  [("Up to 3 months before.", "Hasta 3 meses antes."), ("Only after it has expired.", "Solo cuando ya ha caducado."), ("Up to 1 year before.", "Hasta 1 año antes.")],
  "The new period counts from the expiry date.", "El nuevo periodo se cuenta desde la fecha de caducidad.")
Q("vl5", "valid", "A detail on your licence changes. Within how long must you tell the Traffic Office?", "Cambia un dato de tu permiso. ¿En qué plazo debes comunicarlo a la Jefatura?",
  [("15 days.", "15 días."), ("30 days.", "30 días."), ("3 months.", "3 meses.")],
  "15 days, to get a duplicate.", "15 días, para obtener un duplicado.")
Q("vl6", "valid", "You lose your licence card. What should you do?", "Pierdes la tarjeta del permiso. ¿Qué debes hacer?",
  [("Ask the Traffic Office for a duplicate.", "Pedir un duplicado a la Jefatura."), ("Nothing until it expires.", "Nada hasta que caduque."), ("Take the AM tests again.", "Volver a hacer las pruebas del AM.")],
  "Theft, loss or damage: duplicate.", "Sustracción, extravío o deterioro: duplicado.")
Q("vl7", "valid", "What happens to your licence if you lose all your points?", "¿Qué le pasa a tu permiso si pierdes todos los puntos?",
  [("It loses its validity.", "Pierde su vigencia."), ("Nothing: you may still ride mopeds.", "Nada: puedes seguir conduciendo ciclomotores."), ("It becomes an AM with code 79.02.", "Se convierte en un AM con el código 79.02.")],
  "The Traffic Office declares the loss of validity.", "La Jefatura declara la pérdida de vigencia.")

# ---------------------------------------------------------------- novice
Q("nv1", "novice", "It is December 2026 and this is your first licence. What must your moped carry?", "Es diciembre de 2026 y este es tu primer permiso. ¿Qué debe llevar tu ciclomotor?",
  [("The V-13 “L” plate, visible at the rear.", "La señal V-13 «L», visible detrás."), ("Nothing: the “L” is only for cars.", "Nada: la «L» es solo para turismos."),
   ("An “L” on the front.", "Una «L» delante.")],
  "First licence, first year: the V-13, AM included.", "Primer permiso, primer año: la V-13, también con el AM.", fig=D.q_card_new)
Q("nv2", "novice", "For how long must a new rider display the V-13?", "¿Durante cuánto tiempo debe llevar la V-13 un conductor novel?",
  [("1 year.", "1 año."), ("2 years.", "2 años."), ("6 months.", "6 meses.")],
  "The first year of the first licence.", "El primer año del primer permiso.")
Q("nv3", "novice", "What does the V-13 look like?", "¿Cómo es la señal V-13?",
  [("Green with a white “L”.", "Verde con una «L» blanca."), ("White with a green “L”.", "Blanca con una «L» verde."), ("Blue with a white “L”.", "Azul con una «L» blanca.")],
  "Retroreflective green background, white L.", "Fondo verde reflectante, L blanca.")
Q("nv4", "novice", "You have had the AM for two years and now get the B. Must your car carry the “L”?", "Tienes el AM desde hace dos años y ahora obtienes el B. ¿Debe llevar tu coche la «L»?",
  [("No: you have held another licence for at least a year.", "No: has tenido otro permiso durante al menos un año."), ("Yes, for a year.", "Sí, durante un año."),
   ("Only on motorways.", "Solo en autopista.")],
  "Only a first licence counts as novice.", "Solo el primer permiso cuenta como novel.")
Q("nv5", "novice", "Where does the V-13 go on a moped?", "¿Dónde se coloca la V-13 en un ciclomotor?",
  [("Somewhere visible at the rear.", "En un sitio visible de la parte posterior."), ("On the front mudguard.", "En el guardabarros delantero."), ("On the helmet.", "En el casco.")],
  "Two- and three-wheelers: visible at the rear.", "Vehículos de dos y tres ruedas: visible detrás.")
Q("nv6", "novice", "During your novice year your licence is suspended for 2 months. What happens to the year?", "Durante tu año de novel te suspenden el permiso 2 meses. ¿Qué pasa con el año?",
  [("The count stops and the year is completed later.", "El cómputo se detiene y el año se completa después."), ("It ends on the original date anyway.", "Termina en la fecha prevista de todos modos."),
   ("A new full year starts.", "Empieza un año completo nuevo.")],
  "The suspension time does not count towards the year.", "El tiempo de suspensión no cuenta para el año.")

# ---------------------------------------------------------------- moped
Q("md1", "moped", "In the Reglamento General de Vehículos, a moped’s registration certificate is called…", "En el Reglamento General de Vehículos, el documento de circulación del ciclomotor se llama…",
  [("licencia de circulación.", "licencia de circulación."), ("tarjeta de transporte.", "tarjeta de transporte."), ("certificado de aptitud.", "certificado de aptitud.")],
  "Cars have a permiso de circulación; mopeds, a licencia de circulación.", "Los turismos tienen permiso de circulación; los ciclomotores, licencia de circulación.")
Q("md2", "moped", "Which document proves that your moped matches an approved type?", "¿Qué documento acredita que tu ciclomotor corresponde a un tipo homologado?",
  [("The certificate of characteristics.", "El certificado de características."), ("The insurance receipt.", "El recibo del seguro."), ("The driving licence.", "El permiso de conducción.")],
  "Issued by the manufacturer or the regional industry office.", "Lo expide el fabricante o el órgano de Industria de la comunidad autónoma.")
Q("md3", "moped", "Where is a moped registered?", "¿Dónde se matricula un ciclomotor?",
  [("At the Traffic Office of the owner’s address.", "En la Jefatura de Tráfico del domicilio del titular."), ("At the ITV station.", "En la estación de ITV."), ("At the insurance company.", "En la compañía de seguros.")],
  "The Traffic Office registers it and issues the licencia de circulación.", "La Jefatura lo matricula y expide la licencia de circulación.")
Q("md4", "moped", "You buy this second-hand moped. How long do you have to apply for the papers in your name?", "Compras este ciclomotor de segunda mano. ¿Qué plazo tienes para pedir la documentación a tu nombre?",
  [("30 days.", "30 días."), ("10 days.", "10 días."), ("3 months.", "3 meses.")],
  "Buyer: 30 days. Otherwise the moped may be immobilised.", "Comprador: 30 días. Si no, el ciclomotor puede ser inmovilizado.", fig=D.q_for_sale)
Q("md5", "moped", "You sell your moped. Within how many days must you notify the Traffic Office?", "Vendes tu ciclomotor. ¿En cuántos días debes notificarlo a la Jefatura?",
  [("10 days.", "10 días."), ("30 days.", "30 días."), ("You need not: the buyer does it.", "No hace falta: lo hace el comprador.")],
  "Seller: 10 days; buyer: 30 days.", "Vendedor: 10 días; comprador: 30 días.")

# ---------------------------------------------------------------- plate
Q("pl1", "plate", "Which vehicle carries a number plate like this one?", "¿Qué vehículo lleva una placa de matrícula como esta?",
  [("A moped.", "Un ciclomotor."), ("A motorcycle.", "Una motocicleta."), ("A trailer over 750 kg.", "Un remolque de más de 750 kg.")],
  "Yellow with black characters and the letter C: a moped (or a light quadricycle).", "Amarilla con caracteres negros y la letra C: un ciclomotor (o un cuatriciclo ligero).", fig=D.q_plate_yellow)
Q("pl2", "plate", "How many number plates does a two-wheel moped carry?", "¿Cuántas placas de matrícula lleva un ciclomotor de dos ruedas?",
  [("One, at the rear.", "Una, detrás."), ("Two, front and rear.", "Dos, delante y detrás."), ("One, at the front.", "Una, delante.")],
  "Mopeds and motorcycles: one plate, at the rear.", "Ciclomotores y motocicletas: una placa, detrás.")
Q("pl3", "plate", "Who is responsible that this plate can be read?", "¿Quién es responsable de que esta placa se pueda leer?",
  [("The rider.", "El conductor."), ("Only the owner, at the ITV.", "Solo el titular, en la ITV."), ("Nobody, if it is only a bag.", "Nadie, si solo es una bolsa.")],
  "Nothing may hinder reading the plate; the rider sees to it.", "Nada puede dificultar la lectura de la placa; se encarga el conductor.", fig=D.q_plate_hidden)
Q("pl4", "plate", "What colour is a moped’s number plate?", "¿De qué color es la placa de matrícula de un ciclomotor?",
  [("Yellow with black characters.", "Amarilla con caracteres negros."), ("White with black characters.", "Blanca con caracteres negros."), ("Red with white characters.", "Roja con caracteres blancos.")],
  "Retroreflective yellow, matt black characters.", "Amarilla reflectante, caracteres en negro mate.")
Q("pl5", "plate", "May a light quadricycle carry a plate at the front?", "¿Puede llevar un cuatriciclo ligero placa delantera?",
  [("Yes, as an option, the same as the rear one.", "Sí, de forma opcional, igual que la trasera."), ("No, never.", "No, nunca."), ("Yes, and it must be red.", "Sí, y debe ser roja.")],
  "Quadricycles may add an optional front plate.", "Los cuatriciclos pueden llevar opcionalmente placa delantera.")
Q("pl6", "plate", "A moped’s number starts with the letter…", "La matrícula de un ciclomotor empieza por la letra…",
  [("C.", "C."), ("M.", "M."), ("R.", "R.")],
  "C, four digits and three letters.", "C, cuatro cifras y tres letras.")

# ---------------------------------------------------------------- itv
Q("it1", "itv", "It is December 2026. Should this moped already have passed an ITV?", "Es diciembre de 2026. ¿Debería este ciclomotor haber pasado ya una ITV?",
  [("Yes: a two-wheel moped goes for the first time at 3 years.", "Sí: el ciclomotor de dos ruedas va por primera vez a los 3 años."), ("No: mopeds never go to the ITV.", "No: los ciclomotores nunca pasan la ITV."),
   ("No: the first ITV is at 4 years.", "No: la primera ITV es a los 4 años.")],
  "Registered in March 2023: first ITV due in March 2026.", "Matriculado en marzo de 2023: primera ITV en marzo de 2026.", fig=D.q_itv_2w)
Q("it2", "itv", "It is December 2026. Should this light quadricycle already have passed an ITV?", "Es diciembre de 2026. ¿Debería este cuatriciclo ligero haber pasado ya una ITV?",
  [("No: its first ITV is at 4 years.", "No: su primera ITV es a los 4 años."), ("Yes: at 3 years, like any moped.", "Sí: a los 3 años, como cualquier ciclomotor."),
   ("No: light quadricycles never go.", "No: los cuatriciclos ligeros nunca van.")],
  "Registered in May 2023: first ITV in May 2027.", "Matriculado en mayo de 2023: primera ITV en mayo de 2027.", fig=D.q_itv_quad)
Q("it3", "itv", "After its first ITV, how often does a moped go?", "Después de su primera ITV, ¿cada cuánto va un ciclomotor?",
  [("Every 2 years.", "Cada 2 años."), ("Every year.", "Cada año."), ("Every 5 years.", "Cada 5 años.")],
  "Mopeds and light quadricycles: every 2 years.", "Ciclomotores y cuatriciclos ligeros: cada 2 años.")
Q("it4", "itv", "When does a three-wheel moped pass its first ITV?", "¿Cuándo pasa su primera ITV un ciclomotor de tres ruedas?",
  [("At 4 years.", "A los 4 años."), ("At 3 years.", "A los 3 años."), ("At 2 years.", "A los 2 años.")],
  "Only the two-wheel moped goes at 3.", "Solo el de dos ruedas va a los 3.")
Q("it5", "itv", "Where must the V-19 ITV sticker go on this light quadricycle?", "¿Dónde debe ir el distintivo V-19 de la ITV en este cuatriciclo ligero?",
  [("Position 1.", "Posición 1."), ("Position 2.", "Posición 2."), ("Position 3.", "Posición 3.")],
  "With a windscreen: top right corner, on the inside.", "Con parabrisas: ángulo superior derecho, por la cara interior.", fig=D.q_v19_windscreen)
Q("it6", "itv", "Where does the V-19 go on a moped without a windscreen?", "¿Dónde va el V-19 en un ciclomotor sin parabrisas?",
  [("Somewhere clearly visible.", "En un sitio bien visible."), ("Under the seat.", "Debajo del asiento."), ("With the documents.", "Con la documentación.")],
  "No windscreen: a clearly visible place.", "Sin parabrisas: en un sitio bien visible.")
Q("it7", "itv", "How early may you pass the ITV without losing time?", "¿Con cuánta antelación puedes pasar la ITV sin perder tiempo?",
  [("Up to 30 days.", "Hasta 30 días."), ("Up to 6 months.", "Hasta 6 meses."), ("Not at all.", "Con ninguna.")],
  "The next date still counts from the one you were due.", "La fecha siguiente se cuenta desde la que tocaba.")
Q("it8", "itv", "The ITV result is “negative”. How does the moped leave the station?", "El resultado de la ITV es «negativo». ¿Cómo sale el ciclomotor de la estación?",
  [("Not ridden: by other means, such as a tow truck.", "Sin circular: por otros medios, como una grúa."), ("Ridden straight to the workshop.", "Circulando directamente al taller."),
   ("Ridden home.", "Circulando a casa.")],
  "Negative: a danger on the road; it may not be ridden.", "Negativa: peligro en la vía; no puede circular.")
Q("it9", "itv", "The ITV result is “unfavourable”. What may you do?", "El resultado de la ITV es «desfavorable». ¿Qué puedes hacer?",
  [("Ride it only to the workshop and back to the ITV.", "Llevarlo solo al taller y de vuelta a la ITV."), ("Ride normally for 2 months.", "Circular con normalidad 2 meses."),
   ("Nothing: it may not move at all.", "Nada: no puede moverse.")],
  "Unfavourable: workshop and back, within 2 months.", "Desfavorable: taller y vuelta, en un máximo de 2 meses.")
Q("it10", "itv", "Agents find that your moped’s ITV is out of date. What happens?", "Los agentes comprueban que tu ciclomotor tiene la ITV caducada. ¿Qué ocurre?",
  [("They report it and give you a slip with 10 days to pass it.", "Lo denuncian y te dan un volante con 10 días para pasarla."), ("Nothing, if it is insured.", "Nada, si está asegurado."),
   ("They withdraw your licence.", "Te retiran el permiso.")],
  "They keep the registration certificate and give a temporary slip.", "Retienen la licencia de circulación y entregan un volante provisional.")
Q("it11", "itv", "Agents find that your moped is noisier than allowed. What may they do?", "Los agentes comprueban que tu ciclomotor hace más ruido del permitido. ¿Qué pueden hacer?",
  [("Immobilise it until a workshop certifies the fault is gone.", "Inmovilizarlo hasta que un taller certifique que el defecto ha desaparecido."),
   ("Nothing: noise is not checked on mopeds.", "Nada: el ruido no se controla en los ciclomotores."), ("Only give you a warning.", "Solo advertirte.")],
  "Noise or emissions over the limits: immobilisation.", "Ruido o emisiones por encima de los límites: inmovilización.", fig=D.q_noisy)
Q("it12", "itv", "You fit an exhaust that lets your moped reach 60 km/h. What happens?", "Pones un escape con el que tu ciclomotor llega a 60 km/h. ¿Qué ocurre?",
  [("It no longer matches its certificate and will not pass the ITV.", "Deja de coincidir con su certificado y no pasará la ITV."), ("Nothing, as long as you ride at 45 km/h.", "Nada, mientras circules a 45 km/h."),
   ("Nothing, if the exhaust is new.", "Nada, si el escape es nuevo.")],
  "A moped is built for 45 km/h at most; a “tuned” one is an illegal modification.", "El ciclomotor está construido para 45 km/h como máximo; uno «trucado» es una reforma ilegal.")

# ---------------------------------------------------------------- insure
Q("in1", "insure", "Who must take out the moped’s compulsory insurance?", "¿Quién debe contratar el seguro obligatorio del ciclomotor?",
  [("The owner.", "El propietario."), ("Only the usual rider.", "Solo el conductor habitual."), ("The seller.", "El vendedor.")],
  "The owner, even if someone else signs as policyholder.", "El propietario, aunque firme otro como tomador.")
Q("in2", "insure", "You fall on your own, through your fault. Whose injuries does your compulsory insurance pay?", "Te caes solo, por tu culpa. ¿Las lesiones de quién paga tu seguro obligatorio?",
  [("Only those of the passenger (2).", "Solo las del pasajero (2)."), ("Only yours (1).", "Solo las tuyas (1)."), ("Both.", "Las de los dos.")],
  "The guilty rider’s own injuries are never covered; the passenger’s are.", "Las lesiones del conductor culpable nunca están cubiertas; las del pasajero, sí.", fig=D.q_insured_people)
Q("in3", "insure", "Your passenger is your brother. Are his injuries covered by your compulsory insurance?", "Tu pasajero es tu hermano. ¿Cubre tu seguro obligatorio sus lesiones?",
  [("Yes: the exclusion for relatives is only for their property.", "Sí: la exclusión de los parientes es solo para sus bienes."), ("No, relatives are never covered.", "No, los parientes nunca están cubiertos."),
   ("Only if he is under 18.", "Solo si es menor de 18 años.")],
  "Injuries of relatives are covered; their property is not.", "Las lesiones de los parientes están cubiertas; sus bienes, no.")
Q("in4", "insure", "Does your compulsory insurance pay for the damage to your own moped?", "¿Paga tu seguro obligatorio los daños de tu propio ciclomotor?",
  [("No, only voluntary cover does.", "No, solo una cobertura voluntaria."), ("Yes, always.", "Sí, siempre."), ("Yes, up to 3,000 €.", "Sí, hasta 3.000 €.")],
  "Compulsory insurance covers others, not your own vehicle.", "El seguro obligatorio cubre a los demás, no a tu vehículo.")
Q("in5", "insure", "You have not used this moped for months, but it is parked in the street. Must it be insured?", "No usas este ciclomotor desde hace meses, pero está aparcado en la calle. ¿Debe estar asegurado?",
  [("Yes.", "Sí."), ("No, only when it is ridden.", "No, solo cuando circula."), ("Only if it is over 3 years old.", "Solo si tiene más de 3 años.")],
  "The owner must keep it insured, even when it is not ridden.", "El propietario debe mantenerlo asegurado aunque no circule.", fig=D.q_parked)
Q("in6", "insure", "You ride a moped without insurance. What may the agents do?", "Circulas con un ciclomotor sin seguro. ¿Qué pueden hacer los agentes?",
  [("Immobilise it, and you will be fined.", "Inmovilizarlo, y te multarán."), ("Nothing, if the moped is new.", "Nada, si el ciclomotor es nuevo."), ("Only give you a warning.", "Solo advertirte.")],
  "Uninsured: banned from the road, impounded or sealed, and a fine.", "Sin seguro: no puede circular, se inmoviliza o precinta, y hay multa.")
Q("in7", "insure", "How do agents usually check whether a moped is insured?", "¿Cómo comprueban normalmente los agentes si un ciclomotor está asegurado?",
  [("In the insured-vehicles database (FIVA).", "En el fichero de vehículos asegurados (FIVA)."), ("By phoning the owner.", "Llamando al titular."), ("By looking at the V-19.", "Mirando el V-19.")],
  "If the FIVA cannot be checked, you show the receipt.", "Si no se puede consultar el FIVA, muestras el recibo.")
Q("in8", "insure", "A drunk rider causes a crash. Does the insurer pay the victims?", "Un conductor ebrio causa un accidente. ¿Paga la aseguradora a las víctimas?",
  [("Yes, and it can then claim the money back from the rider.", "Sí, y después puede reclamar el dinero al conductor."), ("No, never.", "No, nunca."), ("Only if the rider is over 18.", "Solo si el conductor es mayor de 18.")],
  "Victims are paid first; the insurer recovers it from the rider.", "Primero se paga a las víctimas; la aseguradora lo repite contra el conductor.")
Q("in9", "insure", "A stolen moped injures someone. Who pays the victim?", "Un ciclomotor robado lesiona a alguien. ¿Quién paga a la víctima?",
  [("The Consorcio de Compensación de Seguros.", "El Consorcio de Compensación de Seguros."), ("The owner of the stolen moped.", "El titular del ciclomotor robado."), ("Nobody.", "Nadie.")],
  "Stolen vehicle: the Consorcio pays the victims.", "Vehículo robado: paga el Consorcio.")

# ---------------------------------------------------------------- points
Q("pt1", "points", "How many points does a new AM licence start with?", "¿Con cuántos puntos empieza un permiso AM nuevo?",
  [("8.", "8."), ("12.", "12."), ("15.", "15.")],
  "A new licence (up to three years old) starts with 8.", "Un permiso nuevo (de hasta tres años) empieza con 8.")
Q("pt2", "points", "This is your balance. Why 8 points and not 12?", "Este es tu saldo. ¿Por qué 8 puntos y no 12?",
  [("New licences start with 8; you get 12 after 2 years without losing points.", "Los permisos nuevos empiezan con 8; a los 2 años sin perder puntos pasas a 12."),
   ("You must have lost 4 points.", "Has debido de perder 4 puntos."), ("AM licences never have more than 8.", "El AM nunca tiene más de 8.")],
  "14 months with no offences: still the initial 8.", "14 meses sin infracciones: aún los 8 iniciales.", fig=D.q_points)
Q("pt3", "points", "A new rider keeps a clean record. When does the balance become 12?", "Un conductor novel no comete infracciones. ¿Cuándo pasa su saldo a 12?",
  [("After 2 years without a firm sanction that takes points.", "Tras 2 años sin sanción firme que reste puntos."), ("After 1 year.", "Tras 1 año."), ("At age 18.", "Al cumplir 18 años.")],
  "8 → 12 after two clean years.", "8 → 12 tras dos años sin sanciones.")
Q("pt4", "points", "What is the highest points balance you can reach?", "¿Cuál es el saldo de puntos más alto que se puede alcanzar?",
  [("15.", "15."), ("12.", "12."), ("20.", "20.")],
  "+2 after 3 clean years, +1 after 3 more.", "+2 tras 3 años sin sanciones, +1 tras otros 3.")
Q("pt5", "points", "You got the AM at 15 and the B at 18. How many points balances do you have?", "Obtuviste el AM a los 15 y el B a los 18. ¿Cuántos saldos de puntos tienes?",
  [("One, for all your licences.", "Uno, para todos tus permisos."), ("Two, one per licence.", "Dos, uno por permiso."), ("One per vehicle you own.", "Uno por vehículo que tengas.")],
  "The points credit is single for every licence you hold.", "El crédito de puntos es único para todas tus autorizaciones.")
Q("pt6", "points", "How many points can you lose at most in one day?", "¿Cuántos puntos puedes perder como máximo en un día?",
  [("8, unless one offence is very serious.", "8, salvo que una infracción sea muy grave."), ("12.", "12."), ("4.", "4.")],
  "With certain very serious offences you lose all the points that apply.", "Con ciertas infracciones muy graves se pierden todos los puntos que correspondan.")
Q("pt7", "points", "A partial points-recovery course gives back at most…", "Un curso de recuperación parcial de puntos devuelve como máximo…",
  [("4 points.", "4 puntos."), ("8 points.", "8 puntos."), ("All of them.", "Todos.")],
  "10 hours, up to 4 points, once every 2 years.", "10 horas, hasta 4 puntos, una vez cada 2 años.")

# ---------------------------------------------------------------- offence
Q("of1", "offence", "Riding without a helmet costs…", "Circular sin casco cuesta…",
  [("4 points.", "4 puntos."), ("2 points.", "2 puntos."), ("No points, only a fine.", "Ningún punto, solo multa.")],
  "Helmet and other compulsory protection: 4 points.", "Casco y demás elementos de protección obligatorios: 4 puntos.")
Q("of2", "offence", "Riding like this costs…", "Conducir así cuesta…",
  [("3 points.", "3 puntos."), ("6 points.", "6 puntos."), ("No points: it is hands-free.", "Ningún punto: es manos libres.")],
  "A phone held between helmet and head: 3 points.", "Móvil sujeto entre el casco y la cabeza: 3 puntos.", fig=D.q_phone_helmet)
Q("of3", "offence", "Holding the phone in your hand while riding costs…", "Sujetar el móvil con la mano mientras conduces cuesta…",
  [("6 points.", "6 puntos."), ("3 points.", "3 puntos."), ("4 points.", "4 puntos.")],
  "Phone in hand: 6 points.", "Móvil en la mano: 6 puntos.")
Q("of4", "offence", "Are intercoms in the helmet allowed?", "¿Están permitidos los intercomunicadores en el casco?",
  [("Yes, certified ones built into the helmet, for intercom or navigation.", "Sí, los certificados integrados en el casco, para intercomunicación o navegación."),
   ("No, never.", "No, nunca."), ("Yes, any earphones.", "Sí, cualquier auricular.")],
  "They must not affect safety.", "No deben afectar a la seguridad.")
Q("of5", "offence", "Since 1 October 2026, riding a moped out of town without protective gloves is…", "Desde el 1 de octubre de 2026, circular en ciclomotor por vía interurbana sin guantes de protección es…",
  [("A serious offence: 200 €.", "Una infracción grave: 200 €."), ("Allowed in summer.", "Permitido en verano."), ("A minor offence: 80 €.", "Una infracción leve: 80 €.")],
  "Gloves out of town and closed shoes on every road.", "Guantes en interurbanas y calzado cerrado en todas las vías.")
Q("of6", "offence", "Apart from the fine and points, what may agents do if you ride without a helmet?", "Además de la multa y los puntos, ¿qué pueden hacer los agentes si circulas sin casco?",
  [("Immobilise the moped.", "Inmovilizar el ciclomotor."), ("Withdraw your licence for a year.", "Retirarte el permiso un año."), ("Nothing else.", "Nada más.")],
  "No helmet is a cause for immobilisation (not for cyclists).", "No llevar casco es causa de inmovilización (salvo ciclistas).")
Q("of7", "offence", "Not stopping at a STOP sign costs…", "No detenerse en una señal de STOP cuesta…",
  [("4 points.", "4 puntos."), ("2 points.", "2 puntos."), ("6 points.", "6 puntos.")],
  "STOP, give way and red light: 4 points.", "STOP, ceda el paso y semáforo en rojo: 4 puntos.")

# ---------------------------------------------------------------- liable
Q("lb1", "liable", "Who answers for this passenger riding without a helmet?", "¿Quién responde de que este pasajero vaya sin casco?",
  [("The rider.", "El conductor."), ("Only the passenger.", "Solo el pasajero."), ("The owner of the moped.", "El titular del ciclomotor.")],
  "The rider is liable for the passenger’s helmet.", "El conductor responde del casco del pasajero.", fig=D.q_passenger_nohelmet)
Q("lb2", "liable", "A 16-year-old rider is fined. Who must pay?", "Multan a un conductor de 16 años. ¿Quién debe pagar?",
  [("The rider, and the parents or guardians are jointly liable.", "El conductor, y los padres o tutores responden solidariamente."),
   ("Only the parents; the rider loses nothing.", "Solo los padres; el conductor no pierde nada."), ("Nobody: minors are not fined.", "Nadie: a los menores no se les multa.")],
  "Under 18: parents, guardians or carers answer jointly for the fine.", "Menor de 18: padres, tutores o guardadores responden solidariamente de la multa.")
Q("lb3", "liable", "The moped’s ITV is out of date. Who is liable?", "El ciclomotor tiene la ITV caducada. ¿Quién es responsable?",
  [("The owner.", "El titular."), ("The ITV station.", "La estación de ITV."), ("The passenger.", "El pasajero.")],
  "Papers, inspections and condition of the vehicle: the owner.", "Documentación, inspecciones y estado del vehículo: el titular.")
Q("lb4", "liable", "A parent without a licence registers a moped in their name for their 15-year-old. What must they do?", "Un padre o una madre sin permiso matricula a su nombre un ciclomotor para su hijo de 15 años. ¿Qué debe hacer?",
  [("Name a habitual driver with the DGT.", "Designar ante la DGT un conductor habitual."), ("Get an AM themselves.", "Sacarse el AM."), ("Nothing more.", "Nada más.")],
  "Compulsory since 1 October 2026 for owners without a licence.", "Obligatorio desde el 1 de octubre de 2026 para titulares sin permiso.")
Q("lb5", "liable", "A camera catches a moped that is not stopped. It has a registered habitual driver. Who is liable?", "Una cámara capta un ciclomotor que no es detenido. Tiene un conductor habitual designado. ¿Quién responde?",
  [("The habitual driver, unless they prove someone else was riding or it was stolen.", "El conductor habitual, salvo que acredite que conducía otro o que fue robado."),
   ("Always the owner.", "Siempre el titular."), ("Nobody, as it was not stopped.", "Nadie, porque no fue detenido.")],
  "No stop and a habitual driver: the habitual driver.", "Sin detención y con conductor habitual: el conductor habitual.")
Q("lb6", "liable", "You carry a 10-year-old passenger who is not your child, without the parents’ authorisation. Who is liable?", "Llevas de pasajero a un niño de 10 años que no es tu hijo, sin autorización de sus padres. ¿Quién responde?",
  [("You, the rider.", "Tú, el conductor."), ("The child’s parents.", "Los padres del niño."), ("Nobody.", "Nadie.")],
  "A passenger under the minimum age: the rider answers.", "Pasajero sin la edad mínima: responde el conductor.")

# ---------------------------------------------------------------- nolic
Q("nl1", "nolic", "A 14-year-old rides a moped on the road. What is it?", "Un menor de 14 años conduce un ciclomotor por la vía. ¿Qué es?",
  [("A crime: riding without ever having obtained a licence.", "Un delito: conducir sin haber obtenido nunca permiso."), ("A minor offence.", "Una infracción leve."), ("Allowed in town.", "Está permitido en poblado.")],
  "Penal Code, art. 384, also for mopeds.", "Código Penal, art. 384, también para ciclomotores.")
Q("nl2", "nolic", "Your licence has been declared to have lost its validity because you lost all your points. You keep riding your moped. That is…", "Te han declarado la pérdida de vigencia del permiso por perder todos los puntos. Sigues conduciendo el ciclomotor. Eso es…",
  [("A crime.", "Un delito."), ("A minor offence.", "Una infracción leve."), ("Allowed with the miDGT app.", "Permitido con la app miDGT.")],
  "Same crime as never having had a licence.", "El mismo delito que no haber tenido nunca permiso.")
Q("nl3", "nolic", "What penalty can a court give for riding a moped without ever having had a licence?", "¿Qué pena puede imponer un juez por conducir un ciclomotor sin haber tenido nunca permiso?",
  [("Prison of 3–6 months, or a fine of 12–24 months, or community work.", "Prisión de 3 a 6 meses, o multa de 12 a 24 meses, o trabajos en beneficio de la comunidad."),
   ("Only a 100 € fine.", "Solo una multa de 100 €."), ("None: mopeds need no licence.", "Ninguna: los ciclomotores no necesitan permiso.")],
  "Community work: 31 to 90 days.", "Trabajos en beneficio de la comunidad: de 31 a 90 días.")
