"""Financiamiento - Scandalo. Toma el monto a desembolsar de Inversión (etapas/inversion.py), que a su vez toma
todo de costos_datos.py.

Decisiones del usuario (2026-12-08):
- Fuente: aporte propio de los 6 socios, en partes iguales.
- Forma: cuotas mensuales durante los 5 meses de construcción, para que la reserva esté completa al lanzar.
- Las demás fuentes se describen en general, sin programas concretos.
"""

import math

import costos_datos as D
from costos_datos import num, usd
from etapas import inversion as INV
from referencias import Citador

ETAPA = "Financiamiento"
CARPETA = "Parte 1/1.7 Financiamiento"
ARCHIVO = "Financiamiento - Scandalo"

SOCIOS = 6


def _c(x):
    return D._redondear(x, 2)


def _cuota(monto, meses):
    """Cuota mensual por socio, redondeada hacia arriba al centavo para que el fondo no quede corto."""
    return math.ceil(round(monto / (SOCIOS * meses) * 100, 6)) / 100


def calcular():
    i = INV.calcular()
    r = i["r"]
    f = {"i": i, "r": r}
    meses = D.MESES_DESARROLLO
    f["monto"] = i["desembolso"]
    f["por_socio"] = _c(f["monto"] / SOCIOS)
    f["cuota"] = _cuota(f["monto"], meses)
    f["aporte_mes"] = _c(f["cuota"] * SOCIOS)
    f["aportado"] = _c(f["aporte_mes"] * meses)
    f["aportado_por_socio"] = _c(f["cuota"] * meses)
    f["sobrante"] = _c(f["aportado"] - f["monto"])
    ia_mes = _c(i["ia"] / meses)
    filas, saldo = [], 0.0
    for m in range(1, meses + 1):
        egresos = ia_mes + (i["marca"] + i["sociedad"] + i["infra"] if m == 1 else 0.0)
        saldo = _c(saldo + f["aporte_mes"] - egresos)
        filas.append((m, f["aporte_mes"], _c(egresos), saldo))
    f["caja_construccion"] = filas
    f["saldo_lanzamiento"] = saldo
    f["saldo_sin_ingresos"] = _c(saldo - i["capital_trabajo"])
    f["meses_cobertura"] = saldo / r["opex_mes"]
    f["monto_pagos"] = i["desembolso_planes_pagos"]
    f["cuota_pagos"] = _cuota(f["monto_pagos"], meses)
    return f


