# Decisiones - Rentabilidad

## 1. Resumen de la etapa

Se armó el flujo de fondos de 5 años de operación en tres casos y se aplicaron Payback (simple y descontado), TPR, IRC, VAN y TIR, con análisis de sensibilidad. Con **crecimiento continuo de clientes** (como FaltaUno) y la **inversión total** (USD 43.109,23, incluye el trabajo del equipo), el caso realista da **VAN +USD 16.654,91 y TIR 17,9%**; el optimista también es rentable y el pesimista no (VAN −USD 26.865,93). Con **solo el dinero de los socios** (USD 9.611,86), el realista da **VAN +USD 50.152,28 y TIR 59,0%**, y hasta el pesimista es positivo (TIR 18,4%). El VAN realista es cero con un precio promedio de USD 21,04 (−19,1%).

## 2. Decisiones tomadas

| Decisión | Alternativas consideradas | Justificación | Quién la confirmó |
|---|---|---|---|
| **Precios: plan básico USD 20/mes y avanzado USD 40/mes por local** | USD 30 / 60; USD 15 / 30 | Accesible (encuesta), unas 8 veces más barato que MarketMan | Usuario (2026-12-08) |
| Mezcla de planes: **70% básico / 30% avanzado** → precio promedio USD 26 | — | Supuesto informado en la pregunta | Usuario (aceptado con los precios, 2026-12-08) |
| **Clientes: crecimiento continuo.** Realista 10 / 50 / 100 / 150 / 200 locales al cierre de cada año; pesimista ×0,5; optimista ×1,5. Ingresos con el promedio entre inicio y cierre del año | Meseta en 100 desde el año 3 (versión inicial: VAN realista −3.149,23, TIR 8,2%); proyección propia del equipo | Parte de los escenarios de Costos y sigue creciendo, como FaltaUno | Usuario (2026-12-08, cambiado de meseta a crecimiento continuo) |
| **Horizonte: 5 años de operación** después de los 5 meses de construcción (año 0) | 6 años como FaltaUno | Informado en la pregunta | Usuario (2026-12-08) |
| **Tasa de descuento: 10% anual en USD** (costo de oportunidad + prima por riesgo) | Plazo fijo en dólares del BNA (como FaltaUno); 15% | Sin deuda; refleja el riesgo de un emprendimiento nuevo | Usuario (2026-12-08) |
| **Sin impuestos**; depreciación y amortización informadas pero sin efecto en el flujo | Incluir IVA, IIBB y Ganancias | Como FaltaUno; simplificación declarada | Usuario (2026-12-08) |
| **Vidas útiles:** notebooks 3 años, software 5, IA de prueba 5 (con el software), marca 10 (vigencia, Ley 22.362) | — | Informadas en la pregunta | Usuario (2026-12-08) |
| **Presentar ambas evaluaciones** (inversión total y dinero de los socios) con sensibilidad | Subir precios a USD 22 / 44 | Muestra cuánto pesa el trabajo del equipo en el resultado | Usuario (2026-12-08) |
| **Costos fijos constantes aunque se superen los 100 locales**, declarado como simplificación | Sumar un escalón de infraestructura (Render OCR, Supabase) | Sin datos de capacidad todavía; se revisa al acercarse a esa escala | Usuario (2026-12-09) |
| Inversión del año 0 = inversión total de Inversión; recupero del capital de trabajo en el año 5; **sin valor residual** del software ni de las notebooks | Valor residual (método contable, comercial o económico) | Prudencia | Usuario (2026-12-09) |
| Costos: OPEX fijo de Costos constante (USD 718,46/mes) + IA variable USD 0,0693 por local y por mes; mantenimiento y soporte siguen sin imputarse | Imputar mantenimiento y soporte (USD 525/mes) | Coherente con Costos | Usuario (2026-12-14) |
| Déficit acumulado máximo con rampa lineal de clientes dentro de cada año | — | Verifica el capital de trabajo de Inversión | Usuario (2026-12-14) |

