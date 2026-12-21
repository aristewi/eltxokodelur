# Contenido de El Txoko de Lur, copiado de la web de Google Sites (diciembre 2026).
# Cada página: ruta -> dict. Las fotos se buscan en site/img/<clave>.jpg

FORM_AMIDOGS = "https://forms.gle/P63D8u55SDHj3May8"
FORM_EMPRESA = "https://forms.gle/UqvwLKbSY4JLEdfs8"
FORM_CONTACTO = "https://docs.google.com/forms/d/e/1FAIpQLSdi1_2wQatnzOuFdVW3YIojh-kdEKF_z9m_aEEQLGoMXvLTtQ/viewform"
INSTAGRAM = "https://www.instagram.com/lurthebluemerle/"

def maps(q):
    from urllib.parse import quote
    return "https://www.google.com/maps/search/?api=1&query=" + quote(q)

PAGES = {}

# ---------------- DOGFRIENDLY ----------------
PAGES["dogfriendly"] = dict(
    kind="index", title="¿Dónde hemos estado de visita?", kicker="DOGFRIENDLY",
    note="siempre con correa", photo="dogfriendly",
    groups=[
        ("ESPAÑA", [
            ("Euskadi", "Gipuzkoa · Donostia · Hondarribia · Oiartzun · Irún", "dogfriendly/euskadi"),
            ("Navarra", "Foz de Lumbier", "dogfriendly/navarra"),
        ]),
        ("FUERA DE ESPAÑA", [
            ("Andorra", "Juberri · Ordino · La Massana", "dogfriendly/andorra"),
            ("Francia", "Hendaya · Sare", "dogfriendly/francia"),
        ]),
    ],
    soon=["Vall d'Aran", "Asturias", "Andalucía", "Salamanca", "Portugal"],
)

PAGES["dogfriendly/euskadi"] = dict(
    kind="hub", title="Euskadi", photo="euskadi",
    intro=[
        "Euskadi se encuentra en el norte de España y al sur de Francia. Está compuesto por tres territorios históricos: Araba, Bizkaia y Gipuzkoa. En este último es donde yo vivo.",
        "Los requisitos para viajar a Euskadi no son estrictos: como para ir a cualquier otra comunidad, el perro deberá estar vacunado de la rabia y con la cartilla o el pasaporte al día.",
    ],
    children=[("Gipuzkoa", "Donostia · Hondarribia · Oiartzun · Irún", "dogfriendly/euskadi/gipuzkoa")],
    soon=["Araba", "Bizkaia"],
)

PAGES["dogfriendly/euskadi/gipuzkoa"] = dict(
    kind="hub", title="Gipuzkoa", kicker="EUSKADI", photo="gipuzkoa",
    intro=["Nuestra casa. Aquí tenemos los rincones que mejor conocemos, porque son los de todos los días."],
    children=[
        ("Donostia – San Sebastián", "Restauración · Playas", "dogfriendly/euskadi/gipuzkoa/donostia-san-sebastian"),
        ("Hondarribia", "Rutas · Playas", "dogfriendly/euskadi/gipuzkoa/hondarribia"),
        ("Oiartzun", "Minas de Arditurri", "dogfriendly/euskadi/gipuzkoa/oiartzun"),
        ("Irún", "Restauración", "dogfriendly/euskadi/gipuzkoa/irun"),
    ],
    soon=["Hernani"],
)

PAGES["dogfriendly/euskadi/gipuzkoa/donostia-san-sebastian"] = dict(
    kind="hub", title="Donostia", subtitle="San Sebastián", kicker="GIPUZKOA", photo="donostia",
    intro=[
        "Donostia-San Sebastián es una ciudad costera que hace funciones de capital de la provincia de Gipuzkoa. Esta maravillosa ciudad está a escasos 20 km de la frontera con Francia.",
        "Las actividades en la ciudad son variadas, pero las más conocidas por los turistas son el monte Igueldo, la bahía de la Concha, el Peine del Viento, el Palacio de Miramar, los pintxos de la parte vieja… Aparte de estos sitios tan turísticos, vamos a haceros llegar una Donostia especial y diferente, fuera del canon turístico.",
        "¿A qué esperas a conocerla con nosotros?",
    ],
    children=[
        ("¿Dónde comer?", "Restauración", "dogfriendly/euskadi/gipuzkoa/donostia-san-sebastian/restauracion"),
        ("Playas", "Del 1 de octubre al 31 de mayo", "dogfriendly/euskadi/gipuzkoa/donostia-san-sebastian/playas"),
    ],
    map="Donostia-San Sebastián",
)

