# Decisiones - Financiamiento

## 1. Resumen de la etapa

Se describieron y evaluaron las fuentes de financiación (internas y externas) y se determinó cómo cubrir los **USD 9.611,86** a desembolsar según Inversión. Resultado: **100% aporte propio de los 6 socios, en partes iguales, en 5 cuotas mensuales de USD 320,40 por socio durante la construcción**. Al lanzamiento la caja es de **USD 9.578,67** (capital de trabajo + imprevistos + USD 0,14 de redondeo). No se necesita financiamiento externo.

## 2. Decisiones tomadas

| Decisión | Alternativas consideradas | Justificación | Quién la confirmó |
|---|---|---|---|
| **Fuente: aporte propio de los 6 socios en partes iguales** (USD 1.601,98 c/u) | Aporte propio + préstamo bancario para el capital de trabajo; aporte propio + programas públicos o concursos como complemento | Monto accesible, sin costo financiero, independencia; la sociedad de hecho no emite acciones. Es lo que hizo FaltaUno | Usuario (2026-12-08) |
| **Aportes en 5 cuotas mensuales durante la construcción:** USD 320,40 por socio (USD 1.922,40/mes; USD 1.602,00 por socio en total) | Un aporte único al lanzamiento (USD 1.601,98 c/u); cuotas de USD 120,90/mes por socio durante la operación | La reserva de 12 meses queda completa al lanzar; menor esfuerzo mensual | Usuario (2026-12-08) |
| **Fuentes externas descriptas en general**, sin programas concretos | Buscar programas vigentes (nacionales, PBA, bancos) y citarlos | Mismo nivel que FaltaUno; no se van a usar ahora | Usuario (2026-12-08) |
| Modelo de planeamiento: **evolución de ingresos y egresos de caja** (cash flow) | Evolución del activo, pasivo y patrimonio neto | Sin crédito bancario y con pocos movimientos, el presupuesto de caja alcanza | Propuesta, a confirmar |
| Cuota redondeada al centavo **hacia arriba** (sobrante USD 0,14 en caja) | Redondeo comercial (el fondo quedaría corto) | El fondo no puede quedar por debajo de lo necesario | Propuesta, a confirmar |
| En la construcción, la marca se paga el mes 1 y la IA (USD 5,25) en partes iguales en los 5 meses (USD 1,05/mes) | Otro calendario | Supuesto simple; el monto es mínimo | Propuesta, a confirmar |
| Ante una caja cercana al mínimo: primero nuevos aportes de los socios, luego fuentes externas | Préstamo directo | Orden de medidas de la cátedra; evita intereses | Usuario (2026-12-09) |

## 3. Datos y supuestos clave (reutilizar tal cual)

- **Monto a financiar:** USD 9.611,86 (de Inversión). Con planes pagos en desarrollo: USD 10.172,86 → cuota USD 339,10 por socio.
- **Socios:** 6, aportes en partes iguales.
- **Cuota:** USD 320,40 por socio y por mes, durante los 5 meses de construcción → USD 1.922,40/mes; total reunido USD 9.612,00.
- **Caja de la construcción** (aportes − egresos → cierre): mes 1: 1.922,40 − 29,13 → 1.893,27; meses 2 a 5: 1.922,40 − 1,05 cada uno → 3.814,62 / 5.735,97 / 7.657,32 / **9.578,67**.
- **Caja al lanzamiento:** USD 9.578,67 = capital de trabajo 8.704,72 + imprevistos 873,81 + redondeo 0,14.
- **Sin ingresos**, la caja cubre **13,2 meses** de OPEX; a los 12 meses quedan USD 873,95 (caja mínima).
- **Sin deuda:** el flujo de fondos de Rentabilidad no tiene intereses; la tasa de descuento parte del costo de oportunidad de los socios (Sapag).
- Código: `_generador/etapas/financiamiento.py` (constante `SOCIOS`); toma todo de `etapas/inversion.py` y `costos_datos.py`.
- Fuentes: diapositivas de Financiamiento (en Referencias, sin cita en el texto), FaltaUno, Ley 19.550, Sapag.

## 4. Relación con otras etapas

- **Toma de Inversión y Costos:** monto a desembolsar, capital de trabajo, imprevistos, inversión diferida y su calendario.
- **Toma de Costos y Responsabilidad legal:** sociedad de hecho (Sección IV, Ley 19.550): no emite acciones; incorporar inversores exigiría transformarla (p. ej. SAS).
- **Toma de Análisis de riesgos:** R5 justifica la reserva y la caja mínima.
- **Toma de Localización:** la expansión a Parque Patricios es el momento para evaluar fuentes externas.
- **Impacta en Rentabilidad:** sin intereses; definir la tasa de descuento (costo de oportunidad); verificar con el déficit acumulado máximo si hacen falta fondos adicionales y cuándo.
- **Impacta en Conceptualizaciones básicas:** monto del proyecto y forma de financiarlo.

## 5. Pendientes y preguntas abiertas

- **Tasa de descuento para Rentabilidad:** preguntar al usuario (costo de oportunidad de los socios; por ejemplo, un plazo fijo en dólares o una tasa de referencia).
- **Fondos adicionales:** se sabrá en Rentabilidad si con la proyección de clientes la caja baja del mínimo.
- ~~Planes gratuitos en desarrollo~~: confirmado el 2026-12-09 (viene de Costos).
- Push al repositorio: pendiente (regla 7 de CLAUDE.md).
