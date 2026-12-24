# -*- coding: utf-8 -*-
"""Category AM, Topic 7 content (lights), bilingual. Every text is a (EN, ES) pair.

Written from the seat of a moped or a light quadricycle. The rules of use come from the Reglamento General de
Circulación (RD 1428/2003, arts. 98–107 and 109, art. 106 as amended by RD 465/2025 and art. 98 by RD 518/2026); the
lights a moped must or may carry come from the Reglamento General de Vehículos (RD 2822/1998, art. 21), as they stand
in December 2026. One figure is shared with Category A1/A2 and three with Category B."""

from blocks import T, H2, H3, P, E, FIG, TABLE, BOX  # noqa: F401
from .diagrams import moped_lights, when_lights, overtake_dazzle, curve_dazzle, dazzled_view, beam_tilt

C, O = T("compulsory", "obligatoria"), T("optional", "opcional")


def blocks():
    B = []

    # ---------------------------------------------------------------- how to use
    B.append(BOX("key", "What this topic is really about", "De qué va realmente este tema", [
        ("<b>Which lights</b> your moped carries: a two-wheeled moped must have only the <b>dipped beam</b>, the <b>rear position light</b>, the <b>brake light</b> and "
         "<b>reflectors</b>; main beam, indicators, front position light and plate light are optional.",
         "<b>Qué luces</b> lleva tu ciclomotor: el de dos ruedas solo está obligado a llevar <b>luz de cruce</b>, <b>luz de posición trasera</b>, <b>luz de freno</b> y "
         "<b>catadióptricos</b>; la luz de carretera, los intermitentes, la posición delantera y la luz de matrícula son opcionales."),
        ("<b>When</b> to switch them on: from sunset to sunrise, in <b>tunnels</b> at any hour, and by day whenever <b>fog, heavy rain, snow, smoke or dust</b> cut visibility. "
         "Unlike a motorcycle, a moped is <b>not required</b> to ride with the dipped beam on by day — but switch it on anyway: being seen is what keeps you alive.",
         "<b>Cuándo</b> encenderlas: de la puesta a la salida del sol, en <b>túneles</b> a cualquier hora y de día siempre que <b>niebla, lluvia intensa, nieve, humo o polvo</b> reduzcan la visibilidad. "
         "A diferencia de la motocicleta, el ciclomotor <b>no está obligado</b> a llevar de día la luz de cruce, pero enciéndela igualmente: que te vean es lo que te mantiene con vida."),
    ]))

    # ---------------------------------------------------------------- 1. purpose
    B.append(H2("1", "Seeing and being seen", "Ver y ser visto"))
    B.append(P(
        "Lights do two jobs: they let you <b>see</b> the road and they let others <b>see you</b>. On a moped the second one matters even more: you are small, slow and easy to miss "
        "in a driver’s mirror or between the lights of the cars behind you. Every rule in this topic applies to <b>every vehicle</b> on the road unless it says otherwise.",
        "Las luces hacen dos cosas: te dejan <b>ver</b> la vía y dejan que los demás <b>te vean</b>. En un ciclomotor la segunda importa aún más: eres pequeño, lento y fácil de pasar por alto "
        "en el retrovisor de un conductor o entre las luces de los coches que te siguen. Cada norma de este tema vale para <b>todos los vehículos</b> salvo que diga otra cosa."))
    B.append(E(
        "Poorly lit road", "Vía insuficientemente iluminada",
        "One where, at some point of the carriageway and with normal eyesight, you cannot <b>read a number plate at 10 m</b> or cannot make out a <b>dark-painted vehicle at 50 m</b>.",
        "Aquella en la que, en algún punto de la calzada y con vista normal, no puede <b>leerse una placa de matrícula a 10 m</b> o no se distingue un <b>vehículo pintado de oscuro a 50 m</b>.",
        pills_=[T("plate at 10 m", "matrícula a 10 m"), T("dark vehicle at 50 m", "vehículo oscuro a 50 m")]))

    # ---------------------------------------------------------------- 2. the lights of a moped
    B.append(H2("2", "The lights of a moped", "Las luces del ciclomotor"))
    B.append(FIG(moped_lights, "Compulsory and optional lights on a two-wheeled moped.", "Luces obligatorias y opcionales de un ciclomotor de dos ruedas."))
    B.append(TABLE(
        [T("Device", "Dispositivo"), T("Two-wheeled moped", "Ciclomotor de dos ruedas"), T("Three-wheeled moped and light quadricycle", "Ciclomotor de tres ruedas y cuatriciclo ligero")],
        [
            [T("Dipped beam (white)", "Luz de cruce (blanca)"), C, C],
            [T("Main beam (white)", "Luz de carretera (blanca)"), O, O],
            [T("Front position light (white)", "Luz de posición delantera (blanca)"), O, C],
            [T("Rear position light (red)", "Luz de posición trasera (roja)"), C, C],
            [T("Brake light (red)", "Luz de freno (roja)"), C, C],
            [T("Indicators (amber)", "Intermitentes (ámbar)"), O, T("compulsory with a closed body, optional without", "obligatorios con carrocería cerrada, opcionales sin ella")],
            [T("Rear number-plate light", "Luz de la placa de matrícula"), O, O],
            [T("Rear reflector (red, not triangular)", "Catadióptrico trasero (rojo, no triangular)"), C, T("compulsory: one up to 1,000 mm wide, two if wider", "obligatorio: uno hasta 1.000 mm de ancho, dos si es más ancho")],
            [T("Side reflectors (amber, not triangular)", "Catadióptricos laterales (ámbar, no triangulares)"), C, O],
            [T("Pedal reflectors (pedals that do not fold away)", "Catadióptricos en los pedales (no retráctiles)"), C, C],
        ],
        widths=["40%", "24%", "36%"],
        cls="small",
    ))
    B.append(BOX("info", "Good to know", "Conviene saber", [
        ("Fog lights and a reversing light are <b>not on the moped’s list</b>: in fog, a moped rides on its <b>dipped beam</b>.",
         "Las luces antiniebla y la de marcha atrás <b>no figuran en la lista del ciclomotor</b>: con niebla, el ciclomotor circula con la <b>luz de cruce</b>."),
        ("Many modern mopeds come with more than the minimum (indicators, front position light, plate light). Whatever is fitted must be <b>approved</b> and <b>work</b>.",
         "Muchos ciclomotores modernos traen más que el mínimo (intermitentes, posición delantera, luz de matrícula). Todo lo que lleve debe estar <b>homologado</b> y <b>funcionar</b>."),
        ("Colours: <b>white</b> to the front, <b>red</b> to the rear, <b>amber</b> for indicators and side reflectors.",
         "Colores: <b>blanco</b> hacia delante, <b>rojo</b> hacia atrás, <b>ámbar</b> en intermitentes y catadióptricos laterales."),
    ]))

    # ---------------------------------------------------------------- 3. when to use them
    B.append(H2("3", "When to switch on which light", "Cuándo encender cada luz"))
    B.append(FIG(when_lights, "The light for each situation, from the seat of a moped.", "La luz de cada situación, desde el asiento del ciclomotor."))
    B.append(H3("3.1 At night and in tunnels", "3.1 De noche y en túneles"))
    B.append(P(
        "From <b>sunset to sunrise</b>, and at <b>any hour</b> in tunnels, underpasses and stretches marked with the <b>Tunnel</b> sign (S-5), every vehicle rides with its "
        "<b>position lights</b> on (and the plate lit). On top of them, a motor vehicle or moped needs a light to see by:",
        "De la <b>puesta a la salida del sol</b>, y a <b>cualquier hora</b> en túneles, pasos inferiores y tramos con la señal de <b>Túnel</b> (S-5), todo vehículo circula con las "
        "<b>luces de posición</b> encendidas (y la placa iluminada). Además, el vehículo de motor y el ciclomotor necesitan una luz para ver:"))
    B.append(TABLE(
        [T("Where", "Dónde"), T("Light", "Luz")],
        [
            [T("Town, lit or not", "Poblado, iluminado o no"), T("position + <b>dipped</b>", "posición + <b>cruce</b>")],
            [T("Interurban road, well lit", "Vía interurbana bien iluminada"), T("position + <b>dipped</b>", "posición + <b>cruce</b>")],
            [T("Interurban road, poorly lit, above 40 km/h", "Vía interurbana mal iluminada, a más de 40 km/h"), T("<b>main beam</b> if fitted — dipped whenever you could dazzle", "<b>carretera</b> si la tiene; cruce siempre que puedas deslumbrar")],
            [T("Same road at 40 km/h or less, or no main beam fitted", "La misma vía a 40 km/h o menos, o sin luz de carretera"), T("position + <b>dipped</b>", "posición + <b>cruce</b>")],
            [T("Tunnel or underpass, well lit (any hour)", "Túnel o paso inferior bien iluminado (cualquier hora)"), T("position + <b>dipped</b>", "posición + <b>cruce</b>")],
            [T("Tunnel, poorly lit, above 40 km/h", "Túnel mal iluminado, a más de 40 km/h"), T("<b>main beam</b> if fitted, unless it would dazzle", "<b>carretera</b> si la tiene, salvo que deslumbre")],
        ],
        widths=["50%", "50%"],
    ))
    B.append(H3("3.2 Main beam", "3.2 Luz de carretera"))
    B.append(P(
        "A moped reaches <b>45 km/h</b>, so the <b>40 km/h</b> threshold is yours: above it, at night, out of town, on a poorly lit road, a moped <b>that has</b> a main beam uses it. "
        "It may be used alone or together with the dipped beam.",
        "El ciclomotor llega a <b>45 km/h</b>, así que el umbral de <b>40 km/h</b> te afecta: por encima, de noche, fuera de poblado y en vía mal iluminada, el ciclomotor <b>que la tenga</b> usa la luz de carretera. "
        "Puede usarse sola o junto con la de cruce."))
    B.append(E(
        "Never with the main beam", "Nunca con la luz de carretera",
        "When the vehicle is <b>stopped or parked</b>, and whenever it could <b>dazzle</b> anyone. In <b>town</b> and on <b>well-lit</b> roads the light to use is the dipped beam. "
        "Flashing between main and dipped beam is allowed only for the warnings the rules foresee (instead of the horn, even in town, in very short flashes and without dazzling).",
        "Con el vehículo <b>parado o estacionado</b> y siempre que pueda <b>deslumbrar</b>. En <b>poblado</b> y en vías <b>bien iluminadas</b> la luz que corresponde es la de cruce. "
        "Alternar carretera y cruce en ráfagas solo se permite para las advertencias previstas (en lugar del claxon, incluso en poblado, a intervalos muy cortos y sin deslumbrar).",
        pills_=[T("stopped: never", "parado: nunca"), T("> 40 km/h", "> 40 km/h")]))
    B.append(H3("3.3 By day", "3.3 De día"))
    B.append(E(
        "Motorcycles yes, mopeds no", "Motocicletas sí, ciclomotores no",
        "The dipped beam by day is compulsory for <b>motorcycles</b> on every road, and for <b>every vehicle</b> on a <b>reversible lane</b>, a <b>temporary extra lane</b> or a lane opened in the "
        "<b>opposite direction</b> to normal. A <b>moped</b> outside those lanes is <b>not obliged</b> to use it by day.",
        "La luz de cruce de día es obligatoria para las <b>motocicletas</b> en todas las vías, y para <b>todos los vehículos</b> en un <b>carril reversible</b>, un <b>carril adicional circunstancial</b> o un carril "
        "habilitado en <b>sentido contrario</b> al normal. El <b>ciclomotor</b>, fuera de esos carriles, <b>no está obligado</b> de día.",
        pills_=[T("reversible lane: all", "carril reversible: todos")]))
    B.append(BOX("key", "Switch it on anyway", "Enciéndela igualmente", [
        ("The dipped beam by day makes a small vehicle <b>visible</b> from much further away, in mirrors and to drivers turning across your path. It costs nothing.",
         "La luz de cruce de día hace <b>visible</b> a un vehículo pequeño desde mucho más lejos, en los retrovisores y para quien gira cruzándose contigo. No cuesta nada."),
        ("Many recent mopeds switch the headlamp on <b>automatically</b> with the engine: leave it that way.", "Muchos ciclomotores recientes encienden el faro <b>automáticamente</b> con el motor: déjalo así."),
    ]))
    B.append(H3("3.4 Fog, heavy rain, snow, smoke or dust", "3.4 Niebla, lluvia intensa, nieve, humo o polvo"))
    B.append(P(
        "When the weather or the surroundings <b>noticeably reduce visibility</b>, lights are compulsory <b>by day too</b>: position lights and the <b>front fog light</b> or the <b>dipped</b> or "
        "<b>main beam</b>. On a moped that means the <b>dipped beam</b>; in thick fog the main beam bounces back off the fog and blinds you.",
        "Cuando el tiempo o el entorno <b>reducen sensiblemente la visibilidad</b>, las luces son obligatorias <b>también de día</b>: las de posición y la <b>antiniebla delantera</b> o la de <b>cruce</b> o "
        "<b>carretera</b>. En un ciclomotor eso significa la <b>luz de cruce</b>; con niebla espesa la de carretera rebota en la niebla y te ciega."))
    B.append(TABLE(
        [T("Fog lights (vehicles fitted with them)", "Luces antiniebla (vehículos que las llevan)"), T("When", "Cuándo")],
        [
            [T("Front fog light", "Antiniebla delantera"), T("fog, heavy rain, snow, smoke or dust clouds — or a <b>narrow road</b> (carriageway 6.50 m or less) signed with a <b>series of bends</b>",
                                                             "niebla, lluvia intensa, nieve, nubes de humo o polvo, o una <b>vía estrecha</b> (calzada de 6,50 m o menos) señalizada con <b>sucesión de curvas</b>")],
            [T("Rear fog light", "Antiniebla trasera"), T("only when conditions are <b>especially bad</b>: thick fog, very heavy rain, heavy snow, dense dust or smoke",
                                                         "solo si las condiciones son <b>especialmente desfavorables</b>: niebla espesa, lluvia muy intensa, fuerte nevada, nubes densas de polvo o humo")],
        ],
        widths=["34%", "66%"],
    ))
    B.append(H3("3.5 Dazzle", "3.5 Deslumbramiento"))
    B.append(TABLE(
        [T("Switch from main beam to dipped…", "Cambia de carretera a cruce…"), T("Until…", "Hasta…")],
        [
            [T("as soon as you could dazzle an <b>oncoming</b> driver — even if they don’t dip", "en cuanto puedas deslumbrar a quien viene de <b>frente</b>, aunque él no cambie"),
             T("you have <b>passed</b> them", "<b>rebasarlo</b>")],
            [T("when you follow a vehicle whose driver could be dazzled <b>through the mirror</b>", "cuando sigues a un vehículo cuyo conductor pueda deslumbrarse <b>por el retrovisor</b>"),
             T("you are level with it when overtaking", "estar a su altura al adelantarlo")],
            [T("when you could dazzle users of <b>another road</b> (a railway, a parallel road)", "cuando puedas deslumbrar a usuarios de <b>otra vía</b> (ferrocarril, vía paralela)"),
             T("the risk is gone", "que desaparezca el riesgo")],
        ],
        widths=["64%", "36%"],
    ))
    B.append(FIG(overtake_dazzle, "Overtaking at night: when to dip and when you may switch back.", "Adelantar de noche: cuándo cruzar y cuándo volver a la de carretera."))
    B.append(FIG(curve_dazzle, "On a bend, the vehicle whose beam sweeps across the other lane dips first.", "En una curva, cruza primero aquel cuyo haz barre el otro carril."))
    B.append(FIG(dazzled_view, "If you are dazzled: look to the right edge, slow down, even stop.", "Si te deslumbran: mira al borde derecho, reduce, incluso detente."))
    B.append(E(
        "If you are dazzled", "Si te deslumbran",
        "Slow down as much as needed — <b>even to a stop</b> — so you don’t run into vehicles or pedestrians ahead. Look at the <b>right-hand edge</b> of the road, not at the lights.",
        "Reduce la velocidad lo necesario, <b>incluso hasta detenerte</b>, para no alcanzar a vehículos o peatones que vayan delante. Mira al <b>borde derecho</b> de la vía, no a las luces.",
        tip=("Dazzling others is a serious offence (200 €).", "Deslumbrar a otros es una infracción grave (200 €).")))
    B.append(FIG(beam_tilt, "A passenger or a load behind lifts the front: the beam rises and dazzles.", "Un pasajero o carga detrás levanta la parte delantera: el haz sube y deslumbra."))
    B.append(P(
        "With a <b>passenger</b> or a heavy <b>top case</b>, the rear sinks and the headlamp points higher. Adjust the headlamp (most mopeds have an adjusting screw) so the dipped beam stays on the road.",
        "Con <b>pasajero</b> o un <b>baúl</b> pesado, la parte trasera baja y el faro apunta más alto. Regula el faro (casi todos los ciclomotores tienen un tornillo de reglaje) para que la luz de cruce siga sobre la vía."))

    # ---------------------------------------------------------------- 4. stopped at night
    B.append(H2("4", "Stopped, parked or broken down", "Parado, estacionado o averiado"))
    B.append(TABLE(
        [T("Situation", "Situación"), T("Lights", "Luces")],
        [
            [T("Immobilised for any reason on the carriageway or shoulder, at night or in poor visibility", "Inmovilizado por cualquier motivo en calzada o arcén, de noche o con poca visibilidad"),
             T("<b>position lights</b> on", "<b>luces de posición</b> encendidas")],
            [T("Stopped or parked at night on a poorly lit <b>travesía</b> (a road through a town)", "Parado o estacionado de noche en una <b>travesía</b> mal iluminada"),
             T("position lights (or parking lights)", "luces de posición (o de estacionamiento)")],
            [T("Parked in a town street (not a travesía) whose lighting lets others see you in time", "Estacionado en una calle de poblado (no travesía) cuya iluminación permite verte a tiempo"),
             T("not compulsory", "no obligatorias")],
            [T("Immobilised in poor visibility (fog, heavy rain…)", "Inmovilizado con poca visibilidad (niebla, lluvia intensa…)"),
             T("<b>hazard lights</b> if fitted, and position lights", "<b>luz de emergencia</b> si la tiene, y las de posición")],
        ],
        widths=["62%", "38%"],
    ))
    B.append(P(
        "Before stopping or braking hard, warn with <b>repeated touches of the brake light</b> (or by moving your arm up and down), and use the <b>indicator</b> of the side you pull in to, if fitted. "
        "Never leave the main beam on with the vehicle stopped.",
        "Antes de detenerte o frenar con fuerza, avisa con <b>toques repetidos de la luz de freno</b> (o moviendo el brazo de arriba abajo) y usa el <b>intermitente</b> del lado hacia el que te apartas, si lo tiene. "
        "Nunca dejes la luz de carretera encendida con el vehículo parado."))

    # ---------------------------------------------------------------- 5. when lights fail
    B.append(H2("5", "When a light fails", "Si falla una luz"))
    B.append(E(
        "Weaker light than you need", "Luz más débil de la necesaria",
        "If a light breaks down on the way and cannot be repaired there, you may go on with a weaker one, but only at a speed that lets you <b>stop within the lit area</b>.",
        "Si una luz se avería en ruta y no puede repararse allí, puedes seguir con otra de menor intensidad, pero solo a una velocidad que te permita <b>detenerte dentro de la zona iluminada</b>.",
        pills_=[T("stop within what you see", "detenerte en lo que ves")]))
    B.append(P(
        "Whenever position lights are compulsory, the <b>rear number plate</b> must be lit too (on a moped that has a plate light). "
        "Riding without lights when they are needed, dazzling others, or leaving an immobilised vehicle unlit in poor visibility are <b>serious offences</b> (200 €).",
        "Siempre que las luces de posición sean obligatorias, también debe ir iluminada la <b>placa de matrícula</b> (en el ciclomotor que tenga esa luz). "
        "Circular sin luces cuando hacen falta, deslumbrar o dejar un vehículo inmovilizado sin luces con poca visibilidad son <b>infracciones graves</b> (200 €)."))

    # ---------------------------------------------------------------- 6. traps
    B.append(H2("6", "Classic exam traps", "Trampas clásicas del examen"))
    B.append(BOX("trap", "Read twice", "Lee dos veces", [
        ("Daytime dipped beam is compulsory for <b>motorcycles</b>, not for <b>mopeds</b> — except on reversible, temporary extra and contraflow lanes, where <b>everyone</b> uses it.",
         "La luz de cruce de día es obligatoria para <b>motocicletas</b>, no para <b>ciclomotores</b>, salvo en carriles reversibles, adicionales circunstanciales y en sentido contrario, donde la usan <b>todos</b>."),
        ("Main beam: above <b>40 km/h</b> on poorly lit interurban roads, never with the vehicle stopped, and only if the moped <b>has</b> one.", "Luz de carretera: a más de <b>40 km/h</b> en interurbanas mal iluminadas, nunca con el vehículo parado y solo si el ciclomotor la <b>tiene</b>."),
        ("In town at night: <b>dipped</b> beam even if the street is poorly lit.", "En poblado de noche: luz de <b>cruce</b> aunque la calle esté mal iluminada."),
        ("Tunnel: lights on <b>at any hour</b>, also at midday in summer.", "Túnel: luces <b>a cualquier hora</b>, también a mediodía en verano."),
        ("Dip for an oncoming driver <b>even if they don’t dip</b>; switch back only once you have passed them.", "Cruza ante quien viene de frente <b>aunque él no lo haga</b>; vuelve a la de carretera solo tras rebasarlo."),
        ("Dazzled: slow down, <b>even stop</b> — don’t flash back.", "Deslumbrado: reduce, <b>incluso detente</b>; no respondas con ráfagas."),
        ("Rear fog light (on vehicles that have it): only when conditions are <b>especially</b> bad, never just for a winding road.",
         "Antiniebla trasera (en los vehículos que la llevan): solo con condiciones <b>especialmente</b> desfavorables, nunca por una carretera con curvas."),
        ("Light failed: speed that lets you <b>stop within the lit area</b>.", "Luz averiada: velocidad que te permita <b>detenerte en la zona iluminada</b>."),
    ]))

    # ---------------------------------------------------------------- 7. numbers
    B.append(H2("7", "Key numbers on one page", "Números clave en una página"))
    B.append(TABLE(
        [T("Item", "Concepto"), T("Number", "Cifra")],
        [
            [T("Main beam compulsory above (poorly lit interurban road, if fitted)", "Luz de carretera obligatoria a más de (interurbana mal iluminada, si la tiene)"), T("40 km/h", "40 km/h")],
            [T("Poorly lit road: plate not readable at · dark vehicle not seen at", "Vía mal iluminada: matrícula ilegible a · vehículo oscuro no visible a"), T("10 m · 50 m", "10 m · 50 m")],
            [T("Narrow road for the front fog light", "Vía estrecha para la antiniebla delantera"), T("carriageway ≤ 6.50 m + bends sign", "calzada ≤ 6,50 m + señal de curvas")],
            [T("Rear reflectors on a light quadricycle", "Catadióptricos traseros en cuatriciclo ligero"), T("1 up to 1,000 mm wide · 2 if wider", "1 hasta 1.000 mm de ancho · 2 si es más ancho")],
            [T("Riding unlit in poor visibility · dazzling", "Circular sin luces con poca visibilidad · deslumbrar"), T("serious offence · 200 €", "infracción grave · 200 €")],
        ],
        widths=["62%", "38%"],
        cls="small",
    ))
    return B