PAGES["dogfriendly/euskadi/gipuzkoa/donostia-san-sebastian/restauracion"] = dict(
    kind="detail", title="¿Dónde comer?", kicker="DONOSTIA – SAN SEBASTIÁN", section="BAR & RESTAURANTES",
    entries=[
        dict(title="Baluarte", link=("Reservar mesa", "https://baluarte-donostia.negocio.site/"), photo="donostia-baluarte",
             map="Baluarte bar restaurante Donostia",
             paras=[
                "Es un bar restaurante bastante selecto y relajante, situado al inicio del Paseo Nuevo desde el puente de María Cristina. Está frente al museo San Telmo, en el corazón de la parte vieja donostiarra.",
                "Es de esos sitios que no te dan para nada la sensación de ser dogfriendly, pero sí señores, ¡lo es!",
                "El trato que le dieron a Lur fue muy bueno: le trajeron un cuenco de agua y a su vez nos ofrecieron un cuenco para poner el pienso. Una de las camareras hasta le dio chuches.",
                "Los platos son bastante selectos, pero no caros teniendo en cuenta en qué parte de la ciudad te encuentras. También se puede ir a desayunar y tienen terraza.",
             ]),
        dict(title="La Mejillonera", link=("Ver web", "https://cerveceriaslamejillonera.com/"), photo="donostia-mejillonera",
             map="La Mejillonera Donostia",
             paras=[
                "Uno de los lugares más emblemáticos de la parte vieja donostiarra.",
                "Como bien dice el nombre, sirven mejillones, calamares y su especialidad, las bravas. ¡Ojo! Las salsas son un poquito picantes, pero también se pueden pedir sin picante. Y qué mejor para acompañar esta comida que una cerveza fresquita.",
                "Esta cervecería también tiene comida para llevar.",
                "Es un lugar petfriendly, donde los perros somos bienvenidos. La única condición que nos pusieron al entrar fue: «Mientras que no me muerda, puede pasar».",
                "No es un local grande, es un pasillo estrecho que en verano y en épocas festivas suele estar abarrotado. Nosotros, para que no hubiera tanta gente, nos pusimos en la entrada, así si me sentía agobiado podíamos salir con facilidad a la calle.",
                "Como dato curioso, cuando piden la ración a la cocina pegan un buen grito, con lo que me quedé mirando al camarero con cara de situación.",
             ]),
    ],
)

PAGES["dogfriendly/euskadi/gipuzkoa/donostia-san-sebastian/playas"] = dict(
    kind="detail", title="Playas", kicker="DONOSTIA – SAN SEBASTIÁN",
    badge=("PERROS PERMITIDOS", "Del 1 de octubre al 31 de mayo"),
    entries=[
        dict(title="La Concha", sub="El sitio más turístico de San Sebastián", photo="donostia-concha", note="con Santa Clara de fondo",
             paras=[
                "La kilométrica playa de la Concha es la más famosa de San Sebastián y tiene un encanto especial. Es el mejor sitio para sacar fotos de postal, con la isla de Santa Clara en medio del mar. A la derecha está el monte Urgull y a la izquierda el parque de atracciones de Igeldo.",
                "La icónica barandilla de la Concha recorre la playa desde el Ayuntamiento o el Club Náutico hasta La Perla. Hace un tiempo subastaron partes de esta barandilla: ¿habrá algún afortunado por aquí que tenga un trocito?",
             ]),
        dict(title="Zurriola", sub="La playa surfera por excelencia", photo="donostia-zurriola", note="entre surfistas",
             paras=[
                "Es la playa surfera por excelencia de la capital. Está justo al lado del monte Ulía, a cuyos pies termina la playa. La mayoría de la gente que viene aquí es amante del surf.",
                "Está cerca del Hotel María Cristina y del Kursaal, donde cada septiembre se celebra el Zinemaldi. No es la mejor playa para llevar a tu perro, porque hay muchos surfistas todo el año.",
             ]),
        dict(title="Ondarreta", sub="Nuestra playa favorita", photo="donostia-ondarreta", note="nuestra favorita",
             paras=[
                "Cuando podemos bajar a la playa, esta es la que más nos gusta. Aparcar es cómodo y barato, y está cerca de la playa.",
                "Está a la derecha de la Concha, así que las vistas son bastante parecidas, pero con menos turistas. Es ideal para los perros: está protegida por el monte Igeldo y a los pies del Palacio de Miramar, que la separa de la Concha.",
                "Además, si seguimos bordeando la playa bajo el monte Igeldo, llegamos al paseo que lleva hasta el Peine del Viento.",
             ]),
    ],
)

