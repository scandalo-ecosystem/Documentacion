"""Datos y cálculos de la etapa Costos (fuente única para el documento y el Excel anexo).

Todos los importes finales en USD. Los precios publicados en pesos se convierten con TC.
Fuentes de cada precio: ver referencias.py (APA 7) y Costos/Decisiones - Costos.md.
"""

TC = 1530.0                 # $ por USD (tipo de cambio de referencia definido por el equipo, dic-2026)
MESES_DESARROLLO = 5

# ---------------------------------------------------------------- mano de obra (bottom-up)
VALOR_HORA = {              # USD por hora (estimación del equipo)
    "Ingeniero en Sistemas": 35.0,
    "Arquitecto de Software": 35.0,
    "Desarrollador de Software": 25.0,
    "Diseñador UX/UI": 20.0,
    "Project Management": 30.0,
}

TAREAS = [  # (actividad, descripción, módulo, profesional, horas)
    ("Análisis", "Relevamiento y especificación de casos de uso y requerimientos", "Requerimientos", "Ingeniero en Sistemas", 24),
    ("Análisis", "Estudio de mercado y análisis de competencia gastronómica", "Gestión y Negocio", "Ingeniero en Sistemas", 20),
    ("Análisis", "Evaluación de factibilidad técnica, operativa y económica", "Gestión y Negocio", "Ingeniero en Sistemas", 18),
    ("Análisis", "Análisis de rentabilidad (VAN, TIR, Payback) y modelo de costos", "Gestión y Negocio", "Ingeniero en Sistemas", 20),
    ("Análisis", "Análisis de encuadre legal, propiedad intelectual y normativas de datos", "Gestión y Negocio", "Ingeniero en Sistemas", 12),
    ("Análisis", "Identificación, matriz de riesgos y plan de mitigación del proyecto", "Gestión y Negocio", "Ingeniero en Sistemas", 14),
    ("Análisis", "Investigar patrones de arquitectura para procesar imágenes", "Arquitectura", "Arquitecto de Software", 12),
    ("Análisis", "Definir la arquitectura general (frontend, backend, BD, OCR)", "Arquitectura", "Arquitecto de Software", 16),
    ("Análisis", "Comparar lenguajes/frameworks de backend para OCR", "Arquitectura", "Arquitecto de Software", 10),
    ("Análisis", "Elegir el motor de base de datos (relacional vs. NoSQL)", "Arquitectura", "Arquitecto de Software", 8),
    ("Análisis", "Definir dónde hostear la aplicación y la BD", "Arquitectura", "Arquitecto de Software", 6),
    ("Diseño", "Documentar el diagrama de arquitectura y flujo de datos", "Arquitectura", "Arquitecto de Software", 16),
    ("Análisis", "Investigar librerías o servicios de OCR para facturas", "Procesamiento de Facturas", "Desarrollador de Software", 16),
    ("Análisis", "Definir la estructura de datos a extraer de la factura", "Procesamiento de Facturas", "Arquitecto de Software", 8),
    ("Desarrollo", "Desarrollar la carga de imagen/PDF desde la app", "Procesamiento de Facturas", "Desarrollador de Software", 20),
    ("Desarrollo", "Integrar el servicio de OCR con el backend", "Procesamiento de Facturas", "Desarrollador de Software", 32),
    ("Testing", "Validar y corregir errores comunes de lectura OCR", "Procesamiento de Facturas", "Desarrollador de Software", 24),
    ("Desarrollo", "Asociar datos extraídos con la BD de ingredientes", "Procesamiento de Facturas", "Desarrollador de Software", 28),
    ("Diseño", "Diseñar el formulario de carga manual de insumos", "Carga Manual", "Diseñador UX/UI", 16),
    ("Desarrollo", "Desarrollar alta y edición manual de insumos en BD", "Carga Manual", "Desarrollador de Software", 20),
    ("Diseño", "Enlazar botón de \"carga manual\" en el flujo de facturas", "Carga Manual", "Diseñador UX/UI", 8),
    ("Testing", "Validar consistencia de formatos de carga manual", "Carga Manual", "Desarrollador de Software", 12),
    ("Desarrollo", "Desarrollar creación de receta con nombre y porciones", "Escandallos y Menú", "Desarrollador de Software", 24),
    ("Desarrollo", "Asociar ingredientes y cantidades a cada receta", "Escandallos y Menú", "Desarrollador de Software", 28),
    ("Desarrollo", "Desarrollar edición y eliminación en escandallos", "Escandallos y Menú", "Desarrollador de Software", 16),
    ("Análisis", "Investigar OCR/IA para reconocer nombres en menús", "Escandallos y Menú", "Desarrollador de Software", 20),
    ("Desarrollo", "Generar plantilla de escandallo desde plato de menú", "Escandallos y Menú", "Desarrollador de Software", 30),
    ("Desarrollo", "Desarrollar cálculo sumatorio de costo por ingrediente", "Motor de Cálculo", "Desarrollador de Software", 16),
    ("Desarrollo", "Incorporar porcentaje de merma al cálculo del costo", "Motor de Cálculo", "Desarrollador de Software", 12),
    ("Desarrollo", "Detectar qué recetas utilizan un ingrediente actualizado", "Motor de Cálculo", "Desarrollador de Software", 14),
    ("Desarrollo", "Disparar recálculo automático al cambiar precio de insumo", "Motor de Cálculo", "Desarrollador de Software", 20),
    ("Diseño", "Diseñar pantalla con costo base actualizado en la receta", "Motor de Cálculo", "Diseñador UX/UI", 12),
    ("Desarrollo", "Desarrollar ingreso de margen de ganancia deseado (%)", "Fijación de Precios", "Desarrollador de Software", 10),
    ("Desarrollo", "Calcular precio de venta sugerido según costo y margen", "Fijación de Precios", "Desarrollador de Software", 10),
    ("Diseño", "Diseñar vista simultánea de costo, margen y PVP", "Fijación de Precios", "Diseñador UX/UI", 16),
    ("Desarrollo", "Permitir guardar precio de venta definido por el usuario", "Fijación de Precios", "Desarrollador de Software", 12),
    ("Diseño", "Diseñar tableros y gráficas de evolución de precios", "Registro Histórico", "Diseñador UX/UI", 16),
    ("Desarrollo", "Desarrollar almacenamiento histórico de variaciones", "Registro Histórico", "Desarrollador de Software", 20),
    ("Desarrollo", "Desarrollar reportes y comparativas de insumos", "Registro Histórico", "Desarrollador de Software", 24),
    ("Gestión", "Gestión de proyecto, coordinación y entregables", "Transversal / Gestión", "Project Management", 80),
]

