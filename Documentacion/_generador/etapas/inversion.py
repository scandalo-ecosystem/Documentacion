"""Inversión - Scandalo. Toma todas las cifras de costos_datos.py (CAPEX y OPEX de la etapa Costos).

Decisiones del usuario (2026-12-08):
- Capital de trabajo: 12 meses de OPEX (método del período de desfase).
- Aportes no dinerarios del equipo (notebooks y mano de obra): valorizados y separados del monto a desembolsar.
- Imprevistos: 10% del monto a desembolsar.
"""

import costos_datos as D
from costos_datos import num, usd
from referencias import Citador

ETAPA = "Inversión"
CARPETA = "Parte 1/1.5 Inversión"
ARCHIVO = "Inversión - Scandalo"

MESES_CAPITAL_TRABAJO = 12
IMPREVISTOS = 0.10


def calcular():
    """Cada partida se redondea al centavo antes de sumar, para que los totales cierren con la tabla."""
    r = D.calcular()
    c = lambda x: D._redondear(x, 2)  # noqa: E731
    capex = {x[0]: x[3] for x in r["capex"]}
    i = {}
    i["notebooks"] = c(capex["Notebooks"])
    i["mano_obra"] = c(capex["Mano de obra para el desarrollo"])
    i["aportes"] = c(i["notebooks"] + i["mano_obra"])
    i["infra"] = c(r["infra_desarrollo"])
    i["ia"] = c(r["ia_desarrollo"])
    i["marca"] = c(r["marca_usd"])
    i["sociedad"] = c(r["sociedad_usd"])
    i["diferida_desembolso"] = c(i["infra"] + i["ia"] + i["marca"] + i["sociedad"])   # = CAPEX imputado
    i["capital_trabajo"] = c(r["opex_mes"] * MESES_CAPITAL_TRABAJO)
    i["base_imprevistos"] = c(i["diferida_desembolso"] + i["capital_trabajo"])
    i["imprevistos"] = c(i["base_imprevistos"] * IMPREVISTOS)
    i["desembolso"] = c(i["base_imprevistos"] + i["imprevistos"])
    i["total"] = c(i["aportes"] + i["desembolso"])
    # referencia: planes pagos durante el desarrollo (se confirmó usar los gratuitos, 2026-12-09)
    base_pagos = c(i["base_imprevistos"] - i["infra"] + r["infra_desarrollo_pago"])
    i["desembolso_planes_pagos"] = c(base_pagos + c(base_pagos * IMPREVISTOS))
    i["total_planes_pagos"] = c(i["aportes"] + i["desembolso_planes_pagos"])
    i["r"] = r
    return i


def pct(parte, total):
    return num(parte / total * 100, 1) + "%"