PAGES["dogfriendly/euskadi/gipuzkoa/hondarribia"] = dict(
    kind="hub", title="Hondarribia", kicker="GIPUZKOA", photo="hondarribia",
    intro=[
        "Hondarribia está a unos 25 km del centro de San Sebastián. Su parte vieja de estilo medieval da ese toque a esta bella ciudad y, junto con su gastronomía, la convierte en un lugar atractivo para el turista.",
        "Aunque digan que es el de San Sebastián, el aeropuerto está en Hondarribia, así que más fácil de llegar no se puede.",
        "Está en la bahía de Txingudi, que abarca Irun, Hendaya (Francia) y Hondarribia. Aquí también empieza (o termina) el Pirineo: el monte Jaizkibel protege la ciudad.",
        "Las zonas más conocidas son el barrio de la Marina y la parte vieja. Es un pueblo pesquero en el que se puede ver a mujeres cosiendo redes, donde se come muy, muy bien y, sobre todo, donde se puede pasear y gozar de la playa cuando nos dejan.",
        "Es la ciudad donde vivo actualmente, así que vamos a explorar cada esquina, cada txoko donde nos dejen estar.",
    ],
    children=[
        ("Playas", "Los Frailes · Kai Zaharra · Playa de Hondarribia", "dogfriendly/euskadi/gipuzkoa/hondarribia/playas"),
        ("Rutas", "Padura de Txingudi · Ermita de Guadalupe", "dogfriendly/euskadi/gipuzkoa/hondarribia/rutas"),
    ],
    map="Hondarribia",
)

PAGES["dogfriendly/euskadi/gipuzkoa/hondarribia/rutas"] = dict(
    kind="detail", title="Rutas", kicker="HONDARRIBIA",
    entries=[
        dict(title="Padura de Txingudi", sub="Las «marismas», como se le llama comúnmente a esta zona", photo="hondarribia-txingudi",
             map="Plaiaundi Txingudi",
             paras=[
                "Es una ruta sencilla, de una hora aproximadamente (ida y vuelta), que nos lleva entre las diferentes marismas que rodean este paisaje.",
                "A las faldas de Jaizkibel nos encontraremos con marismas de diferentes tamaños, en las que no se recomienda salir del camino marcado: es un terreno fangoso y con bastante fauna silvestre.",
                "Si te gusta comer moras, puede ser tu próximo destino, pero ten cuidado dónde pisas para cogerlas.",
                "Es un lugar donde puedes meter a la mascota en el agua sin peligro. En el paseo puedes encontrarte patos, pero no os preocupéis, que enseguida se apartan y se van al agua. Podréis llevarlo suelto siempre que la mascota haga caso: aunque un cartel diga que hay que llevarlo atado, si es educado la gente no dice nada.",
                "Hay huertas en el camino y, si os apetece, podéis hablar con el «casero», que os venderá lo que tenga de temporada.",
             ]),
        dict(title="Ermita Ama Guadalupekoa", sub="La patrona de Hondarribia, en la ladera de Jaizkibel", photo="hondarribia-guadalupe",
             map="Santuario de Guadalupe Hondarribia",
             paras=[
                "En la ladera del monte Jaizkibel se encuentra la Virgen de Guadalupe, patrona de Hondarribia.",
                "Es de fácil acceso: se puede subir en coche o caminando. Si elegimos caminar, tenemos dos opciones.",
                "Una es rodear el monte Jaizkibel por la zona de las calas, empezando por el faro de Higer. Son unas dos horas. Detrás del camping de Higer hay un camino señalizado, donde dejaremos a mano derecha la depuradora de aguas de la zona. Pasado ese punto, seguiremos el camino de Talaia hasta llegar arriba.",
                "La otra es salir desde el barrio de Muliate en dirección a Jaizkibel, por su ladera. Es la opción más sencilla.",
                "El santuario de Guadalupe se ve desde toda la bahía de Txingudi (Hendaya, Hondarribia e Irun) y está a 545 m de altitud.",
                "Cada 8 de septiembre se celebra una romería, tradicionalmente de pescadores en cumplimiento de un voto a la Virgen, con elementos del mar como barcos o indumentaria.",
                "Ese mismo día se celebra el Alarde de Hondarribia: tras recorrer las calles de la ciudad, las compañías suben al santuario a celebrar la romería y hacer la descarga en honor a la Virgen, conmemorando la victoria contra las tropas francesas en 1638.",
             ]),
    ],
)