# ---------------------------------------------------------------- equipamiento
NOTEBOOK_ARS = 3_339_830.0
NOTEBOOK_CANT = 6
NOTEBOOK_DESC = ("Notebook Banghó GM-15Z13: Intel Core i7, 16 GB de RAM, 1 TB de almacenamiento, "
                 "placa de video RTX 3050 de 6 GB, Windows 11 Home")

# ---------------------------------------------------------------- infraestructura (USD/mes)
SERVICIOS = [  # (componente según diagrama de despliegue, servicio y plan, USD/mes)
    ("Frontend (interfaz web)", "Vercel Pro (1 miembro)", 20.0),
    ("Espacio de trabajo del servidor", "Render Pro (workspace)", 25.0),
    ("Backend Core", "Render, instancia 0,5 CPU / 512 MB", 7.0),
    ("Procesamiento OCR", "Render, instancia 1 CPU / 2 GB", 25.0),
    ("Base de datos, autenticación y almacenamiento (bucket)", "Supabase Pro", 25.0),
]
DOMINIO_ARS_ANUAL = 8_500.0        # scandalo.com.ar en NIC Argentina (SSL incluido en Vercel)
# Decisión del 2026-12-08, confirmada el 2026-12-09: planes gratuitos de Vercel, Render y Supabase durante el
# desarrollo; planes pagos (SERVICIOS) desde la salida a producción.
PLANES_GRATUITOS_DESARROLLO = True

# ---------------------------------------------------------------- OCR
OCR_LECTURAS_DESARROLLO_MES = 100
FACTURAS_POR_CLIENTE = 60
ESCENARIOS_OCR = [("Lanzamiento / Inicial", 10), ("Crecimiento Moderado", 50), ("Consolidación", 100)]