def construir(DocScandalo):
    i = calcular()
    r = i["r"]
    d = DocScandalo(etapa=ETAPA)
    R = Citador()
    B = {"b": True}

    # ------------------------------------------------------------------ 1
    d.seccion("1. Introducción")
    d.parrafo([
        ("La inversión es uno de los pilares de la formulación de un proyecto: cuantifica los recursos que hay "
         "que comprometer antes de que ", {}),
        ("Scandalo", B),
        (" genere ingresos, tanto para construir la aplicación como para sostenerla durante sus primeros meses "
         "en el mercado. Un análisis correcto de la inversión permite saber cuánto dinero hace falta, en qué se "
         "aplica y cuánto de ese esfuerzo lo aportan los propios integrantes del equipo.", {}),
    ])
    d.parrafo("Esta etapa parte directamente de los resultados de Costos. Allí se calcularon el CAPEX (los costos "
              "de la fase de construcción) y el OPEX (los costos mensuales de operación); acá esos montos se "
              "reorganizan según las categorías de la inversión que propone la cátedra: inversión fija tangible, "
              "inversión fija intangible o diferida y capital de trabajo. "
              "Se agrega, además, una previsión para imprevistos.")
    d.parrafo("El resultado alimenta a las dos etapas siguientes: el Financiamiento determinará de dónde saldrá el "
              "monto a desembolsar, y la Rentabilidad comparará la inversión total con los flujos de fondos "
              "esperados para calcular el período de recuperación, el VAN y la TIR.")

    # ------------------------------------------------------------------ 2
    d.seccion("2. Definición")
    d.parrafo("Según la cátedra, invertir es postergar el beneficio inmediato de un bien "
              "a cambio de la promesa de un beneficio futuro más o menos probable. En toda inversión intervienen "
              "un inversor, un activo financiero (el dinero), la renuncia a una satisfacción inmediata, un activo "
              "en el que se invierte y una recompensa futura incierta. Por eso implica a la vez un riesgo, porque "
              "la devolución del dinero no está garantizada, y una oportunidad, porque puede multiplicarse.")

    d.subseccion("2.1 Las variables de una inversión")
    d.parrafo("La cátedra señala cuatro variables distintas pero relacionadas, que en Scandalo se leen de la "
              "siguiente manera:")
    for rot, txt in [
        ("Rendimiento esperado:", "la rentabilidad que se espera obtener, medida como porcentaje de lo invertido. "
                                  "Se calculará en la etapa de Rentabilidad."),
        ("Riesgo aceptado:", "la incertidumbre sobre el rendimiento y sobre la posibilidad de no recuperar el "
                             "dinero. En Scandalo, el riesgo principal sobre los ingresos es la baja adopción de la "
                             "herramienta (R5), identificado en el Análisis de riesgos."),
        ("Horizonte temporal:", "el plazo en el que se espera el rendimiento: corto, mediano o largo. La "
                                "construcción insume cinco meses y recién después la aplicación empieza a cobrar "
                                "suscripciones."),
        ("Liquidez:", "la rapidez y el costo con que se puede recuperar lo invertido. Un proyecto nuevo y "
                      "pequeño es poco líquido: la mayor parte de lo invertido (horas de trabajo y software "
                      "desarrollado) no puede venderse con facilidad."),
    ]:
        d.vineta(txt, rotulo=rot)

    d.subseccion("2.2 Activos")
    d.parrafo("Los activos son los bienes, derechos y recursos económicos que posee un emprendimiento y que pueden "
              "convertirse en beneficios o aportar un rendimiento económico. Siguiendo el enfoque de Sapag Chain y "
              f"Sapag Chain {R.n('sapag')} y el material de la cátedra, se agrupan en tres "
              "categorías:")
    for rot, txt in [
        ("Inversión fija tangible:", "bienes físicos que se adquieren una sola vez y se usan durante varios "
                                     "períodos, como terrenos, edificios, maquinarias, herramientas y equipos. "
                                     "Pierden valor con el uso y el paso del tiempo (depreciación)."),
        ("Inversión fija intangible o diferida:", "derechos adquiridos y servicios necesarios para estudiar e "
                                                  "implementar el proyecto, que no están sujetos a desgaste "
                                                  "físico: trabajos de investigación y estudios, tecnología e "
                                                  "ingeniería, gastos de organización y de puesta en marcha, "
                                                  "patentes, licencias e imprevistos. Su valor se distribuye en el "
                                                  "tiempo mediante la amortización."),
        ("Activos corrientes:", "recursos que pueden convertirse en dinero en los próximos doce meses y con los "
                                "que se opera día a día. La cátedra los agrupa en existencias (inventarios, materias "
                                "primas, productos), disponibles (caja y banco) y exigibles (cuentas por cobrar y "
                                "créditos de proveedores)."),
    ]:
        d.vineta(txt, rotulo=rot)

    d.subseccion("2.3 Pasivos")
    d.parrafo("El pasivo es el conjunto de deudas y obligaciones del emprendimiento. Interesa en particular el "
              "pasivo corriente, formado por las obligaciones que vencen en menos de un año, como las cuentas a "
              "pagar a proveedores y los sueldos, porque es uno de los componentes del capital de trabajo.")

    d.subseccion("2.4 Capital de trabajo")
    d.parrafo("El capital de trabajo es el conjunto de recursos que el proyecto necesita para operar desde que "
              "empieza a funcionar hasta que sus ingresos alcanzan para cubrir los gastos. Según la cátedra, desde que "
              "se pagan los primeros servicios o sueldos se incurre en gastos que deben financiarse mientras no "
              "haya ingresos suficientes por la venta del servicio. Contablemente, equivale a los "
              "activos corrientes menos los pasivos corrientes.")
    d.parrafo(f"Sapag Chain y Sapag Chain {R.n('sapag')} proponen tres métodos para estimarlo antes de que el "
              "proyecto exista:")
    for rot, txt in [
        ("Método contable:", "proyecta los niveles promedio de activos y pasivos corrientes a partir de la "
                             "operación esperada. Requiere conocer inventarios, plazos de cobro y de pago."),
        ("Método del período de desfase:", "multiplica el costo de operación promedio por la cantidad de "
                                           "períodos que transcurren desde que se empieza a gastar hasta que los "
                                           "ingresos cubren los gastos."),
        ("Método del déficit acumulado máximo:", "proyecta mes a mes ingresos y egresos y toma como capital de "
                                                 "trabajo el mayor saldo negativo acumulado. Requiere conocer los "
                                                 "precios y la proyección de clientes."),
    ]:
        d.vineta(txt, rotulo=rot)

    # ------------------------------------------------------------------ 3
    d.seccion("3. Cálculo de la inversión")
    d.parrafo("Para calcular la inversión, cada recurso valorizado en la etapa de Costos se ubicó en una de las "
              "categorías anteriores. A diferencia de un proyecto industrial, Scandalo no necesita terrenos, "
              "edificios ni maquinarias: según la Localización, el equipo trabaja de forma remota desde sus "
              "hogares y se reúne en Campana, por lo que no hay obras físicas ni alquileres que invertir.")
    d.parrafo([
        ("Además, se distingue entre lo que ", {}),
        ("aporta el equipo sin desembolso de dinero", B),
        (" (sus notebooks y sus horas de trabajo, que en Costos se valorizaron pero no se imputaron) y lo que ", {}),
        ("hay que desembolsar", B),
        (". Así, la inversión total refleja el esfuerzo completo que requiere el proyecto y, al mismo tiempo, "
         "deja claro cuánto dinero hace falta conseguir.", {}),
    ])

    d.subseccion("3.1 Inversión fija tangible")
    d.parrafo(f"El único activo tangible son las {D.NOTEBOOK_CANT} notebooks con las que el equipo diseña, programa "
              f"y prueba la aplicación, valorizadas en Costos en {usd(r['notebook_usd'])} cada una "
              f"({usd(i['notebooks'])} en total). Son un activo fijo porque se usan durante varios años como "
              "herramienta de trabajo. Como cada integrante trabaja con su propio equipo, no requieren un "
              "desembolso: se registran como aporte no dinerario de los socios.")

    d.subseccion("3.2 Inversión fija intangible (diferida)")
    d.parrafo("La inversión intangible reúne los gastos necesarios para construir y poner en marcha la "
              "aplicación, que no se consumen físicamente:")
    for rot, txt in [
        ("Desarrollo del software (tecnología e ingeniería):",
         f"las {num(r['horas_total'])} horas de análisis, diseño, desarrollo, pruebas y gestión calculadas con el "
         f"método de descomposición de Costos, por {usd(i['mano_obra'])}. Es el componente principal del proyecto. "
         "Al igual que las notebooks, se registra como aporte no dinerario, porque las horas las ponen los "
         "propios integrantes."),
        ("Pruebas de la API de inteligencia artificial:",
         f"los 10 millones de tokens de DeepSeek consumidos durante el desarrollo, por {usd(i['ia'])}. Forman "
         "parte de los trabajos de investigación y prueba previos al lanzamiento."),
        ("Registro de la marca:",
         f"solicitud ante el INPI en una clase (clase 42), por {usd(i['marca'])}. Es un derecho que protege el "
         "nombre de la aplicación."),
        ("Infraestructura y OCR durante el desarrollo:",
         "USD 0, porque en esa etapa se usan los planes gratuitos de Vercel, Render y Supabase, y el OCR (docTR "
         "y pdfminer.six) es de código abierto."),
        ("Constitución de la sociedad:",
         "USD 0, porque la sociedad de hecho (Sección IV de la Ley 19.550) no requiere inscripción registral y "
         "el CUIT se obtiene sin costo."),
    ]:
        d.vineta(txt, rotulo=rot)
    d.parrafo(f"La parte a desembolsar de la inversión diferida suma {usd(i['diferida_desembolso'])}, que coincide "
              "con el CAPEX imputado en Costos.")
    d.parrafo(f"Como referencia, si se contrataran los planes pagos de la nube desde el inicio, la inversión "
              f"diferida sumaría {usd(r['infra_desarrollo_pago'])} más y, con los imprevistos, el monto a "
              f"desembolsar pasaría a {usd(i['desembolso_planes_pagos'])}.", nota_destacada=True)

    d.subseccion("3.3 Capital de trabajo")
    d.parrafo("Scandalo es un servicio por suscripción: no tiene existencias (no compra materias primas ni "
              "almacena productos) y, como las suscripciones se cobran por adelantado, tampoco acumula cuentas "
              "por cobrar significativas. Al iniciar la operación no tiene deudas, por lo que el pasivo corriente "
              "es nulo. En consecuencia, el capital de trabajo se compone solo de disponibles: el dinero en caja y "
              "en banco necesario para pagar los gastos operativos mientras los ingresos no alcancen a cubrirlos.")
    d.parrafo("Como todavía no están definidos los precios de las suscripciones ni la proyección de clientes, no "
              "es posible aplicar el método del déficit acumulado máximo. Se adopta el método del período de "
              f"desfase, con un período de {MESES_CAPITAL_TRABAJO} meses: es decir, se reserva el OPEX de un año "
              "completo de operación.")
    d.parrafo(f"Se eligió un horizonte de {MESES_CAPITAL_TRABAJO} meses por prudencia. La adopción de la "
              "herramienta por parte de los negocios gastronómicos será gradual (riesgo R5) y el marketing, que "
              f"representa {pct(D.MARKETING_MES, r['opex_mes'])} del OPEX, es un gasto que hay que sostener desde "
              "el lanzamiento para conseguir los primeros clientes. Con un año de cobertura, el proyecto puede "
              "atravesar la fase de lanzamiento sin depender de que los ingresos lleguen en los primeros meses.",
              destacado=True)
    d.tabla(
        ["Concepto", "Cálculo", "Valor"],
        [["OPEX mensual (Costos)", "Gastos operativos imputados", usd(r["opex_mes"])],
         ["Período de desfase", "Meses cubiertos", f"{MESES_CAPITAL_TRABAJO} meses"],
         ["CAPITAL DE TRABAJO", f"{usd(r['opex_mes'])} × {MESES_CAPITAL_TRABAJO} meses",
          usd(i["capital_trabajo"])]],
        anchos=[170, 211, 110], junta=True,
    )
    d.parrafo("Este monto se revisará en la etapa de Rentabilidad: cuando se conozcan los precios y la proyección "
              "de clientes, el método del déficit acumulado máximo permitirá comprobar si doce meses alcanzan o si "
              "sobran.")

    d.subseccion("3.4 Imprevistos")
    d.parrafo(f"La cátedra incluye los imprevistos entre los componentes de la inversión diferida. "
              f"Se adopta una previsión del {num(IMPREVISTOS * 100)}% sobre el monto a "
              f"desembolsar (inversión diferida más capital de trabajo), es decir, {usd(i['imprevistos'])}. Cubre "
              "variaciones de precios de los servicios en dólares, consumos de la nube o de la IA mayores a los "
              "previstos y gastos menores no identificados. No se aplica sobre los aportes del equipo, porque "
              "estos no implican pagos.")

    d.subseccion("3.5 Resumen de la inversión")
    d.parrafo("La tabla siguiente reúne la inversión total y la separa entre el aporte no dinerario de los socios y "
              "el monto a desembolsar:")
    filas = [
        ["Inversión fija tangible", "Notebooks (6 unidades)", num(i["notebooks"], 2), "0,00"],
        ["Inversión fija intangible", f"Desarrollo del software ({num(r['horas_total'])} h)", num(i["mano_obra"], 2),
         "0,00"],
        ["Inversión fija intangible", "Pruebas de la API de IA (DeepSeek)", "0,00", num(i["ia"], 2)],
        ["Inversión fija intangible", "Registro de la marca (INPI)", "0,00", num(i["marca"], 2)],
        ["Inversión fija intangible", "Infraestructura y OCR en desarrollo (planes gratuitos)", "0,00",
         num(i["infra"], 2)],
        ["Inversión fija intangible", "Constitución de la sociedad de hecho", "0,00", num(i["sociedad"], 2)],
        ["Capital de trabajo", f"{MESES_CAPITAL_TRABAJO} meses de OPEX", "0,00", num(i["capital_trabajo"], 2)],
        ["Imprevistos", f"{num(IMPREVISTOS * 100)}% del monto a desembolsar", "0,00", num(i["imprevistos"], 2)],
        ["SUBTOTAL", "", num(i["aportes"], 2), num(i["desembolso"], 2)],
        ["INVERSIÓN TOTAL", "Aporte de los socios + monto a desembolsar", "", num(i["total"], 2)],
    ]
    d.tabla(["Categoría", "Concepto", "Aporte de los socios (USD)", "A desembolsar (USD)"], filas,
            anchos=[120, 181, 95, 95], junta=True)
    d.parrafo([
        ("La inversión total de Scandalo asciende a ", {}),
        (usd(i["total"]), B),
        (". De ese total, ", {}),
        (usd(i["aportes"]) + f" ({pct(i['aportes'], i['total'])})", B),
        (" corresponden al aporte no dinerario de los socios y ", {}),
        (usd(i["desembolso"]) + f" ({pct(i['desembolso'], i['total'])})", B),
        (" deben desembolsarse. Dentro del monto a desembolsar, el capital de trabajo representa "
         f"{pct(i['capital_trabajo'], i['desembolso'])}.", {}),
    ])

    d.subseccion("3.6 Momento de los desembolsos")
    d.parrafo(f"Los desembolsos no se producen todos juntos. La inversión diferida ({usd(i['diferida_desembolso'])}) "
              f"se paga durante los {D.MESES_DESARROLLO} meses de construcción: el registro de la marca al inicio y "
              "el consumo de la API de IA a medida que se hacen las pruebas. El capital de trabajo, en cambio, debe "
              "estar disponible a partir del lanzamiento, cuando empiezan a pagarse los planes de la nube, el "
              "marketing y las demás partidas del OPEX. Esta secuencia es la que deberá cubrir el Financiamiento.")

    # ------------------------------------------------------------------ 4
    d.seccion("4. Conclusión")
    d.parrafo("El cálculo de la inversión permite dimensionar el esfuerzo que requiere poner en marcha Scandalo "
              "antes de invertir o de pedir fondos. La mayor parte de la inversión no es dinero sino el trabajo y "
              f"el equipamiento del propio equipo ({pct(i['aportes'], i['total'])}). Esto es lo esperable en un "
              "proyecto de software: no se necesitan maquinarias ni instalaciones, y el principal componente es el "
              "tiempo dedicado a analizar, diseñar, desarrollar y probar la aplicación.")
    d.parrafo([
        ("El monto a desembolsar, ", {}),
        (usd(i["desembolso"]), B),
        (", está explicado casi por completo por el capital de trabajo de doce meses, que da al proyecto un año "
         "de margen para conseguir clientes. La inversión fija a desembolsar es mínima gracias a los planes "
         "gratuitos de la nube durante el desarrollo, el OCR de código abierto y la sociedad de hecho.", {}),
    ])
    d.parrafo("Estos resultados se relacionan con las etapas anteriores y siguientes:")
    for rot, txt in [
        ("Costos:", "la inversión diferida coincide con el CAPEX imputado y el capital de trabajo se calcula con el "
                    "OPEX mensual; si cambia una cifra en Costos, cambia aquí."),
        ("Localización:", "el trabajo remoto evita invertir en inmuebles; la futura expansión al Distrito "
                          "Tecnológico de Parque Patricios sumaría inversión fija y gastos de alquiler."),
        ("Análisis de riesgos:", "el riesgo de baja adopción (R5) justifica el horizonte de doce meses del capital "
                                 "de trabajo, y los planes pagos de la nube en producción se vinculan con R3."),
        ("Financiamiento:", f"deberá definir de dónde saldrán los {usd(i['desembolso'])} a desembolsar, teniendo "
                            "en cuenta que el aporte no dinerario de los socios ya cubre la mayor parte de la "
                            "inversión y que la sociedad de hecho no puede emitir acciones."),
        ("Rentabilidad:", f"tomará la inversión total de {usd(i['total'])} para calcular el período de "
                          "recuperación, el VAN y la TIR, incluirá la depreciación de las notebooks y la "
                          "amortización de la inversión intangible y revisará el capital de trabajo con el método "
                          "del déficit acumulado máximo."),
    ]:
        d.vineta(txt, rotulo=rot)

    R.ref("cat_inversion", "cat_rentabilidad")  # material de la cátedra: en Referencias, sin cita en el texto
    d.referencias(R.lista())
    return d
