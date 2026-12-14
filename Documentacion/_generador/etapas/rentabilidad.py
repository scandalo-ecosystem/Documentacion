"""Rentabilidad - Scandalo. Todas las cifras salen de rentabilidad_datos.py (que toma Inversión y Costos).

Decisión del usuario (2026-12-08): mostrar la evaluación con la inversión total (incluye el aporte no
dinerario del equipo) y, además, la rentabilidad del dinero que aportan los socios, con análisis de
sensibilidad. El 2026-12-08 se cambió la proyección de clientes a crecimiento continuo.
"""

import costos_datos as D
import rentabilidad_datos as RD
from costos_datos import num, usd
from etapas import financiamiento as FIN
from referencias import Citador

ETAPA = "Rentabilidad"
CARPETA = "Parte 1/1.8 Rentabilidad"
ARCHIVO = "Rentabilidad - Scandalo"


def pct(x, dec=1):
    return "—" if x is None else num(x * 100, dec) + "%"


def anios(x):
    return "No se recupera en el horizonte" if x is None else f"{num(x, 1)} años"


def construir(DocScandalo):
    res = RD.calcular()
    base, r = res["base"], res["r"]
    esc = {e["nombre"]: e for e in res["escenarios"]}
    real, pes, opt = esc["Realista"], esc["Pesimista"], esc["Optimista"]
    caja = FIN.calcular()["saldo_lanzamiento"]
    # valor actual del mantenimiento y soporte no imputados (se mencionan en 3.2)
    mant_va = r["opex_aportes"] * 12 * sum(1 / (1 + RD.TASA) ** t for t in range(1, RD.ANIOS + 1))
    d = DocScandalo(etapa=ETAPA)
    R = Citador()
    B = {"b": True}

    # ------------------------------------------------------------------ 1
    d.seccion("1. Introducción")
    d.parrafo([
        ("La rentabilidad de un proyecto expresa, de la forma más simple, la relación entre lo que cuesta y lo que "
         "genera. Esta etapa responde la pregunta central de la formulación: si conviene invertir el dinero y el "
         "esfuerzo que requiere ", {}),
        ("Scandalo", B),
        (", es decir, si los ingresos que se esperan de las suscripciones alcanzan para recuperar la inversión y "
         "dejar una ganancia que compense el riesgo asumido.", {}),
    ])
    d.parrafo("Para responderla se reúnen los resultados de las etapas anteriores: la inversión total y el capital "
              "de trabajo de Inversión, los costos operativos de Costos, la forma de financiamiento (aporte propio, "
              "sin deuda ni intereses) y la cantidad de locales de los escenarios de adopción. A partir de ellos se "
              "arma el flujo de fondos de cinco años de operación en tres casos (pesimista, realista y optimista) y "
              "se aplican los métodos de evaluación que propone la cátedra.")

    # ------------------------------------------------------------------ 2
    d.seccion("2. Métodos de evaluación")
    d.parrafo("La cátedra distingue entre criterios subjetivos, como la imagen de la empresa o el servicio a los "
              "clientes, y criterios objetivos, que miden la conveniencia económica de la inversión. Entre estos "
              "últimos se aplican los siguientes:")
    d.subseccion("2.1 Período de recuperación simple (Payback)")
    d.parrafo("Es el tiempo que tarda el proyecto en recuperar la inversión inicial con los flujos de fondos que "
              "genera. Su criterio es preferir el proyecto que recupera antes lo invertido. Es simple de calcular, "
              "pero no tiene en cuenta el valor del dinero en el tiempo ni lo que ocurre después de la "
              "recuperación.")
    d.subseccion("2.2 Período de recuperación descontado")
    d.parrafo("Es la variante del método anterior que trabaja con los flujos actualizados a la tasa de descuento. "
              "Corrige la principal debilidad del Payback simple, porque un dólar recibido dentro de cuatro años "
              "vale menos que uno recibido hoy.")
    d.subseccion("2.3 Tasa promedio de retorno (TPR)")
    d.parrafo("Relaciona el flujo de fondos anual promedio con la inversión inicial: TPR = (suma de los flujos / "
              "cantidad de años) / inversión inicial. Es sencilla, pero supone flujos constantes y tampoco "
              "considera el valor del dinero en el tiempo.")
    d.subseccion("2.4 Índice de rotación del capital (IRC)")
    d.parrafo("Es el cociente entre las ventas anuales del proyecto y la inversión inicial. La cátedra lo presenta "
              "con valores de referencia de distintas industrias, que van de 0,1 en una central hidroeléctrica a 3 en "
              "el transporte por camión: cuanto más alto, menos capital inmovilizado necesita el negocio por cada "
              "dólar que vende.")
    d.subseccion("2.5 Valor actual neto (VAN)")
    d.parrafo("Es la diferencia entre el valor actual de los ingresos y el de los egresos del proyecto, descontados "
              "a una tasa de interés determinada: VAN = suma de Ft / (1 + i) elevado a la t, donde Ft es el flujo "
              "del año t (el del año 0 es la inversión, con signo negativo) e i la tasa de descuento. Representa la "
              "máxima cantidad que se podría pagar por la oportunidad de hacer la inversión sin perder dinero. Si el "
              "VAN es positivo, el proyecto rinde más que la tasa exigida y se acepta; si es negativo, se rechaza.")
    d.subseccion("2.6 Tasa interna de retorno (TIR)")
    d.parrafo("Es la tasa que hace que el VAN sea igual a cero. Representa la tasa máxima que el inversor podría "
              "pagar por los fondos sin perder dinero. Se compara con la tasa de referencia: si la supera, el "
              "proyecto se acepta; si es menor, se rechaza.")
    d.subseccion("2.7 Análisis de sensibilidad")
    d.parrafo("Todos los indicadores anteriores dependen de supuestos sobre precios, cantidad de clientes y costos. "
              "Por eso la cátedra recomienda variar los factores de mayor incidencia e incertidumbre para estudiar "
              "cómo responde el resultado. En Scandalo se varían el precio, la cantidad de locales y la tasa de "
              "descuento.")
    d.parrafo("Se utilizan todos los métodos, pero la decisión se apoya en el VAN y la TIR, que son los únicos que "
              f"consideran el valor del dinero en el tiempo.",
              destacado=True)

    # ------------------------------------------------------------------ 3
    d.seccion("3. Supuestos del cálculo")
    d.subseccion("3.1 Ingresos")
    d.parrafo([
        ("Según el Estudio de mercado, Scandalo cobra una suscripción mensual por local con dos planes. Los precios "
         "fijados por el equipo son ", {}),
        (f"{usd(RD.PRECIO_BASICO, 0)} por mes el plan básico y {usd(RD.PRECIO_AVANZADO, 0)} el avanzado", B),
        (f". Se supone que el {num(RD.MEZCLA_BASICO * 100)}% de los locales elige el plan básico, lo que da un "
         f"precio promedio de {usd(res['precio'])} por local. Es un precio accesible, como pidieron los "
         "encuestados, y muy inferior al de los sistemas integrales como MarketMan (USD 199 a 249 por mes).", {}),
    ])
    d.parrafo("La cantidad de locales parte de los escenarios de adopción de Costos: en el caso realista, Scandalo "
              "llega a 10 locales al cierre del primer año, 50 al segundo y 100 al tercero. A partir de ahí sigue "
              "creciendo a un ritmo de 50 locales por año, hasta 200 en el quinto año: el crecimiento es "
              "continuo durante todo el horizonte. El caso pesimista toma la "
              "mitad de locales y el optimista un 50% más. Como los clientes se suman a lo largo del año, los "
              "ingresos de cada año se calculan con el promedio entre los locales del inicio y los del cierre.")
    d.tabla(
        ["Locales al cierre del año", "Año 1", "Año 2", "Año 3", "Año 4", "Año 5"],
        [[e["nombre"]] + [num(f["fin"]) for f in e["filas"]] for e in (pes, real, opt)],
        anchos=[141, 70, 70, 70, 70, 70], junta=True,
    )

    d.subseccion("3.2 Costos, inversión y horizonte")
    for rot, txt in [
        ("Costos fijos:", f"el OPEX fijo de Costos, {usd(r['opex_fijo'])} por mes ({usd(real['filas'][0]['fijo'])} "
                          "por año): planes pagos de la nube, dominio, marketing y herramientas. Se mantiene "
                          "constante en los cinco años. Es una simplificación: con más de 100 locales "
                          "probablemente haya que ampliar la instancia de OCR de Render o el plan de "
                          "Supabase, lo que aumentaría estos costos en los últimos años."),
        ("Costos variables:", f"el consumo de la API de IA, que crece con las facturas procesadas: "
                              f"{usd(r['ia_prod_mes'] / 100, 4)} por local y por mes según el escenario de "
                              "consolidación de Costos. El OCR es de código abierto y la mensajería es gratuita."),
        ("Inversión inicial (año 0):", f"la inversión total de la etapa de Inversión, {usd(base['total'])}, que "
                                       "incluye el aporte no dinerario del equipo (notebooks y horas de "
                                       f"desarrollo, {usd(base['aportes'])}) y el monto a desembolsar "
                                       f"({usd(base['desembolso'])})."),
        ("Recupero del capital de trabajo:", f"los {usd(base['capital_trabajo'])} de capital de trabajo se "
                                             "recuperan al final del horizonte, como indica Sapag Chain y Sapag "
                                             f"Chain {R.n('sapag')}. Por prudencia, no se asigna valor residual al "
                                             "software ni a las notebooks."),
        ("Horizonte:", f"{RD.ANIOS} años de operación, después de los {D.MESES_DESARROLLO} meses de construcción "
                       "(año 0)."),
        ("Tasa de descuento:", f"{pct(RD.TASA, 0)} anual en dólares. Como el proyecto se financia con aporte "
                               "propio, la tasa representa el costo de oportunidad de los socios más una prima por "
                               "el riesgo de un emprendimiento nuevo; es la rentabilidad mínima que el equipo le "
                               "exige al proyecto."),
        ("Mantenimiento y soporte:", f"no se imputan. Costos los valoriza en {D.MANTENIMIENTO_HS + D.SOPORTE_HS} "
                                     f"horas por mes ({D.MANTENIMIENTO_HS} de mantenimiento y {D.SOPORTE_HS} de "
                                     f"soporte) a {usd(D.VALOR_HORA_OPERACION, 0)} la hora, es decir "
                                     f"{usd(r['opex_aportes'])} por mes ({usd(r['opex_aportes'] * 12)} por año), "
                                     "pero los realizan los propios socios, sin sueldo, como parte de su aporte. "
                                     "Si se pagaran, el valor actual de ese costo en los cinco años sería "
                                     f"{usd(mant_va)}: el VAN realista con la inversión total pasaría a "
                                     f"{usd(real['van'] - mant_va)} y el del dinero de los socios a "
                                     f"{usd(real['van_dinero'] - mant_va)}. La rentabilidad del caso realista "
                                     "depende, entonces, de que el equipo siga a cargo de la aplicación."),
        ("Impuestos:", "no se incluyen. Es una simplificación: incorporar IVA, Ingresos "
                       "Brutos y Ganancias reduciría los flujos."),
        ("Moneda:", "todos los valores en dólares constantes, para que la inflación no distorsione la comparación."),
    ]:
        d.vineta(txt, rotulo=rot)

    d.subseccion("3.3 Depreciación y amortización")
    d.parrafo("La cátedra define la depreciación como la distribución del costo de un bien tangible a lo largo de su "
              "vida útil, y la amortización como el mismo procedimiento aplicado a los intangibles. Se usa el método "
              "de línea recta:")
    d.tabla(
        ["Bien", "Valor de origen (USD)", "Vida útil", "Cuota anual (USD)", "Fundamento"],
        [[b, num(v, 2), f"{n} años", num(q, 2), f] for b, v, n, f, q in res["depreciacion"]],
        anchos=[120, 80, 60, 80, 151], junta=True,
    )
    d.parrafo([
        ("La vida útil de la marca surge de la vigencia de diez años del registro ", {}), (R.c("ley22362"), {}),
        ("; las demás son supuestos del equipo. Como el flujo no incluye impuestos, la depreciación y la "
         "amortización no generan ahorro fiscal y no modifican el flujo de fondos: se informan para que estén "
         "disponibles si en una revisión posterior se incorporan los impuestos.", {}),
    ])

    # ------------------------------------------------------------------ 4
    d.seccion("4. Cálculo de la rentabilidad")
    d.parrafo("Para cada caso se presenta el flujo de fondos anual y los indicadores. El flujo de cada año es la "
              "diferencia entre los ingresos por suscripciones y los costos fijos y variables; en el año 5 se suma "
              "el recupero del capital de trabajo.")
    titulos = {"Realista": "4.1 Caso realista", "Pesimista": "4.2 Caso pesimista", "Optimista": "4.3 Caso optimista"}
    for e in (real, pes, opt):
        d.subseccion(titulos[e["nombre"]])
        filas = [["0", "—", "—", "—", "—", "—", num(-e["inversion"], 2)]]
        for f in e["filas"]:
            filas.append([str(f["anio"]), num(f["prom"], 1), num(f["ingresos"], 2), num(-f["fijo"], 2),
                          num(-f["variable"], 2), num(f["recupero_ct"], 2) if f["recupero_ct"] else "—",
                          num(f["flujo"], 2)])
        d.tabla(["Año", "Locales (prom.)", "Ingresos", "Costos fijos", "Costos variables", "Recupero CT",
                 "Flujo neto"], filas, anchos=[40, 62, 72, 75, 72, 70, 100], junta=True)
        d.parrafo([
            ("Indicadores: ", B),
            (f"VAN {usd(e['van'])}; TIR {pct(e['tir'])}; Payback {anios(e['payback']).lower()}; Payback descontado "
             f"{anios(e['payback_desc']).lower()}; TPR {pct(e['tpr'])}; IRC {num(e['irc'], 2)} (con las ventas del "
             "año 5).", {}),
        ])
        if e is real:
            d.parrafo(f"En el caso realista el proyecto genera flujos positivos desde el segundo año y recupera la "
                      f"inversión total en {anios(e['payback'])} ({anios(e['payback_desc'])} con los flujos "
                      f"descontados). La TIR ({pct(e['tir'])}) supera la tasa exigida del {pct(RD.TASA, 0)} y el VAN "
                      f"es positivo ({usd(e['van'])}): los ingresos de cinco años alcanzan para remunerar al 10% "
                      "anual todo lo invertido, incluido el trabajo del equipo.")
        elif e is pes:
            d.parrafo("En el caso pesimista el proyecto recién tiene flujos positivos en el tercer año y no recupera "
                      "la inversión total dentro del horizonte: con 100 locales al quinto año, los flujos no alcanzan "
                      "a compensar las pérdidas de los dos primeros años y una inversión que incluye el trabajo del "
                      "equipo. Con la inversión total, el proyecto no es rentable en este escenario.")
        else:
            d.parrafo(f"En el caso optimista el VAN es claramente positivo y la TIR ({pct(e['tir'])}) más que triplica "
                      f"la tasa exigida: el proyecto recupera la inversión total, incluido el trabajo del equipo, en "
                      f"{anios(e['payback'])}.")

    # ------------------------------------------------------------------ 5
    d.seccion("5. Análisis de los resultados")
    d.subseccion("5.1 Resumen de los indicadores")
    d.tabla(
        ["Indicador", "Pesimista", "Realista", "Optimista"],
        [["VAN al 10% (USD)"] + [num(e["van"], 2) for e in (pes, real, opt)],
         ["TIR"] + [pct(e["tir"]) for e in (pes, real, opt)],
         ["Payback simple"] + [anios(e["payback"]) for e in (pes, real, opt)],
         ["Payback descontado"] + [anios(e["payback_desc"]) for e in (pes, real, opt)],
         ["TPR"] + [pct(e["tpr"]) for e in (pes, real, opt)],
         ["IRC (año 5)"] + [num(e["irc"], 2) for e in (pes, real, opt)]],
        anchos=[131, 120, 120, 120], junta=True,
    )

    d.subseccion("5.2 Rentabilidad del dinero que aportan los socios")
    d.parrafo([
        ("La evaluación anterior trata las notebooks y las horas de desarrollo del equipo como si fueran dinero "
         "invertido. Es la mirada más exigente, porque obliga al proyecto a remunerar también ese trabajo. Si en "
         "cambio se considera solo el dinero que los socios ponen según Financiamiento (", {}),
        (usd(base["desembolso"]), {}),
        ("), el resultado cambia sustancialmente:", {}),
    ])
    d.tabla(
        ["Indicador", "Pesimista", "Realista", "Optimista"],
        [["VAN al 10% (USD)"] + [num(e["van_dinero"], 2) for e in (pes, real, opt)],
         ["TIR"] + [pct(e["tir_dinero"]) for e in (pes, real, opt)]],
        anchos=[131, 120, 120, 120], junta=True,
    )
    d.parrafo(f"Desde este punto de vista, en el caso realista cada dólar que aportan los socios rinde una TIR del "
              f"{pct(real['tir_dinero'])}, muy por encima del 10% exigido, e incluso el caso pesimista resulta "
              f"rentable (TIR {pct(pes['tir_dinero'])}). La diferencia entre ambas evaluaciones es el valor del "
              "trabajo del equipo: en el caso pesimista, el proyecto recupera con ganancia el dinero invertido, "
              "pero no alcanza a pagar ese trabajo a los valores hora de Costos.", destacado=True)

    d.subseccion("5.3 Análisis de sensibilidad")
    d.parrafo("La tabla muestra el VAN del caso realista (con la inversión total) al variar, de a uno, el precio "
              "promedio, la cantidad de locales y la tasa de descuento:")
    filas = []
    for (fp, vp), (fc, vc) in zip(res["sens_precio"], res["sens_clientes"]):
        filas.append([f"{'+' if fp > 1 else ''}{num((fp - 1) * 100)}%", num(vp, 2), num(vc, 2)])
    d.tabla(["Variación", "VAN variando el precio (USD)", "VAN variando los locales (USD)"], filas,
            anchos=[131, 180, 180], junta=True)
    d.tabla(["Tasa de descuento"] + [pct(t, 0) for t, _ in res["sens_tasa"]],
            [["VAN realista (USD)"] + [num(v, 2) for _, v in res["sens_tasa"]]],
            anchos=[131, 72, 72, 72, 72, 72], junta=True)
    d.parrafo([
        ("El precio y la cantidad de locales tienen un efecto casi idéntico sobre el resultado. El VAN se mantiene "
         "positivo aunque ambos bajen un 10%, y recién se vuelve negativo con una caída cercana al 20%. El precio "
         "promedio que hace el VAN igual a cero es de ", {}),
        (usd(res["precio_van0"]), B),
        (f", un {pct(1 - res['precio_van0'] / res['precio'])} por debajo del supuesto. El resultado también "
         "resiste una tasa de descuento más exigente: con el 15% anual el VAN sigue siendo positivo. Además, el punto de "
         f"equilibrio operativo es de {num(res['equilibrio_locales'], 1)} locales: a partir de esa cantidad, los "
         "ingresos mensuales cubren los costos de operación.", {}),
    ])

    d.subseccion("5.4 Verificación del capital de trabajo")
    d.parrafo([
        ("En Inversión se reservaron doce meses de OPEX como capital de trabajo, con el compromiso de verificarlo "
         "con el método del déficit acumulado máximo de Sapag Chain y Sapag Chain ", {}), (R.n("sapag"), {}),
        (". Proyectando los ingresos y egresos mes a mes, el mayor déficit acumulado del caso realista es de ", {}),
        (usd(real["deficit"]["maximo"]), B),
        (f" y se alcanza en el mes {real['deficit']['mes']} de operación, por debajo de los "
         f"{usd(base['capital_trabajo'])} reservados. En el caso optimista el déficit máximo es de "
         f"{usd(opt['deficit']['maximo'])}. En el pesimista, en cambio, llega a {usd(pes['deficit']['maximo'])} "
         f"(mes {pes['deficit']['mes']}) y supera la caja disponible al lanzamiento "
         f"({usd(caja)}, según Financiamiento): harían falta unos {usd(pes['deficit']['maximo'] - caja)} de "
         "aportes adicionales de los socios, la primera medida que prevé Financiamiento si la caja baja del "
         "mínimo.", {}),
    ])

    # ------------------------------------------------------------------ 6
    d.seccion("6. Conclusión")
    d.parrafo([
        ("Con los supuestos definidos, Scandalo ", {}),
        ("es viable desde el punto de vista del dinero que aportan los socios", B),
        (f": en el caso realista, ese dinero rinde una TIR del {pct(real['tir_dinero'])}, la operación cubre sus "
         "costos desde el segundo año y el capital de trabajo de doce meses alcanza. ", {}),
        ("Además, el caso realista es rentable aun cuando se le exige remunerar el trabajo del equipo", B),
        (f": la TIR es del {pct(real['tir'])} frente al {pct(RD.TASA, 0)} exigido y el VAN es de "
         f"{usd(real['van'])}. El caso optimista también lo es; el pesimista, en cambio, solo es rentable para el "
         "dinero de los socios, no para el trabajo del equipo.", {}),
    ])
    d.parrafo(f"El análisis de sensibilidad muestra un margen razonable: el VAN realista sigue siendo positivo mientras "
              f"el precio promedio no baje de {usd(res['precio_van0'])}, y también con un 10% menos de locales. El cálculo "
              "no asigna valor residual al software, pero supone que los costos fijos no aumentan al pasar de 100 "
              "locales, algo que habrá que revisar al acercarse a esa escala. Los factores críticos del proyecto "
              "siguen siendo la adopción (riesgo R5) y el precio, y el equipo debe seguirlos de cerca durante el "
              "lanzamiento.")
    d.parrafo("Estos resultados se relacionan con las demás etapas:")
    for rot, txt in [
        ("Estudio de mercado:", "los precios y la cantidad de locales deben validarse con la encuesta completa y la "
                                "prueba gratuita del lanzamiento."),
        ("Costos e Inversión:", "el OPEX fijo, dominado por el marketing, es el principal egreso; la inversión total "
                                "incluye el trabajo del equipo, que es lo que vuelve exigente la evaluación; con más de 100 "
                                "locales habrá que revisar la escala de la infraestructura."),
        ("Financiamiento:", "al no haber deuda, el flujo no tiene intereses; en el caso pesimista harían falta "
                            "aportes adicionales de los socios."),
        ("Análisis de riesgos:", "la sensibilidad confirma que la baja adopción (R5) es el riesgo con mayor impacto "
                                 "económico."),
    ]:
        d.vineta(txt, rotulo=rot)

    R.ref("cat_inversion", "cat_rentabilidad")  # material de la cátedra: en Referencias, sin cita en el texto
    d.referencias(R.lista())
    return d