PAGES["dogfriendly/euskadi/gipuzkoa/hondarribia/playas"] = dict(
    kind="detail", title="Playas", kicker="HONDARRIBIA",
    entries=[
        dict(title="Playa de los Frailes", sub="Dogfriendly los 365 días del año", photo="hondarribia-frailes",
             map="Playa de los Frailes Hondarribia",
             paras=[
                "Es una cala a las faldas del monte Jaizkibel, en la zona del faro de Higer.",
                "Podríamos decir que es el punto más lejano del centro de la ciudad, y también donde acaba o empieza el monte Jaizkibel, según cómo se quiera ver.",
                "Es una cala dogfriendly los 365 días del año, con un acceso bastante farragoso, sobre todo si ha llovido. El camino es estrecho y, para no molestar al resto, se recomienda llevar al perro atado. Se llega pasado el puerto de Hondarribia, siguiendo los carteles del camping Faro de Higer.",
                "Esta «playa» no es de arena sino de piedras, así que hay que tener especial cuidado al pisar para no lesionarse.",
             ]),
        dict(title="Kai Zaharra", sub="Dos mini playas frente a Hendaya", photo="hondarribia-kai-zaharra",
             map="Kai Zaharra Hondarribia",
             paras=[
                "Muchos no la considerarán una playa, pero creo que es donde mejor encaja. Son dos especies de mini playas en el centro de Hondarribia, desde donde se ve la bahía de Txingudi.",
                "Si nos situamos en esta playa y levantamos la mirada, tendremos enfrente el puerto de Hendaya, en Francia.",
                "Es una zona dogfriendly los 365 días del año, pero el perro siempre debe ir atado y controlado por su dueño.",
             ]),
        dict(title="Playa de Hondarribia", sub="Solo en temporada de invierno", photo="hondarribia-playa",
             map="Playa de Hondarribia",
             paras=[
                "La playa principal de Hondarribia es la que está al lado del paseo marítimo, junto a uno de los amarres de barcos de la ciudad.",
                "Los perros solo pueden disfrutarla en temporada de invierno; el resto del año está totalmente prohibido el acceso con ellos.",
                "Para llegar, hay que seguir los carteles de la playa o del faro de Higer.",
             ]),
    ],
)

PAGES["dogfriendly/euskadi/gipuzkoa/oiartzun"] = dict(
    kind="hub", title="Oiartzun", kicker="GIPUZKOA", photo="oiartzun",
    children=[("Minas de Arditurri", "Vía verde · 12 km", "dogfriendly/euskadi/gipuzkoa/oiartzun/minas-de-arditurri")],
    map="Oiartzun",
)

PAGES["dogfriendly/euskadi/gipuzkoa/oiartzun/minas-de-arditurri"] = dict(
    kind="detail", title="Minas de Arditurri", kicker="OIARTZUN",
    lead="La vía verde de Arditurri, en Oiartzun, es exclusiva para peatones y ciclistas, y pasa por el barrio de Ergoien.",
    entries=[
        dict(title="La vía verde", sub="Unos 12 km · 2 h 30 min (solo la ida)", photo="arditurri-via",
             paras=[
                "Empieza entre Errenteria y Lezo y, siguiendo el río Oiartzun, llega a los pies de Peñas de Aia, donde está la meta: las minas de Arditurri.",
                "Este bidegorri está integrado en la naturaleza y muy transitado, así que lo mejor es llevar a los animales atados.",
                "Se recomienda empezar por la mañana, porque son unos 12 km: dependiendo del ritmo, unas 2 horas y 30 minutos. Recordad: solo la ida…",
                "Merece la pena ir. Es un buen ejercicio para el animal y lo pasará genial.",
                "Durante el recorrido hay zonas de descanso, agua y restaurantes para recuperar fuerzas o simplemente comer en un paisaje poco habitual.",
             ]),
        dict(title="Las minas", sub="La meta de la ruta", photo="arditurri-minas", map="Minas de Arditurri",
             paras=[
                "Las minas de Arditurri son un antiguo complejo minero y, en nuestro caso, la meta de la ruta.",
                "Están en la ladera de Peñas de Aia. Se han explotado en varias épocas porque la zona es rica en minerales, y por eso hay unos 15 km de galerías abiertas y varias minas a cielo abierto.",
             ]),
    ],
)

