# Decisiones - Inversión

## 1. Resumen de la etapa

Se reorganizaron el CAPEX y el OPEX de Costos según las categorías de la cátedra (inversión fija tangible, intangible o diferida y capital de trabajo), y se agregaron imprevistos. Resultado: **inversión total USD 43.109,23**, de la que **USD 33.497,37 (77,7%)** son aporte no dinerario de los socios (notebooks y horas de desarrollo) y **USD 9.611,86 (22,3%)** hay que desembolsarlos. El 90,6% de lo que hay que desembolsar es capital de trabajo (12 meses de OPEX).

## 2. Decisiones tomadas

| Decisión | Alternativas consideradas | Justificación | Quién la confirmó |
|---|---|---|---|
| **Capital de trabajo: 12 meses de OPEX** (USD 8.704,72), método del período de desfase | 3 meses (USD 2.176,17, recomendada), 6 meses (USD 4.352,34); método del déficit acumulado máximo | Prudencia: la adopción será gradual (R5) y el marketing (82,7% del OPEX) se paga desde el lanzamiento. Todavía no hay precios ni proyección de clientes para aplicar el déficit acumulado máximo | Usuario (2026-12-08) |
| **Aportes no dinerarios valorizados y separados**: la tabla muestra la inversión total y la divide en "aporte de los socios" y "a desembolsar" | Solo mencionarlos en el texto; imputarlos como inversión (como FaltaUno) | Coherente con Costos (valorizados, no imputados) y deja el aporte propio listo para Financiamiento | Usuario (2026-12-08) |
| **Imprevistos: 10% del monto a desembolsar** (USD 873,81), no se aplica sobre los aportes | Sin imprevistos | La cátedra los incluye en la inversión diferida; los aportes no implican pagos | Usuario (2026-12-08) |
| Clasificación: notebooks = inversión fija tangible; desarrollo del software, IA de prueba, marca INPI, infraestructura y sociedad = inversión fija intangible (diferida) | Mano de obra como capital de trabajo (FaltaUno) | Las horas de desarrollo construyen el software, que es un activo intangible ("tecnología e ingeniería" en la clasificación de la cátedra) | Usuario (2026-12-09) |
| Capital de trabajo solo con disponibles (caja y banco): sin existencias, exigibles ni pasivo corriente | Método contable | Servicio por suscripción, cobro por adelantado, sin deudas al inicio | Usuario (2026-12-09) |
| Depreciación y amortización se calculan en **Rentabilidad**, no acá | Incluirlas en Inversión | FaltaUno no las incluye en Inversión; la cátedra las presenta en las diapositivas de Rentabilidad | Propuesta, a confirmar |

## 3. Datos y supuestos clave (reutilizar tal cual)

- **Aporte no dinerario de los socios:** notebooks USD 13.097,37 + desarrollo del software (740 h) USD 20.400,00 = **USD 33.497,37**.
- **Inversión diferida a desembolsar:** IA de prueba USD 5,25 + marca INPI USD 28,08 + infraestructura USD 0 (planes gratuitos) + sociedad USD 0 = **USD 33,33** (= CAPEX imputado de Costos).
- **Capital de trabajo:** USD 725,39 × 12 = **USD 8.704,72**.
- **Imprevistos:** 10% × (33,33 + 8.704,72) = **USD 873,81**.
- **Monto a desembolsar: USD 9.611,86.** Inversión total: **USD 43.109,23**.
- **Con planes pagos en desarrollo** (solo referencia: se confirmó usar los gratuitos, 2026-12-09): diferida +USD 510 → a desembolsar **USD 10.172,86**, total USD 43.670,23.
- **Momento de los desembolsos:** la diferida durante los 5 meses de construcción (marca al inicio, IA durante las pruebas); el capital de trabajo, desde el lanzamiento.
- Código: `_generador/etapas/inversion.py` (constantes `MESES_CAPITAL_TRABAJO` e `IMPREVISTOS`); toma todo de `costos_datos.py`.
- Fuentes citadas: Sapag Chain y Sapag Chain (2008) y FaltaUno. Las diapositivas de Inversión y Rentabilidad de la cátedra van en Referencias, pero en el texto se nombran como "la cátedra", sin cita entre paréntesis (decisión del usuario, 2026-12-08).

## 4. Relación con otras etapas

- **Toma de Costos:** CAPEX imputado, OPEX mensual y valorización de notebooks y mano de obra. Si cambia `costos_datos.py`, regenerar también Inversión.
- **Toma de Localización:** el home office explica que no haya inversión en inmuebles; Parque Patricios la sumaría.
- **Toma de Análisis de riesgos:** R5 justifica los 12 meses de capital de trabajo; R3 se vincula con los planes de la nube.
- **Impacta en Financiamiento:** hay que cubrir USD 9.611,86 (o USD 10.172,86 con planes pagos); el aporte propio no dinerario es USD 33.497,37. La sociedad de hecho no emite acciones.
- **Impacta en Rentabilidad:** inversión total USD 43.109,23 para Payback, VAN y TIR; calcular depreciación de notebooks y amortización de la intangible; revisar el capital de trabajo con el déficit acumulado máximo.
- **Impacta en Conceptualizaciones básicas:** "Monto del proyecto".

## 5. Pendientes y preguntas abiertas

- ~~Revisar el capital de trabajo en Rentabilidad~~: resuelto el 2026-12-08. Déficit acumulado máximo: realista USD 7.935,30 (mes 17) y optimista USD 6.363,36, menores que los USD 8.704,72 reservados; en el pesimista (USD 11.489,70) faltarían ≈ USD 1.911 de aportes adicionales.
- ~~Vida útil~~: resuelto en Rentabilidad (2026-12-08): notebooks 3 años, software 5, marca 10.
- ~~Planes gratuitos en desarrollo~~: confirmado el 2026-12-09 (viene de Costos).
- Push al repositorio: pendiente (regla 7 de CLAUDE.md).