## 3. Datos y supuestos clave (reutilizar tal cual)

| Indicador | Pesimista | Realista | Optimista |
|---|---|---|---|
| Locales al cierre del año 5 | 100 | 200 | 300 |
| VAN 10% (inversión total) | −26.865,93 | 16.654,91 | 60.175,76 |
| TIR (inversión total) | −6,5% | 17,9% | 34,4% |
| Payback simple | no recupera | 4,1 años | 3,4 años |
| Payback descontado | no recupera | 4,5 años | 3,7 años |
| TPR | 13,6% | 43,2% | 72,8% |
| IRC (año 5) | 0,63 | 1,27 | 1,90 |
| VAN 10% (dinero de los socios) | 6.631,44 | 50.152,28 | 93.673,13 |
| TIR (dinero de los socios) | 18,4% | 59,0% | 88,0% |
| Déficit acumulado máximo | 11.489,70 (mes 25) | 7.935,30 (mes 17) | 6.363,36 (mes 14) |

- Flujos realistas (USD): año 0 −43.109,23; años 1 a 5: −7.065,72 / 713,49 / 14.716,07 / 30.274,49 / 54.537,63 (incluye el recupero del capital de trabajo, 8.704,72).
- **Punto de equilibrio operativo:** 27,7 locales. **Precio promedio con VAN = 0:** USD 21,04 (−19,1%).
- **Sensibilidad (VAN realista):** precio o locales −20% / −10% / +10% / +20% → ≈ −780 / +7.940 / +25.370 / +34.090. Tasa 5% / 8% / 12% / 15% → 31.159,52 / 22.012,28 / 11.811,59 / 5.386,60.
- **Capital de trabajo:** alcanza en el realista y el optimista; en el pesimista faltan ≈ USD 1.911,03 sobre la caja al lanzamiento (USD 9.578,67) → nuevos aportes de los socios.
- Código: `_generador/rentabilidad_datos.py` (constantes de precios, clientes, tasa y vidas útiles) y `etapas/rentabilidad.py`.

## 4. Relación con otras etapas

- **Toma de Estudio de mercado:** modelo de suscripción por local, precios de la competencia, disposición a pagar "accesible".
- **Toma de Costos:** OPEX fijo, IA por local, escenarios de 10 / 50 / 100 locales.
- **Toma de Inversión:** inversión total, capital de trabajo (se verificó con el déficit acumulado máximo).
- **Toma de Financiamiento:** sin deuda ni intereses; caja al lanzamiento; aportes adicionales en el pesimista.
- **Toma de Análisis de riesgos:** la sensibilidad confirma que R5 (adopción) es el riesgo de mayor impacto.
- **Impacta en Conceptualizaciones básicas:** resumen ejecutivo (VAN y TIR), factibilidad económica.

## 5. Pendientes y preguntas abiertas

- **Validar precios y adopción** con la encuesta completa y la prueba gratuita del lanzamiento.
- **Impuestos:** si la cátedra lo pide, incorporar IVA, IIBB y Ganancias (la depreciación ya está calculada).
- **Mezcla 70/30** de planes: supuesto a validar.
- **Escala de la infraestructura** por encima de 100 locales: hoy se supone que los costos fijos no cambian.
- ~~Planes gratuitos en desarrollo~~: confirmado el 2026-12-09.
- Push al repositorio: pendiente (regla 7 de CLAUDE.md).
- **Mantenimiento y soporte (2026-12-14, usuario):** siguen sin imputarse, pero ahora 3.2 lo dice de forma explícita: 21 h/mes a USD 25 (USD 525/mes, USD 6.300/año), valor actual en 5 años USD 23.881,96. Si se pagaran, el VAN realista con la inversión total sería USD -7.227,04 y el del dinero de los socios USD 26.270,33. La rentabilidad realista depende de que el equipo siga a cargo de la aplicación. El documento queda en 8 páginas.
