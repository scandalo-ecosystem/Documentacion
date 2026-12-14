"""Localización - Scandalo. Basado en el PDF original (Documentacion/_originales); citas en APA 7 desde la primera
revisión del Ing. Gobbe (2026-12-08)."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from referencias import Citador  # noqa: E402

ETAPA = "Localización"
CARPETA = "Parte 1/1.4 Localización"
ARCHIVO = "Localización - Scandalo"



def construir(DocScandalo):
    d = DocScandalo(etapa="Localización")
    R = Citador()

    d.seccion("1. Introducción")
    d.parrafo("El objetivo del Estudio de la Localización de un proyecto es analizar las diferentes alternativas de "
              "ubicación espacial del mismo. Más específicamente tiene por objetivo analizar los diferentes "
              "lugares donde es posible ubicar el proyecto, buscando establecer un lugar que ofrezca los "
              "máximos beneficios y los menores costos, es decir, en donde se obtenga la máxima ganancia.")
    d.parrafo("En el estudio de localización se toman en cuenta dos aspectos: la macro y la micro localización. A "
              "su vez, se deben analizar otros factores, llamados factores locacionales, que influyen "
              "directamente en la inversión y viabilidad de un determinado proyecto.")
    d.parrafo("En el caso particular de Scandalo, enfocaremos el análisis en dos dimensiones:")
    d.vineta("Determinar la zona geográfica y el mercado prioritario en el cual comercializamos y validamos "
             "nuestra aplicación web de gestión financiera.", rotulo="Macrolocalización:")
    d.vineta("Definir el esquema de organización física inicial del equipo y proyectar el lugar idóneo en "
             "Buenos Aires para la radicación de las oficinas centrales de la empresa en una etapa de "
             "escalamiento técnico y comercial.", rotulo="Microlocalización:")

    d.seccion("2. Factores locacionales")
    d.parrafo("Son los factores que influyen en el análisis de la localización de un proyecto y servirán como guía "
              "para la toma de decisiones de Scandalo, tomando como base la bibliografía de “Preparación y "
              f"Evaluación de Proyectos” de Nassir y Reinaldo SAPAG {R.c('sapag')}.")
    factores = [
        ("Medios y costos del transporte:",
         "Se busca localizar el proyecto en un lugar fácilmente accesible para los interesados y que minimice "
         "el costo de transporte. Dado que los integrantes de Scandalo residen en distintas localidades de la "
         "región del Corredor Norte (Zárate, Pilar, Capilla del Señor y Los Cardales), se define a la Zona de "
         "Campana (específicamente la zona común de la universidad) como el punto de encuentro físico "
         "intermedio óptimo para reuniones presenciales de desarrollo, diseño y coordinación, minimizando el "
         "costo y tiempo de transporte total del equipo."),
        ("Disponibilidad y costo de mano de obra:",
         "En una primera etapa, la mano de obra necesaria para el desarrollo de la aplicación web y la atención "
         "comercial recae exclusivamente en los miembros fundadores de Scandalo. Por lo tanto, el núcleo "
         "operativo se localiza en la Zona Norte del GBA. Pensando en el crecimiento futuro, la cercanía con "
         "centros universitarios tecnológicos de la región garantiza disponibilidad de talento calificado a "
         "costos competitivos."),
        ("Cercanía de las fuentes de abastecimiento:",
         "Debido a la naturaleza 100% digital de Scandalo (una plataforma web basada en la nube), NO APLICA de "
         "forma física tradicional, ya que no se requiere el procesamiento ni transporte de materias primas."),
        ("Factores ambientales:",
         "NO APLICA, ya que el desarrollo de software y el costeo financiero no generan efluentes, residuos ni "
         "procesos de impacto industrial contaminante."),
        ("Cercanía del mercado:",
         "Este es el factor locacional crítico. Scandalo soluciona la ineficiencia en el control de costos "
         "variables y la desactualización de precios en un contexto inflacionario en Argentina. Según datos "
         "difundidos por el Gobierno porteño en 2026, la Ciudad Autónoma de Buenos Aires cuenta con más de "
         f"7.000 locales gastronómicos y un sector que emplea a más de 75.000 personas {R.c('turismo_bolsillo')}. "
         "Además, la oferta está muy concentrada: un relevamiento anterior ubicaba casi el 60% de los locales "
         f"en solo siete barrios {R.c('lanacion')}. Esta extrema cercanía del mercado convierte "
         "a la región metropolitana en la zona prioritaria para la captación de restaurantes, cafeterías, bares "
         "y empresas de catering."),
        ("Costo y disponibilidad de terrenos:",
         "En una primera etapa, este factor NO APLICA, dado que el software se aloja en infraestructura cloud "
         "(evitando servidores propios) y el equipo opera mediante teletrabajo. A largo plazo, se proyecta "
         "mitigar los costos inmobiliarios de oficinas mediante la radicación en distritos de fomento "
         "tecnológico."),
        ("Topografía de suelos:",
         "NO APLICA sobre nuestro proyecto por su naturaleza digital."),
        ("Estructura impositiva y legal:",
         "Factor de alta relevancia para el sector tecnológico en Argentina. Se prioriza para el futuro la "
         "instalación de oficinas en zonas amparadas por la Ley de Economía del Conocimiento o distritos "
         "promocionales locales que brinden exenciones fiscales sustanciales (como Ingresos Brutos y sellos) "
         "para proteger los flujos por suscripciones mensuales de la app."),
        ("Disponibilidad de agua, energía y otros suministros:",
         "Los recursos esenciales son la energía eléctrica y la conectividad a internet de alta velocidad. Tanto "
         "los hogares del equipo como la zona metropolitana de Buenos Aires cuentan con las redes de "
         "telecomunicaciones de fibra óptica y conectividad móvil requeridas para garantizar el soporte técnico "
         "de la app y la subida de fotos/PDFs de facturas de proveedores por parte de los clientes."),
        ("Comunicaciones:",
         "La conectividad digital es la base operativa del proyecto. Las comunicaciones terrestres y de red en "
         "el corredor Zárate-Campana-Pilar facilitan el movimiento del equipo, mientras que la infraestructura "
         "de internet del AMBA respalda la estabilidad de la aplicación web."),
        ("Posibilidad de desprenderse de desechos:",
         "NO APLICA por la naturaleza intangible de los servicios de software desarrollados."),
    ]
    for rotulo, texto in factores:
        d.vineta(texto, rotulo=rotulo)

    d.seccion("3. Macrolocalización")
    d.parrafo([
        ("La macrolocalización define la región geográfica más ventajosa para comercializar Scandalo. De "
         "acuerdo con las conclusiones del Estudio de Mercado, el foco macro comercial prioritario se "
         "establece en el AMBA (Área Metropolitana de Buenos Aires).", {}),
    ])
    d.parrafo("Esta delimitación estratégica está plenamente justificada por los siguientes factores de mercado:",
              destacado=True)
    d.vineta("Concentra la mayor densidad de comercios gastronómicos del país (restaurantes, bares, cafeterías, "
             "rotiserías), los cuales padecen de manera directa la necesidad diaria de actualizar el costo de sus "
             "recetas debido al contexto inflacionario local.", rotulo="Concentración y Densidad de Clientes:")
    d.vineta("Presenta los niveles más altos de conectividad a internet y penetración de dispositivos móviles, lo "
             "que elimina las barreras tecnológicas para que los encargados gastronómicos adopten una plataforma "
             "web y utilicen herramientas avanzadas como la carga de facturas por OCR.",
             rotulo="Infraestructura Digital de los Usuarios:")
    d.vineta("La cercanía de los hogares del equipo con el corredor Norte del GBA y los accesos rápidos a la "
             "Capital Federal permiten articular de manera eficiente acciones de contacto directo, "
             "demostraciones presenciales y vinculación con cámaras comerciales gastronómicas locales.",
             rotulo="Logística de Validación Corta:")

    d.seccion("4. Microlocalización")
    d.parrafo("La microlocalización consiste en determinar el punto preciso donde funcionará operativamente la "
              "empresa.")
    d.vineta("Scandalo se estructurará bajo un modelo de Trabajo Remoto (Home Office) descentralizado desde las "
             "ciudades de origen del equipo (Zárate, Pilar, Capilla del Señor y Los Cardales). Las instancias "
             "presenciales de co-creación, testing de la plataforma y reuniones semanales se centralizan en un "
             "espacio común e intermedio en la ciudad de Campana (aprovechando las instalaciones comunes de la "
             "facultad). Esto elimina por completo los costos fijos de alquiler, conectividad corporativa y "
             "equipamiento en la etapa inicial de baja capitalización.",
             rotulo="Fase Inicial (Lanzamiento y Validación):")
    d.vineta([
        ("Pensando en un crecimiento de la base de clientes suscriptos y la necesidad de consolidar un centro "
         "físico de atención al cliente y desarrollo se optó por ", {}),
        ("El Distrito Tecnológico de Parque Patricios (CABA)",
         {"b": True, "color": "3D4400"}),
        (" ya que ofrece el marco de la Ley de Distritos Tecnológicos " + R.c("ley6392") + ", otorgando exenciones del 100% en el "
         "Impuesto a los Ingresos Brutos y excelentes facilidades de conectividad y transporte urbano.", {}),
    ], rotulo="Fase de Expansión (Mediano y Largo Plazo):")

    d.seccion("5. Conclusión")
    d.parrafo("El estudio de localización demuestra que Scandalo aprovecha de manera estratégica su naturaleza "
              "tecnológica. Al descentralizar la operación inicial mediante el trabajo remoto y centralizar las "
              "reuniones en Campana, se logra una estructura de costos ágil y de bajísima fricción. En paralelo, "
              "orientar los esfuerzos de macrolocalización comercial hacia el mercado denso y afectado por la "
              "inflación del AMBA maximiza la probabilidad de adopción y validación de la aplicación web, "
              "postergando la instalación de una oficina física corporativa para una etapa avanzada en los "
              "distritos o polos tecnológicos que brinden los mayores beneficios impositivos del sector.")
    d.referencias(R.lista())
    return d
