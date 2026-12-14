"""Genera el Excel anexo de Costos con fórmulas (los valores salen de costos_datos.py).

Uso: python costos_excel.py <ruta_salida.xlsx>
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side

import costos_datos as D

NO_EQUIPO = "No: aporte del equipo (trabajo y equipos propios)"
ENC = PatternFill("solid", fgColor="D99000")
FILA_A = PatternFill("solid", fgColor="EEF0E5")
TOT = PatternFill("solid", fgColor="EECA8C")
BORDE = Border(*(Side(style="thin", color="77736D"),) * 4)
F_ENC = Font(name="Arial", bold=True, color="FFFFFF", size=10)
F_TXT = Font(name="Arial", size=10, color="252321")
F_BOLD = Font(name="Arial", size=10, bold=True, color="252321")
F_TIT = Font(name="Arial", size=13, bold=True, color="B87900")
USD = '"USD" #,##0.00'
ARS = '"$" #,##0.00'
P = "'Parámetros'!"


def encabezado(ws, fila, col, titulos, anchos=None):
    for i, t in enumerate(titulos):
        c = ws.cell(row=fila, column=col + i, value=t)
        c.fill, c.font, c.border = ENC, F_ENC, BORDE
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    if anchos:
        for i, a in enumerate(anchos):
            ws.column_dimensions[ws.cell(row=1, column=col + i).column_letter].width = a


def fila(ws, f, col, valores, formatos=None, zebra=False, total=False):
    for i, v in enumerate(valores):
        c = ws.cell(row=f, column=col + i, value=v)
        c.border = BORDE
        c.font = F_BOLD if (total or i == 0) else F_TXT
        c.alignment = Alignment(vertical="top", wrap_text=True)
        if total:
            c.fill = TOT
        elif zebra:
            c.fill = FILA_A
        if formatos and formatos[i]:
            c.number_format = formatos[i]


def titulo(ws, texto):
    ws["A1"] = texto
    ws["A1"].font = F_TIT
    ws.sheet_view.showGridLines = False


def construir(ruta):
    wb = Workbook()

    # ------------------------------------------------------------ Parámetros
    ws = wb.active
    ws.title = "Parámetros"
    titulo(ws, "Parámetros y precios de referencia")
    encabezado(ws, 3, 1, ["Parámetro", "Valor", "Unidad", "Fuente"], [46, 16, 18, 70])
    params = [
        ("Tipo de cambio", D.TC, "$ por USD", "Tipo de cambio de referencia definido por el equipo (dic-2026)"),        # B4
        ("Meses de desarrollo", D.MESES_DESARROLLO, "meses", "Estimación del equipo"),                                 # B5
        ("Valor hora: Ingeniero en Sistemas", D.VALOR_HORA["Ingeniero en Sistemas"], "USD/h", "Estimación del equipo"),  # B6
        ("Valor hora: Arquitecto de Software", D.VALOR_HORA["Arquitecto de Software"], "USD/h", "Estimación del equipo"),  # B7
        ("Valor hora: Desarrollador de Software", D.VALOR_HORA["Desarrollador de Software"], "USD/h", "Estimación del equipo"),  # B8
        ("Valor hora: Diseñador UX/UI", D.VALOR_HORA["Diseñador UX/UI"], "USD/h", "Estimación del equipo"),            # B9
        ("Valor hora: Project Management", D.VALOR_HORA["Project Management"], "USD/h", "Estimación del equipo"),      # B10
        ("Notebook (precio en pesos)", D.NOTEBOOK_ARS, "$", "Publicación de Mercado Libre consultada por el equipo"),   # B11
        ("Cantidad de notebooks", D.NOTEBOOK_CANT, "unidades", "Una por integrante"),                                  # B12
        ("Vercel Pro", 20, "USD/mes", "https://vercel.com/pricing (plan pago en producción; en desarrollo, plan gratuito)"),                                                   # B13
        ("Render Pro (workspace)", 25, "USD/mes", "https://render.com/pricing (plan pago en producción; en desarrollo, plan gratuito)"),                                       # B14
        ("Render Backend Core (0,5 CPU / 512 MB)", 7, "USD/mes", "https://render.com/pricing (plan pago en producción; en desarrollo, plan gratuito)"),                         # B15
        ("Render Procesamiento OCR (1 CPU / 2 GB)", 25, "USD/mes", "https://render.com/pricing (plan pago en producción; en desarrollo, plan gratuito)"),                       # B16
        ("Supabase Pro", 25, "USD/mes", "https://supabase.com/pricing (plan pago en producción; en desarrollo, plan gratuito)"),                                               # B17
        ("Dominio scandalo.com.ar (anual)", D.DOMINIO_ARS_ANUAL, "$ por año", "NIC Argentina (https://nic.ar), arancel 2026"),   # B18
        ("DeepSeek deepseek-flash: input (cache miss, pico)", D.IA_PRECIO_INPUT, "USD por 1M tokens", "https://api-docs.deepseek.com/quick_start/pricing"),  # B19
        ("DeepSeek deepseek-flash: output (pico)", D.IA_PRECIO_OUTPUT, "USD por 1M tokens", "https://api-docs.deepseek.com/quick_start/pricing"),  # B20
        ("Valor UMAPI", D.UMAPI_ARS, "$", "https://portaltramites.inpi.gob.ar/InfoPortal/Aranceles"),                  # B21
        ("Solicitud de marca (1 clase)", D.MARCA_UMAPI, "UMAPI", "Aranceles INPI (Res. INPI 75/2026)"),                # B22
        ("Forma jurídica", "Sociedad de hecho", "-", "Sección IV de la Ley 19.550 (arts. 21 a 26)"),  # B23
        ("Inscripción registral de la sociedad de hecho", D.SOCIEDAD_INSCRIPCION_ARS, "$", "No requiere inscripción (Ley 19.550, Sección IV)"),  # B24
        ("Inscripción impositiva (CUIT ante ARCA)", D.SOCIEDAD_CUIT_ARS, "$", "Trámite gratuito"),                       # B25
        ("Marketing (Meta Ads)", D.MARKETING_MES, "USD/mes", "Presupuesto definido por el equipo"),                    # B26
        ("Figma Professional (1 usuario)", D.FIGMA_MES, "USD/mes", "https://www.figma.com/pricing"),                    # B27
        ("Horas de mantenimiento adaptativo", D.MANTENIMIENTO_HS, "hs/mes", "Estimación del equipo"),                  # B28
        ("Horas de soporte técnico", D.SOPORTE_HS, "hs/mes", "Estimación del equipo"),                                 # B29
        ("Tokens de entrada por llamada", D.TOKENS_INPUT_LLAMADA, "tokens", "Estimación del equipo"),                  # B30
        ("Tokens de salida por llamada", D.TOKENS_OUTPUT_LLAMADA, "tokens", "Estimación del equipo"),                  # B31
        ("Pruebas de IA por día (desarrollo)", D.PRUEBAS_DIA, "pruebas", "Estimación del equipo"),                     # B32
        ("Días laborables por mes", D.DIAS_LABORABLES, "días", "Estimación del equipo"),                               # B33
        ("Margen de tokens por lectura de menús", D.IA_MARGEN_MENUS, "proporción", "Estimación del equipo (10 % sobre las facturas)"),  # B34
        ("Lecturas OCR por mes (desarrollo)", D.OCR_LECTURAS_DESARROLLO_MES, "lecturas", "Estimación del equipo"),      # B35
        ("Facturas mensuales por cliente", D.FACTURAS_POR_CLIENTE, "facturas", "Estimación del equipo"),               # B36
        ("Planes gratuitos en desarrollo (1 = sí, 0 = no)", 1 if D.PLANES_GRATUITOS_DESARROLLO else 0, "-", "Decisión del 2026-12-08, confirmada el 2026-12-09"),  # B37
        ("Mensajería con proveedores (wa.me + email gratuito)", D.MENSAJERIA_MES, "USD/mes", "WhatsApp clic para chatear y plan gratuito de Brevo"),  # B38
    ]
    fmt_val = {4: ARS, 11: ARS, 18: ARS, 21: ARS, 23: None, 24: ARS, 25: ARS, 34: "0%", 37: "0", 38: USD}
    for i, (a, b, c, d) in enumerate(params):
        f = 4 + i
        fmt = fmt_val.get(f, "#,##0.00" if isinstance(b, float) and b != int(b) else "#,##0")
        fila(ws, f, 1, [a, b, c, d], [None, fmt, None, None], zebra=i % 2 == 0)

    # ------------------------------------------------------------ Mano de obra
    mo = wb.create_sheet("Mano de obra")
    titulo(mo, "Mano de obra: estimación por descomposición (Bottom-Up)")
    encabezado(mo, 3, 1, ["Actividad", "Descripción", "Módulo", "Profesional", "Horas", "Valor hora", "Total"],
               [12, 62, 26, 26, 9, 12, 13])
    roles = {"Ingeniero en Sistemas": "$B$6", "Arquitecto de Software": "$B$7",
             "Desarrollador de Software": "$B$8", "Diseñador UX/UI": "$B$9", "Project Management": "$B$10"}
    f = 4
    for i, (act, desc, mod, prof, hs) in enumerate(D.TAREAS):
        fila(mo, f, 1, [act, desc, mod, prof, hs, f"={P}{roles[prof]}", f"=E{f}*F{f}"],
             [None, None, None, None, "#,##0", USD, USD], zebra=i % 2 == 0)
        f += 1
    ult = f - 1
    fila(mo, f, 1, ["TOTAL", "", "", "", f"=SUM(E4:E{ult})", "", f"=SUM(G4:G{ult})"],
         [None, None, None, None, "#,##0", None, USD], total=True)
    mo_total = f"'Mano de obra'!$G${f}"
    mo_horas = f"'Mano de obra'!$E${f}"

    encabezado(mo, 3, 9, ["Resumen por rol", "Cant. horas", "Valor hora", "Total"])
    for col, a in zip("IJKL", [28, 12, 12, 14]):
        mo.column_dimensions[col].width = a
    r = 4
    for i, rol in enumerate(["Arquitecto de Software", "Desarrollador de Software", "Diseñador UX/UI",
                             "Project Management", "Ingeniero en Sistemas"]):
        fila(mo, r, 9, [rol, f"=SUMIF($D$4:$D${ult},I{r},$E$4:$E${ult})", f"={P}{roles[rol]}", f"=J{r}*K{r}"],
             [None, "#,##0", USD, USD], zebra=i % 2 == 0)
        r += 1
    fila(mo, r, 9, ["TOTAL", f"=SUM(J4:J{r-1})", "", f"=SUM(L4:L{r-1})"], [None, "#,##0", None, USD], total=True)

    # ------------------------------------------------------------ IA y OCR
    io = wb.create_sheet("IA y OCR")
    titulo(io, "API de IA (DeepSeek) y Tecnología OCR (docTR y pdfminer.six)")
    encabezado(io, 3, 1, ["Cálculo de tokens en desarrollo", "Valor"], [50, 18])
    calc = [
        ("Tokens por llamada", f"={P}B30+{P}B31", "#,##0"),                       # B4
        ("Pruebas mensuales", f"={P}B32*{P}B33", "#,##0"),                         # B5
        ("Pruebas totales en el desarrollo", f"=B5*{P}B5", "#,##0"),               # B6
        ("Tokens totales en el desarrollo", "=B4*B6", "#,##0"),                    # B7
    ]
    for i, (a, b, fm) in enumerate(calc):
        fila(io, 4 + i, 1, [a, b], [None, fm], zebra=i % 2 == 0)

    encabezado(io, 9, 1, ["Tipo de token", "Tokens estimados", "Precio por millón (USD)", "Costo total (USD)"])
    io.column_dimensions["C"].width = 22
    io.column_dimensions["D"].width = 18
    fila(io, 10, 1, ["Tokens de entrada (input)", f"={P}B30*B6", f"={P}B19", "=B10/1000000*C10"],
         [None, "#,##0", USD, '"USD" #,##0.000'], zebra=True)
    fila(io, 11, 1, ["Tokens de salida (output)", f"={P}B31*B6", f"={P}B20", "=B11/1000000*C11"],
         [None, "#,##0", USD, '"USD" #,##0.000'])
    fila(io, 12, 1, ["TOTAL ESTIMADO EN DESARROLLO", "=B10+B11", "", "=D10+D11"],
         [None, "#,##0", None, '"USD" #,##0.000'], total=True)

    encabezado(io, 14, 1, ["IA en producción por escenario", "Facturas mensuales", "Tokens mensuales (con menús)",
                           "Costo mensual (USD)"])
    for i, (n, c) in enumerate(D.ESCENARIOS_OCR):
        rr = 15 + i
        fila(io, rr, 1, [n, f"=D{20 + i}", f"=B{rr}*B4*(1+{P}B34)",
                         f"=C{rr}*{P}B30/B4/1000000*{P}B19+C{rr}*{P}B31/B4/1000000*{P}B20"],
             [None, "#,##0", "#,##0", '"USD" #,##0.000'], zebra=i % 2 == 0)

    encabezado(io, 19, 1, ["Escenario de adopción", "Clientes activos", "Facturas mensuales por cliente",
                           "Total lecturas OCR mensuales"])
    for i, (n, c) in enumerate(D.ESCENARIOS_OCR):
        rr = 20 + i
        fila(io, rr, 1, [n, c, f"={P}B36", f"=B{rr}*C{rr}"], [None, "#,##0", "#,##0", "#,##0"], zebra=i % 2 == 0)
    fila(io, 24, 1, ["Lecturas OCR en desarrollo", f"={P}B35*{P}B5"], [None, "#,##0"], total=True)

    # ------------------------------------------------------------ CAPEX
    cx = wb.create_sheet("CAPEX")
    titulo(cx, "CAPEX: inversión de la fase de construcción (USD)")
    encabezado(cx, 3, 1, ["CAPEX", "Cantidad / Horas", "Costo unitario", "Costo total", "¿Se imputa?"],
               [52, 26, 16, 16, 40])
    capex = [
        ("Notebooks", f'={P}B12&" unidades"', f"={P}B11/{P}B4", f"={P}B12*C4", NO_EQUIPO),
        ("Mano de obra para el desarrollo", f'=TEXT({mo_horas},"0")&" horas"', "-", f"={mo_total}", NO_EQUIPO),
        ("Infraestructura en la nube (Vercel, Render, Supabase)", f'={P}B5&" meses"', f"=IF({P}B37=1,0,SUM({P}B13:B17))", f"=C6*{P}B5", "Sí (planes gratuitos en desarrollo)"),
        ("Tecnología OCR (docTR y pdfminer.six, open source)", "='IA y OCR'!B24&\" lecturas de prueba\"", 0, 0, "Sí"),
        ("API de IA (DeepSeek)", "10 millones de tokens", "-", "='IA y OCR'!D12", "Sí"),
        ("Registro de la marca (INPI, 1 clase)", "1 clase", f"={P}B21*{P}B22/{P}B4", "=C9", "Sí"),
        ("Constitución de la sociedad de hecho", "1 trámite", f"=({P}B24+{P}B25)/{P}B4", "=C10", "Sí"),
    ]
    for i, vals in enumerate(capex):
        fila(cx, 4 + i, 1, list(vals), [None, None, USD, USD, None], zebra=i % 2 == 0)
    fila(cx, 11, 1, ["Total valorizado", "", "", "=SUM(D4:D10)", ""], [None, None, None, USD, None])
    fila(cx, 12, 1, ["Menos: aportes del equipo (no se imputan)", "", "", '=-SUMIF(E4:E10,"No*",D4:D10)', ""],
         [None, None, None, USD, None])
    fila(cx, 13, 1, ["TOTAL CAPEX", "", "", "=D11+D12", ""], [None, None, None, USD, None], total=True)
    fila(cx, 14, 1, ["Referencia: TOTAL CAPEX con planes pagos en desarrollo", "", "", f"=D13-D6+SUM({P}B13:B17)*{P}B5", ""],
         [None, None, None, USD, None])

    # ------------------------------------------------------------ OPEX
    ox = wb.create_sheet("OPEX")
    titulo(ox, "OPEX: costos operativos mensuales (USD)")
    encabezado(ox, 3, 1, ["OPEX", "Detalle / Base de cálculo", "Cantidad por mes", "Costo unitario",
                          "Costo total mensual", "Tipo", "¿Se imputa?"], [44, 58, 22, 16, 18, 10, 40])
    fila_ia = 15 + [n for n, _ in D.ESCENARIOS_OCR].index(D.IA_ESCENARIO_OPEX)
    opex = [
        ("Dominio y certificado de seguridad", "Dominio scandalo.com.ar (prorrateo mensual); SSL incluido en Vercel", "1 dominio", f"={P}B18/12/{P}B4", "=D4", "Fijo"),
        ("Alojamiento: Vercel Pro", "Frontend web", "1 miembro", f"={P}B13", "=D5", "Fijo"),
        ("Alojamiento: Render Pro", "Espacio de trabajo del servidor", "1 suscripción", f"={P}B14", "=D6", "Fijo"),
        ("Alojamiento: Render Backend Core", "Instancia 0,5 CPU / 512 MB", "1 instancia", f"={P}B15", "=D7", "Fijo"),
        ("Alojamiento: Render Procesamiento OCR", "Instancia 1 CPU / 2 GB", "1 instancia", f"={P}B16", "=D8", "Fijo"),
        ("Alojamiento: Supabase Pro", "Base de datos PostgreSQL, autenticación y almacenamiento", "1 suscripción", f"={P}B17", "=D9", "Fijo"),
        ("Tecnología OCR: docTR y pdfminer.six", "Lectura de facturas (open source)", "='IA y OCR'!D22&\" lecturas\"", 0, 0, "Variable"),
        ("API de IA: DeepSeek (deepseek-flash)", f"Interpretación de facturas, remitos y menús (escenario {D.IA_ESCENARIO_OPEX})",
         f"=ROUND('IA y OCR'!C{fila_ia}/1000000,1)&\" millones de tokens\"", "-", f"='IA y OCR'!D{fila_ia}", "Variable"),
        ("Mensajería con proveedores", "Enlace wa.me de WhatsApp y email transaccional (plan gratuito)", "Pedidos del mes", "-", f"={P}B38", "Variable"),
        ("Mantenimiento adaptativo y de plataforma", "Compatibilidad con navegadores, librerías y servicios externos", f'={P}B28&" hs"', f"={P}B8", f"={P}B28*D13", "Fijo"),
        ("Soporte técnico operativo y correctivo", "Bolsa de horas para corrección de errores e incidentes", f'={P}B29&" hs"', f"={P}B8", f"={P}B29*D14", "Fijo"),
        ("Marketing y publicidad", "Meta Ads (Instagram, Facebook)", "Presupuesto mensual", "-", f"={P}B26", "Fijo"),
        ("Herramientas administrativas y de colaboración", "Trello (gratuito) y Figma Professional (1 usuario)", "1 usuario", f"={P}B27", "=D16", "Fijo"),
    ]
    imputa = ["Sí"] * 9 + [NO_EQUIPO, NO_EQUIPO, "Sí", "Sí"]
    for i, vals in enumerate(opex):
        fila(ox, 4 + i, 1, list(vals) + [imputa[i]], [None, None, None, USD, USD, None, None], zebra=i % 2 == 0)
    f7 = [None] * 4 + [USD, None, None]
    fila(ox, 17, 1, ["Total valorizado", "", "", "", "=SUM(E4:E16)", "", ""], f7)
    fila(ox, 18, 1, ["Menos: aportes del equipo (no se imputan)", "", "", "", '=-SUMIF(G4:G16,"No*",E4:E16)', "", ""], f7)
    fila(ox, 19, 1, ["TOTAL MENSUAL", "", "", "", "=E17+E18", "", ""], f7, total=True)
    fila(ox, 20, 1, ["TOTAL ANUAL", "", "", "", "=E19*12", "", ""], f7, total=True)
    fila(ox, 21, 1, ["Costos fijos mensuales (imputados)", "", "", "", '=SUMIFS(E4:E16,F4:F16,"Fijo",G4:G16,"Sí*")', "", ""], f7)
    fila(ox, 22, 1, ["Costos variables mensuales (imputados)", "", "", "", '=SUMIFS(E4:E16,F4:F16,"Variable",G4:G16,"Sí*")', "", ""], f7)

    encabezado(ox, 24, 1, ["Gastos generales excluidos", "Motivo", "", "", "Costo mensual estimado", ""])
    for i, (c, d, v) in enumerate(D.EXCLUIDOS_MES):
        fila(ox, 25 + i, 1, [c, f"{d}. No se imputa: trabajo remoto desde los hogares (ver Localización)", "", "", v, ""],
             [None, None, None, None, USD, None], zebra=i % 2 == 0)

    wb.save(ruta)


if __name__ == "__main__":
    construir(sys.argv[1])
    print("OK", sys.argv[1])
