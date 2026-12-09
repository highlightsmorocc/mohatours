# -*- coding: utf-8 -*-
"""All Mohatours copy, EN + ES. Edit here, then run build.py."""

BRAND = "Mohatours"
WA = "212668561321"
WA_DISPLAY = "+212 668 561 321"
CITY = "Marrakech"

# ---------------------------------------------------------------- TOURS
TOURS = [
    {
        "key": "merzouga",
        "img": "merzouga.webp",
        "days": 3, "iso": "P3D",
        "slug": {"en": "3-day-marrakech-merzouga-desert-tour", "es": "tour-3-dias-marrakech-desierto-merzouga"},
        "title": {"en": "3-Day Marrakech to Merzouga Desert Tour", "es": "Tour de 3 días de Marrakech al desierto de Merzouga"},
        "card": {"en": "Erg Chebbi dunes, camel ride at sunset and a night in a Berber desert camp.",
                 "es": "Dunas de Erg Chebbi, paseo en camello al atardecer y noche en un campamento bereber."},
        "route": {"en": "Marrakech · Aït Ben Haddou · Dades · Merzouga", "es": "Marrakech · Aït Ben Haddou · Dades · Merzouga"},
        "tag": {"en": "Best seller", "es": "Más vendido"},
        "answer": {
            "en": "The 3-day Marrakech to Merzouga desert tour is a private trip that crosses the High Atlas, visits the kasbah of Aït Ben Haddou, the Dades and Todra gorges, and ends with a camel ride into the Erg Chebbi dunes and a night in a Berber camp. Pickup and drop-off at your riad or hotel in Marrakech.",
            "es": "El tour de 3 días de Marrakech a Merzouga es un viaje privado que cruza el Alto Atlas, visita la kasbah de Aït Ben Haddou, las gargantas del Dades y del Todra, y termina con un paseo en camello por las dunas de Erg Chebbi y una noche en un campamento bereber. Recogida y regreso en tu riad u hotel de Marrakech."},
        "itin": {
            "en": [("Marrakech – Tizi n'Tichka – Aït Ben Haddou – Dades Valley", "Morning pickup and drive over the Tizi n'Tichka pass (2,260 m). Guided visit of the UNESCO-listed ksar of Aït Ben Haddou, then on through Ouarzazate and the Valley of Roses to your hotel in the Dades Valley."),
                   ("Dades Gorges – Todra Gorges – Merzouga", "Short walk inside the Todra Gorges, lunch in Tinghir and continue to Merzouga. At sunset, camel ride into the Erg Chebbi dunes. Dinner, drums and an overnight in a Berber desert camp."),
                   ("Merzouga – Drâa Valley – Marrakech", "Sunrise over the dunes, breakfast and return by 4x4/minivan via the Drâa Valley and the Atlas. Arrival in Marrakech in the evening.")],
            "es": [("Marrakech – Tizi n'Tichka – Aït Ben Haddou – valle del Dades", "Recogida por la mañana y ruta por el puerto de Tizi n'Tichka (2.260 m). Visita guiada del ksar de Aït Ben Haddou (Patrimonio UNESCO) y continuación por Ouarzazate y el valle de las Rosas hasta el hotel en el valle del Dades."),
                   ("Gargantas del Dades – gargantas del Todra – Merzouga", "Paseo por las gargantas del Todra, almuerzo en Tinghir y llegada a Merzouga. Al atardecer, paseo en camello por las dunas de Erg Chebbi. Cena, tambores y noche en un campamento bereber."),
                   ("Merzouga – valle del Drâa – Marrakech", "Amanecer sobre las dunas, desayuno y regreso por el valle del Drâa y el Atlas. Llegada a Marrakech por la tarde-noche.")],
        },
    },
    {
        "key": "zagora",
        "img": "zagora.webp",
        "days": 2, "iso": "P2D",
        "slug": {"en": "2-day-marrakech-zagora-desert-tour", "es": "tour-2-dias-marrakech-desierto-zagora"},
        "title": {"en": "2-Day Marrakech to Zagora Desert Tour", "es": "Tour de 2 días de Marrakech al desierto de Zagora"},
        "card": {"en": "The shortest way to sleep in the Sahara: kasbahs, palm groves and a desert camp.",
                 "es": "La forma más corta de dormir en el Sáhara: kasbahs, palmerales y campamento."},
        "route": {"en": "Marrakech · Aït Ben Haddou · Drâa Valley · Zagora", "es": "Marrakech · Aït Ben Haddou · valle del Drâa · Zagora"},
        "tag": {"en": "Short trip", "es": "Escapada corta"},
        "answer": {
            "en": "The 2-day Zagora desert tour is the quickest way to experience a night in the Moroccan desert from Marrakech: High Atlas crossing, Aït Ben Haddou, the palm groves of the Drâa Valley, a camel ride and one night in a desert camp near Zagora.",
            "es": "El tour de 2 días a Zagora es la forma más rápida de vivir una noche en el desierto marroquí desde Marrakech: cruce del Alto Atlas, Aït Ben Haddou, los palmerales del valle del Drâa, paseo en camello y una noche en un campamento cerca de Zagora."},
        "itin": {
            "en": [("Marrakech – Aït Ben Haddou – Agdz – Zagora", "Drive over the Atlas, visit Aït Ben Haddou, lunch, then follow the Drâa Valley palm groves to Zagora. Camel ride at sunset to the camp, dinner and night under the stars."),
                   ("Zagora – Ouarzazate – Marrakech", "Sunrise, breakfast and return to Marrakech through Ouarzazate and the Tizi n'Tichka pass.")],
            "es": [("Marrakech – Aït Ben Haddou – Agdz – Zagora", "Cruce del Atlas, visita de Aït Ben Haddou, almuerzo y ruta por los palmerales del valle del Drâa hasta Zagora. Paseo en camello al atardecer, cena y noche bajo las estrellas."),
                   ("Zagora – Ouarzazate – Marrakech", "Amanecer, desayuno y regreso a Marrakech por Ouarzazate y el puerto de Tizi n'Tichka.")],
        },
    },
    {
        "key": "fes",
        "img": "fes-desert.webp",
        "days": 3, "iso": "P3D",
        "slug": {"en": "3-day-fes-to-marrakech-desert-tour", "es": "tour-3-dias-fez-marrakech-por-el-desierto"},
        "title": {"en": "3-Day Fes to Marrakech Desert Tour", "es": "Tour de 3 días de Fez a Marrakech por el desierto"},
        "card": {"en": "Cedar forests, Merzouga dunes and the gorges, ending in Marrakech.",
                 "es": "Bosques de cedros, dunas de Merzouga y gargantas, terminando en Marrakech."},
        "route": {"en": "Fes · Ifrane · Merzouga · Todra · Marrakech", "es": "Fez · Ifrane · Merzouga · Todra · Marrakech"},
        "tag": {"en": "One way", "es": "Solo ida"},
        "answer": {
            "en": "The 3-day Fes to Marrakech desert tour is a one-way private trip: Ifrane and the Middle Atlas cedar forest, a night in a Merzouga desert camp, the Todra and Dades gorges and Aït Ben Haddou, finishing at your accommodation in Marrakech.",
            "es": "El tour de 3 días de Fez a Marrakech por el desierto es un viaje privado de solo ida: Ifrane y el bosque de cedros del Atlas Medio, una noche en un campamento de Merzouga, las gargantas del Todra y del Dades y Aït Ben Haddou, terminando en tu alojamiento de Marrakech."},
        "itin": {
            "en": [("Fes – Ifrane – Midelt – Merzouga", "Pickup in Fes, stop in Ifrane and the cedar forest (Barbary macaques), lunch in Midelt and arrival in Merzouga for a sunset camel ride and desert camp night."),
                   ("Merzouga – Todra Gorges – Dades Valley", "Sunrise in the dunes, visit of the Todra Gorges and drive to the Dades Valley for the night."),
                   ("Dades – Ouarzazate – Aït Ben Haddou – Marrakech", "Valley of Roses, Ouarzazate, guided visit of Aït Ben Haddou and crossing of the High Atlas to Marrakech.")],
            "es": [("Fez – Ifrane – Midelt – Merzouga", "Recogida en Fez, parada en Ifrane y el bosque de cedros (monos de Berbería), almuerzo en Midelt y llegada a Merzouga para el paseo en camello y noche en campamento."),
                   ("Merzouga – gargantas del Todra – valle del Dades", "Amanecer en las dunas, visita de las gargantas del Todra y ruta al valle del Dades para dormir."),
                   ("Dades – Ouarzazate – Aït Ben Haddou – Marrakech", "Valle de las Rosas, Ouarzazate, visita guiada de Aït Ben Haddou y cruce del Alto Atlas hasta Marrakech.")],
        },
    },
    {
        "key": "ourika",
        "img": "ourika.webp",
        "days": 1, "iso": "PT9H",
        "slug": {"en": "ourika-valley-atlas-day-trip", "es": "excursion-valle-ourika-atlas"},
        "title": {"en": "Ourika Valley & Atlas Mountains Day Trip", "es": "Excursión al valle del Ourika y el Atlas"},
        "card": {"en": "Berber villages, waterfalls in Setti Fatma and lunch by the river.",
                 "es": "Pueblos bereberes, cascadas de Setti Fatma y almuerzo junto al río."},
        "route": {"en": "Marrakech · Ourika · Setti Fatma", "es": "Marrakech · Ourika · Setti Fatma"},
        "tag": {"en": "Day trip", "es": "Excursión de un día"},
        "answer": {
            "en": "The Ourika Valley day trip from Marrakech takes you about one hour into the High Atlas: a Berber house visit with mint tea, an argan cooperative, a walk to the Setti Fatma waterfalls and lunch by the river, back in Marrakech before evening.",
            "es": "La excursión al valle del Ourika desde Marrakech te lleva en una hora al Alto Atlas: visita a una casa bereber con té, cooperativa de argán, caminata hasta las cascadas de Setti Fatma y almuerzo junto al río, con regreso a Marrakech antes de la noche."},
        "itin": {
            "en": [("Marrakech – Ourika Valley – Setti Fatma – Marrakech", "Pickup at 9:00, drive into the Atlas foothills, Berber house and argan cooperative, guided walk to the waterfalls, free time for lunch and return around 18:00.")],
            "es": [("Marrakech – valle del Ourika – Setti Fatma – Marrakech", "Recogida a las 9:00, ruta hacia las faldas del Atlas, casa bereber y cooperativa de argán, caminata guiada a las cascadas, tiempo libre para almorzar y regreso hacia las 18:00.")],
        },
    },
    {
        "key": "essaouira",
        "img": "essaouira.webp",
        "days": 1, "iso": "PT11H",
        "slug": {"en": "essaouira-day-trip-from-marrakech", "es": "excursion-essaouira-desde-marrakech"},
        "title": {"en": "Essaouira Day Trip from Marrakech", "es": "Excursión a Essaouira desde Marrakech"},
        "card": {"en": "Atlantic ocean, blue boats, a UNESCO medina and argan trees with goats.",
                 "es": "Océano Atlántico, barcas azules, medina UNESCO y cabras en los arganes."},
        "route": {"en": "Marrakech · Argan route · Essaouira", "es": "Marrakech · ruta del argán · Essaouira"},
        "tag": {"en": "Day trip", "es": "Excursión de un día"},
        "answer": {
            "en": "The Essaouira day trip leaves Marrakech in the morning and reaches the Atlantic coast in about 2.5–3 hours, with stops on the argan route. You get free time in the UNESCO-listed medina, the fishing port and the beach before returning in the evening.",
            "es": "La excursión a Essaouira sale de Marrakech por la mañana y llega a la costa atlántica en unas 2,5–3 horas, con paradas en la ruta del argán. Tendrás tiempo libre en la medina (Patrimonio UNESCO), el puerto pesquero y la playa antes de regresar por la tarde."},
        "itin": {
            "en": [("Marrakech – Essaouira – Marrakech", "Pickup at 8:00, argan cooperative stop, arrival in Essaouira around 11:00, free time in the medina, port and ramparts, return to Marrakech around 19:00.")],
            "es": [("Marrakech – Essaouira – Marrakech", "Recogida a las 8:00, parada en una cooperativa de argán, llegada a Essaouira hacia las 11:00, tiempo libre en la medina, el puerto y las murallas, regreso a Marrakech hacia las 19:00.")],
        },
    },
    {
        "key": "ouzoud",
        "img": "ouzoud.webp",
        "days": 1, "iso": "PT10H",
        "slug": {"en": "ouzoud-waterfalls-day-trip", "es": "excursion-cascadas-de-ouzoud"},
        "title": {"en": "Ouzoud Waterfalls Day Trip", "es": "Excursión a las cascadas de Ouzoud"},
        "card": {"en": "The highest waterfalls in North Africa, olive groves and wild monkeys.",
                 "es": "Las cascadas más altas del norte de África, olivos y monos salvajes."},
        "route": {"en": "Marrakech · Azilal · Ouzoud", "es": "Marrakech · Azilal · Ouzoud"},
        "tag": {"en": "Day trip", "es": "Excursión de un día"},
        "answer": {
            "en": "The Ouzoud waterfalls day trip from Marrakech visits the 110-metre falls in the Middle Atlas, about 2.5–3 hours away. You walk down through olive groves, can take a boat to the foot of the falls and see Barbary macaques.",
            "es": "La excursión a las cascadas de Ouzoud desde Marrakech visita los saltos de 110 metros del Atlas Medio, a unas 2,5–3 horas. Bajarás entre olivos, podrás subir a una barca al pie de la cascada y ver monos de Berbería."},
        "itin": {
            "en": [("Marrakech – Ouzoud – Marrakech", "Pickup at 8:00, drive to the Middle Atlas, guided walk around the falls, optional boat ride, lunch with a view and return in the late afternoon.")],
            "es": [("Marrakech – Ouzoud – Marrakech", "Recogida a las 8:00, ruta al Atlas Medio, paseo guiado alrededor de las cascadas, barca opcional, almuerzo con vistas y regreso a media tarde.")],
        },
    },
]

