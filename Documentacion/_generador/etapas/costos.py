"""Costos - Scandalo. Basado en el borrador del equipo (Costos.docx + Costos Scandalo.xlsx), con
precios actualizados a fuentes oficiales. Todas las cifras salen de costos_datos.py."""

import costos_datos as D
from costos_datos import ars, num, usd
from referencias import Citador
from scandalo_docx import _sombrear
from docx.oxml import OxmlElement

ETAPA = "Costos"
CARPETA = "Parte 1/1.6 Costos"
ARCHIVO = "Costos - Scandalo"



def pct(parte, total):
    return num(parte / total * 100, 1) + "%"


def construir(DocScandalo):
    r = D.calcular()
    d = DocScandalo(etapa="Costos")
    R = Citador()
    B = {"b": True}

    # ------------------------------------------------------------------ 1
    d.seccion("1. Introducción")
    d.parrafo([
        ("El costo es, junto con el alcance y el tiempo, una de las tres restricciones que delimitan todo "
         "proyecto: cualquier cambio en las funcionalidades comprometidas o en el plazo de construcción se "
         "traduce en más o menos recursos a consumir. Por eso, en esta etapa se identifican, clasifican y "
         "cuantifican todos los desembolsos necesarios para construir ", {}),
        ("Scandalo", B),
        (" y para mantenerlo operativo una vez lanzado al mercado.", {}),
    ])
    d.parrafo("El resultado de este análisis es el insumo de las etapas siguientes: la Inversión toma los costos "
              "de la fase de construcción como inversión inicial, el Financiamiento determina de dónde saldrán "
              "esos fondos y la Rentabilidad compara los costos operativos con los ingresos esperados para "
              "evaluar la viabilidad económica del proyecto.")
    d.parrafo([
        ("Todos los importes se expresan en dólares estadounidenses. Los precios publicados en pesos se "
         "convirtieron a un tipo de cambio de referencia de ", {}),
        (f"{ars(D.TC)} por dólar", {"b": True}),
        (", fijado por el equipo al 4 de diciembre de 2026 y contrastado con la cotización del Banco de la "
         "Nación Argentina " + R.c("bna") + ", lo que permite que las cifras no pierdan vigencia frente a la "
         "inflación.", {}),
    ])

    # ------------------------------------------------------------------ 2
    d.seccion("2. Definición de costo")
    d.parrafo("Se entiende por costo a todo recurso económico que debe consumirse para obtener un bien o prestar "
              "un servicio. Según la posibilidad de asignarlo de forma clara a la aplicación, se distinguen "
              "costos directos e indirectos.")

    d.subseccion("2.1 Costos directos")
    d.parrafo("Son los gastos que pueden rastrearse y asignarse de forma clara y exclusiva al proyecto. El "
              "componente principal es la mano de obra del equipo técnico, complementado por el equipamiento y "
              "los servicios tecnológicos que la aplicación utiliza:")
    for rot, txt in [
        ("Equipamiento:", "computadoras con las que el equipo diseña, programa y prueba la aplicación. Se valoriza, "
                          "pero no se imputa al total porque cada integrante trabaja con su propio equipo."),
        ("Alojamiento de la aplicación:", "servicios en la nube que ejecutan el frontend (Vercel), el backend y "
                                          "el procesamiento OCR (Render) y la base de datos, la autenticación y el "
                                          "almacenamiento de comprobantes (Supabase)."),
        ("Tecnología OCR:", "motor que extrae los datos de las facturas de proveedores. Solo genera costo si no "
                            "es de código abierto."),
        ("Inteligencia artificial:", "API que valida e interpreta el texto de facturas, remitos y menús, "
                                     "estructura listas de ingredientes y sugiere escandallos."),
        ("Dominio y certificados de seguridad:", "dirección web de la aplicación y cifrado de las conexiones."),
        ("Mantenimiento adaptativo y de plataforma:", "ajustes para mantener la compatibilidad con navegadores, "
                                                       "librerías y servicios externos, a cargo del propio equipo."),
        ("Soporte técnico operativo y correctivo:", "atención de incidentes y corrección de errores reportados por "
                                                    "los usuarios, a cargo del propio equipo."),
        ("Mano de obra:", "horas de Ingeniero en Sistemas, Arquitecto de Software, Desarrollador de Software, "
                          "Diseñador UX/UI y Project Management. Las tareas las realizan los propios "
                          "integrantes, por lo que se valoriza pero no se imputa al total."),
    ]:
        d.vineta(txt, rotulo=rot)

    d.subseccion("2.2 Costos indirectos")
    d.parrafo("Son gastos generales que no pueden asignarse a una tarea o línea de código en particular, pero que "
              "sostienen la actividad del emprendimiento. Para Scandalo aplican los siguientes:")
    for rot, txt in [
        ("Marketing y publicidad:", "campañas en redes sociales para captar locales gastronómicos."),
        ("Registro de la marca “Scandalo”:", "solicitud ante el INPI para proteger el nombre comercial."),
        ("Constitución de la sociedad:", "conformación de la sociedad de hecho entre los integrantes del equipo, "
                                          "que no tiene costo (ver punto 5.6)."),
        ("Herramientas de software administrativo y colaboración:", "organización de tareas y diseño de "
                                                                    "interfaces."),
        ("Alquiler de oficina, energía e internet:", "se identifican como gastos generales típicos, pero no se "
                                                     "imputan al proyecto porque el equipo trabaja de forma remota "
                                                     "desde sus hogares, tal como se definió en la etapa de "
                                                     "Localización (ver punto 5.7)."),
    ]:
        d.vineta(txt, rotulo=rot)

    # ------------------------------------------------------------------ 3
    d.seccion("3. Clasificación de los costos")
    d.parrafo("A su vez, los costos directos e indirectos pueden clasificarse según el momento en que se "
              "producen, en costos de inversión inicial (CAPEX) y costos operativos recurrentes (OPEX), y según "
              "su comportamiento frente al nivel de actividad, en costos fijos y variables.")

    d.subseccion("3.1 CAPEX")
    d.parrafo("El CAPEX comprende todos los desembolsos únicos realizados durante la fase de construcción para "
              f"crear el activo tecnológico antes del lanzamiento. Estimamos que la construcción del software "
              f"llevará aproximadamente {D.MESES_DESARROLLO} meses. Incluye el equipamiento, la mano de obra del "
              "desarrollo, el alojamiento, la tecnología OCR y la API de IA utilizados durante las pruebas, el "
              "registro de la marca y la constitución de la sociedad.")
    d.parrafo("El equipamiento y la mano de obra se valorizan para dimensionar el esfuerzo que requiere el "
              "proyecto, pero no se imputan al total: los integrantes realizarán las tareas de desarrollo con sus "
              "propios equipos, por lo que no representan un desembolso.", destacado=True)

    d.subseccion("3.2 OPEX")
    d.parrafo("El OPEX reúne los costos recurrentes necesarios para mantener la plataforma funcionando y "
              "comercializarla una vez que sale a producción: dominio y certificados, mantenimiento, soporte "
              "técnico, alojamiento, tecnología OCR, API de IA, marketing y herramientas de colaboración.")
    d.parrafo("Los servicios de alojamiento, OCR e IA aparecen en ambas clasificaciones porque, una vez "
              "comercializada la aplicación, el consumo mensual de los usuarios reales pasa a ser un gasto "
              "operativo directo.", nota_destacada=True)

    d.subseccion("3.3 Costos fijos y variables")
    d.parrafo("Los costos fijos no dependen de la cantidad de locales que usen la aplicación, mientras que los "
              "variables crecen a medida que aumenta el uso:")
    d.vineta("suscripciones de alojamiento (Vercel, Render y Supabase), dominio, marketing y herramientas de "
             "colaboración. El mantenimiento y el soporte técnico también son fijos, pero los realiza el propio "
             "equipo y no se imputan.", rotulo="Fijos:")
    d.vineta("API de IA (se paga por token procesado) y tecnología OCR (lecturas de facturas). Si el consumo "
             "supera los límites incluidos en los planes contratados, también el alojamiento pasa a tener un "
             "componente variable.", rotulo="Variables:")

    # ------------------------------------------------------------------ 4
    d.seccion("4. Método de análisis de costos")
    d.parrafo("El método de costeo es el proceso para calcular, organizar y prever todos los recursos monetarios "
              "necesarios para completar un trabajo. Sirve para definir el presupuesto base y controlar los "
              "gastos desde el inicio hasta el final. A continuación se mencionan los métodos existentes para la "
              "estimación de costos de desarrollo de software y por qué se adopta o descarta cada uno:")
    for rot, txt in [
        ("Modelo COCOMO:", "modelo algorítmico que estima el esfuerzo y el costo a partir del tamaño del software "
                           "medido en líneas de código (LOC). No se utiliza porque requiere estimar las líneas de "
                           "código de forma anticipada, métrica difícil de prever con precisión en etapas "
                           "iniciales."),
        ("Puntos de Función:", "mide el tamaño del software desde la perspectiva del usuario, evaluando la "
                               "complejidad de entradas, salidas, consultas y archivos. Se descarta porque implica "
                               "una medición abstracta de elementos de interfaz y base de datos que agrega "
                               "complejidad al análisis."),
        ("Juicio de Expertos:", "consulta a especialistas con experiencia en proyectos similares. Aplica sobre "
                                "todo a desarrollos con tecnologías novedosas de las que se tiene poco "
                                "conocimiento, que no es el caso de Scandalo."),
        ("Estimación Análoga:", "compara el proyecto con iniciativas pasadas similares y ajusta sus costos "
                                "históricos. No se utiliza porque el equipo no dispone de experiencia en "
                                "proyectos equivalentes."),
        ("Técnica de Descomposición (Bottom-Up):", "divide el software en módulos y tareas pequeñas, calcula el "
                                                   "costo de cada una y suma las partes. Es el método adoptado: "
                                                   "resulta intuitivo y se apoya directamente en las tareas del "
                                                   "Marco lógico definido en la etapa de Objetivos."),
    ]:
        d.vineta(txt, rotulo=rot)

    # ------------------------------------------------------------------ 5
    d.seccion("5. Detalle de los costos")

    d.subseccion("5.1 Equipamiento")
    d.parrafo([
        (f"Se valorizaron {D.NOTEBOOK_CANT} equipos de trabajo, uno para cada integrante del equipo "
         "(Ancherama Ignacio, Trotta Milagros, Della Vecchia Priscila, Sanchez Agustín, Gonzalez Tomás y Vazquez "
         f"Julián), con las siguientes especificaciones: {D.NOTEBOOK_DESC}. Su precio de lista es de ", {}),
        (ars(D.NOTEBOOK_ARS), {"b": True}),
        (", según una publicación de Mercado Libre consultada por el equipo " + R.c("ml"), {}),
        (f", equivalente a {usd(r['notebook_usd'])} por unidad y {usd(r['equipamiento'])} en total.", {}),
    ])
    d.parrafo("Este importe no se imputa al total del CAPEX, ya que cada integrante realizará las tareas de "
              "desarrollo con su propio equipo.", destacado=True)

    d.subseccion("5.2 Mano de obra")
    d.parrafo([
        ("Se aplicó la técnica de descomposición: cada tarea del Marco lógico se asignó al perfil profesional "
         "correspondiente y se estimaron sus horas. El resultado es de ", {}),
        (f"{num(r['horas_total'])} horas", B),
        (" de trabajo, con un costo de ", {}),
        (usd(r["mano_obra"]), B),
        (". Los valores por hora son una estimación del equipo.", {}),
    ])
    d.parrafo("Este costo se valoriza para dimensionar el esfuerzo del proyecto, pero no se imputa al total del "
              "CAPEX, ya que las tareas de desarrollo las realizarán los propios integrantes del equipo.",
              destacado=True)
    d.tabla(
        ["Actividad", "Descripción", "Módulo", "Profesional", "Horas", "Total (USD)"],
        [[a, desc, mod, prof, str(hs), num(tot)] for a, desc, mod, prof, hs, vh, tot in r["tareas"]]
        + [["TOTAL", "", "", "", num(r["horas_total"]), num(r["mano_obra"])]],
        anchos=[68, 160, 84, 88, 42, 49],
    )
    d.parrafo("Agrupando las horas por perfil profesional:")
    d.tabla(
        ["Perfil profesional", "Horas", "Valor hora (USD)", "Total (USD)"],
        [[rol, num(hs), num(vh), num(tot)] for rol, hs, vh, tot in r["por_rol"]]
        + [["TOTAL", num(r["horas_total"]), "", num(r["mano_obra"])]],
        anchos=[191, 90, 105, 105], junta=True,
    )

    d.subseccion("5.3 Infraestructura en la nube")
    d.parrafo([
        ("Los servicios se definieron a partir del diagrama de despliegue de la aplicación. El frontend web se "
         "aloja en ", {}),
        ("Vercel " + R.c("vercel"), {}),
        ("; el backend principal y el servicio de procesamiento OCR, en dos instancias de ", {}),
        ("Render " + R.c("render"), {}),
        ("; y la base de datos, el almacenamiento de comprobantes (bucket) y la autenticación de usuarios, en ", {}),
        ("Supabase " + R.c("supabase_precios"), {}),
        (". El plan Pro de Supabase incluye 100.000 usuarios activos mensuales, 8 GB de base de datos, 100 GB "
         "de almacenamiento, 250 GB de transferencia y copias de seguridad diarias.", {}),
    ])
    d.parrafo(f"Durante los {D.MESES_DESARROLLO} meses de desarrollo se utilizarán los planes gratuitos de los tres "
              "servicios, y los planes pagos de la tabla siguiente se contratarán al salir a producción. Así, la "
              "infraestructura no suma al CAPEX y sí forma parte del OPEX. Los planes gratuitos de Vercel y Render "
              "están limitados a uso personal o no comercial, condición que se cumple mientras la aplicación no "
              "tenga clientes; en producción, los planes pagos aportan copias de seguridad diarias y mayor "
              "disponibilidad frente al riesgo de interrupciones del servicio (R3).")
    d.parrafo(f"Como referencia, si se contrataran los planes pagos desde el inicio del desarrollo, la infraestructura "
              f"sumaría {usd(r['infra_desarrollo_pago'])} y el CAPEX ascendería a "
              f"{usd(r['capex_con_planes_pagos'])}.", nota_destacada=True)
    d.tabla(
        ["Componente", "Servicio y plan", "Costo mensual (USD)"],
        [[c, s, num(v, 2)] for c, s, v in D.SERVICIOS]
        + [["TOTAL MENSUAL", "", num(r["infra_mes"], 2)]],
        anchos=[200, 181, 110], junta=True,
    )
    d.parrafo([
        ("A esto se suma el dominio scandalo.com.ar, con un arancel anual de ", {}),
        (ars(D.DOMINIO_ARS_ANUAL) + ", según los aranceles 2026 de NIC Argentina " + R.c("nic"), {}),
        (f" ({usd(r['dominio_mes'])} por mes). El certificado de seguridad (SSL) está incluido sin costo en "
         "Vercel.", {}),
    ])
    d.parrafo("Para enviar los pedidos a los proveedores, la mensajería tampoco genera costo. Por WhatsApp se usa "
              "la función de clic para chatear: un enlace wa.me que abre el chat con el proveedor y el pedido ya "
              f"redactado, sin necesidad de contratar una API {R.c('whatsapp')}. Por correo electrónico se usa el "
              "plan gratuito de un proveedor de email transaccional; se toma como referencia el de Brevo, que "
              f"permite enviar hasta 300 correos por día {R.c('brevo')}, suficiente para el volumen de pedidos "
              "previsto.")

    d.subseccion("5.4 Tecnología OCR")
    d.parrafo([
        ("Para el escaneo de facturas se eligió ", {}),
        ("docTR", {"b": True}), (" " + R.c("doctr"), {}),
        (", un motor de código abierto basado en aprendizaje profundo (licencia Apache 2.0), complementado con ", {}),
        ("pdfminer.six", {"b": True}), (" " + R.c("pdfminer"), {}),
        (" (licencia MIT) para extraer el texto de los PDF nativos. Ninguno tiene costos de licenciamiento por "
         "volumen y ambos se ejecutan en la instancia de procesamiento OCR de Render, por lo que su costo ya está "
         "incluido en la infraestructura (ver la etapa de Tecnología).", {}),
    ])
    d.parrafo(f"Durante la construcción, el consumo responde a pruebas de integración, validación de formatos de "
              f"facturas y casos de borde: {D.OCR_LECTURAS_DESARROLLO_MES} lecturas por mes × "
              f"{D.MESES_DESARROLLO} meses = {num(r['ocr_lecturas_desarrollo'])} lecturas. En producción, el "
              f"consumo depende de los locales activos y de las facturas que procesa cada uno (estimadas en "
              f"{D.FACTURAS_POR_CLIENTE} por mes):")
    d.tabla(
        ["Escenario de adopción", "Clientes activos", "Facturas mensuales por cliente", "Lecturas OCR mensuales"],
        [[n, num(c), num(f), num(t)] for n, c, f, t in r["ocr_escenarios"]],
        anchos=[151, 100, 120, 120], junta=True,
    )

    d.subseccion("5.5 API de inteligencia artificial")
    d.parrafo([
        ("Se eligió la API de ", {}),
        ("DeepSeek", {"b": True}),
        (" (modelo deepseek-flash), que ofrece una gran capacidad de análisis a muy bajo costo: ", {}),
        (f"USD {num(D.IA_PRECIO_INPUT, 2)} por millón de tokens de entrada y USD {num(D.IA_PRECIO_OUTPUT, 2)} por "
         "millón de tokens de salida " + R.c("deepseek_precios") + ". Se toma la tarifa en horario pico; fuera "
         "de ese horario el precio se reduce a la mitad", {}),
        (". Permite validar e interpretar el texto de facturas, remitos y menús, estructurar listas de ingredientes y sugerir escandallos sin disparar el "
         "presupuesto.", {}),
    ])
    d.parrafo(f"Cada llamada promedio consume {num(D.TOKENS_INPUT_LLAMADA)} tokens de entrada (texto de la factura, "
              f"el remito o el menú más las instrucciones del sistema) y {num(D.TOKENS_OUTPUT_LLAMADA)} tokens de salida (estructura "
              f"JSON con los datos identificados), es decir {num(r['tokens_llamada'])} tokens. Con "
              f"{D.PRUEBAS_DIA} pruebas diarias (desarrolladores, tests automatizados y validaciones de QA) durante "
              f"{D.DIAS_LABORABLES} días laborables, se obtienen {num(r['pruebas_mes'])} pruebas mensuales y "
              f"{num(r['pruebas_total'])} en los {D.MESES_DESARROLLO} meses de desarrollo:")
    d.tabla(
        ["Tipo de token", "Tokens estimados", "Precio por millón (USD)", "Costo total (USD)"],
        [["Entrada (input)", num(r["tokens_in"]), num(D.IA_PRECIO_INPUT, 2), num(r["ia_in_usd"], 2)],
         ["Salida (output)", num(r["tokens_out"]), num(D.IA_PRECIO_OUTPUT, 2), num(r["ia_out_usd"], 2)],
         ["TOTAL EN DESARROLLO", num(r["tokens_total"]), "", num(r["ia_desarrollo"], 2)]],
        anchos=[151, 110, 120, 110], junta=True,
    )
    d.parrafo(f"Aunque los tokens de salida cuestan cuatro veces más que los de entrada, el costo se mantiene muy "
              f"bajo. En producción, cada factura o remito procesado genera una llamada a la IA (validación e "
              f"identificación de sus datos), a la que se suma un {num(D.IA_MARGEN_MENUS * 100)}% adicional para "
              f"la interpretación de menús y las recomendaciones. Con la misma proporción entre entrada y salida, "
              f"el consumo en cada escenario de adopción es el siguiente:")
    d.tabla(
        ["Escenario de adopción", "Facturas mensuales", "Tokens mensuales (millones)", "Costo mensual (USD)"],
        [[n, num(f), num(t / 1e6, 1), num(c, 2)] for n, cl, f, t, c in r["ia_escenarios"]],
        anchos=[151, 100, 130, 110], junta=True,
    )
    d.parrafo(f"Para el OPEX se toma, por prudencia, el escenario de {D.IA_ESCENARIO_OPEX.lower()}: "
              f"{num(r['ia_tokens_prod'] / 1e6, 1)} millones de tokens por mes, que representan "
              f"{usd(r['ia_prod_mes'])} mensuales.")

    d.subseccion("5.6 Comercialización y constitución")
    d.vineta([
        (f"la solicitud de registro en una clase (clase 42, servicios de software) cuesta {D.MARCA_UMAPI} UMAPI. "
         f"Con la UMAPI a ", {}),
        ("$" + num(D.UMAPI_ARS, 2) + ", según los aranceles vigentes " + R.c("inpi"), {}),
        (f", el arancel es de {ars(r['marca_ars'])} ({usd(r['marca_usd'])}).", {}),
    ], rotulo="Registro de la marca (INPI):")
    d.vineta([
        ("los seis integrantes conformarán una sociedad de hecho, hoy regulada como sociedad de la ", {}),
        ("Sección IV de la Ley General de Sociedades N.° 19.550 " + R.n("ley19550") + ", artículos 21 a 26", {}),
        (". No requiere inscripción registral ni pago de tasas; basta con la inscripción impositiva ante ARCA, "
         "que es gratuita, por lo que su costo es de $0. Como contrapartida, los socios responden frente a "
         "terceros de forma mancomunada y por partes iguales (art. 24).", {}),
    ], rotulo="Constitución de la sociedad de hecho:")
    d.vineta(f"presupuesto mensual de {usd(D.MARKETING_MES)} en Meta Ads (Instagram y Facebook), definido por el "
             "equipo para la captación de locales gastronómicos.", rotulo="Marketing y publicidad:")
    d.vineta([
        ("Trello en su versión gratuita para la organización de tareas y ", {}),
        ("Figma Professional " + R.c("figma"), {}),
        (f" para el diseño de interfaces ({usd(D.FIGMA_MES)} por mes, un usuario).", {}),
    ], rotulo="Herramientas de colaboración:")

    d.subseccion("5.7 Gastos generales excluidos")
    d.parrafo([
        ("En el análisis inicial se consideraron los siguientes gastos generales. ", {}),
        ("No se imputan a los costos del proyecto", {"b": True, "color": "3D4400"}),
        (" porque el equipo trabajará de forma remota desde sus hogares, con reuniones presenciales esporádicas "
         "en Campana, tal como se fundamentó en la etapa de Localización:", {}),
    ])
    d.tabla(
        ["Gasto general", "Detalle", "Costo mensual estimado (USD)"],
        [[c, det, num(v, 2)] for c, det, v in D.EXCLUIDOS_MES]
        + [["TOTAL EXCLUIDO", "", num(r["excluidos_mes"], 2)]],
        anchos=[150, 211, 130], junta=True,
    )
    d.parrafo(f"Esta decisión representa un ahorro de {usd(r['excluidos_mes'])} por mes "
              f"({usd(r['excluidos_mes'] * 12)} por año). Si en el futuro se concreta la expansión al Distrito "
              "Tecnológico de Parque Patricios, estos gastos deberán incorporarse al OPEX.")

    d.subseccion("5.8 Resumen de CAPEX")
    d.parrafo(f"Costo total de la fase de construcción ({D.MESES_DESARROLLO} meses). Los conceptos que aporta "
              "el equipo se muestran valorizados, pero se descuentan del total:").paragraph_format.keep_with_next = True
    d.tabla(
        ["Concepto", "Cantidad", "Costo unitario (USD)", "Costo total (USD)", "¿Se imputa?"],
        [[c, cant, "-" if u is None else num(u, 2), num(t, 2), "Sí" if imp else "No (aporte del equipo)"]
         for c, cant, u, t, imp in r["capex"]]
        + [["Total valorizado", "", "", num(r["capex_valorizado"], 2), ""],
           ["Menos: aportes del equipo", "", "", "-" + num(r["capex_aportes"], 2), ""],
           ["TOTAL CAPEX", "", "", num(r["capex_total"], 2), ""],
           ["Referencia: TOTAL con planes pagos en desarrollo*", "", "", num(r["capex_con_planes_pagos"], 2), ""]],
        anchos=[160, 96, 72, 72, 91], junta=True,
    )
    d.parrafo([(
        f"* Parte del total valorizado ({usd(r['capex_valorizado'])}) y descuenta los aportes del equipo "
        f"({usd(r['capex_aportes'])}): las 6 notebooks ({usd(r['equipamiento'])}) y la mano de obra del desarrollo "
        f"({usd(r['mano_obra'])}). Se descuentan porque no son un desembolso: los integrantes ponen sus propios "
        f"equipos y su trabajo. Así se llega al TOTAL CAPEX de {usd(r['capex_total'])}. A ese total se le quita la "
        f"nube con planes gratuitos ({usd(r['infra_desarrollo'])}) y se le suman los planes pagos durante los "
        f"{D.MESES_DESARROLLO} meses de construcción ({usd(r['infra_mes'])} por mes × {D.MESES_DESARROLLO} = "
        f"{usd(r['infra_desarrollo_pago'])}): {usd(r['capex_total'])} − {usd(r['infra_desarrollo'])} + "
        f"{usd(r['infra_desarrollo_pago'])} = {usd(r['capex_con_planes_pagos'])}. Es solo una referencia y no se "
        "suma al total.", {"size": 9})])

    d.subseccion("5.9 Resumen de OPEX")
    d.parrafo("Costos operativos mensuales una vez que la aplicación sale a producción. El mantenimiento y el "
              "soporte técnico los realiza el propio equipo, por lo que se valorizan pero no se imputan:").paragraph_format.keep_with_next = True
    t_opex = d.tabla(
        ["Concepto", "Detalle", "Cantidad por mes", "Costo mensual (USD)", "Tipo", "¿Se imputa?"],
        [[c, det, cant, num(m, 2), t, "Sí" if imp else "No"] for c, det, cant, u, m, t, imp in r["opex"]]
        + [["Total valorizado", "", "", num(r["opex_valorizado"], 2), "", ""],
           ["Menos: aportes del equipo", "", "", "-" + num(r["opex_aportes"], 2), "", ""],
           ["TOTAL MENSUAL", "", "", num(r["opex_mes"], 2), "", ""],
           ["TOTAL ANUAL*", "", "", num(r["opex_anual"], 2), "", ""]],
        anchos=[106, 134, 64, 58, 56, 73],
    )
    # La tabla ocupa una página entera: la nota * va como última fila (todas las columnas unidas) para que no
    # quede separada de los totales en la página siguiente.
    no_imp = [(c, cant, u, m) for c, det, cant, u, m, t, imp in r["opex"] if not imp]
    nota = (f"* Parte del total valorizado ({usd(r['opex_valorizado'])} por mes) y descuenta los aportes del equipo "
            f"({usd(r['opex_aportes'])} por mes): "
            + " y ".join(f"{c.lower()} ({cant} × {usd(u)} por hora = {usd(m)})" for c, cant, u, m in no_imp)
            + ". Se descuentan porque no son un desembolso: esas tareas las hacen los propios integrantes. Así se "
            f"llega al TOTAL MENSUAL de {usd(r['opex_mes'])}, que multiplicado por 12 meses da el TOTAL ANUAL: "
            f"{usd(r['opex_mes'])} × 12 = {usd(r['opex_anual'])}.")
    fila = t_opex.add_row()
    celda = fila.cells[0].merge(fila.cells[-1])
    _sombrear(celda._tc.get_or_add_tcPr(), "F7F4EE")
    par = celda.paragraphs[0]
    d._fmt_celda(par)
    d._runs(par, [(nota, {"size": 9})])
    trpr = fila._tr.get_or_add_trPr()
    trpr.append(OxmlElement("w:cantSplit"))
    for f in t_opex.rows[-5:-1]:
        f._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
        for c in f.cells:
            for pp in c.paragraphs:
                pp.paragraph_format.keep_with_next = True

    # ------------------------------------------------------------------ 6
    d.seccion("6. Conclusión")
    d.parrafo([
        ("La construcción de Scandalo requiere una inversión de ", {}),
        (usd(r["capex_total"]), B),
        (f" durante {D.MESES_DESARROLLO} meses, que corresponde al registro de la marca y a la API de IA: la "
         "infraestructura en la nube se cubre con planes gratuitos durante el desarrollo y la tecnología OCR y la constitución de la sociedad de hecho no tienen costo. "
         "A esto se suma el aporte del propio equipo, valorizado en ", {}),
        (usd(r["capex_aportes"]), B),
        (" (mano de obra y equipamiento), que no implica un desembolso porque los integrantes desarrollarán la "
         "aplicación con sus propios equipos.", {}),
    ])
    d.parrafo([
        ("Una vez en producción, el OPEX asciende a ", {}),
        (f"{usd(r['opex_mes'])} por mes ({usd(r['opex_anual'])} por año)", B),
        (f". El {pct(r['opex_fijo'], r['opex_mes'])} son costos fijos, con el marketing como principal componente "
         f"({pct(D.MARKETING_MES, r['opex_mes'])}), por lo que el costo de atender a un local adicional es "
         "mínimo: la estructura escala con muy bajo costo marginal mientras el consumo se mantenga dentro de los "
         "límites de los planes contratados. Si el equipo decidiera contratar los planes pagos de la nube "
         f"desde el inicio del desarrollo, el CAPEX ascendería a {usd(r['capex_con_planes_pagos'])}.", {}),
    ])
    d.parrafo("Estas cifras alimentan directamente las etapas siguientes: el CAPEX constituye la base de la "
              "Inversión, define el monto a cubrir en el Financiamiento y, junto con el OPEX, es el punto de "
              "partida del flujo de fondos con el que se calcularán el VAN, la TIR y el período de recuperación "
              "en la etapa de Rentabilidad. El detalle completo y editable de los cálculos se incluye en el "
              "anexo “Anexo - Costos Scandalo.xlsx”.")
    R.ref("cpciba_honorarios")  # respaldo de los valores hora (5.2): solo en Referencias, sin cita en el texto
    d.referencias(R.lista())
    return d
