"""Datos y cálculos de la etapa Rentabilidad (fuente única para el documento).

Decisiones del usuario (2026-12-08):
- Precios: plan básico USD 20/mes y plan avanzado USD 40/mes por local; mezcla supuesta 70% / 30%.
- Clientes (cambiado el 2026-12-08 a crecimiento continuo): realista 10, 50, 100, 150 y 200 locales
  al cierre de cada año. Pesimista: la mitad. Optimista: 50% más. Horizonte: 5 años tras 5 meses de construcción.
- Tasa de descuento: 10% anual en USD (costo de oportunidad de los socios más una prima por riesgo).
- Sin impuestos; la depreciación y la amortización se informan pero no cambian el flujo.
"""

import costos_datos as D
from etapas import inversion as INV

PRECIO_BASICO = 20.0
PRECIO_AVANZADO = 40.0
MEZCLA_BASICO = 0.70
TASA = 0.10
ANIOS = 5
CLIENTES_REALISTA = [10, 50, 100, 150, 200]     # locales al cierre de cada año de operación (crecimiento continuo)
FACTORES = [("Pesimista", 0.5), ("Realista", 1.0), ("Optimista", 1.5)]
VIDA_UTIL = [  # (bien, valor de origen key de Inversión, años, fundamento)
    ("Notebooks", "notebooks", 3, "Supuesto del equipo: obsolescencia tecnológica"),
    ("Desarrollo del software", "mano_obra", 5, "Supuesto del equipo: horizonte de evaluación"),
    ("Pruebas de la API de IA", "ia", 5, "Se amortiza junto con el software"),
    ("Registro de la marca (INPI)", "marca", 10, "Vigencia legal del registro (Ley 22.362)"),
]


def c(x):
    return D._redondear(x, 2)


def precio_promedio():
    return PRECIO_BASICO * MEZCLA_BASICO + PRECIO_AVANZADO * (1 - MEZCLA_BASICO)


def van(flujos, tasa):
    return sum(f / (1 + tasa) ** t for t, f in enumerate(flujos))


def tir(flujos):
    """Bisección entre -99% y 1000%; None si el VAN no cambia de signo."""
    lo, hi = -0.99, 10.0
    if van(flujos, lo) * van(flujos, hi) > 0:
        return None
    for _ in range(200):
        mid = (lo + hi) / 2
        if van(flujos, lo) * van(flujos, mid) <= 0:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


def recupero(flujos, tasa=None):
    """Años (con fracción) hasta recuperar la inversión del año 0; None si no se recupera en el horizonte."""
    acum = flujos[0]
    for t in range(1, len(flujos)):
        f = flujos[t] / (1 + tasa) ** t if tasa else flujos[t]
        if acum + f >= 0:
            return t - 1 + (-acum / f)
        acum += f
    return None


def escenario(nombre, factor, base, precio=None, tasa=TASA):
    r = base["r"]
    precio = precio or precio_promedio()
    ia_local = r["ia_prod_mes"] / dict(D.ESCENARIOS_OCR)["Consolidación"]   # USD/mes por local
    fin = [x * factor for x in CLIENTES_REALISTA]
    ini = [0] + fin[:-1]
    prom = [(a + b) / 2 for a, b in zip(ini, fin)]
    filas = []
    for t in range(ANIOS):
        ingresos = c(prom[t] * precio * 12)
        fijo = c(r["opex_fijo"] * 12)
        variable = c(prom[t] * ia_local * 12)
        recupero_ct = base["capital_trabajo"] if t == ANIOS - 1 else 0.0
        flujo = c(ingresos - fijo - variable + recupero_ct)
        filas.append(dict(anio=t + 1, fin=fin[t], prom=prom[t], ingresos=ingresos, fijo=fijo, variable=variable,
                          recupero_ct=recupero_ct, flujo=flujo))
    inv = base["total"]
    flujos = [-inv] + [f["flujo"] for f in filas]
    flujos_dinero = [-base["desembolso"]] + [f["flujo"] for f in filas]
    prom_flujo = sum(f["flujo"] for f in filas) / ANIOS
    ingresos_anuales = filas[-1]["ingresos"]
    return dict(
        nombre=nombre, factor=factor, filas=filas, flujos=flujos, inversion=inv,
        van=van(flujos, tasa), tir=tir(flujos), payback=recupero(flujos), payback_desc=recupero(flujos, tasa),
        tpr=prom_flujo / inv, irc=ingresos_anuales / inv,
        van_dinero=van(flujos_dinero, tasa), tir_dinero=tir(flujos_dinero),
        deficit=deficit_mensual(fin, precio, r, ia_local),
    )


def deficit_mensual(fin, precio, r, ia_local):
    """Déficit acumulado máximo de la operación, mes a mes (clientes con rampa lineal dentro de cada año)."""
    acum, minimo, mes_min = 0.0, 0.0, 0
    prev = 0
    for t, objetivo in enumerate(fin):
        for m in range(1, 13):
            clientes = prev + (objetivo - prev) * m / 12
            acum += clientes * precio - (r["opex_fijo"] + clientes * ia_local)
            if acum < minimo:
                minimo, mes_min = acum, t * 12 + m
        prev = objetivo
    return dict(maximo=-minimo, mes=mes_min)


def calcular():
    base = INV.calcular()
    r = base["r"]
    res = dict(base=base, r=r, precio=precio_promedio())
    res["escenarios"] = [escenario(n, f, base) for n, f in FACTORES]
    res["equilibrio_locales"] = r["opex_fijo"] / (precio_promedio() - r["ia_prod_mes"] / 100)
    real = next(e for e in res["escenarios"] if e["nombre"] == "Realista")
    # sensibilidad del caso realista
    res["sens_precio"] = [(p, escenario("Realista", 1.0, base, precio=precio_promedio() * p)["van"])
                          for p in (0.8, 0.9, 1.0, 1.1, 1.2)]
    res["sens_clientes"] = [(f, escenario("Realista", f, base)["van"]) for f in (0.8, 0.9, 1.0, 1.1, 1.2)]
    res["sens_tasa"] = [(t, van(real["flujos"], t)) for t in (0.05, 0.08, 0.10, 0.12, 0.15)]
    # precio promedio que hace VAN = 0 en el caso realista
    lo, hi = 1.0, 200.0
    for _ in range(100):
        mid = (lo + hi) / 2
        if escenario("Realista", 1.0, base, precio=mid)["van"] < 0:
            lo = mid
        else:
            hi = mid
    res["precio_van0"] = hi
    res["depreciacion"] = [(b, base[k], n, f, base[k] / n) for b, k, n, f in VIDA_UTIL]
    return res


if __name__ == "__main__":
    res = calcular()
    print("precio prom", res["precio"], "equilibrio locales", round(res["equilibrio_locales"], 1),
          "precio VAN0", round(res["precio_van0"], 2))
    for e in res["escenarios"]:
        print(f"\n{e['nombre']}: VAN {e['van']:,.2f} TIR {e['tir']} payback {e['payback']} desc {e['payback_desc']} "
              f"TPR {e['tpr']:.3f} IRC {e['irc']:.3f} | VAN dinero {e['van_dinero']:,.2f} TIR dinero {e['tir_dinero']} "
              f"| deficit max {e['deficit']['maximo']:,.2f} mes {e['deficit']['mes']}")
        for f in e["filas"]:
            print("  ", f)
    print(res["sens_precio"]); print(res["sens_clientes"]); print(res["sens_tasa"])
    for x in res["depreciacion"]:
        print(x)
