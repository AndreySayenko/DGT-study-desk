# -*- coding: utf-8 -*-
"""Question bank for Category AM, Topic 6 (people, goods and protective equipment). In every question the FIRST option
is the correct one (the page shuffles options when it shows them). Ids must be unique and must not start with "ai".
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
    "people": dict(sec=1, en="A passenger on the moped", es="Pasajero en el ciclomotor",
        recap=[("One passenger, if the moped’s papers allow it.", "Un pasajero, si lo permite la documentación del ciclomotor."),
               ("Over 12; over 7 with parent, guardian or an authorised adult.", "Mayor de 12; mayor de 7 con padre, madre, tutor o adulto autorizado."),
               ("Behind the rider, astride, feet on the footrests; never in front.", "Detrás del conductor, a horcajadas, pies en los reposapiés; nunca delante."),
               ("An AM rider may carry a passenger from 15.", "El conductor AM puede llevar pasajero desde los 15.")],
        trap=("Thinking a small child may stand in front of the rider.", "Pensar que un niño pequeño puede ir de pie delante del conductor.")),
    "quad": dict(sec=1, en="Light quadricycles", es="Cuatriciclos ligeros",
        recap=[("No more people than seats.", "No más personas que plazas."),
               ("Belts fastened if fitted.", "Cinturones abrochados si los tiene."),
               ("Children up to 135 cm: approved child restraint.", "Niños de hasta 135 cm: sistema de retención homologado."),
               ("Protective structure + belts in the certificate: belt instead of helmet.", "Estructura de autoprotección + cinturones en el certificado: cinturón en vez de casco.")],
        trap=("Thinking a child may sit on an adult’s lap in a two-seater.", "Pensar que un niño puede ir en brazos en un biplaza.")),
    "gear": dict(sec=2, en="Protective equipment", es="Equipo de protección",
        recap=[("Helmet UNECE R22, fastened, every road.", "Casco UNECE R22, abrochado, en todas las vías."),
               ("Gloves on interurban roads; closed shoes everywhere.", "Guantes en vías interurbanas; calzado cerrado en todas."),
               ("Same for the passenger.", "Lo mismo para el pasajero."),
               ("Certified moped helmets only until 1 October 2027.", "Cascos certificados en ciclomotor solo hasta el 1 de octubre de 2027.")],
        trap=("Thinking gloves are compulsory in town too.", "Pensar que los guantes también son obligatorios en poblado.")),
    "load": dict(sec=3, en="Load and trailer", es="Carga y remolque",
        recap=[("Placed so it can’t fall, shift or hide lights and signals.", "Colocada de forma que no caiga, no se desplace ni tape luces o señales."),
               ("Two-wheeler: 0.25 m behind, 0.50 m each side of the axis, nothing in front.", "Dos ruedas: 0,25 m detrás, 0,50 m a cada lado del eje, nada delante."),
               ("No V-20 under 1 m wide.", "Sin V-20 en vehículos de menos de 1 m de ancho."),
               ("Trailer: ≤ 50 % unladen mass, by day, −10 %, nobody in it.", "Remolque: ≤ 50 % de la masa en vacío, de día, −10 %, sin personas.")],
        trap=("Measuring the side overhang from the edge of the moped instead of from its axis.", "Medir el saliente lateral desde el borde del ciclomotor en vez de desde su eje.")),
}

# ---------------------------------------------------------------- people
Q("pe1", "people", "How many passengers may a moped carry?", "¿Cuántos pasajeros puede llevar un ciclomotor?",
  [("One, if its papers allow it.", "Uno, si lo permite su documentación."), ("Two, if they are children.", "Dos, si son niños."), ("None.", "Ninguno.")],
  "Never more than one, and only on a moped approved for two.", "Nunca más de uno, y solo en un ciclomotor homologado para dos.")
Q("pe2", "people", "Is this allowed?", "¿Está permitido esto?",
  [("No: one passenger at most.", "No: un pasajero como máximo."), ("Yes, if they are light.", "Sí, si pesan poco."), ("Yes, in town.", "Sí, en poblado.")],
  "Besides the rider, a moped carries at most one passenger.", "Además del conductor, el ciclomotor lleva como máximo un pasajero.", fig=D.q_two_passengers)
Q("pe3", "people", "May a 10-year-old ride as a passenger on a moped?", "¿Puede viajar como pasajero en un ciclomotor un niño de 10 años?",
  [("Yes, if the rider is their parent or guardian, or an adult they authorise.", "Sí, si conduce su padre, madre o tutor, o un mayor de edad autorizado por ellos."),
   ("No, under 12 never.", "No, menores de 12 nunca."), ("Yes, with any rider.", "Sí, con cualquier conductor.")],
  "Over 7 is the exception; over 12 is the rule.", "Mayor de 7 es la excepción; mayor de 12, la norma.")
Q("pe4", "people", "What is the minimum age of a passenger on a moped as a general rule?", "¿Cuál es la edad mínima del pasajero de un ciclomotor como norma general?",
  [("Over 12.", "Mayor de 12 años."), ("Over 7.", "Mayor de 7 años."), ("Over 16.", "Mayor de 16 años.")],
  "Over 7 only with a parent, guardian or an adult they authorise.", "Mayor de 7 solo con padre, madre, tutor o un mayor de edad autorizado.")
Q("pe5", "people", "You are 16 and have the AM permit. May you carry a passenger?", "Tienes 16 años y el permiso AM. ¿Puedes llevar pasajero?",
  [("Yes, if the moped is approved for two and the passenger is over 12.", "Sí, si el ciclomotor está homologado para dos y el pasajero es mayor de 12."),
   ("No, not until you are 18.", "No, hasta los 18 años."), ("Only a relative.", "Solo a un familiar.")],
  "The ban on passengers for AM riders under 18 was lifted in 2015.", "La prohibición de llevar pasajero para los menores de 18 con AM se suprimió en 2015.")
Q("pe6", "people", "You are 17. May you carry your 9-year-old brother on your moped with your parents’ permission?", "Tienes 17 años. ¿Puedes llevar a tu hermano de 9 en el ciclomotor con permiso de tus padres?",
  [("No: the rider must be his parent, guardian or an adult.", "No: debe conducir su padre, madre, tutor o un mayor de edad."), ("Yes, with written permission.", "Sí, con permiso por escrito."), ("Yes, in town.", "Sí, en poblado.")],
  "The authorised person must be an adult (18 or over).", "La persona autorizada debe ser mayor de edad.")
Q("pe7", "people", "Is it allowed to carry a child like this?", "¿Está permitido llevar así a un niño?",
  [("No, never between the rider and the handlebar.", "No, nunca entre el conductor y el manillar."), ("Yes, if the child is over 7.", "Sí, si es mayor de 7."), ("Yes, at low speed.", "Sí, a poca velocidad.")],
  "The passenger always goes on the seat behind the rider.", "El pasajero va siempre en el asiento detrás del conductor.", fig=D.q_child_front)
Q("pe8", "people", "How must the passenger sit?", "¿Cómo debe ir el pasajero?",
  [("Astride, with feet on the side footrests.", "A horcajadas, con los pies en los reposapiés laterales."), ("Sideways, if it is more comfortable.", "De lado, si es más cómodo."), ("Any way, if they hold on.", "De cualquier forma, si se sujeta.")],
  "And on the seat behind the rider, with a helmet.", "Y en el asiento detrás del conductor, con casco.")
Q("pe9", "people", "What is wrong in this picture?", "¿Qué es incorrecto en esta imagen?",
  [("The passenger’s feet are not on the footrests.", "El pasajero no lleva los pies en los reposapiés."), ("Nothing.", "Nada."), ("The passenger should sit in front.", "El pasajero debería ir delante.")],
  "Feet on the side footrests is a condition for carrying a passenger.", "Llevar los pies en los reposapiés laterales es condición para llevar pasajero.", fig=D.q_feet)
Q("pe10", "people", "Where is it shown that your moped may carry a passenger?", "¿Dónde consta que tu ciclomotor puede llevar pasajero?",
  [("In its papers (licencia or permiso de circulación).", "En su documentación (licencia o permiso de circulación)."), ("On the seat.", "En el asiento."), ("In your permit.", "En tu permiso.")],
  "If the papers say one seat, no passenger.", "Si la documentación dice una plaza, sin pasajero.")
Q("pe11", "people", "What must the passenger in this picture wear on an interurban road?", "¿Qué debe llevar el pasajero de la imagen en una vía interurbana?",
  [("Fastened helmet, protective gloves and closed shoes.", "Casco abrochado, guantes de protección y calzado cerrado."), ("Only a helmet.", "Solo el casco."), ("Nothing: only the rider.", "Nada: solo el conductor.")],
  "The equipment rule covers riders and passengers alike.", "La norma del equipo afecta igual a conductores y pasajeros.", fig=D.q_passenger)
Q("pe12", "people", "With a passenger, your braking distance…", "Con pasajero, tu distancia de frenado…",
  [("…gets longer.", "…aumenta."), ("…gets shorter, there is more grip.", "…disminuye, hay más agarre."), ("…stays the same.", "…no cambia.")],
  "More mass needs more metres to stop. Brake earlier and leave more room.", "Más masa necesita más metros para detenerse. Frena antes y deja más margen.")
Q("pe13", "people", "What should your passenger do in a bend?", "¿Qué debe hacer tu pasajero en una curva?",
  [("Lean with you, keeping still.", "Inclinarse contigo, sin moverse."), ("Lean the other way to balance.", "Inclinarse al lado contrario para equilibrar."), ("Put a foot down.", "Bajar un pie.")],
  "Sudden movements or leaning against the bike unsettle it.", "Los movimientos bruscos o inclinarse en contra desestabilizan el vehículo.")
Q("pe14", "people", "When should your passenger get on the moped?", "¿Cuándo debe subir tu pasajero al ciclomotor?",
  [("When you, already seated with the moped steady, tell them to.", "Cuando tú, ya sentado y con el ciclomotor firme, se lo digas."),
   ("Before you, to hold the moped.", "Antes que tú, para sujetarlo."), ("While you move off.", "Mientras arrancas.")],
  "You keep the moped balanced; they get on from the side away from traffic.", "Tú mantienes el equilibrio; sube por el lado contrario al tráfico.")
Q("pe15", "people", "Carrying a passenger, what should you check on the moped?", "Al llevar pasajero, ¿qué conviene revisar en el ciclomotor?",
  [("The tyre pressures for the extra weight.", "La presión de los neumáticos para el peso extra."), ("The horn.", "El claxon."), ("Nothing.", "Nada.")],
  "Follow the owner’s manual; adjust the suspension if possible.", "Sigue el manual; ajusta la suspensión si se puede.")

# ---------------------------------------------------------------- quad
Q("qd1", "quad", "How many people may travel in a light quadricycle?", "¿Cuántas personas pueden viajar en un cuatriciclo ligero?",
  [("No more than the seats in its papers.", "No más que las plazas de su documentación."), ("Two adults and a child on a lap.", "Dos adultos y un niño en brazos."), ("Any number within its MMA.", "Las que quepan dentro de su MMA.")],
  "Neither the seats nor the MMA may be exceeded.", "No se pueden superar ni las plazas ni la MMA.")
Q("qd2", "quad", "A 6-year-old, 120 cm tall, travels in this two-seat light quadricycle. How?", "Un niño de 6 años y 120 cm viaja en este cuatriciclo ligero de dos plazas. ¿Cómo?",
  [("In the front seat, in an approved child restraint for their size.", "En el asiento delantero, con un sistema de retención homologado para su talla."),
   ("On the passenger’s lap.", "En brazos del acompañante."), ("With the adult belt only.", "Solo con el cinturón de adulto.")],
  "With no rear seats, the child may go in front in a child restraint.", "Sin asientos traseros, el niño puede ir delante en un sistema de retención.", fig=D.q_quad_child)
Q("qd3", "quad", "Up to what height must children use a child restraint?", "¿Hasta qué estatura deben usar los niños un sistema de retención infantil?",
  [("135 cm.", "135 cm."), ("150 cm.", "150 cm."), ("120 cm.", "120 cm.")],
  "Minors 135 cm tall or less.", "Menores de estatura igual o inferior a 135 cm.")
Q("qd4", "quad", "Does the driver of this light quadricycle need a helmet?", "¿Necesita casco el conductor de este cuatriciclo ligero?",
  [("No, if it has a protective structure and seat belts and its certificate says so; then the belt.", "No, si tiene estructura de autoprotección y cinturones y así consta en su certificado; entonces, cinturón."),
   ("Yes, always: it is a moped.", "Sí, siempre: es un ciclomotor."), ("No, never.", "No, nunca.")],
  "Without that structure and belts, the helmet rule applies.", "Sin esa estructura y cinturones, se aplica la norma del casco.", fig=D.q_quad_belts)
Q("qd5", "quad", "In a light quadricycle with a front airbag, may a child travel in front in a rear-facing seat?", "En un cuatriciclo ligero con airbag frontal, ¿puede viajar un niño delante en una silla a contramarcha?",
  [("Only if the airbag is switched off.", "Solo si el airbag está desactivado."), ("Yes, always.", "Sí, siempre."), ("No, never.", "No, nunca.")],
  "An airbag opening against a rear-facing seat can kill the child.", "Un airbag que se abre contra una silla a contramarcha puede matar al niño.")
Q("qd6", "quad", "Must the passenger of a light quadricycle fitted with belts wear one in town?", "¿Debe llevar cinturón en poblado el pasajero de un cuatriciclo ligero que los tiene?",
  [("Yes, in and out of town.", "Sí, dentro y fuera de poblado."), ("Only out of town.", "Solo fuera de poblado."), ("No, only the driver.", "No, solo el conductor.")],
  "Belts are compulsory on urban and interurban roads.", "El cinturón es obligatorio en vías urbanas e interurbanas.")
Q("qd7", "quad", "In a two-seat light quadricycle you carry two passengers besides yourself. What is it?", "En un cuatriciclo ligero de dos plazas llevas a dos pasajeros además de ti. ¿Qué es?",
  [("A very serious offence; the vehicle may be immobilised.", "Una infracción muy grave; el vehículo puede ser inmovilizado."), ("A minor offence.", "Una infracción leve."), ("Allowed if one is a child.", "Permitido si uno es un niño.")],
  "Exceeding the seats (driver not counted) by 50 % or more is very serious.", "Superar en un 50 % o más las plazas (sin contar al conductor) es muy grave.")

# ---------------------------------------------------------------- gear
Q("gr1", "gear", "On which roads must a moped rider wear a helmet?", "¿En qué vías debe llevar casco el conductor de un ciclomotor?",
  [("On every road.", "En todas las vías."), ("Only on interurban roads.", "Solo en vías interurbanas."), ("Only above 30 km/h.", "Solo por encima de 30 km/h.")],
  "Rider and passenger, approved and fastened.", "Conductor y pasajero, homologado y abrochado.")
Q("gr2", "gear", "This rider wears the helmet with the strap undone. Is that correct?", "Este conductor lleva el casco con la correa sin abrochar. ¿Es correcto?",
  [("No: it must be properly fastened.", "No: debe ir adecuadamente abrochado."), ("Yes, in town.", "Sí, en poblado."), ("Yes, for short trips.", "Sí, en trayectos cortos.")],
  "An unfastened helmet comes off in a fall and counts as not wearing one.", "Un casco sin abrochar sale despedido en una caída y equivale a no llevarlo.", fig=D.q_strap_open)
Q("gr3", "gear", "Since 1 October 2026, to which standard must helmets be approved?", "Desde el 1 de octubre de 2026, ¿según qué norma deben estar homologados los cascos?",
  [("UNECE Regulation R22.", "El Reglamento UNECE R22."), ("Any European standard.", "Cualquier norma europea."), ("No standard: certified is enough.", "Ninguna: basta con que esté certificado.")],
  "Moped users have a transition period for certified helmets.", "Los usuarios de ciclomotor tienen un periodo transitorio para los cascos certificados.")
Q("gr4", "gear", "Until when may moped users keep wearing helmets that are certified but not approved?", "¿Hasta cuándo pueden seguir usando los usuarios de ciclomotor cascos certificados no homologados?",
  [("Until 1 October 2027.", "Hasta el 1 de octubre de 2027."), ("Indefinitely.", "Indefinidamente."), ("They could never use them.", "Nunca han podido usarlos.")],
  "One year from RD 518/2026 coming into force.", "Un año desde la entrada en vigor del RD 518/2026.", fig=D.q_helmet_label)
Q("gr5", "gear", "Where must a moped rider wear protective gloves?", "¿Dónde debe llevar guantes de protección el conductor de un ciclomotor?",
  [("In place 2.", "En el lugar 2."), ("In place 1.", "En el lugar 1."), ("In both.", "En los dos.")],
  "Gloves are compulsory on interurban roads; in town they are advised.", "Los guantes son obligatorios en vías interurbanas; en poblado son recomendables.", fig=D.q_gloves_where)
Q("gr6", "gear", "Must the passenger also wear gloves on an interurban road?", "¿Debe llevar guantes también el pasajero en una vía interurbana?",
  [("Yes.", "Sí."), ("No, only the rider.", "No, solo el conductor."), ("Only if under 18.", "Solo si es menor de 18.")],
  "The rule covers riders and passengers.", "La norma incluye a conductores y pasajeros.")
Q("gr7", "gear", "Which of these may you wear to ride a moped?", "¿Cuál de estos calzados puedes llevar para conducir un ciclomotor?",
  [("Number 2.", "El 2."), ("Number 1.", "El 1."), ("Any of them in town.", "Cualquiera en poblado.")],
  "Closed shoes covering the whole foot, on every road.", "Calzado cerrado que cubra todo el pie, en todas las vías.", fig=D.q_shoes)
Q("gr8", "gear", "On which roads are closed shoes compulsory on a moped?", "¿En qué vías es obligatorio el calzado cerrado en ciclomotor?",
  [("On every road.", "En todas las vías."), ("Only interurban roads.", "Solo en vías interurbanas."), ("Only at night.", "Solo de noche.")],
  "Unlike gloves, which are only compulsory out of town.", "A diferencia de los guantes, obligatorios solo en interurbanas.")
Q("gr9", "gear", "A food delivery rider on a moped must wear a high-visibility vest…", "Un repartidor de comida en ciclomotor debe llevar chaleco de alta visibilidad…",
  [("…on every road while working.", "…en todas las vías mientras trabaja."), ("…only at night.", "…solo de noche."), ("…never.", "…nunca.")],
  "New since 1 October 2026 for professional riders.", "Novedad desde el 1 de octubre de 2026 para quien circula por trabajo.")
Q("gr10", "gear", "Your moped breaks down out of town and you are not working. Must you wear the vest when you get off?", "Tu ciclomotor se avería fuera de poblado y no circulas por trabajo. ¿Debes ponerte el chaleco al bajar?",
  [("It is not compulsory on a moped, but it is wise.", "En ciclomotor no es obligatorio, pero es prudente."), ("Yes, always.", "Sí, siempre."), ("Only on autovías.", "Solo en autovías.")],
  "The vest is compulsory equipment on motorcycles, not mopeds.", "El chaleco es dotación obligatoria de las motocicletas, no de los ciclomotores.", fig=D.q_vest)
Q("gr11", "gear", "Which type of helmet protects the face and chin best?", "¿Qué tipo de casco protege mejor la cara y la mandíbula?",
  [("Full-face.", "El integral."), ("Open-face (jet).", "El abierto (jet)."), ("All the same.", "Todos igual.")],
  "Modular helmets should be ridden closed.", "El modular debe usarse cerrado.")
Q("gr12", "gear", "Your helmet took a hard knock in a fall but looks fine. What should you do?", "Tu casco recibió un golpe fuerte en una caída pero parece intacto. ¿Qué haces?",
  [("Replace it.", "Cambiarlo."), ("Keep using it.", "Seguir usándolo."), ("Use it only in town.", "Usarlo solo en poblado.")],
  "The inner shell may be damaged without showing it.", "El interior puede estar dañado sin que se note.")
Q("gr13", "gear", "What is the penalty for riding a moped without a helmet?", "¿Qué sanción tiene circular en ciclomotor sin casco?",
  [("A serious offence: 200 € and 4 points.", "Infracción grave: 200 € y 4 puntos."), ("A minor offence with no points.", "Infracción leve sin puntos."), ("Only a warning.", "Solo una advertencia.")],
  "It applies to the passenger without a helmet too, and the rider is responsible.", "También si el pasajero no lo lleva; el responsable es el conductor.")
Q("gr14", "gear", "Which item is advised but not compulsory?", "¿Qué elemento es recomendable pero no obligatorio?",
  [("A jacket with protectors.", "Una chaqueta con protecciones."), ("Closed shoes.", "El calzado cerrado."), ("A helmet.", "El casco.")],
  "Protectors at shoulders, elbows, back and knees reduce injuries a lot.", "Las protecciones en hombros, codos, espalda y rodillas reducen mucho las lesiones.")
Q("gr15", "gear", "Why wear bright colours and reflective parts on a moped?", "¿Por qué llevar colores vivos y elementos reflectantes en ciclomotor?",
  [("So others see you sooner.", "Para que los demás te vean antes."), ("Because the law requires them.", "Porque lo exige la norma."), ("To ride faster.", "Para circular más rápido.")],
  "Many moped crashes happen because the other driver ‘didn’t see’ the rider.", "Muchos siniestros ocurren porque el otro conductor «no vio» al ciclomotorista.")

# ---------------------------------------------------------------- load
Q("ld1", "load", "How far may the load stick out behind a two-wheeled moped?", "¿Cuánto puede sobresalir la carga por detrás de un ciclomotor de dos ruedas?",
  [("0.25 m.", "0,25 m."), ("0.50 m.", "0,50 m."), ("10 % of its length.", "El 10 % de su longitud.")],
  "On vehicles less than 1 m wide.", "En vehículos de menos de 1 m de ancho.", fig=D.q_load_rear)
Q("ld2", "load", "How far may the load stick out to each side?", "¿Cuánto puede sobresalir la carga por cada lado?",
  [("0.50 m measured from the axis.", "0,50 m medidos desde el eje."), ("0.50 m from the edge of the moped.", "0,50 m desde el borde del ciclomotor."), ("0.25 m from the axis.", "0,25 m desde el eje.")],
  "So the total width with the load is at most 1 m.", "Así la anchura total con la carga es como máximo 1 m.", fig=D.q_load_wide)
Q("ld3", "load", "May the load stick out in front of a moped?", "¿Puede sobresalir la carga por delante de un ciclomotor?",
  [("No.", "No."), ("Yes, up to 0.25 m.", "Sí, hasta 0,25 m."), ("Yes, if it is signalled.", "Sí, si se señaliza.")],
  "Nothing may stick out in front on vehicles less than 1 m wide.", "En vehículos de menos de 1 m de ancho no puede sobresalir nada por delante.", fig=D.q_load_front)
Q("ld4", "load", "The load on your moped sticks out 20 cm behind. Must you signal it with a V-20 panel?", "La carga de tu ciclomotor sobresale 20 cm por detrás. ¿Debes señalizarla con el panel V-20?",
  [("No: not on vehicles less than 1 m wide.", "No: no en vehículos de menos de 1 m de ancho."), ("Yes, always.", "Sí, siempre."), ("Only at night.", "Solo de noche.")],
  "On wider vehicles a rear overhang needs the V-20.", "En vehículos más anchos el voladizo trasero lleva la V-20.")
Q("ld5", "load", "Is this a correct way to carry shopping?", "¿Es una forma correcta de llevar la compra?",
  [("No: bags on the handlebar can catch the steering.", "No: las bolsas en el manillar pueden enganchar la dirección."), ("Yes, if they are light.", "Sí, si pesan poco."), ("Yes, in town.", "Sí, en poblado.")],
  "Use the top case, side cases or a rucksack.", "Usa el baúl, las maletas o una mochila.", fig=D.q_bags_bar)
Q("ld6", "load", "The load must never…", "La carga nunca debe…",
  [("…hide the lights, the number plate or your arm signals.", "…ocultar las luces, la matrícula o tus señales con el brazo."), ("…be tied down.", "…ir sujeta."), ("…be carried in a top case.", "…ir en un baúl.")],
  "Nor drag, fall, shift or unbalance the vehicle.", "Ni arrastrar, caer, desplazarse o desequilibrar el vehículo.")
Q("ld7", "load", "You carry sand that may blow away. What must you do?", "Llevas arena que puede volarse. ¿Qué debes hacer?",
  [("Cover it fully and effectively.", "Cubrirla total y eficazmente."), ("Ride slowly.", "Circular despacio."), ("Nothing, if it is a little.", "Nada, si es poca.")],
  "Loads that make dust or may fall are always covered.", "Las cargas que producen polvo o pueden caer van siempre cubiertas.")
Q("ld8", "load", "Where should the weight of a load go on a moped?", "¿Dónde debe ir el peso de la carga en un ciclomotor?",
  [("Low, centred and balanced.", "Bajo, centrado y equilibrado."), ("High, so it is visible.", "Alto, para que se vea."), ("All on one side.", "Todo a un lado.")],
  "A high or one-sided load unsettles the moped, above all when braking and in bends.", "Una carga alta o a un lado desestabiliza el ciclomotor, sobre todo al frenar y en curvas.")
Q("ld9", "load", "The load on a light quadricycle (1.4 m wide, not built only for goods) is divisible. How far may it stick out behind?", "La carga de un cuatriciclo ligero (1,4 m de ancho, no destinado solo a mercancías) es divisible. ¿Cuánto puede sobresalir por detrás?",
  [("10 % of the vehicle’s length.", "El 10 % de la longitud del vehículo."), ("15 % of its length.", "El 15 % de su longitud."), ("0.25 m.", "0,25 m.")],
  "15 % if the load is indivisible.", "El 15 % si es indivisible.")
Q("ld10", "load", "What may this moped tow?", "¿Qué puede arrastrar este ciclomotor?",
  [("A trailer of up to 50 % of the moped’s unladen mass.", "Un remolque de hasta el 50 % de la masa en vacío del ciclomotor."),
   ("Any trailer within the moped’s MMA.", "Cualquier remolque dentro de la MMA del ciclomotor."), ("Nothing: mopeds may not tow.", "Nada: los ciclomotores no pueden remolcar.")],
  "By day, with good visibility, at 10 % less speed and with nobody in the trailer.", "De día, con buena visibilidad, un 10 % más despacio y sin personas en el remolque.", fig=D.q_trailer)
Q("ld11", "load", "Towing a trailer with your moped, when may you ride?", "Arrastrando un remolque con tu ciclomotor, ¿cuándo puedes circular?",
  [("By day, when visibility is not reduced.", "De día y sin visibilidad reducida."), ("At any time, with the lights on.", "A cualquier hora, con las luces encendidas."), ("Only at weekends.", "Solo los fines de semana.")],
  "At night or in fog, rain or snow you may not tow.", "De noche o con niebla, lluvia o nieve no se puede remolcar.")
Q("ld12", "load", "May your friend ride in the trailer of your moped?", "¿Puede viajar tu amigo en el remolque de tu ciclomotor?",
  [("No, never.", "No, nunca."), ("Yes, if seated.", "Sí, si va sentado."), ("Yes, in town.", "Sí, en poblado.")],
  "No people are carried in the trailer in any case.", "En ningún caso se transportan personas en el remolque.")
Q("ld13", "load", "What is your maximum speed out of town when your moped tows a trailer?", "¿Cuál es tu velocidad máxima fuera de poblado cuando tu ciclomotor arrastra un remolque?",
  [("40.5 km/h.", "40,5 km/h."), ("35 km/h.", "35 km/h."), ("45 km/h.", "45 km/h.")],
  "10 % less than the generic 45 km/h.", "Un 10 % menos que los 45 km/h genéricos.")
Q("ld14", "load", "Who decides whether you may tow a trailer with your moped in town?", "¿Quién decide si puedes arrastrar un remolque con tu ciclomotor en poblado?",
  [("The town’s bylaws.", "Las ordenanzas municipales."), ("Nobody: it is always allowed.", "Nadie: siempre está permitido."), ("The DGT, case by case.", "La DGT, caso por caso.")],
  "In urban traffic the municipal bylaws apply.", "En circulación urbana se está a lo que digan las ordenanzas municipales.")

# ---------------------------------------------------------------- more questions
Q("pe16", "people", "Your passenger rides without a helmet and you are stopped by the police. Who is liable?", "Tu pasajero va sin casco y te para la policía. ¿Quién es responsable?",
  [("You, the rider.", "Tú, el conductor."), ("The passenger.", "El pasajero."), ("The moped’s owner.", "El titular del ciclomotor.")],
  "The rider answers for a passenger without a helmet or under the minimum age.", "El conductor responde del pasajero sin casco o sin la edad mínima.")
Q("pe17", "people", "May your passenger ride side-saddle, with both legs on one side?", "¿Puede ir tu pasajero de lado, con las dos piernas hacia el mismo lado?",
  [("No: astride, one leg on each side.", "No: a horcajadas, una pierna a cada lado."), ("Yes, with a skirt.", "Sí, si lleva falda."), ("Yes, in town.", "Sí, en poblado.")],
  "Astride, with the feet on the side footrests.", "A horcajadas y con los pies en los reposapiés laterales.")
Q("qd8", "quad", "You drive an open light quadricycle with no protective structure. What must you wear on an interurban road?", "Conduces un cuatriciclo ligero abierto, sin estructura de autoprotección. ¿Qué debes llevar en vía interurbana?",
  [("Helmet, protective gloves and closed shoes.", "Casco, guantes de protección y calzado cerrado."), ("Only the seat belt.", "Solo el cinturón."), ("Nothing special.", "Nada especial.")],
  "Only a protective structure with belts, in the certificate, exempts from them.", "Solo la estructura de autoprotección con cinturones, en el certificado, exime de ellos.")
Q("qd9", "quad", "A child under 135 cm travels without a child restraint in your quadricycle. Who is liable?", "Un niño de menos de 135 cm viaja sin sistema de retención en tu cuatriciclo. ¿Quién es responsable?",
  [("The driver.", "El conductor."), ("The child’s parents only.", "Solo los padres del niño."), ("Nobody, in a quadricycle.", "Nadie, en un cuatriciclo.")],
  "The driver answers for children without a child restraint.", "El conductor responde de los menores sin sistema de retención.")
Q("qd10", "quad", "In a vehicle that has rear seats, where must a child up to 135 cm travel?", "En un vehículo con asientos traseros, ¿dónde debe viajar un niño de hasta 135 cm?",
  [("In a rear seat, in a child restraint.", "En un asiento trasero, con sistema de retención."), ("In front, so you can watch them.", "Delante, para vigilarlo."), ("Anywhere, with the adult belt.", "En cualquier sitio, con el cinturón de adulto.")],
  "The front seat is allowed only in the exceptions, such as no rear seats.", "El asiento delantero solo en las excepciones, como no tener asientos traseros.")
Q("gr16", "gear", "Which protective gloves are valid today?", "¿Qué guantes de protección valen hoy?",
  [("Gloves like those used until now, until a ministerial order sets their specifications.", "Guantes como los que se usaban hasta ahora, hasta que una orden ministerial fije sus especificaciones."),
   ("Only gloves with a 2027 approval label.", "Solo guantes con etiqueta de homologación de 2027."), ("Any wool gloves.", "Cualquier guante de lana.")],
  "The technical specifications are left to an order of the Interior Ministry.", "Las especificaciones técnicas quedan para una orden del Ministerio del Interior.")
Q("gr17", "gear", "Do the helmet, gloves and closed-shoes rules apply to three-wheeled mopeds?", "¿Se aplican las normas de casco, guantes y calzado cerrado a los ciclomotores de tres ruedas?",
  [("Yes, like two-wheeled mopeds.", "Sí, como a los de dos ruedas."), ("No, they are more stable.", "No, son más estables."), ("Only the helmet.", "Solo el casco.")],
  "Unless they have a protective structure and belts in their certificate.", "Salvo que tengan estructura de autoprotección y cinturones en su certificado.")
Q("gr18", "gear", "Riding your moped in town, are gloves compulsory?", "Circulando con tu ciclomotor en poblado, ¿son obligatorios los guantes?",
  [("No, but they are advised.", "No, pero son recomendables."), ("Yes, always.", "Sí, siempre."), ("Only in winter.", "Solo en invierno.")],
  "Compulsory on interurban roads only. In a fall the hands touch the ground first.", "Obligatorios solo en vías interurbanas. En una caída las manos tocan el suelo primero.")
Q("gr19", "gear", "Why is riding without a visor or goggles dangerous?", "¿Por qué es peligroso circular sin pantalla ni gafas?",
  [("Insects, wind or rain in your eyes can make you lose control.", "Los insectos, el viento o la lluvia en los ojos pueden hacerte perder el control."),
   ("It isn’t: an open helmet is enough.", "No lo es: basta un casco abierto."), ("Because it is forbidden.", "Porque está prohibido.")],
  "Keep the visor clean and unscratched; tinted only by day.", "Mantén la pantalla limpia y sin arañazos; tintada solo de día.")
Q("ld15", "load", "The load on your two-wheeled moped sticks out 30 cm behind. Is it allowed?", "La carga de tu ciclomotor de dos ruedas sobresale 30 cm por detrás. ¿Está permitido?",
  [("No: 25 cm is the maximum.", "No: el máximo son 25 cm."), ("Yes, up to 50 cm.", "Sí, hasta 50 cm."), ("Yes, if it is signalled.", "Sí, si se señaliza.")],
  "Rear 0.25 m; sides 0.50 m from the axis; front nothing.", "Detrás 0,25 m; lados 0,50 m desde el eje; delante nada.")
Q("ld16", "load", "What is the maximum total width of a two-wheeled moped with its load?", "¿Cuál es la anchura total máxima de un ciclomotor de dos ruedas con su carga?",
  [("1 m.", "1 m."), ("1.5 m.", "1,5 m."), ("0.5 m.", "0,5 m.")],
  "0.50 m each side of the long axis.", "0,50 m a cada lado del eje longitudinal.")
Q("ld17", "load", "Your top case hides the brake light. What do you do?", "Tu baúl tapa la luz de freno. ¿Qué haces?",
  [("Place the load so that the lights can be seen.", "Colocar la carga de forma que se vean las luces."), ("Ride with the hazard lights on.", "Circular con la luz de emergencia."), ("Nothing, by day.", "Nada, de día.")],
  "A load may never hide lights, plates or arm signals.", "La carga nunca puede ocultar luces, placas ni señales con el brazo.")
Q("ld18", "load", "On a light quadricycle (more than 1 m wide, not only for goods), how far may an indivisible load stick out behind?", "En un cuatriciclo ligero (más de 1 m de ancho, no destinado solo a mercancías), ¿cuánto puede sobresalir por detrás una carga indivisible?",
  [("15 % of the vehicle’s length.", "El 15 % de la longitud del vehículo."), ("10 % of its length.", "El 10 % de su longitud."), ("0.25 m.", "0,25 m.")],
  "10 % if divisible, 15 % if indivisible.", "10 % si es divisible, 15 % si es indivisible.")
Q("ld19", "load", "On a light quadricycle, the load sticks out behind at night. How do you signal it?", "En un cuatriciclo ligero la carga sobresale por detrás de noche. ¿Cómo la señalizas?",
  [("V-20 panel and a red light.", "Panel V-20 y una luz roja."), ("V-20 panel only.", "Solo el panel V-20."), ("No signal is needed.", "No hace falta señal.")],
  "By day in clear weather the V-20 is enough.", "De día y con buena visibilidad basta la V-20.")
Q("ld20", "load", "What should you check before carrying a heavy top case?", "¿Qué conviene comprobar antes de llevar un baúl pesado?",
  [("The maximum load of the rack and the moped’s MMA.", "La carga máxima del portaequipajes y la MMA del ciclomotor."), ("Nothing, if it is closed.", "Nada, si va cerrado."), ("Only its colour.", "Solo su color.")],
  "Too much weight at the back makes the front wheel light.", "Demasiado peso detrás aligera la rueda delantera.")
