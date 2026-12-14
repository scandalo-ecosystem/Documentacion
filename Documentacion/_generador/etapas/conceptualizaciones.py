"""Conceptualizaciones básicas - Scandalo (cap. 1 de la Parte 1).

Decisiones del usuario (2026-12-08):
- Absorbe el contenido de Objetivos (problema, objetivo general, objetivos específicos y marco lógico) sin
  cambios: se toma de etapas/objetivos.py, aprobado por la cátedra en la Revisión 1. La carpeta Objetivos queda.
- Cronograma derivado de las tareas y horas de Costos, por mes (Mes 1 a Mes 5), sin fechas calendario.
- Dirección del proyecto compartida: sin líder único.
- Población objetivo cuantificada con el padrón de sociedades (Indicadores AR, CIIU 561019).
"""

import costos_datos as D
import rentabilidad_datos as RD
from costos_datos import num, usd
from referencias import Citador
from scandalo_docx import _sombrear
from etapas import objetivos as OBJ
from etapas import inversion as INV
from etapas import financiamiento as FIN

ETAPA = "Conceptualizaciones básicas"
CARPETA = "Parte 1/1.1 Conceptualizaciones básicas"
ARCHIVO = "Conceptualizaciones básicas - Scandalo"

B = {"b": True}

# Padrón de sociedades con actividad principal CIIU 561019 (Indicadores AR, consultado el 2026-12-08).
SOCIEDADES_CABA = 5823
SOCIEDADES_PBA = 2268

# Cronograma: módulo de Costos -> meses de construcción en que se trabaja (1 a 5).
CRONOGRAMA = [
    ("Requerimientos", [1]),
    ("Gestión y Negocio", [1, 2]),
    ("Arquitectura", [1, 2]),
    ("Procesamiento de Facturas", [2, 3]),
    ("Carga Manual", [3]),
    ("Escandallos y Menú", [3, 4]),
    ("Motor de Cálculo", [4]),
    ("Fijación de Precios", [4, 5]),
    ("Registro Histórico", [5]),
    ("Transversal / Gestión", [1, 2, 3, 4, 5]),
]
NOMBRE_MODULO = {
    "Gestión y Negocio": "Formulación (mercado, costos, rentabilidad, legal y riesgos)",
    "Procesamiento de Facturas": "Procesamiento de facturas (OCR)",
    "Carga Manual": "Carga manual de costos",
    "Escandallos y Menú": "Escandallos y lectura de menús",
    "Motor de Cálculo": "Motor de cálculo del costo",
    "Fijación de Precios": "Fijación de precios",
    "Registro Histórico": "Registro histórico y reportes",
    "Transversal / Gestión": "Coordinación del proyecto",
}
C_BARRA = "EECA8C"


def cronograma():
    horas = {}
    for _, _, mod, _, h in D.TAREAS:
        horas[mod] = horas.get(mod, 0) + h
    meses = D.MESES_DESARROLLO
    filas, por_mes = [], [0.0] * meses
    for mod, activos in CRONOGRAMA:
        h = horas[mod]
        fila = [NOMBRE_MODULO.get(mod, mod), num(h)]
        for m in range(1, meses + 1):
            if m in activos:
                por_mes[m - 1] += h / len(activos)
                fila.append(num(h / len(activos)))
            else:
                fila.append("")
        filas.append(fila)
    assert set(horas) == {m for m, _ in CRONOGRAMA}, "Hay módulos de Costos fuera del cronograma"
    return filas, por_mes, sum(horas.values())