# ---------------------------------------------------------------- IA (DeepSeek, modelo deepseek-flash, tarifa pico)
IA_PRECIO_INPUT = 0.30             # USD por 1M tokens (cache miss)
IA_PRECIO_OUTPUT = 1.20            # USD por 1M tokens
TOKENS_INPUT_LLAMADA = 1500
TOKENS_OUTPUT_LLAMADA = 500
PRUEBAS_DIA = 50
DIAS_LABORABLES = 20
# Producción (decisión del 2026-12-08): una llamada por factura o remito procesado, más un margen para la
# interpretación de menús y las recomendaciones. Para el OPEX se toma el escenario de consolidación.
IA_MARGEN_MENUS = 0.10
IA_ESCENARIO_OPEX = "Consolidación"

# ---------------------------------------------------------------- comercialización y constitución
UMAPI_ARS = 429.68
MARCA_UMAPI = 100                  # solicitud de marca, 1 clase (clase 42)
# Forma jurídica: sociedad de hecho, hoy "sociedad de la Sección IV" de la Ley 19.550
# (arts. 21 a 26). No requiere inscripción registral; la inscripción impositiva (CUIT ante ARCA) es gratuita.
SOCIEDAD_INSCRIPCION_ARS = 0.0
SOCIEDAD_CUIT_ARS = 0.0
MARKETING_MES = 600.0              # presupuesto mensual Meta Ads (definido por el equipo)

# ---------------------------------------------------------------- OPEX recurrentes en horas
MANTENIMIENTO_HS = 5
SOPORTE_HS = 16
VALOR_HORA_OPERACION = VALOR_HORA["Desarrollador de Software"]
FIGMA_MES = 16.0
# Mensajería con proveedores (decisión del 2026-12-08): enlace wa.me de WhatsApp (sin costo, sin API) y email
# transaccional con plan gratuito (referencia: Brevo, hasta 300 emails por día).
MENSAJERIA_MES = 0.0
EXCLUIDOS_MES = [("Alquiler de oficina", "Puesto de coworking / espacio físico", 400.0),
                 ("Energía", "Consumo mensual de oficina y equipos", 80.0),
                 ("Internet", "Conexión comercial de fibra óptica", 35.0)]