PAGES["dogfriendly/euskadi/gipuzkoa/irun"] = dict(
    kind="hub", title="Irún", kicker="GIPUZKOA", photo="irun",
    children=[("¿Dónde comer?", "Restauración", "dogfriendly/euskadi/gipuzkoa/irun/restauracion")],
    map="Irun",
)

PAGES["dogfriendly/euskadi/gipuzkoa/irun/restauracion"] = dict(
    kind="detail", title="¿Dónde comer?", kicker="IRÚN", section="BAR & RESTAURANTES",
    entries=[
        dict(title="Don Jabugo", photo="irun-don-jabugo", map="Don Jabugo Irun",
             paras=[
                "En la misma plaza del Ensanche, en el corazón de Irún, está este bar de pintxos y platos combinados de calidad.",
                "Los perros pueden estar dentro y fuera del local, siempre atados y controlados. El dueño es muy amable y cariñoso con los animales.",
                "La comida es casera, hecha con productos locales. No pidáis de más si no queréis salir rodando.",
                "Los empleados son muy amables y atentos; algunos días encontraréis a los propios dueños atendiendo o cocinando.",
                "Relación calidad-precio muy buena.",
             ]),
    ],
)

PAGES["dogfriendly/navarra"] = dict(
    kind="hub", title="Navarra", photo="navarra",
    intro=[
        "La Comunidad Foral de Navarra está en el norte y hace frontera con Gipuzkoa, Araba y el País Vasco francés, entre otros.",
        "Su capital, como todos sabemos, es Pamplona (Iruña), donde cada 7 de julio se celebra el día grande, San Fermín. La fiesta dura aproximadamente una semana desde que se lanza el chupinazo en la plaza consistorial. Cada día, los toros de las diferentes ganaderías corren por las calles de Pamplona hasta la plaza de toros.",
        "Por si hubiera algún despistado: para entrar en la Comunidad Foral, el perro debe estar vacunado de la rabia, llevar microchip y tener la cartilla en vigor y actualizada.",
    ],
    children=[("Foz de Lumbier", "Ruta fácil para toda la familia", "dogfriendly/navarra/foz-de-lumbier")],
    map="Navarra",
)

PAGES["dogfriendly/navarra/foz-de-lumbier"] = dict(
    kind="detail", title="Foz de Lumbier", kicker="NAVARRA",
    entries=[
        dict(title="La ruta", sub="Menos de una hora · camino ancho y llano", photo="lumbier", map="Foz de Lumbier",
             paras=[
                "La Foz de Lumbier es una ruta de senderismo muy sencilla y para toda la familia. El paseo no lleva más de una hora.",
                "Está en la comarca de Sangüesa, a una media hora de Pamplona. Es una garganta estrecha en la que estaremos rodeados de aves salvajes.",
                "Es muy fácil y apta para todas las edades: el camino es ancho y llano.",
                "Después de dejar el coche en el aparcamiento, solo hay que seguir los carteles y enseguida empiezan las panorámicas y las gargantas que nos acompañarán por el camino.",
                "Al dejar el mirador encontraremos dos túneles de roca, que eran de la antigua línea de ferrocarril. Importante: llevad linterna para no chocaros, porque dentro no hay luz.",
                "El aparcamiento cuesta 3 € por vehículo. Fuera de horario es gratis, y también fuera de temporada (de mediados de diciembre a Semana Santa).",
             ]),
    ],
)

PAGES["dogfriendly/andorra"] = dict(
    kind="hub", title="Andorra", subtitle="Principat d'Andorra", photo="andorra",
    intro=[
        "El Principado de Andorra está entre Francia y España, y se puede entrar desde ambos países. La entrada es libre (agosto de 2021): no hace falta pasaporte ni visado, aunque sí hay que pasar una aduana.",
        "Para ir con perro hay que llevar esta documentación:",
    ],
    bullets=[
        "Pasaporte: es un documento como la cartilla, pero válido para viajar a cualquier país. En él figuran la procedencia del animal, dónde lleva el chip, el domicilio y los datos del dueño, además de las vacunas, collares o pastillas antiparasitarias, etc.",
        "Vacuna de la rabia: como para casi todos los países o comunidades autónomas de España, el animal debe estar vacunado antes de entrar.",
        "Si lleva algún antiparasitario, como el Seresto, debe constar en el pasaporte y estar sellado por tu veterinario.",
    ],
    extra=[("Tiendas y centros comerciales",
            "Andorra es un país muy dogfriendly en el sector privado: el perro es admitido en todos los establecimientos excepto en la cadena Olympia, en los supermercados y en muy pocas cafeterías (donde solo puede estar en la terraza).")],
    children=[
        ("Juberri", "Jardines de Juberri", "dogfriendly/andorra/juberri"),
        ("Ordino", "Mirador Solar · Lacs de Tristaina · La Coma", "dogfriendly/andorra/ordino"),
        ("La Massana", "Camí Ral", "dogfriendly/andorra/la-massana"),
    ],
    map="Andorra",
)