INCLUDED = {
    "en": ["Private air-conditioned vehicle", "English/Spanish-speaking driver", "Pickup and drop-off at your riad or hotel", "Fuel and tolls"],
    "es": ["Vehículo privado con aire acondicionado", "Conductor de habla española/inglesa", "Recogida y regreso en tu riad u hotel", "Combustible y peajes"],
}
INCLUDED_MULTI = {
    "en": ["Hotel and desert camp accommodation", "Breakfasts and dinners", "Camel ride in the dunes"],
    "es": ["Alojamiento en hotel y campamento en el desierto", "Desayunos y cenas", "Paseo en camello por las dunas"],
}
EXCLUDED = {
    "en": ["Lunches and drinks", "Local guides' fees at monuments (optional)", "Tips"],
    "es": ["Almuerzos y bebidas", "Guías locales en los monumentos (opcional)", "Propinas"],
}

# ---------------------------------------------------------------- FAQ
FAQ = {
    "en": [
        ("Are Mohatours trips private?", "Yes. Every tour is private: only you and your group travel with your driver, and the itinerary can be adapted to your pace."),
        ("How much does a Morocco desert tour cost?", "Price depends on the number of travellers, the season and the type of camp. Send us your dates on WhatsApp and we reply with a clear quote, usually within a few hours."),
        ("Where does the tour start?", "We pick you up at your riad or hotel in Marrakech (or Fes for the Fes–Marrakech route). If your riad is inside the medina, we meet you at the nearest car access point."),
        ("What is the best time to visit the Sahara?", "October to May is the most comfortable season. Summer is very hot during the day, and December–January nights in the desert are cold, so bring warm layers."),
        ("Can I customise the itinerary?", "Of course. Tell us how many days you have and what you want to see, and we build a private route for you: desert, Atlas Mountains, imperial cities or coast."),
        ("How do I book?", "Message us on WhatsApp or use the booking form. We confirm availability, the price and the pickup time before anything is booked."),
    ],
    "es": [
        ("¿Los viajes de Mohatours son privados?", "Sí. Todos los tours son privados: solo viajas tú y tu grupo con tu conductor, y el itinerario se adapta a vuestro ritmo."),
        ("¿Cuánto cuesta un tour por el desierto de Marruecos?", "El precio depende del número de viajeros, la temporada y el tipo de campamento. Envíanos tus fechas por WhatsApp y te respondemos con un presupuesto claro, normalmente en pocas horas."),
        ("¿Dónde empieza el tour?", "Te recogemos en tu riad u hotel de Marrakech (o de Fez para la ruta Fez–Marrakech). Si tu riad está dentro de la medina, quedamos en el acceso para coches más cercano."),
        ("¿Cuál es la mejor época para ir al Sáhara?", "De octubre a mayo es la temporada más agradable. En verano hace mucho calor de día, y en diciembre–enero las noches en el desierto son frías: lleva ropa de abrigo."),
        ("¿Puedo personalizar el itinerario?", "Por supuesto. Dinos cuántos días tienes y qué quieres ver, y diseñamos una ruta privada para ti: desierto, Atlas, ciudades imperiales o costa."),
        ("¿Cómo reservo?", "Escríbenos por WhatsApp o usa el formulario de reserva. Confirmamos disponibilidad, precio y hora de recogida antes de reservar nada."),
    ],
}