# ================================================================ cálculos
def calcular():
    r = {}
    filas = []
    for act, desc, mod, prof, hs in TAREAS:
        vh = VALOR_HORA[prof]
        filas.append((act, desc, mod, prof, hs, vh, hs * vh))
    r["tareas"] = filas
    por_rol = []
    for rol in ["Arquitecto de Software", "Desarrollador de Software", "Diseñador UX/UI",
                "Project Management", "Ingeniero en Sistemas"]:
        hs = sum(f[4] for f in filas if f[3] == rol)
        por_rol.append((rol, hs, VALOR_HORA[rol], hs * VALOR_HORA[rol]))
    r["por_rol"] = por_rol
    r["horas_total"] = sum(x[1] for x in por_rol)
    r["mano_obra"] = sum(x[3] for x in por_rol)

    r["notebook_usd"] = NOTEBOOK_ARS / TC
    r["equipamiento"] = r["notebook_usd"] * NOTEBOOK_CANT

    r["infra_mes"] = sum(s[2] for s in SERVICIOS)
    r["infra_desarrollo_pago"] = r["infra_mes"] * MESES_DESARROLLO       # si se usaran planes pagos
    r["infra_desarrollo"] = 0.0 if PLANES_GRATUITOS_DESARROLLO else r["infra_desarrollo_pago"]
    r["dominio_mes"] = DOMINIO_ARS_ANUAL / 12 / TC

    r["ocr_lecturas_desarrollo"] = OCR_LECTURAS_DESARROLLO_MES * MESES_DESARROLLO
    r["ocr_escenarios"] = [(n, c, FACTURAS_POR_CLIENTE, c * FACTURAS_POR_CLIENTE) for n, c in ESCENARIOS_OCR]

    tokens_llamada = TOKENS_INPUT_LLAMADA + TOKENS_OUTPUT_LLAMADA
    pruebas_mes = PRUEBAS_DIA * DIAS_LABORABLES
    pruebas_total = pruebas_mes * MESES_DESARROLLO
    t_in = TOKENS_INPUT_LLAMADA * pruebas_total
    t_out = TOKENS_OUTPUT_LLAMADA * pruebas_total
    r.update(tokens_llamada=tokens_llamada, pruebas_mes=pruebas_mes, pruebas_total=pruebas_total,
             tokens_in=t_in, tokens_out=t_out, tokens_total=t_in + t_out,
             ia_in_usd=t_in / 1e6 * IA_PRECIO_INPUT, ia_out_usd=t_out / 1e6 * IA_PRECIO_OUTPUT)
    r["ia_desarrollo"] = r["ia_in_usd"] + r["ia_out_usd"]
    prop_in = TOKENS_INPUT_LLAMADA / tokens_llamada

    def costo_tokens(t):
        return t * prop_in / 1e6 * IA_PRECIO_INPUT + t * (1 - prop_in) / 1e6 * IA_PRECIO_OUTPUT

    r["ia_escenarios"] = []  # (escenario, clientes, facturas/mes, tokens/mes, USD/mes)
    for n, c in ESCENARIOS_OCR:
        fact = c * FACTURAS_POR_CLIENTE
        tok = fact * tokens_llamada * (1 + IA_MARGEN_MENUS)
        r["ia_escenarios"].append((n, c, fact, tok, costo_tokens(tok)))
    esc = next(e for e in r["ia_escenarios"] if e[0] == IA_ESCENARIO_OPEX)
    r["ia_tokens_prod"] = esc[3]
    r["ia_prod_llamadas"] = esc[3] / tokens_llamada
    r["ia_prod_mes"] = esc[4]

    r["marca_ars"] = UMAPI_ARS * MARCA_UMAPI
    r["marca_usd"] = r["marca_ars"] / TC
    r["sociedad_ars"] = SOCIEDAD_INSCRIPCION_ARS + SOCIEDAD_CUIT_ARS
    r["sociedad_usd"] = r["sociedad_ars"] / TC

    # (concepto, cantidad, unitario, total, se_imputa). Notebooks y mano de obra se valorizan pero no se
    # imputan: el equipo desarrolla con sus propios equipos (aporte de los socios, decisión 2026-12-04).
    r["capex"] = [
        ("Notebooks", f"{NOTEBOOK_CANT} unidades", r["notebook_usd"], r["equipamiento"], False),
        ("Mano de obra para el desarrollo", f"{r['horas_total']:.0f} horas", None, r["mano_obra"], False),
        ("Infraestructura en la nube (Vercel, Render, Supabase), planes gratuitos" if PLANES_GRATUITOS_DESARROLLO
         else "Infraestructura en la nube (Vercel, Render, Supabase)", f"{MESES_DESARROLLO} meses",
         0.0 if PLANES_GRATUITOS_DESARROLLO else r["infra_mes"], r["infra_desarrollo"], True),
        ("Tecnología OCR (docTR y pdfminer.six)", f"{r['ocr_lecturas_desarrollo']} lecturas de prueba", 0.0, 0.0, True),
        ("API de IA (DeepSeek)", "10 millones de tokens", None, r["ia_desarrollo"], True),
        ("Registro de la marca (INPI)", "1 clase", r["marca_usd"], r["marca_usd"], True),
        ("Constitución de la sociedad de hecho", "1 trámite", r["sociedad_usd"], r["sociedad_usd"], True),
    ]
    r["capex_valorizado"] = sum(x[3] for x in r["capex"])
    r["capex_aportes"] = sum(x[3] for x in r["capex"] if not x[4])
    r["capex_total"] = sum(x[3] for x in r["capex"] if x[4])
    r["capex_con_planes_pagos"] = r["capex_total"] - r["infra_desarrollo"] + r["infra_desarrollo_pago"]

    mant = MANTENIMIENTO_HS * VALOR_HORA_OPERACION
    sop = SOPORTE_HS * VALOR_HORA_OPERACION
    r["opex"] = [  # (concepto, detalle, cantidad, unitario, mensual, tipo, se_imputa)
        ("Dominio y certificado de seguridad", "Dominio scandalo.com.ar (prorrateo mensual); SSL incluido en Vercel", "1 dominio", r["dominio_mes"], r["dominio_mes"], "Fijo", True),
        ("Alojamiento: Vercel Pro", "Frontend web", "1 miembro", 20.0, 20.0, "Fijo", True),
        ("Alojamiento: Render Pro", "Espacio de trabajo del servidor", "1 suscripción", 25.0, 25.0, "Fijo", True),
        ("Alojamiento: Render Backend Core", "Instancia 0,5 CPU / 512 MB", "1 instancia", 7.0, 7.0, "Fijo", True),
        ("Alojamiento: Render Procesamiento OCR", "Instancia 1 CPU / 2 GB", "1 instancia", 25.0, 25.0, "Fijo", True),
        ("Alojamiento: Supabase Pro", "Base de datos PostgreSQL, autenticación y almacenamiento", "1 suscripción", 25.0, 25.0, "Fijo", True),
        ("Tecnología OCR: docTR y pdfminer.six", "Lectura de facturas (open source)", "6.000 lecturas", 0.0, 0.0, "Variable", True),
        ("API de IA: DeepSeek (deepseek-flash)", "Interpretación de facturas, remitos y menús", f"{num(r['ia_tokens_prod'] / 1e6, 1)} millones de tokens", None, r["ia_prod_mes"], "Variable", True),
        ("Mensajería con proveedores", "Enlace wa.me de WhatsApp y email transaccional (plan gratuito)", "Pedidos del mes", 0.0, MENSAJERIA_MES, "Variable", True),
        ("Mantenimiento adaptativo y de plataforma", "Compatibilidad con navegadores, librerías y servicios externos", f"{MANTENIMIENTO_HS} hs", VALOR_HORA_OPERACION, mant, "Fijo", False),
        ("Soporte técnico operativo y correctivo", "Bolsa de horas para corrección de errores e incidentes", f"{SOPORTE_HS} hs", VALOR_HORA_OPERACION, sop, "Fijo", False),
        ("Marketing y publicidad", "Meta Ads (Instagram, Facebook)", "Presupuesto mensual", None, MARKETING_MES, "Fijo", True),
        ("Herramientas administrativas y de colaboración", "Trello (gratuito) y Figma Professional (1 usuario)", "1 usuario", FIGMA_MES, FIGMA_MES, "Fijo", True),
    ]
    r["opex_valorizado"] = sum(x[4] for x in r["opex"])
    r["opex_aportes"] = sum(x[4] for x in r["opex"] if not x[6])
    r["opex_mes"] = sum(x[4] for x in r["opex"] if x[6])
    r["opex_anual"] = r["opex_mes"] * 12
    r["opex_fijo"] = sum(x[4] for x in r["opex"] if x[6] and x[5] == "Fijo")
    r["opex_variable"] = sum(x[4] for x in r["opex"] if x[6] and x[5] == "Variable")
    r["excluidos_mes"] = sum(x[2] for x in EXCLUIDOS_MES)
    return r


def _redondear(x, dec):
    """Redondeo comercial (mitad hacia arriba), como Excel: 2,625 -> 2,63."""
    from decimal import ROUND_HALF_UP, Decimal
    return float(Decimal(repr(x)).quantize(Decimal(1).scaleb(-dec), rounding=ROUND_HALF_UP))


def usd(x, dec=2):
    """Formato argentino: USD 1.234,56"""
    return f"USD {num(x, dec)}"


def ars(x):
    return "$" + num(x, 0)


def num(x, dec=0):
    x = _redondear(x, dec)
    return f"{x:,.{dec}f}".replace(",", "X").replace(".", ",").replace("X", ".")


if __name__ == "__main__":
    r = calcular()
    for k in ["horas_total", "mano_obra", "notebook_usd", "equipamiento", "infra_mes", "infra_desarrollo",
              "dominio_mes", "ia_desarrollo", "ia_tokens_prod", "ia_prod_mes", "capex_con_planes_pagos", "marca_usd", "sociedad_usd", "capex_valorizado", "capex_aportes", "capex_total",
              "opex_valorizado", "opex_aportes",
              "opex_mes", "opex_anual", "opex_fijo", "opex_variable"]:
        print(f"{k:18s} {r[k]:,.4f}")