def construir(DocScandalo):
    f = calcular()
    i, r = f["i"], f["r"]
    meses = D.MESES_DESARROLLO
    d = DocScandalo(etapa=ETAPA)
    R = Citador()
    B = {"b": True}

    # ------------------------------------------------------------------ 1
    d.seccion("1. Introducción")
    d.parrafo([
        ("El financiamiento es el proceso por el cual una persona o una empresa consigue los fondos para llevar "
         "adelante un proyecto. En la etapa de Inversión se determinó cuánto dinero hay que desembolsar para "
         "construir y lanzar ", {}),
        ("Scandalo", B),
        ("; en esta etapa se analiza de dónde saldrá ese dinero, en qué momento tiene que estar disponible y qué "
         "obligaciones futuras genera.", {}),
    ])
    d.parrafo("Según la cátedra, todo financiamiento implica una obligación futura: un crédito bancario exige "
              "pagar cuotas periódicas con intereses, y los aportes de los socios se retribuyen con la distribución "
              "de las ganancias. Elegir la fuente adecuada, por lo tanto, no solo resuelve cómo empezar, sino "
              "también cuánto le costará al proyecto el dinero que usa, un dato que la etapa de Rentabilidad "
              "necesita para evaluar si Scandalo conviene.")
    d.parrafo("El capítulo se organiza en tres partes: primero se describen las fuentes de financiación disponibles "
              "y se evalúa cuáles le sirven a Scandalo; luego se presenta el planeamiento financiero propuesto por la "
              "cátedra; y por último se determina la financiación necesaria, con el plan de aportes de los socios y "
              "el presupuesto de caja de la construcción.")

    # ------------------------------------------------------------------ 2
    d.seccion("2. Fuentes de financiación")
    d.parrafo("Las fuentes de financiación son las personas, entidades o empresas, públicas o privadas, a las que se "
              "puede recurrir para conseguir fondos. Según su origen, se clasifican en dos grupos:")
    for rot, txt in [
        ("Fuentes internas:", "los recursos que aportan los propios dueños del proyecto, ya sea dinero, bienes o "
                              "trabajo. Dan independencia, porque no se depende de terceros, y transmiten confianza: "
                              "quienes ponen su propio dinero demuestran que creen en el proyecto."),
        ("Fuentes externas:", "los recursos que provienen de terceros, como bancos, organismos públicos o "
                              "inversores. Permiten conseguir montos mayores, pero a cambio de intereses, de ceder "
                              "parte de la propiedad o de cumplir requisitos y plazos ajenos."),
    ]:
        d.vineta(txt, rotulo=rot)
    d.parrafo("La tabla siguiente resume las fuentes más utilizadas por los emprendimientos, con sus ventajas y "
              "desventajas, y evalúa si le sirven a Scandalo en su etapa actual:")
    d.tabla(
        ["Fuente", "Ventajas", "Desventajas", "Evaluación para Scandalo"],
        [
            ["Aportes de los socios (interna)", "Sin costo financiero ni devolución; independencia; muestra "
             "confianza en el proyecto.", "Limitada al dinero disponible de cada socio.",
             "Elegida: el monto es accesible para seis socios."],
            ["Socios capitalistas", "Aportan montos importantes sin costo financiero.",
             "Se cede parte de la propiedad; relación a largo plazo.",
             "No aplica hoy: la sociedad de hecho no emite acciones."],
            ["Familiares y amigos", "Trámite sencillo, sin garantías; devolución flexible.",
             "Si el proyecto fracasa, afecta las relaciones personales.",
             "Respaldo individual si algún socio no puede cubrir su cuota."],
            ["Sector bancario", "Fuente conocida, sólida y de solicitud sencilla.",
             "Intereses; exige garantías y antecedentes de ingresos.",
             "No es necesario para este monto y agregaría intereses."],
            ["Financiamiento público", "Tasas y plazos más convenientes que los bancarios.",
             "Trámite complejo y lento; requisitos del organismo.",
             "A considerar para la expansión a Parque Patricios."],
            ["Subvenciones", "No se devuelven.", "Dependen de convocatorias puntuales y requisitos.",
             "Complemento posible, no planificable."],
            ["Concursos y premios", "Fondos no reembolsables; dan visibilidad.", "Obtención incierta y competitiva.",
             "Complemento posible, no planificable."],
            ["Inversores ángeles", "Capital, experiencia y contactos; relación cercana.",
             "Pueden intervenir en la gestión; piden participación.", "A evaluar en la etapa de crecimiento."],
            ["Capital de riesgo", "Inversores solventes, con respaldo legal y apoyo profesional.",
             "Exigen alta rentabilidad y control; no invierten en etapas iniciales.",
             "No aplica en la etapa inicial."],
            ["Préstamos entre particulares", "Trámite sencillo y devolución flexible.",
             "Montos chicos y costo financiero alto por el riesgo.", "Descartado: última opción."],
            ["Financiamiento colectivo", "Con buena difusión se reúnen montos importantes.",
             "Resultado incierto, imposible de planificar.", "Descartado por ahora."],
            ["Colaboración abierta", "Trabajo de profesionales sin costo económico.",
             "No aporta dinero; complica la dirección del proyecto.", "Descartado: no aporta fondos."],
        ],
        anchos=[100, 130, 130, 131],
    )
    d.parrafo([
        ("La forma jurídica elegida en Costos condiciona varias de estas opciones. La sociedad de hecho (Sección IV "
         "de la Ley 19.550) no emite acciones, por lo que el ingreso de socios capitalistas, inversores ángeles o "
         "fondos de capital de riesgo requeriría transformarla en otro tipo societario, como una SAS ", {}),
        (R.c("ley19550"), {}),
        (". Además, al no tener antecedentes de ingresos, un emprendimiento nuevo tiene un acceso limitado al "
         "crédito bancario.", {}),
    ])

    # ------------------------------------------------------------------ 3
    d.seccion("3. Planeamiento financiero")
    d.parrafo("Según la cátedra, el planeamiento financiero consiste en confeccionar presupuestos centrados en los "
              "niveles futuros de efectivo. El presupuesto expresa en números un plan de acción y sirve para "
              "controlar el desempeño comparando lo real con lo previsto, comprometer y coordinar a los "
              "participantes y fijar responsables con metas cuantitativas.")
    d.subseccion("3.1 Cobertura y administración de necesidades")
    d.parrafo("El objetivo es mantener una caja mínima que permita afrontar los desfasajes entre cobros y pagos. Un "
              "nivel por debajo de ese mínimo vuelve inviable la gestión; uno muy por encima desperdicia "
              "oportunidades de inversión. Si se prevé que la caja quedará por debajo del mínimo, hay que planificar "
              "medidas como pedir préstamos o realizar nuevos aportes de los socios; si quedará por encima, se puede "
              "invertir el excedente o cancelar deudas.")
    d.subseccion("3.2 Modelos de planeamiento")
    d.parrafo("La cátedra presenta dos modelos:")
    for rot, txt in [
        ("Evolución de ingresos y egresos de caja (cash flow):", "a la caja inicial se le suman los ingresos "
                                                                 "pronosticados y se le restan los egresos de "
                                                                 "cada período, hasta llegar a la caja final."),
        ("Evolución del activo, el pasivo y el patrimonio neto:", "calcula la variación de cada cuenta del balance. "
                                                                   "Es más completo y es el que suelen pedir los "
                                                                   "bancos, porque permite armar balances y "
                                                                   "estados de resultados proyectados."),
    ]:
        d.vineta(txt, rotulo=rot)
    d.parrafo("Para Scandalo se utiliza el primer modelo. Como el proyecto no pedirá crédito bancario y durante la "
              "construcción solo tiene aportes de los socios y pocos pagos, el presupuesto de caja alcanza para "
              "planificar sus necesidades. El segundo modelo cobrará sentido si en el futuro se busca financiamiento "
              "externo.")

    # ------------------------------------------------------------------ 4
    d.seccion("4. Determinación de la financiación necesaria")
    d.subseccion("4.1 Monto a financiar")
    d.parrafo([
        ("Según la etapa de Inversión, la inversión total de Scandalo es de ", {}),
        (usd(i["total"]), {}),
        (". De ese total, ", {}),
        (usd(i["aportes"]), {}),
        (" ya están cubiertos por el aporte no dinerario de los socios: sus notebooks y las horas de desarrollo. "
         "El monto que hay que financiar con dinero es de ", {}),
        (usd(f["monto"]), B),
        (f", formado por la inversión diferida ({usd(i['diferida_desembolso'])}), el capital de trabajo de doce "
         f"meses ({usd(i['capital_trabajo'])}) y los imprevistos ({usd(i['imprevistos'])}).", {}),
    ])

    d.subseccion("4.2 Fuente elegida: aporte propio de los socios")
    d.parrafo([
        ("Scandalo se financiará en su totalidad con ", {}),
        ("aportes de los seis socios, en partes iguales", B),
        (f": {usd(f['por_socio'])} por socio. La decisión se justifica por cuatro motivos:", {}),
    ])
    for rot, txt in [
        ("Monto accesible:", "repartido entre seis personas y en cuotas, el monto puede cubrirse con recursos "
                             "propios sin recurrir a terceros."),
        ("Sin costo financiero:", "no hay intereses que pagar, lo que mejora el flujo de fondos que se evaluará "
                                  "en Rentabilidad."),
        ("Independencia:", "el equipo conserva el control total del proyecto y de sus decisiones."),
        ("Coherencia con la forma jurídica:", "la sociedad de hecho no puede incorporar inversores mediante "
                                              "acciones, y el reparto en partes iguales coincide con la forma en "
                                              "que los socios responden por las obligaciones de la sociedad."),
    ]:
        d.vineta(txt, rotulo=rot)
    d.parrafo("Que el aporte no tenga costo financiero no significa que el dinero sea gratis: los socios renuncian "
              "a otros usos posibles de esos fondos. Ese costo de oportunidad de los recursos propios es la base de "
              f"la tasa de descuento que se usará en Rentabilidad {R.c('sapag')}.", destacado=True)

    d.subseccion("4.3 Plan de aportes")
    d.parrafo([
        (f"Los aportes se realizarán en {meses} cuotas mensuales durante la construcción de la aplicación, de ", {}),
        (usd(f["cuota"]) + " por socio", B),
        (f" ({usd(f['aporte_mes'])} por mes entre los seis). Así, cada socio aporta en total "
         f"{usd(f['aportado_por_socio'])}, y al momento del lanzamiento la reserva de capital de trabajo ya está "
         "completa. La cuota se redondeó al centavo hacia arriba, por lo que el fondo reunido "
         f"({usd(f['aportado'])}) supera al necesario en {usd(f['sobrante'])}, que quedan en caja.", {}),
    ])
    d.parrafo("Repartir el aporte en cuotas tiene dos ventajas: reduce el esfuerzo mensual de cada integrante y "
              "acompaña el ritmo del proyecto, porque durante la construcción casi no hay pagos y la mayor "
              "necesidad de fondos aparece recién con la salida a producción.")

    d.subseccion("4.4 Presupuesto de caja de la construcción")
    d.parrafo("La tabla siguiente aplica el modelo de evolución de ingresos y egresos de caja a los meses de "
              f"construcción. El registro de la marca se paga en el primer mes y el consumo de la API de IA "
              f"({usd(i['ia'])} en total) se reparte en partes iguales entre los {meses} meses; la infraestructura "
              "usa los planes gratuitos y la constitución de la sociedad no tiene costo.")
    d.tabla(
        ["Mes de construcción", "Aportes de los socios (USD)", "Egresos (USD)", "Caja al cierre (USD)"],
        [[f"Mes {m}", num(a, 2), num(e, 2), num(s, 2)] for m, a, e, s in f["caja_construccion"]]
        + [["TOTAL", num(f["aportado"], 2), num(i["diferida_desembolso"], 2), num(f["saldo_lanzamiento"], 2)]],
        anchos=[121, 130, 110, 130], junta=True,
    )
    d.parrafo([
        ("Al lanzamiento, la caja de Scandalo será de ", {}),
        (usd(f["saldo_lanzamiento"]), B),
        (f": el capital de trabajo ({usd(i['capital_trabajo'])}), los imprevistos ({usd(i['imprevistos'])}) y el "
         f"sobrante del redondeo ({usd(f['sobrante'])}). La caja nunca es negativa, de modo que no hace falta "
         "ninguna financiación adicional durante la construcción.", {}),
    ])

    d.subseccion("4.5 Caja en la operación y fondos adicionales")
    d.parrafo([
        ("Desde el lanzamiento, la caja empieza a pagar el OPEX de ", {}),
        (usd(r["opex_mes"]) + " por mes", {}),
        (". Aun en el caso extremo de que Scandalo no tuviera ningún ingreso durante el primer año, la caja "
         f"alcanzaría para cubrir {num(f['meses_cobertura'], 1)} meses de operación, y después de doce meses "
         f"quedarían {usd(f['saldo_sin_ingresos'])}, que corresponden a los imprevistos. Ese saldo funciona como "
         "la caja mínima que recomienda la cátedra para absorber desfasajes entre cobros y pagos.", {}),
    ])
    d.parrafo("En la práctica, las suscripciones de los primeros clientes reducirán ese consumo. Si la adopción "
              "fuera más lenta de lo previsto (riesgo R5) y la caja se acercara al mínimo, el equipo seguiría el "
              "orden de medidas que propone la cátedra: primero, nuevos aportes de los socios; luego, evaluar las "
              "fuentes externas de la sección 2. La etapa de Rentabilidad, con los precios y la proyección de "
              "clientes, permitirá estimar si se necesitarán fondos adicionales y en qué momento.")
    d.parrafo(f"Como referencia, si se contrataran los planes pagos de la nube durante el "
              f"desarrollo, el monto a financiar sube a {usd(f['monto_pagos'])} y la cuota mensual por socio pasa a "
              f"{usd(f['cuota_pagos'])}.", nota_destacada=True)

    # ------------------------------------------------------------------ 5
    d.seccion("5. Conclusión")
    d.parrafo([
        ("Scandalo no necesita financiamiento externo para empezar. El monto a financiar, ", {}),
        (usd(f["monto"]), B),
        (", se cubre con aportes de los seis socios en cinco cuotas mensuales de ", {}),
        (usd(f["cuota"]), B),
        (" cada uno durante la construcción. Sumado al aporte no dinerario de sus notebooks y su trabajo, el "
         "equipo financia el 100% de la inversión con recursos propios, sin intereses y sin ceder parte de la "
         "propiedad.", {}),
    ])
    d.parrafo("Estos resultados se relacionan con las demás etapas:")
    for rot, txt in [
        ("Costos e Inversión:", "el monto a financiar sale del CAPEX imputado, del OPEX y de las decisiones de "
                                "Inversión sobre capital de trabajo e imprevistos; si cambian, cambia el plan de "
                                "aportes."),
        ("Responsabilidad legal:", "la sociedad de hecho limita las fuentes externas a las que no requieren emitir "
                                   "acciones; incorporar inversores exigiría cambiar la forma jurídica."),
        ("Análisis de riesgos:", "la reserva de doce meses y la caja mínima protegen al proyecto frente a una "
                                 "adopción lenta (R5)."),
        ("Localización:", "la expansión al Distrito Tecnológico de Parque Patricios es el momento natural para "
                          "evaluar financiamiento público o inversores."),
        ("Rentabilidad:", "al no haber deuda, el flujo de fondos no tiene intereses y la tasa de descuento se basa "
                          "en el costo de oportunidad de los socios."),
    ]:
        d.vineta(txt, rotulo=rot)

    R.ref("cat_financiamiento")  # material de la cátedra: en Referencias, sin cita en el texto
    d.referencias(R.lista())
    return d