PAGES["dogfriendly/andorra/juberri"] = dict(
    kind="detail", title="Juberri", kicker="ANDORRA",
    entries=[
        dict(title="Jardines de Juberri", sub="A 1275 metros de altitud", photo="juberri", map="Jardins de Juberri",
             paras=[
                "Los jardines de Juberri están en el pequeño pueblo de Juberri, en lo alto de la montaña, a 1275 metros de altitud, en la parroquia de Sant Julià de Lòria.",
                "Es un jardín muy agradable y muy bien cuidado (esperemos que siga así aunque aumenten las visitas). Para ir con niños es un lugar espectacular, donde pueden correr de una figura a otra sin miedo. También es petfriendly: admiten animales, que deben ir atados para poder disfrutar de las esculturas.",
             ]),
        dict(title="Lugares", photo="juberri-lugares",
             paras=["Nos encontraremos con la Estatua de la Libertad o con la torre Eiffel."]),
        dict(title="Dinosaurios", photo="juberri-dinosaurios",
             paras=["Una zona para niños y para los que no lo son tanto. Como indica el nombre, es una zona para observar diferentes dinosaurios."]),
        dict(title="Animales", photo="juberri-animales",
             paras=[
                "La zona de los animales es muy variada: en cualquier esquina te puedes encontrar uno. Tened mucho cuidado, ¡que igual alguno os muerde!",
                "En el jardín también hay un belén y los Reyes Magos de Oriente.",
                "No todos los animales son de mentira: también recibiréis la visita de un gato y un perro. No os asustéis, están acostumbrados a la gente. Son de la primera casa de la entrada de los jardines.",
             ]),
    ],
)

PAGES["dogfriendly/andorra/ordino"] = dict(
    kind="hub", title="Ordino", subtitle="Ordino-Arcalís", kicker="ANDORRA", photo="ordino",
    children=[
        ("Mirador Solar", "Frontera con Francia", "dogfriendly/andorra/ordino/mirador-solar"),
        ("Lacs de Tristaina", "Tres lagos y uno escondido", "dogfriendly/andorra/ordino/lacs-de-tristaina"),
    ],
    extra=[("La Coma",
            "Da igual si subimos andando o en telecabina: nos encontraremos con La Coma, un restaurante a 2220 metros de altitud donde se puede comer, tomar algo o simplemente descansar.\n"
            "¡Ojo! No admiten mascotas en el interior, pero tiene una terraza bastante grande para disfrutar de las vistas.\n"
            "Los aseos son libres y están bien cuidados.\n"
            "Tienen wifi gratis y, he de decir, de los pocos gratuitos que va como un tiro.")],
    extra_photo="ordino-la-coma",
    map="Ordino Arcalís",
)

PAGES["dogfriendly/andorra/ordino/mirador-solar"] = dict(
    kind="detail", title="Mirador Solar", kicker="ORDINO",
    lead="El Mirador Solar está en lo más alto de Ordino, rodeado de picos.",
    entries=[
        dict(title="Cómo subir", photo="mirador-subida", map="Mirador Solar de Tristaina",
             paras=[
                "Hay dos formas de subir. Andando: rodeando primero los lagos de Tristaina o subiendo en telecabina y, una vez en La Coma, por el tramo más amable. O en telecabina y después en telesilla, que en verano de 2021 costaba 14 € por persona.",
                "Una vez arriba, antes del mirador hay una recta con dos mapas que indican los picos de alrededor y un poste que marca la frontera entre Francia y Andorra.",
             ]),
        dict(title="El mirador", photo="mirador-plataforma", video="_HttRPZb4MM",
             paras=[
                "Siguiendo el camino marcado llegaremos al Mirador Solar, nuestro objetivo desde el inicio de la cuesta.",
                "Al acercarnos hay que ir con cuidado (si hace viento, mucho más): hay unas tres «escaleras» para llegar a la entrada. El mirador es una plataforma circular construida por un arquitecto vizcaíno.",
                "La plataforma se mueve, así que no es un sitio para correr ni pisar fuerte, porque hace temblar la estructura.",
                "Las vistas desde arriba son impresionantes: se ven los picos cercanos y los lagos de Tristaina, que seguramente habréis visitado en la subida.",
             ]),
    ],
)