def construir(DocScandalo):
    d = DocScandalo(etapa=ETAPA)
    R = Citador()
    inv = INV.calcular()
    fin = FIN.calcular()
    ren = RD.calcular()
    pes, real, opt = ren["escenarios"]
    r = inv["r"]
    sociedades = SOCIEDADES_CABA + SOCIEDADES_PBA
    locales_5 = RD.CLIENTES_REALISTA[-1]

    # ------------------------------------------------------------------ 1
    d.seccion("1. Introducción")
    d.parrafo("Las conceptualizaciones básicas presentan el proyecto en su conjunto: qué problema atiende, qué se "
              "propone lograr, a quién está dirigido, si es posible llevarlo adelante con los recursos del equipo, "
              "cuánto cuesta, en qué plazo se construye y quiénes lo dirigen. Funcionan como la puerta de entrada "
              "a la formulación, porque reúnen en pocas páginas los resultados de las etapas que la desarrollan en "
              "detalle: Estudio de mercado, Tecnología, Localización, Costos, Inversión, Financiamiento, "
              "Rentabilidad, Responsabilidad legal, Análisis de riesgos e Impacto ambiental.")
    d.parrafo("El objetivo general, los objetivos específicos y el marco lógico se reproducen sin cambios del "
              "documento Objetivos, que la cátedra aprobó en su primera revisión. Las demás secciones se "
              "construyen a partir de las cifras y decisiones de las etapas ya documentadas, de modo que todo el "
              "proyecto sea coherente.")

    # ------------------------------------------------------------------ 2
    d.seccion("2. Resumen ejecutivo")
    d.parrafo("En la gastronomía argentina, el precio de los insumos cambia todos los meses. Un restaurante, una "
              "cafetería o una rotisería compran decenas de ingredientes a distintos proveedores, y cada aumento "
              "modifica el costo de todos los platos que los usan. Sin embargo, la mayoría de los negocios "
              "pequeños y medianos no sabe cuánto le cuesta realmente cada plato: el costo se calcula a mano, en "
              "planillas que se actualizan tarde, o directamente se estima. El resultado es que los precios de la "
              "carta se ajustan cuando el margen ya se perdió.")
    d.parrafo([
        ("Scandalo", B),
        (" es una aplicación web de gestión financiera que resuelve ese problema. El usuario fotografía o sube "
         "en PDF las facturas de sus proveedores; la aplicación lee los comprobantes con reconocimiento óptico "
         "de caracteres (OCR) e inteligencia artificial, actualiza el precio de cada insumo y recalcula al "
         "instante el costo de todos los platos que lo usan, a partir de sus escandallos (la receta con los "
         "ingredientes y cantidades de cada plato). Con ese costo, el negocio puede simular márgenes, fijar el "
         "precio de venta y seguir la evolución histórica de sus insumos.", {}),
    ])
    d.parrafo("A diferencia de los sistemas integrales del mercado, que son caros y están pensados para cadenas, o "
              "de las plataformas extranjeras de costeo, que no se adaptan a los pesos ni a la inflación local, "
              "Scandalo se enfoca solo en el costo y el margen de cada plato, con un precio accesible para un "
              "negocio independiente.")
    d.parrafo([
        ("El proyecto lo llevan adelante seis estudiantes de Ingeniería en Sistemas de Información de la UTN "
         "Facultad Regional Delta. Se construye en cinco meses, con una ", {}),
        (f"inversión total de {usd(inv['total'])}", B),
        (f", de la cual {usd(inv['aportes'])} son el trabajo y el equipamiento que aporta el propio equipo y "
         f"{usd(inv['desembolso'])} es dinero que los socios ponen en cuotas, sin deuda. Se comercializa por "
         "suscripción mensual por local en el AMBA. En el escenario realista, con ", {}),
        (f"{locales_5} locales al quinto año", B),
        (f", el proyecto tiene un VAN de {usd(real['van'])} y una TIR del {num(real['tir'] * 100, 1)}%", {}),
        (", por encima del 10% exigido.", {}),
    ])

    # ------------------------------------------------------------------ 3
    d.seccion("3. Definición del problema")
    d.parrafo(OBJ.PROBLEMA)

    d.seccion("4. Objetivo general")
    d.parrafo(OBJ.OBJETIVO_GENERAL)

    d.seccion("5. Objetivos específicos")
    for t in OBJ.OBJETIVOS_ESPECIFICOS:
        d.vineta(t)

    # ------------------------------------------------------------------ 6
    d.seccion("6. Diagnóstico de situación")
    d.parrafo([
        ("La inflación obliga a los negocios gastronómicos a revisar sus costos con mucha frecuencia. Según el "
         "Índice de Precios al Consumidor, en abril de 2026 el nivel general subió 2,6% mensual y 32,4% "
         "interanual, y la división Restaurantes y hoteles también aumentó 2,6% en el mes ", {}),
        (R.c("indec_ipc"), {}),
        (". En ese contexto, un costo calculado hace dos o tres meses ya no sirve para fijar el precio de un "
         "plato.", {}),
    ])
    d.parrafo("Hoy los negocios resuelven el problema de tres maneras, todas con limitaciones:")
    d.vineta([("los sistemas como MarketMan ", {}), (R.c("marketman"), {}),
              (" centralizan toda la operación, pero cuestan entre USD 199 y 249 por mes y su implementación es "
               "compleja para un negocio pequeño.", {})], rotulo="Sistemas integrales:")
    d.vineta([("plataformas como Haddock ", {}), (R.c("haddock"), {}),
              (" leen facturas y calculan escandallos, pero no trabajan con pesos argentinos ni con la "
               "facturación local.", {})], rotulo="Plataformas de costeo extranjeras:")
    d.vineta("no tienen costo, pero todo se carga a mano, se actualizan tarde y son propensas a errores.",
             rotulo="Planillas de cálculo:")
    d.parrafo("La encuesta del Estudio de mercado, todavía con resultados preliminares, confirma las necesidades: "
              "automatizar el costo de cada plato, dejar de cargar precios a mano desde las facturas, actualizar "
              "costos con una foto o un PDF y pasar de revisar precios cuando el aumento ya se notó a hacerlo de "
              "forma automática.")
    d.parrafo("De ese diagnóstico surge Scandalo, con un alcance acotado a lo que el equipo puede construir en cinco "
              "meses: la lectura de facturas, la carga manual como alternativa, los escandallos, el motor de "
              "cálculo, la fijación de precios y el registro histórico. La principal limitación técnica es la "
              "lectura automática de comprobantes, que depende de la calidad de las fotos y del formato de cada "
              "proveedor (riesgo R1 del Análisis de riesgos); por eso la carga manual forma parte del alcance "
              "desde el inicio.")
    d.parrafo("Quedan fuera del alcance, como líneas de trabajo futuras, otras necesidades que surgieron en el "
              "Estudio de mercado: el control de stock integrado, el envío de pedidos a proveedores con historial "
              "y la actualización automática del menú digital del local.")

    # ------------------------------------------------------------------ 7
    d.seccion("7. Población objetivo")
    d.parrafo("Scandalo está dirigido a los negocios gastronómicos del AMBA que elaboran sus propios platos y "
              "necesitan controlar el costo de la materia prima: restaurantes y bares independientes, cafeterías y "
              "panaderías, rotiserías, viandas y catering, y emprendimientos pequeños o familiares. Las cadenas y "
              "franquicias son un segmento secundario. Quienes usan la aplicación son los dueños, encargados o "
              "responsables de compras de esos negocios, mayores de edad.")
    d.parrafo([
        ("Para dimensionar la población se toma el padrón nacional de sociedades que declararon como actividad "
         "principal los servicios de expendio de comidas y bebidas con servicio de mesa o mostrador (código "
         "CIIU 561019). Según ese padrón, hay ", {}),
        (f"{num(SOCIEDADES_CABA)} sociedades con domicilio en la Ciudad de Buenos Aires", B),
        (" " + R.c("padron_caba") + " y ", {}),
        (f"{num(SOCIEDADES_PBA)} en la Provincia de Buenos Aires", B),
        (" " + R.c("padron_pba") + f", en total {num(sociedades)}.", {}),
    ])
    d.tabla(["Jurisdicción", "Sociedades gastronómicas (CIIU 561019)", "Participación"],
            [["Ciudad de Buenos Aires", num(SOCIEDADES_CABA), f"{num(SOCIEDADES_CABA / sociedades * 100, 1)}%"],
             ["Provincia de Buenos Aires", num(SOCIEDADES_PBA), f"{num(SOCIEDADES_PBA / sociedades * 100, 1)}%"],
             ["Total", num(sociedades), "100,0%"]],
            anchos=[170, 200, 120], junta=True)
    d.parrafo("La cifra debe leerse como una referencia mínima, por tres motivos:")
    for rot, txt in [
        ("Solo sociedades:", "el padrón no incluye a las personas humanas inscriptas como monotributistas o "
                             "responsables inscriptos, que son la forma más común de los negocios pequeños y "
                             "familiares, justamente el segmento con más atracción para Scandalo."),
        ("Un solo código de actividad:", "quedan afuera los negocios registrados con otros códigos "
                                         "gastronómicos, y una sociedad puede tener varios locales, mientras "
                                         "que Scandalo cobra por local."),
        ("Alcance geográfico:", "la cifra de la Provincia incluye todo su territorio y no solo los partidos del "
                                "conurbano que forman parte del AMBA."),
    ]:
        d.vineta(txt, rotulo=rot)
    d.parrafo(f"Aun con esta referencia mínima, los {locales_5} locales del escenario realista de Rentabilidad al "
              f"quinto año representan el {num(locales_5 / sociedades * 100, 1)}% de las sociedades "
              "gastronómicas del padrón. La meta es exigente en adopción, pero no depende de captar una porción "
              "grande del mercado.", destacado=True)

    # ------------------------------------------------------------------ 8
    d.seccion("8. Factibilidad operativa")
    d.parrafo("El proyecto se considera factible desde el punto de vista operativo por los siguientes motivos:")
    for rot, txt in [
        ("Equipo:", "seis estudiantes avanzados de Ingeniería en Sistemas de Información, con formación en "
                    "análisis, diseño, programación, bases de datos y gestión de proyectos, que cubren los "
                    "perfiles definidos en Costos: ingeniero en sistemas, arquitecto de software, "
                    "desarrolladores, diseño de interfaces y gestión del proyecto."),
        ("Prototipo funcionando:", "el equipo ya construyó un prototipo que calcula el costo de los platos de "
                                   "una pizzería a partir de sus ingredientes, simula la lectura de facturas, "
                                   "actualiza los precios y muestra el historial de cada insumo y el impacto de "
                                   "cada factura en el costo de los platos. Valida el flujo principal de "
                                   "Scandalo antes de construirlo."),
        ("Tecnología disponible:", "la etapa Tecnología eligió herramientas de código abierto y bien "
                                   "documentadas (Angular, Java con Spring Boot, Python con docTR y "
                                   "PostgreSQL) y servicios de nube administrados (Vercel, Render y Supabase), "
                                   "que el equipo puede aprender y operar sin infraestructura propia."),
        ("Recursos accesibles:", f"durante la construcción se usan planes gratuitos de la nube, el equipo "
                                 f"trabaja con sus propias notebooks desde sus hogares, con reuniones en Campana, "
                                 f"y el dinero necesario ({usd(inv['desembolso'])}) se cubre con aportes de "
                                 f"{usd(fin['cuota'])} por mes por socio durante cinco meses."),
        ("Riesgos controlados:", "el Análisis de riesgos identificó los principales problemas que pueden "
                                 "aparecer (lectura de comprobantes, seguridad de los datos, caída del "
                                 "servicio, dependencia de servicios externos y baja adopción) y definió "
                                 "medidas de control para cada uno."),
        ("Aval de la cátedra:", "los objetivos y el marco lógico fueron aprobados por la cátedra en su primera "
                                "revisión."),
    ]:
        d.vineta(txt, rotulo=rot)

    # ------------------------------------------------------------------ 9
    d.seccion("9. Marco lógico", salto_pagina=True)
    d.parrafo("El marco lógico vincula cada objetivo específico con el resultado que se espera obtener y con las "
              "tareas necesarias para lograrlo:")
    d.tabla(OBJ.ENCABEZADOS_MARCO, OBJ.MARCO_LOGICO, anchos=OBJ.ANCHOS_MARCO)

    # ------------------------------------------------------------------ 10
    filas, por_mes, total_h = cronograma()
    meses = D.MESES_DESARROLLO
    d.seccion("10. Cronograma de tareas")
    d.parrafo(f"La construcción dura {meses} meses. El cronograma agrupa las tareas estimadas en Costos por "
              f"módulo ({num(total_h)} horas en total) y las ordena según sus dependencias: primero los "
              "requerimientos, la formulación y la arquitectura; después los módulos que alimentan al resto "
              "(lectura de facturas y carga manual); luego los escandallos y el motor de cálculo, que usan esos "
              "precios; y al final la fijación de precios y el registro histórico. La coordinación acompaña todo "
              "el proyecto. Cada celda indica las horas estimadas del módulo en ese mes:")
    t = d.tabla(["Módulo", "Horas"] + [f"Mes {m}" for m in range(1, meses + 1)],
                filas + [["Total por mes", num(total_h)] + [num(h) for h in por_mes]],
                anchos=[170, 50] + [54] * meses, junta=True)
    for i, (_, activos) in enumerate(CRONOGRAMA):
        for m in activos:
            _sombrear(t.rows[i + 1].cells[1 + m]._tc.get_or_add_tcPr(), C_BARRA)
    d.parrafo(f"La carga se concentra entre el segundo y el cuarto mes, cuando se desarrollan en paralelo los "
              f"módulos principales. El quinto mes tiene menos horas asignadas a propósito: deja margen para la "
              "integración de los módulos, las pruebas de punta a punta y la puesta en producción en los planes "
              "pagos de la nube, que marca el inicio de la operación comercial.")

    # ------------------------------------------------------------------ 11
    d.seccion("11. Monto del proyecto")
    d.parrafo([
        ("Según la etapa Inversión, el monto total del proyecto es de ", {}),
        (usd(inv["total"]), B),
        (", compuesto por:", {}),
    ])
    d.tabla(["Concepto", "Importe (USD)", "Detalle"], [
        ["Aporte no dinerario del equipo", num(inv["aportes"], 2),
         "Notebooks y horas de trabajo de los seis integrantes (inversión fija tangible e intangible)"],
        ["A desembolsar", num(inv["desembolso"], 2),
         f"Inversión diferida {usd(inv['diferida_desembolso'])}, capital de trabajo de 12 meses "
         f"{usd(inv['capital_trabajo'])} e imprevistos {usd(inv['imprevistos'])}"],
        ["Total", num(inv["total"], 2), ""],
    ], anchos=[140, 90, 260], junta=True)
    d.parrafo(f"El monto a desembolsar se financia por completo con aportes de los seis socios en partes iguales: "
              f"{usd(fin['cuota'])} por mes por socio durante los {meses} meses de construcción, sin deuda. Al "
              f"lanzamiento, la caja es de {usd(fin['saldo_lanzamiento'])}, suficiente para "
              f"{num(fin['meses_cobertura'], 1)} meses de operación ({usd(r['opex_mes'])} por mes) aunque no "
              "hubiera ingresos.")

    # ------------------------------------------------------------------ 12
    d.seccion("12. Dirección del proyecto")
    d.parrafo("El proyecto tiene una dirección compartida: no hay un líder único, sino que los seis integrantes "
              "toman las decisiones en conjunto. Esta forma de trabajo es coherente con la sociedad de hecho "
              "elegida en Costos, en la que los socios participan y responden en partes iguales, y con el "
              "financiamiento por aportes iguales.")
    for rot, txt in [
        ("Decisiones:", "las decisiones que afectan al alcance, al cronograma o al presupuesto se toman en las "
                        "reuniones de equipo, presenciales en Campana o virtuales, y quedan registradas."),
        ("Responsabilidades:", "cada módulo del cronograma tiene uno o más integrantes responsables, que "
                               "responden por su avance; las tareas se organizan y siguen en un tablero "
                               "compartido de Trello."),
        ("Coordinación:", "las tareas de coordinación del proyecto (seguimiento del cronograma, entregables y "
                          "comunicación con la cátedra) se reparten entre los integrantes."),
        ("Supervisión académica:", "las entregas son revisadas por los profesores de la cátedra Proyecto Final, "
                                   "Ing. José Luis Gobbe e Ing. David Tua."),
    ]:
        d.vineta(txt, rotulo=rot)

    # ------------------------------------------------------------------ 13
    d.seccion("13. Marco institucional")
    d.parrafo("El proyecto es desarrollado por los alumnos Ancherama Ignacio, Della Vecchia Priscila, Gonzalez "
              "Tomás, Sanchez Agustín, Trotta Milagros y Vazquez Julián, en el marco de la cátedra Proyecto Final "
              "(ciclo 2026) de la carrera de Ingeniería en Sistemas de Información de la Universidad Tecnológica "
              "Nacional, Facultad Regional Delta, con sede en Campana.")
    d.parrafo("Se entrega una copia de este documento a la cátedra y a la Facultad. La propiedad intelectual del "
              "proyecto y del software pertenece a sus autores, como se fundamentó en la etapa Responsabilidad "
              "legal, y su explotación comercial queda a cargo de la sociedad de hecho que forman los seis "
              "integrantes.")

    # ------------------------------------------------------------------ 14
    d.seccion("14. Conclusión")
    d.parrafo([
        ("Scandalo atiende un problema concreto y vigente: con inflación mensual, los negocios gastronómicos ", {}),
        ("necesitan conocer el costo real de cada plato para no perder margen", B),
        (", y las soluciones actuales son caras, extranjeras o manuales. El proyecto propone una aplicación "
         "enfocada solo en ese problema, con un precio accesible y la lectura automática de facturas como "
         "diferencial.", {}),
    ])
    d.parrafo(f"Las etapas de la formulación muestran que el proyecto es factible: el equipo cuenta con los "
              f"conocimientos, un prototipo y una tecnología accesible; el dinero necesario es moderado "
              f"({usd(inv['desembolso'])}) y se cubre sin deuda; y en el escenario realista el proyecto es "
              f"rentable aun pagando el trabajo del equipo. El cronograma de {meses} meses y la dirección "
              "compartida ordenan cómo se construye.")
    d.parrafo("El factor crítico es la adopción: hay que convencer a los negocios de dejar las planillas o la "
              "intuición. Por eso la validación con la encuesta, la prueba gratuita del lanzamiento y el "
              "seguimiento del riesgo R5 son los próximos pasos clave, junto con la Parte 2 del proyecto, que "
              "desarrolla los requerimientos, el diseño, la arquitectura y el manual de usuario.")

    d.referencias(R.lista())
    return d