# ---------------------------------------------------------------- UI STRINGS
T = {
    "en": {
        "nav": [("home", "Home"), ("tours", "Tours"), ("about", "About"), ("faq", "FAQ"), ("contact", "Contact")],
        "skip": "Skip to content", "menu": "Open menu", "book": "Book on WhatsApp", "plan": "Plan my trip",
        "view": "View tour", "days": "days", "day": "day", "private": "Private tour", "from_city": "From Marrakech",
        "price_req": "Price on request", "home_crumb": "Home",
        "f_about": "Private Morocco tours from Marrakech: Sahara desert trips, Atlas Mountains and day excursions with local drivers.",
        "f_pages": "Pages", "f_tours": "Popular tours", "f_contact": "Contact", "f_rights": "All rights reserved.",
        "wa_msg": "Hello Mohatours, I would like information about a tour.",
    },
    "es": {
        "nav": [("home", "Inicio"), ("tours", "Tours"), ("about", "Nosotros"), ("faq", "Preguntas"), ("contact", "Contacto")],
        "skip": "Saltar al contenido", "menu": "Abrir menú", "book": "Reservar por WhatsApp", "plan": "Planear mi viaje",
        "view": "Ver tour", "days": "días", "day": "día", "private": "Tour privado", "from_city": "Desde Marrakech",
        "price_req": "Precio a consultar", "home_crumb": "Inicio",
        "f_about": "Tours privados por Marruecos desde Marrakech: viajes al desierto del Sáhara, montañas del Atlas y excursiones de un día con conductores locales.",
        "f_pages": "Páginas", "f_tours": "Tours populares", "f_contact": "Contacto", "f_rights": "Todos los derechos reservados.",
        "wa_msg": "Hola Mohatours, quisiera información sobre un tour.",
    },
}