PAGES["dogfriendly/andorra/ordino/lacs-de-tristaina"] = dict(
    kind="detail", title="Lacs de Tristaina", kicker="ORDINO",
    lead="Idílico sitio para cualquier «trucha» perruna.",
    entries=[
        dict(title="Los tres lagos", photo="tristaina", map="Estanys de Tristaina",
             paras=["Son tres lagos bastante cercanos entre sí."],
             bullets=[
                "Estany Primer: como indica el nombre, es el primero que encontraréis si subís andando en vez de en telecabina. Aquí hay que tener cuidado con los caballos y las vacas: si vais con perro, llevadlo atado para que no altere a estos animales.",
                "Estany del Mig: es el segundo si seguís el camino desde el Estany Primer. Si subís en telecabina, será el primero que veáis.",
                "Estany del Més Amunt: el tercero y último. Se llega desde el Estany del Mig o se puede ver desde lo alto del mirador.",
             ],
             after=["El acceso es parecido al del Mirador Solar. Si subís en telecabina, en vez de coger el camino de la izquierda (subida al mirador), tomad el de la derecha, que lleva al Estany del Mig. Si subís andando desde abajo, este camino será el de salida hacia el mirador."]),
        dict(title="Estany de Creussans", sub="El lago escondido", photo="tristaina-creussans",
             paras=[
                "En la subida al Mirador Solar hay otro lago, el Estany de Creussans. Como casi no hay gente, se está mucho mejor que en los anteriores.",
                "El agua está bastante fresquita y lo bueno es que no hay animales salvajes (o no los vimos), así que se puede soltar al perro sin problema. Eso sí, siempre respetando la naturaleza y a quienes suben andando al mirador.",
             ]),
    ],
)

PAGES["dogfriendly/andorra/la-massana"] = dict(
    kind="hub", title="La Massana", kicker="ANDORRA", photo="la-massana",
    children=[("Camí Ral", "Ruta sencilla junto al río", "dogfriendly/andorra/la-massana/cami-ral")],
    map="La Massana Andorra",
)

PAGES["dogfriendly/andorra/la-massana/cami-ral"] = dict(
    kind="detail", title="Camí Ral", kicker="LA MASSANA",
    lead="Una ruta sencilla que nos lleva desde la avenida Meritxell de Andorra la Vella hasta La Massana.",
    entries=[
        dict(title="El camino", sub="Siguiendo el río Valira del Nord", photo="cami-ral", map="Camí Ral La Massana",
             paras=[
                "Esta ruta de senderismo es bastante sencilla y sigue el río Valira.",
                "El camino está perfectamente marcado y pasa por puentes de piedra o de madera en perfecto estado. También disfrutaremos del bosque, de torrentes y de las aguas bravas del río.",
                "Más o menos a mitad de camino encontraremos la ermita y la fuente de San Antonio.",
             ]),
        dict(title="Con perro", photo="cami-ral-rio",
             paras=[
                "Es un camino donde se podría llevar suelta a la mascota, siempre que tengas control sobre ella y respetando la naturaleza. Si no, mejor atada. Es un camino clásico de domingueros, así que encontrarás a mucha gente paseando.",
                "Pasada la mitad del recorrido hay una especie de bajada al río donde la mascota puede refrescarse en verano.",
                "Al final del camino llegaremos a la plaza junto a la estación de esquí de Pal, donde hay sitios para recargar pilas.",
             ]),
    ],
)

PAGES["dogfriendly/francia"] = dict(
    kind="hub", title="Francia", photo="francia",
    intro=[
        "Francia, nuestro país vecino, es miembro de la Unión Europea y, como tal, para entrar con nuestras mascotas es obligatorio llevar la vacuna de la rabia y el pasaporte animal, con todos los datos al día, como si fuera una cartilla sanitaria.",
        "Como vivimos en una ciudad transfronteriza, lo que más visitaremos y os contaremos es el País Vasco francés, en el departamento de Pirineos Atlánticos (Lapurdi, Nafarroa Beherea y Zuberoa).",
    ],
    children=[
        ("Hendaya", "Playa de Txingudi", "dogfriendly/francia/hendaya"),
        ("Sare", "Larhun y su tren cremallera", "dogfriendly/francia/sare"),
    ],
    map="Pyrénées-Atlantiques",
)