# ------------------------------------------------------------------------------------------
QUIZ_IDS = ["eq1", "eq4", "nt1", "nt5", "mb2", "mb5", "dy1", "dy4", "fg2", "dz2", "st1", "fl1"]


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
    ("Reglamento General de Circulación (RD 1428/2003), arts. 98–107 (lights) and 109 (optical warnings) — consolidated text", "https://www.boe.es/buscar/act.php?id=BOE-A-2003-23514"),
    ("Reglamento General de Vehículos (RD 2822/1998), art. 21: lights and reflectors of mopeds and light quadricycles", "https://www.boe.es/buscar/act.php?id=BOE-A-1999-1826"),
    ("Real Decreto 465/2025 (BOE 17-06-2025): front fog light on narrow roads with bends (art. 106)", "https://www.boe.es/buscar/doc.php?id=BOE-A-2025-12199"),
    ("DGT, Fichas de seguimiento de la enseñanza de la conducción, Permiso AM (2023): the AM theory syllabus", "https://www.dgt.es/export/sites/web-DGT/.galleries/downloads/nuestros_servicios/para-colaboradores-y-empresas/autoescuelas/CUADERNILLO-FORMACION-DGT-AM.pdf"),
]

GLOSSARY = [
    ("alumbrado", "lights (lighting)"),
    ("luz de posición", "position light"),
    ("luz de cruce · de corto alcance", "dipped beam · low beam"),
    ("luz de carretera · de largo alcance", "main beam · high beam"),
    ("luz de freno · de frenado", "brake light"),
    ("intermitente · luz indicadora de dirección", "indicator"),
    ("luz de emergencia", "hazard lights"),
    ("luz de la placa de matrícula", "number-plate light"),
    ("catadióptrico", "reflector"),
    ("antiniebla delantera · trasera", "front · rear fog light"),
    ("luz de estacionamiento", "parking light"),
    ("faro", "headlamp"),
    ("reglaje del faro", "headlamp adjustment"),
    ("deslumbrar · deslumbramiento", "to dazzle · dazzle"),
    ("ráfaga", "flash (of the headlights)"),
    ("de la puesta a la salida del sol", "from sunset to sunrise"),
    ("vía suficientemente / insuficientemente iluminada", "well-lit / poorly lit road"),
    ("túnel · paso inferior", "tunnel · underpass"),
    ("carril reversible", "reversible lane"),
    ("carril adicional circunstancial", "temporary extra lane"),
    ("travesía", "stretch of an interurban road through a town"),
    ("inmovilizado", "immobilised (stopped, not by choice)"),
    ("avería", "breakdown"),
    ("homologado", "approved (type-approved)"),
]
