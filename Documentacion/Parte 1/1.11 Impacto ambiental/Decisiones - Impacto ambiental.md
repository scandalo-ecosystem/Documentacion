# Decisiones - Impacto ambiental

## 1. Resumen de la etapa

Se hizo una Evaluación de Impacto Ambiental de **Scandalo** con el método de la cátedra:
- Se caracterizaron los consumos, las generaciones y las situaciones de emergencia.
- Cada aspecto se evaluó con severidad × frecuencia. Es significativo si el resultado es ≥ 30.

Resultado: **ningún aspecto es significativo**; el valor máximo es 9, el de los traslados en vehículo. Aun así se definieron controles preventivos, pautas de salud ocupacional y un plan de contingencia.

La estructura se basa en el capítulo 11 de FaltaUno y en las diapositivas de cátedra.

## 2. Decisiones tomadas

| Decisión | Alternativas consideradas | Justificación | Quién la confirmó |
|---|---|---|---|
| Se evalúa con **severidad × frecuencia (umbral 30)**, según las diapositivas de cátedra | Signo / valor / lugar (método de FaltaUno, cap. 11.3) | Es el método que enseña la cátedra (CLAUDE.md §7) | Usuario (2026-12-09) |
| Se incluyen **controles preventivos** aunque ningún aspecto sea significativo | Omitir los controles | FaltaUno también los definió; dan buenas prácticas verificables | Usuario (2026-12-09) |
| Se incluyen las secciones de **Salud ocupacional** y **Plan de contingencia**, con contenido breve | "N.A.", como FaltaUno | Las situaciones de emergencia forman parte de la caracterización de la cátedra; la ergonomía también aparece en FaltaUno | Usuario (2026-12-09) |
| El consumo eléctrico de los centros de datos se trata como **aspecto indirecto**, sin puntaje | Evaluarlo numéricamente | Depende de la infraestructura de terceros y no hay datos de consumo | Usuario (2026-12-09) |
| Se agregan **impactos positivos**: menos papel, menos desperdicio de alimentos y menos traslados | No mencionarlos | La cátedra define el impacto como adverso o beneficioso | Usuario (2026-12-09) |

## 3. Datos y supuestos clave

**Supuestos conservadores (no medidos):**
- Energía: 150 W por equipo, 8 h por día y 6 equipos, unos 7,2 kWh por jornada. Queda en el rango de magnitud 1 (1 a 1.000 kWh).
- Traslados: como máximo, una reunión presencial por semana en Campana.
- RAEE (residuos de aparatos eléctricos y electrónicos): se generan una vez por año o menos, y nunca más de 50 kg.

**Evaluación (S = severidad, F = frecuencia):**

| Aspecto | S | F | S × F |
|---|---|---|---|
| Energía de red | 2 | 4 | 8 |
| Combustibles fósiles | 3 | 3 | 9 |
| Emisiones de vehículos | 1 | 3 | 3 |
| Material de oficina no reciclado | 2 | 2 | 4 |
| RAEE y baterías | 3 | 1 | 3 |
| Residuos asimilables a urbanos | 1 | 3 | 3 |

**Normativa:**
- Ley 25.675 General del Ambiente.
- ISO 14001:2015.
- Ley 14.321 de la Provincia de Buenos Aires, sobre RAEE.

### Fuentes

- Ley 25.675: https://servicios.infoleg.gob.ar/infolegInternet/anexos/75000-79999/79980/norma.htm
- ISO 14001:2015: https://www.iso.org/standard/60857.html
- Ley 14.321 de la Provincia de Buenos Aires: https://normas.gba.gob.ar/ar-b/ley/2011/14321/11491
- Diapositivas de cátedra: `Presentaciones y Diapositivas/Impacto ambiental.pdf`

## 4. Relación con otras etapas

**Toma de etapas anteriores:**
- **Localización:** el trabajo remoto desde los hogares y las reuniones en Campana.
- **Costos:** que se excluyan alquiler, energía e internet, y los servicios en la nube.
- **Objetivos:** el porcentaje de merma en el escandallo.
- **Análisis de riesgos:** R3 (continuidad del trabajo) y R4 (alertas de facturación).

**Impacta en etapas siguientes:**
- **Tecnología:** dimensionar las instancias en la nube y detener las que no se usan.
- **Dominio y requerimientos:** los impactos positivos sirven como argumento de valor del producto.

## 5. Pendientes y preguntas abiertas

- **Frecuencia real de las reuniones presenciales:** si fuera mayor a una por semana, recalcular. Aun con una reunión diaria (F = 4), el resultado sería 12, todavía por debajo de 30.
- **Consumo real de las notebooks de cada integrante:** hoy se usa un supuesto de 150 W.
- **Push al repositorio:** pendiente hasta que el usuario indique la URL.