PAGES["dogfriendly/francia/hendaya"] = dict(
    kind="detail", title="Hendaya", kicker="FRANCIA",
    lead=[
        "Hendaya es una localidad transfronteriza que completa la bahía de Txingudi con Hondarribia e Irun. Pertenece al departamento de Pirineos Atlánticos.",
        "Es famosa por tener la playa más larga de la zona, donde están las llamadas «Dos Hermanas». A esa zona no se puede acceder con perros.",
        "También es conocida por su conexión de tren con París: gracias a la estación de la SNCF hay conexiones de tren tanto por territorio español como francés.",
    ],
    section="PLAYA",
    entries=[
        dict(title="Txingudi", sub="La única playa dogfriendly los 365 días del año", photo="hendaya-txingudi",
             map="Boulevard de la Baie de Chingoudy Hendaye",
             paras=[
                "Bordea el boulevard de la Baie de Chingoudy, el bidegorri que va desde el gimnasio hasta el centro náutico.",
                "Con la marea baja hay varios metros de playa donde tu perro puede correr, jugar e incluso bañarse. Hay que tener mucho cuidado con quienes estén haciendo deportes acuáticos en ese momento.",
                "La playa es de arena y, para que cubra, hay que meterse bastante mar adentro, así que no os preocupéis.",
             ]),
    ],
)

PAGES["dogfriendly/francia/sare"] = dict(
    kind="detail", title="Sare", kicker="FRANCIA",
    lead=[
        "Sare es una comuna francesa fronteriza con el pueblo navarro de Bera.",
        "Forma parte de la asociación «Les plus beaux villages de France» y alberga uno de los patrimonios de mayor interés de la zona: el monte Larhun.",
        "Lo más recomendable es llegar desde Bera: hay que cruzar el pueblo navarro y coger dirección Sara/Zugarramurdi. Pasado el puerto llegaremos a la localidad francesa. Son una media hora en coche.",
    ],
    entries=[
        dict(title="Le Train de la Rhune", sub="Tren cremallera desde 1924", photo="sare-tren",
             link=("Comprar tickets", "https://www.rhune.com/es/comprar-en-linea/"), map="Le Petit Train de la Rhune",
             paras=[
                "El tren de Larhun sale del Col de Saint-Ignace, a las faldas del monte Larhun, en la frontera con Senpere y Navarra.",
                "Este tren cremallera de colección se fundó en 1924. En 35 minutos sube hasta 905 m de altitud; la bajada dura lo mismo.",
                "En parte del trayecto se ven los pueblos costeros de alrededor, como Hondarribia, Hendaya, San Juan de Luz o Biarritz.",
                "Cuando lo visitamos funcionaba del 19 de mayo al 17 de octubre, con parada a mediodía. Los precios varían según la edad. Por perro se pagaban 5 €, sin excepciones de raza ni tamaño. Consultad fechas y precios actuales en su web.",
             ]),
        dict(title="Larhun", sub="905 m · primera cumbre del Pirineo por el oeste", photo="sare-larhun", map="La Rhune",
             paras=[
                "La montaña de Larhun, en el Pirineo occidental, es la primera del relieve pirenaico empezando por el oeste. Es una cumbre fronteriza entre los puertos de Ibardin y Lizuniaga y separa Lapurdi de Navarra.",
                "Arriba, a 905 m, veremos que no es una cumbre al uso: hay tres bares (en uno venden hasta souvenirs), un helipuerto y una antena de televisión.",
                "Desde lo más alto se ve toda la costa, desde el faro de Higer (final del monte Jaizkibel) hasta Biarritz, sin necesidad de ojo de halcón. Esta vista está justo encima de la estación del tren.",
                "Si vamos a la parte de «atrás», detrás de los restaurantes, el paisaje cambia por completo: el valle de Bortziriak, con los pueblos del norte de Navarra (Lesaka, Bera, Igantzi, Etxalar y Arantza).",
                "La subida a pie empieza en el Col de Saint-Ignace, a 169 m, donde sale también el tren. Hay que cruzar las vías y seguir los indicadores que pongan «Sommet».",
                "Antes, cuando no era tan turístico, se subía y bajaba siguiendo las vías del tren cremallera.",
             ]),
    ],
)
