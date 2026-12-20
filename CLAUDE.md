# CLAUDE.md — Proyecto Final (Ingeniería en Sistemas de Información)

Este archivo define cómo trabajar en la **documentación del Proyecto Final**. Leerlo completo antes de crear o modificar cualquier documento.

---

## 0. Estado actual y traspaso (leer primero)

**Traspaso de equipo (2026-12-08).** El proyecto se trabajó hasta acá en otra computadora y se pasó a esta comprimiendo la carpeta `Proyecto Final`. El historial de esas conversaciones **no viaja**: todo el contexto necesario quedó en este archivo, en los `Decisiones - <Etapa>.md`, en `Documentacion/Pendientes.md` y en `Documentacion/Revisiones/`. No hay memoria de Claude que recuperar.

**Primera vez en esta computadora.** Antes de generar cualquier documento, preparar el entorno siguiendo `Documentacion/_generador/README.md`. Hay que instalar la fuente Poppins (copia en `_generador/fuentes/`) y LibreOffice, y crear un entorno virtual de Python con `requirements.txt`. Después, probar con `python generar.py objetivos` y comparar el PDF con el que ya está en `Documentacion/Parte 1/1.1 Conceptualizaciones básicas/Objetivos/`. Si el usuario no tiene Python o LibreOffice, ayudarlo a instalarlos (preguntando antes).

**Entorno en esta computadora (Windows, listo el 2026-12-08):** Python del entorno virtual `%USERPROFILE%\venv-scandalo\Scripts\python.exe`, LibreOffice en `C:\Program Files\LibreOffice` y Poppins instalada para el usuario. Si `generar.py` avisa que un PDF salió sin Poppins, ejecutar `_generador/instalar_fuentes.ps1` (2026-12-14: la fuente estaba copiada pero no registrada en Windows).

**Dónde quedamos (2026-12-08):**
- **Parte 1 hecha:** 12 etapas documentadas con `.docx` y `.pdf`: Conceptualizaciones básicas, Objetivos, Estudio de mercado, Localización, Análisis de riesgos, Costos (con Excel anexo), Inversión, Financiamiento, Rentabilidad, Responsabilidad legal, Impacto ambiental y Tecnología.
- **Primera revisión del Ing. Gobbe aplicada:**
  - Riesgos: plan de contingencia solo para R1–R3; R4 y R5 con seguimiento y replanificación.
  - Citas en APA 7 con Referencias en todas las etapas.
  - Detalle en `Documentacion/Revisiones/Revisión 1 - Ing. Gobbe.txt`.
- **Pendientes de Costos cerrados:**
  - Tokens de IA atados a las facturas por escenario.
  - Mensajería: wa.me + email gratuito.
  - Planes gratuitos en desarrollo y pagos en producción (confirmado por el usuario, 2026-12-09).
  - Cifras vigentes: **CAPEX USD 33,33** (USD 543,33 con planes pagos) y **OPEX USD 725,39/mes** (USD 8.704,72/año).
- **Inversión hecha (2026-12-08):** inversión total **USD 43.109,23** = aporte no dinerario de los socios **USD 33.497,37** + a desembolsar **USD 9.611,86** (diferida USD 33,33 + capital de trabajo de 12 meses USD 8.704,72 + imprevistos 10% USD 873,81). Con planes pagos en desarrollo: USD 10.172,86 a desembolsar. Ver `Decisiones - Inversión.md`.
- **Financiamiento hecho (2026-12-08):** 100% aporte propio de los 6 socios en partes iguales, en 5 cuotas mensuales de **USD 320,40** por socio durante la construcción; caja al lanzamiento **USD 9.578,67**; sin deuda. Ver `Decisiones - Financiamiento.md`.
- **Rentabilidad hecha (2026-12-08):** precios USD 20 / 40 por local (70/30, promedio USD 26); locales con crecimiento continuo 10/50/100/150/200 (realista), pesimista ×0,5, optimista ×1,5; 5 años; tasa 10%; sin impuestos. Realista con inversión total: **VAN +USD 16.654,91, TIR 17,9%**; con el dinero de los socios: **VAN +USD 50.152,28, TIR 59,0%**; pesimista con inversión total VAN −USD 26.865,93. VAN = 0 con precio promedio USD 21,04. Ver `Decisiones - Rentabilidad.md`.
- **Conceptualizaciones básicas hecha (2026-12-08):** absorbe Objetivos sin cambios (constantes de `etapas/objetivos.py`); población 8.091 sociedades gastronómicas (CABA 5.823 + PBA 2.268, padrón CIIU 561019, Indicadores AR); cronograma de 5 meses derivado de Costos (740 h); dirección compartida (sin líder único). Ver `Decisiones - Conceptualizaciones básicas.md`.
- **Revisión de la Parte 1 (2026-12-09):** el usuario confirmó todas las propuestas abiertas documento por documento; único cambio, base de datos en São Paulo. Estudio de mercado tiene "1. Introducción" y Localización usa el dato de 2026 (más de 7.000 locales) y la Ley 6.392 verificada.
- **Parte 1 completa.**
- **Dominio y requerimientos hecha (2026-12-09):** primera etapa de la Parte 2.
  - Roles Dueño, Encargado y Cocinero; planes por funciones; ingreso con correo o con Google.
  - 7 módulos (SG, ID, PP, IN, PC, AN, RD), 42 RF, 12 RNF, 31 casos de uso (11 detallados), 8 diagramas de secuencia y 8 de comunicación, mock-ups (15 pantallas de Figma en `Documentacion/Pantallas de Figma/`: 4 del equipo y 11 diseñadas por Claude en el mismo archivo, 2026-12-14) y diagrama de objetos.
  - Responsabilidad legal actualizada con el ingreso con Google.
  - Ver `Decisiones - Dominio y requerimientos.md`.
- **Diseño hecha (2026-12-14):** 12 patrones (capas, DTO, repositorio sobre JDBC, cola en TAREAS_OCR con SKIP LOCKED, Estrategia, Adaptador, Observador, multicliente por `negocio_id`), diagrama de clases (3 figuras) y diagrama de datos (3 figuras) con diccionario. El usuario eligió completar el DER: de 15 a 19 tablas (INVITACIONES, COMPROBANTE_ITEMS, VENTAS, HISTORIAL_COSTOS_PLATO), FACTURAS pasa a COMPROBANTES y PLATOS suma `precio_carta`. Ver `Decisiones - Diseño.md`.
- **Arquitectura hecha (2026-12-14):** monolito en capas + servicio OCR separado; 3 diagramas de componentes, despliegue (Vercel, Render con Docker y servicio en segundo plano, Supabase São Paulo) y plan de pruebas con 12 pruebas funcionales (CP-01 a CP-12) y una herramienta por capa (JUnit + Mockito, pytest, Vitest, Postman, Playwright). El usuario eligió: ingreso con correo por el Backend Core con bloqueo en la tabla INTENTOS_INGRESO (el modelo pasa a 20 tablas; CU-02 de Dominio actualizado) y RLS sin políticas en Supabase. Ver `Decisiones - Arquitectura.md`.
- **Manual de usuario hecho (2026-12-14):** 13 secciones en el orden del menú lateral, las 15 pantallas de Figma (todas las funciones tienen pantalla desde el 2026-12-14), pasos numerados y tabla de mensajes (textuales de los RF). Ver `Decisiones - Manual de usuario.md`.
- **Documento integrador (2026-12-14):** `Documentacion/Proyecto Final/Proyecto Final - Scandalo.docx/.pdf`, 182 páginas. Lo arma `_generador/integrador.py` con `python generar.py integrado`: portada (UTN FRD, docentes, integrantes), índice con páginas en dos pasadas, separadores de Parte 1 y 2, y los 15 capítulos con secciones y figuras numeradas por capítulo. Las Referencias van todas juntas al final, en una sola lista con letras APA comunes; en los documentos por etapa, al final de cada etapa (usuario, 2026-12-14); Objetivos no va aparte, porque lo absorbe Conceptualizaciones. **Al cambiar cualquier etapa, regenerar también el integrado.** Ver `Decisiones - Proyecto Final.md`.
- **Las 15 etapas están documentadas.** Próximo paso: lo que quede en `Pendientes.md` (confirmaciones del equipo, revisiones externas, dominio web).
- **Carpetas por parte (2026-12-14):** las etapas están en `Documentacion/Parte 1/1.1 …` a `1.11 …` y `Parte 2/2.1 …` a `2.4 …` (orden del proyecto); Objetivos dentro de 1.1. El integrador tiene el logo del prototipo en la portada (`_generador/logo-scandalo.png`).
- **Repositorio (2026-12-14):** `https://github.com/scandalo-ecosystem/Documentacion.git`, rama `main`. El repositorio es **privado** y desde el 2026-12-14 se sube **todo**, incluido el material de consulta (FaltaUno, Diapositivas, Estudio de Mercado y Analisis de Riesgos viejos), por decisión del usuario; el `.gitignore` solo excluye temporales. `http.postBuffer` en 500 MB porque el primer push se cortaba.
- **Dirección web (2026-12-14):** **scandalo.com.ar** (usuario), en Costos, Responsabilidad legal, Arquitectura y Manual. Es hipotética: no se registra.
- **Propuestas confirmadas (2026-12-14):** el usuario confirmó todas las propuestas de las 15 etapas sin cambios; Rentabilidad explica en 3.2 el mantenimiento y soporte no imputados.
- **Supuestos técnicos revisados (2026-12-15):** el equipo evaluó los 54 supuestos y los aprobó **todos sin cambios**. Se evaluó pasar de pdfminer.six a MuPDF y **se descartó**: MuPDF tiene licencia AGPL o comercial paga, y Scandalo es software propietario; sigue pdfminer.six (MIT). El documento `Revisión del equipo/` se quitó; la lista aprobada quedó en `Prompt desarrollo/v1/docs/especificacion/10-supuestos-tecnicos.md` (se mantiene a mano).
- **Carpeta de modificaciones (2026-12-15):** `Documentacion/Modificaciones/Modificaciones.md`, vacío; ahí el usuario y el equipo anotan los cambios que quieren hacer. **Leerlo al empezar a trabajar:** si tiene contenido, decirle al usuario qué encontró y confirmar antes de aplicarlo.
- **Paquete para la IA de desarrollo (2026-12-14):** `Prompt desarrollo/v1/` (pedido del usuario): CLAUDE.md para Claude Code, metodología por iteraciones (0 Fundaciones … 8 Cierre), configuración de servicios desde Chrome (`docs/SERVICIOS.md`), avisos al celular con Remote Control, permisos en `.claude/settings.json`, reglas por servicio en `.claude/rules/`, planificación de cada cambio con **OpenSpec 2.4.1** (2026-12-20: `openspec/config.yaml` y `docs/OPENSPEC.md`; solo en el paquete, no en los entregables; lo instala la IA en la iteración 0) y la especificación en Markdown generada con `python generar.py prompt` (`_generador/exportar_md.py`). La carpeta de trabajo de la IA es **`C:\Users\anche\scandalo`** (2026-12-20, fuera de OneDrive): copia de `v1` con la ruta ya completada; en el repositorio `v1` conserva `[x]` como plantilla. Si una etapa cambia, regenerar el paquete y copiar `docs/especificacion/` a esa carpeta.
- **Columnas agregadas (2026-12-20):** 12 columnas en 5 tablas (siguen siendo 20) para categoría, foto y estado del plato, rubro y observaciones del proveedor, entrega, pago y observaciones del pedido, y avisos por tipo. Actualizados Dominio, Diseño, Manual, integrador y paquete. Quedan ejemplos de Figma por corregir (ver `Pendientes.md`).
- **Todo lo abierto** está en `Documentacion/Pendientes.md`: respuesta al Ing. Gobbe (la envía el equipo cuando decida), ejemplos de Figma que contradicen los requisitos y contenido del Dashboard.

**Cómo prefiere trabajar el usuario:**
- **El proyecto es hipotético** (usuario, 2026-12-14): los documentos describen un plan, pero el equipo no va a registrar el dominio, consultar a un abogado, hacer trámites (AAIP, NIC, marca), firmar contratos ni contactar proveedores. No proponer esas acciones como pendientes reales; si un documento las menciona, son parte del plan.
- **Idioma:** español.
- **Preguntas:** cuando falta un dato, preguntar con opciones concretas y marcar la recomendada. El usuario suele elegirla o pedir "dejala como pendiente para revisar luego": en ese caso se aplica y se registra en `Pendientes.md` y en el `Decisiones` de la etapa.
- **Devoluciones de la cátedra:** el usuario pega el mail del profesor. Se aplican las correcciones y se deja un archivo de texto plano `Documentacion/Revisiones/Revisión N - <Profesor>.txt` con:
  - la devolución;
  - lo corregido en cada documento;
  - lo que falta confirmar.
- **Al cerrar cualquier trabajo:**
  - regenerar y revisar visualmente los PDF;
  - actualizar `Decisiones - <Etapa>.md`, `Pendientes.md` y este archivo si cambian cifras o decisiones;
  - hacer commit y push al repositorio (regla 7).

---

## 1. Contexto del proyecto

| Campo | Detalle |
|---|---|
| Proyecto | **Scandalo** — aplicación web de gestión financiera y costeo de recetas (escandallos) para negocios gastronómicos. |
| Material descartado | Todo lo relacionado con **MG Gastronómico** es viejo y se **desestima** (confirmado, 2026-12-04): no se usa ni como formato ni como fuente de contenido. |
| Problema central | Ineficiencia en la gestión de los costos y márgenes unitarios por plato (agravado por la inflación en Argentina). |
| Objetivo general | Desarrollar e implementar una aplicación de gestión financiera para negocios gastronómicos que automatice el cálculo de costos y márgenes mediante la digitalización de comprobantes de compra (OCR/IA) y el escandallo de platos. |
| Cátedra | Proyecto Final, ciclo 2026 — Ing. José Luis Gobbe e Ing. David Tua. |
| Facultad | UTN — Facultad Regional Delta (Campana). El equipo reside en Zárate, Pilar, Capilla del Señor y Los Cardales. |
| Mercado prioritario | AMBA (macrolocalización); trabajo remoto con reuniones en Campana (microlocalización inicial); a futuro Distrito Tecnológico de Parque Patricios (CABA). |
| Equipo (6 integrantes) | Ancherama Ignacio, Trotta Milagros, Della Vecchia Priscila, Sanchez Agustín, Gonzalez Tomás, Vazquez Julián (confirmado, 2026-12-04). |
| Prototipo | `Prototipo/prototipo/` — FastAPI + SQLite + HTML/JS + Pico.css + Docker. Demo de costeo de pizzería con lectura de facturas simulada. |

### Etapas ya documentadas (fuente de verdad del contenido)

| Etapa | Archivo | Datos clave a reutilizar |
|---|---|---|
| Objetivos + Marco lógico | `Documentacion/Parte 1/1.1 Conceptualizaciones básicas/Objetivos/` | Problema, objetivo general, 7 objetivos específicos, marco lógico (objetivo → resultado esperado → tareas). Aprobado por la cátedra (Revisión 1); el contenido vive en constantes de `etapas/objetivos.py`. |
| Conceptualizaciones básicas | `Documentacion/Parte 1/1.1 Conceptualizaciones básicas/` | Resumen ejecutivo, objetivos y marco lógico (de Objetivos), diagnóstico, población objetivo (8.091 sociedades gastronómicas CABA + PBA, referencia mínima; 200 locales = 2,5%), factibilidad operativa (equipo, prototipo, tecnología, recursos, riesgos, aval de la cátedra), cronograma de 5 meses por módulo (740 h: 116/156/195/173/100 por mes), monto USD 43.109,23, dirección compartida, marco institucional. Ver `Decisiones - Conceptualizaciones básicas.md`. |
| Estudio de mercado | `Documentacion/Parte 1/1.2 Estudio de mercado/` | Segmentos, panorama competitivo (sistemas integrales como MarketMan, plataformas de food cost como Haddock, planillas manuales), demanda (IPC INDEC abril 2026), comercialización, resultados preliminares de la encuesta. |
| Localización | `Documentacion/Parte 1/1.4 Localización/` | Factores locacionales (Sapag), macro: AMBA; micro: home office + Campana; expansión: Parque Patricios. |
| Análisis de riesgos | `Documentacion/Parte 1/1.10 Análisis de riesgos/` | R1 OCR, R2 seguridad de datos, R3 downtime, R4 APIs externas, R5 adopción; matriz prob./impacto; mitigación y contingencia. |
| Inversión | `Documentacion/Parte 1/1.5 Inversión/` | Inversión total USD 43.109,23: aporte no dinerario de los socios USD 33.497,37 (notebooks = fija tangible; desarrollo del software = fija intangible) + a desembolsar USD 9.611,86 (diferida USD 33,33 = CAPEX imputado; capital de trabajo 12 meses de OPEX USD 8.704,72, método del período de desfase; imprevistos 10% USD 873,81). Depreciación y amortización quedan para Rentabilidad. Ver `Decisiones - Inversión.md`. |
| Financiamiento | `Documentacion/Parte 1/1.7 Financiamiento/` | Aporte propio 100% (6 socios, partes iguales): monto USD 9.611,86 en 5 cuotas mensuales de USD 320,40 por socio durante la construcción; caja al lanzamiento USD 9.578,67 (cubre 13,2 meses de OPEX sin ingresos). Sin deuda: Rentabilidad sin intereses, tasa = costo de oportunidad. Modelo de caja: evolución de ingresos y egresos. Ver `Decisiones - Financiamiento.md`. |
| Rentabilidad | `Documentacion/Parte 1/1.8 Rentabilidad/` | Precios USD 20 / 40 (promedio USD 26); locales realista 10/50/100/150/200 (crecimiento continuo, como FaltaUno); tasa 10%; 5 años; sin impuestos; costos fijos constantes (simplificación). Inversión total: VAN realista +16.654,91 (TIR 17,9%), pesimista −26.865,93, optimista +60.175,76. Dinero de los socios: VAN realista +50.152,28 (TIR 59,0%). Equilibrio 27,7 locales. Datos en `rentabilidad_datos.py`. Ver `Decisiones - Rentabilidad.md`. |
| Costos | `Documentacion/Parte 1/1.6 Costos/` | CAPEX USD 33,33 (5 meses; planes gratuitos de la nube en desarrollo, confirmado el 2026-12-09; con planes pagos serían USD 543,33, solo como referencia; notebooks y mano de obra valorizados en USD 33.497,37 pero no imputados, son aporte del equipo); OPEX USD 725,39/mes (planes pagos en producción; IA atada a las facturas, escenario de consolidación USD 6,93; mensajería wa.me + email gratuito USD 0; mantenimiento y soporte no imputados); TC $1.530; infraestructura Vercel + Render + Supabase; IA DeepSeek; OCR docTR + pdfminer.six; forma jurídica: sociedad de hecho (como FaltaUno, Sección IV Ley 19.550). Ver `Decisiones - Costos.md`. |
| Responsabilidad legal | `Documentacion/Parte 1/1.9 Responsabilidad legal/` | Ley 25.326 (+ Dec. 1558/01), Ley 26.388, Ley 11.723, Ley 22.362, Ley 24.240 y CCyC; software propietario (SaaS por suscripción); modelo resumido de Términos y Condiciones y Política de Privacidad; a DeepSeek el texto de facturas, remitos y menús (nunca imágenes ni datos de cuentas); base de datos en São Paulo (2026-12-09); jurisdicción Zárate-Campana. Ver `Decisiones - Responsabilidad legal.md`. |
| Tecnología | `Documentacion/Parte 1/1.3 Tecnología/` | Fuente: `Scandalo Propuesta Técnica- proyecto final (1).pdf` (raíz). Frontend Angular (Vercel); Backend Core Java + Spring Boot (Render, API REST con JWT); Procesamiento OCR Python + docTR + pdfminer.six (Render, cola en tabla TAREAS_OCR); PostgreSQL + bucket S3 + Supabase Auth (Supabase); DeepSeek; mensajería wa.me + email transaccional gratuito (Brevo como referencia). 7 módulos: Ingesta de documentos, Proveedores y Pedidos, Ingredientes, Platos y costeo, Alertas y Notificaciones, Reportes y Dashboard, Aplicación web. Backups diarios (7 días). Ver `Decisiones - Tecnología.md`. |
| Dominio y requerimientos | `Documentacion/Parte 2/2.1 Dominio y requerimientos/` | ISO/IEC/IEEE 29148 y UML 2.5.1. Roles Dueño ⊃ Encargado ⊃ Cocinero. Plan básico (USD 20): comprobantes, ingredientes, platos, alertas, dashboard; avanzado (USD 40): pedidos, stock, reportes históricos y Excel, hasta 5 usuarios. Ingreso con correo o Google (Supabase Auth). Módulos SG, ID, PP, IN, PC, AN, RD; RF por módulo (SG-1…RD-4), RNF-01…12; CU-01…CU-31. Nuevo atributo `precio_carta`. Diagramas con `_generador/diagramas.py`. Ver `Decisiones - Dominio y requerimientos.md`. |
| Arquitectura | `Documentacion/Parte 2/2.3 Arquitectura/` | Monolito en capas + servicio OCR asíncrono + servicios gestionados. Ingreso con correo por `POST /auth/ingresar` del backend (INTENTOS_INGRESO, bloqueo 15 min al 5.º fallido); Google directo con Supabase Auth; RLS sin políticas y rol del backend con bypassrls; Brevo como SMTP de Supabase Auth. Backend en Render como imagen Docker; OCR como servicio en segundo plano. Entornos local / desarrollo (gratis) / producción (pagos). Pruebas CP-01…CP-12; JUnit + Mockito, pytest, Vitest, Postman, Playwright; CI con GitHub Actions en scandalo-ecosystem; lote de ≥50 comprobantes reales de ≥5 proveedores. Ver `Decisiones - Arquitectura.md`. |
| Manual de usuario | `Documentacion/Parte 2/2.4 Manual de usuario/` | Uso paso a paso en el orden del menú (Dashboard, Facturas, Insumos, Menú, Proveedores, Reportes y alertas), con las 15 pantallas de Figma; mensajes de error textuales de los RF; sin Referencias. Ver `Decisiones - Manual de usuario.md`. |
| Diseño | `Documentacion/Parte 2/2.2 Diseño/` | Patrones por componente; clases del dominio (Usuario, Membresia, Negocio, Invitacion, Proveedor, Comprobante, ItemComprobante, TareaOcr, Ingrediente, PrecioHistorico, Plato, ItemReceta, CostoPlatoHistorico, Pedido, ItemPedido, MovimientoStock, Venta, Alerta) y 16 enumeraciones; 20 tablas PostgreSQL (19 del DER completado + INTENTOS_INGRESO de Arquitectura; uuid, `numeric(14,2)` montos, `numeric(12,3)` cantidades, CHECK en valores cerrados, `negocio_id` en cada tabla principal). Lo agregado al DER va en verde oliva. Ver `Decisiones - Diseño.md`. |
| Impacto ambiental | `Documentacion/Parte 1/1.11 Impacto ambiental/` | Método de cátedra severidad × frecuencia (umbral 30): ningún aspecto significativo (máx. 9, traslados); controles preventivos, RAEE según Ley 14.321 PBA, salud ocupacional y contingencia. Ver `Decisiones - Impacto ambiental.md`. |

**Toda etapa nueva debe ser coherente con estas** (mismos nombres de módulos, mismos riesgos, mismo mercado, mismas cifras). Si algo nuevo contradice un documento existente, avisar y consultar antes de escribir.

---

## 2. Reglas de trabajo (obligatorias)

1. **Formato exacto.** Cada documento nuevo copia el formato especificado en §4, no otro. No inventar estilos, colores, fuentes ni estructuras.
2. **Carpeta por etapa con .docx, .pdf y .md de decisiones.** Cada documento genera una carpeta con el nombre de la etapa y, adentro, un `.docx` y un `.pdf` con el mismo contenido, más un `.md` con las decisiones más importantes de esa etapa (ver §5).
3. **Usar siempre FaltaUno como referencia** (`Proyectos Pasados/Proyecto Final - faltauno.pdf`, proyecto aprobado de la misma cátedra) para saber qué secciones lleva cada etapa, con qué profundidad y en qué orden (ver §6). Se toma la **estructura y el enfoque**, nunca se copia su contenido (FaltaUno es una app de partidos de fútbol, otro dominio). **FaltaUno nunca se nombra ni se cita en los documentos entregables** (.docx, .pdf, Excel): ni en el texto, ni en Referencias, ni como "proyecto de referencia" (decisión del usuario, 2026-12-08). Es solo una guía interna; puede aparecer en CLAUDE.md, en los `Decisiones` y en comentarios del código.
4. **Ser lo más descriptivo posible.** Redacción completa, en español rioplatense formal (impersonal o primera persona del plural, como los documentos existentes), con introducción, desarrollo justificado y conclusión en cada etapa. Nada de punteos sueltos sin explicación.
5. **Pensarlo y relacionarlo.** Antes de escribir: releer las etapas existentes (§1), el material de cátedra de esa etapa (§7) y el capítulo equivalente de FaltaUno. Cada etapa debe citar/relacionarse con las anteriores (p. ej. Inversión usa la localización elegida; Rentabilidad usa Inversión y Costos; Riesgos se cruza con Tecnología).
6. **No asumir: preguntar.** Si falta un dato (cifras, precios, nombres del equipo, decisiones técnicas, fuentes), **consultar al usuario** en lugar de inventarlo. No completar con datos genéricos ni “de relleno”. Si se usa un dato externo, citarlo en **APA 7** (autor, fecha de publicación, título, fecha de acceso y URL), registrándolo en `_generador/referencias.py`.
7. **Push al terminar.** Los commits y PR van **sin línea de coautoría ni atribución a Claude** (nada de `Co-Authored-By` ni «Generated with Claude Code»; usuario, 2026-12-15). Al terminar cada documentación se hace `commit` + `push` a `https://github.com/scandalo-ecosystem/Documentacion.git` (rama `main`, configurado el 2026-12-14). Se sube toda la carpeta (decisión del usuario, 2026-12-14); antes de subir, revisar que no entren secretos (claves, contraseñas, `.env`). Si el repositorio pasara a ser público, consultar antes por el material de terceros (FaltaUno, Diapositivas).

---

## 3. Estructura actual de la carpeta

```
Proyecto Final/
├── CLAUDE.md
├── Prompt desarrollo/                     # Paquetes para la IA de desarrollo (v1: CLAUDE.md, metodología, servicios, especificación en Markdown); ver su LEEME.md
├── README.md                              # Presentación del repositorio: qué tiene cada documento y cómo regenerarlos (actualizar si cambian cifras o carpetas)
├── .gitignore                             # Excluye solo temporales (__pycache__, ~$*, .DS_Store, .env)
├── Proyectos Pasados/                     # Proyectos aprobados de otros grupos (consulta interna)
│   └── Proyecto Final - faltauno.pdf      # Proyecto aprobado de referencia (221 págs.)
├── Scandalo Propuesta Técnica- proyecto final (1).pdf  # Propuesta técnica del equipo (stack y diagramas)
├── Clases/                                # Notas de clase: 1. Clase 27-03-2026 (vacía), 2. Clase 10-04-2026, 3. Clase 24-04-2026 (vacía)
├── Documentacion/                         # Documentos finales Scandalo (formato estándar)
│   ├── Parte 1/                           # Formulación: una carpeta por capítulo, numerada en el orden del proyecto
│   │   ├── 1.1 Conceptualizaciones básicas/   # .docx + .pdf + Decisiones; adentro Objetivos/ (aprobado, lo absorbe 1.1)
│   │   ├── 1.2 Estudio de mercado/        # .docx + .pdf
│   │   ├── 1.3 Tecnología/                # .docx + .pdf + Decisiones
│   │   ├── 1.4 Localización/              # .docx + .pdf
│   │   ├── 1.5 Inversión/                 # .docx + .pdf + Decisiones
│   │   ├── 1.6 Costos/                    # .docx + .pdf + Decisiones + Anexo - Costos Scandalo.xlsx
│   │   ├── 1.7 Financiamiento/            # .docx + .pdf + Decisiones
│   │   ├── 1.8 Rentabilidad/              # .docx + .pdf + Decisiones
│   │   ├── 1.9 Responsabilidad legal/     # .docx + .pdf + Decisiones
│   │   ├── 1.10 Análisis de riesgos/      # .docx + .pdf
│   │   └── 1.11 Impacto ambiental/        # .docx + .pdf + Decisiones
│   ├── Pantallas de Figma/                # 15 pantallas en PNG, en el orden del Manual (01 Registro … 15 Usuarios del negocio); las usan Dominio y Manual vía _generador/pantallas.py
│   ├── Parte 2/                           # Construcción
│   │   ├── 2.1 Dominio y requerimientos/  # .docx + .pdf + Decisiones
│   │   ├── 2.2 Diseño/                    # .docx + .pdf + Decisiones
│   │   ├── 2.3 Arquitectura/              # .docx + .pdf + Decisiones
│   │   └── 2.4 Manual de usuario/         # .docx + .pdf + Decisiones
│   ├── Proyecto Final/                    # Documento integrador: Proyecto Final - Scandalo.docx + .pdf + Decisiones
│   ├── Revisiones/                        # Devoluciones de la cátedra y correcciones aplicadas (texto plano); borrador de respuesta a Gobbe
│   ├── Modificaciones/                    # Modificaciones.md: cambios que pide el equipo (empieza vacío; leerlo al empezar a trabajar)
│   ├── Pendientes.md                      # Pendientes consolidados de todas las etapas (actualizar al cerrar cada una)
│   ├── _generador/                        # Código que genera los .docx/.pdf (ver §5 y su README.md)
│   │   ├── README.md                      # Puesta en marcha en un equipo nuevo y uso del generador
│   │   ├── requirements.txt               # python-docx, openpyxl, pymupdf, matplotlib
│   │   ├── fuentes/                       # Poppins (.ttf + licencia OFL) para instalar en el sistema
│   │   ├── scandalo_docx.py               # Estilo Scandalo (página, barras, tablas, notas al pie, Referencias)
│   │   ├── referencias.py                 # Fuentes en APA 7 y clase Citador
│   │   ├── generar.py                     # Genera .docx, convierte a .pdf y regenera el Excel de Costos
│   │   ├── pantallas.py                   # Ruta y nombre de cada pantalla de Figma (Documentacion/Pantallas de Figma)
│   │   ├── integrador.py                  # Documento único del Proyecto Final (generar.py integrado)
│   │   ├── costos_datos.py                # Datos y cálculos de Costos (fuente única para el doc y el Excel)
│   │   ├── costos_excel.py                # Genera el Excel anexo de Costos con fórmulas (openpyxl)
│   │   ├── rentabilidad_datos.py          # Datos y cálculos de Rentabilidad (precios, clientes, VAN, TIR, sensibilidad)
│   │   ├── diagramas.py                   # Diagramas UML, de clases, de datos, de capas, de componentes y de despliegue con matplotlib (colores Scandalo)
│   │   ├── instalar_fuentes.ps1           # Instala y registra Poppins para el usuario en Windows
│   │   └── etapas/<etapa>.py              # Contenido de cada etapa
│   └── _originales/                       # PDF originales de Google Docs (antes de estandarizar)
├── Diapositivas/                          # Diapositivas de cátedra, ciclo 2026 (ver §7): Análisis de riesgos,
│                                          #   Costos, Estudio_de_mercado, Financiamiento, Impacto ambiental,
│                                          #   Inversión, Localización, Rentabilidad, Responsabilidad legal, Tecnologías
├── Estudio de Mercado/                    # Material viejo
│   ├── Estudio de Mercado - MG Gastronomico.docx / .pdf   # DESCARTADO (viejo)
│   ├── Estudio_de_mercado.pdf             # Copia idéntica de la de Diapositivas/
│   └── Proyecto Final - faltauno.pdf      # Copia idéntica de la de Proyectos Pasados/
├── Analisis de Riesgos/Análisis de riesgos.pdf      # Versión 2025 de las diapositivas (usar la de Diapositivas/)
└── Prototipo/prototipo/                   # Código del prototipo (FastAPI)
```

---

## 4. Especificación de formato (estilo Scandalo)

Tomada de **Objetivos - Scandalo** como documento de referencia y aplicada a todos (estandarización del 2026-12-04, confirmada por el usuario). Está implementada en `Documentacion/_generador/scandalo_docx.py`: **no cambiar valores a mano en cada documento, se cambian ahí**.

### 4.1 Página
| Elemento | Valor |
|---|---|
| Tamaño | **A4** (21 × 29,7 cm) — obligatorio. *(variante descartada: Carta, del Estudio de mercado)* |
| Orientación | Vertical |
| Color de fondo de página | **#F7F4EE** (crema) en todas las páginas |
| Márgenes | Izquierdo y derecho **52 pt (1,83 cm)**; superior 66 pt (2,33 cm); inferior 54 pt (1,9 cm); encabezado a 30 pt y pie a 18 pt del borde |
| Ancho útil | ≈ 17,3 cm (491 pt) |
| Fuente general | **Poppins** (Regular y Bold) |

### 4.2 Encabezado y pie
| Elemento | Valor |
|---|---|
| Encabezado | `Scandalo - <Etapa>` (ej. `Scandalo - Objetivos`), Poppins Regular **7,5 pt**, color **#252321**, alineado a la izquierda, en todas las páginas. *(variante descartada: a la derecha con guion largo y línea #EECA8C)* |
| Pie | `Página N`, Times New Roman **8 pt**, color **#56504A**, alineado a la izquierda. *(variante descartada: `Página N de M` centrado)* |
| Citas y referencias | **APA 7** (decisión del 2026-12-08, primera revisión del Ing. Gobbe). Cita en el texto `(Autor, año)` o narrativa `Autor (año)`; **no** usar notas al pie `Fuente: URL`. Cada etapa termina con la barra sin número `Referencias` (antes de los anexos): orden alfabético, sangría francesa 36 pt, título en cursiva, `Recuperado el <fecha> de <URL>` con la URL en #B87900. Fuentes en `_generador/referencias.py` (`Citador`: `R.c(clave)`, `R.n(clave)`, `d.referencias(R.lista())`). Las notas al pie reales de Word solo se usan para aclaraciones que no son fuentes (ej. enlace a la encuesta). **Material de la cátedra sin cita en el texto** (decisión del usuario, 2026-12-08): las diapositivas de Gobbe y Tua **sí van en Referencias**, pero en el medio del texto no se pone la cita entre paréntesis (nada de `(Gobbe y Tua, 2026)`); se las nombra como "según la cátedra" o "el material de la cátedra" y se registran con `R.ref("cat_...")`. Las demás fuentes (Sapag, FaltaUno, leyes, precios) se citan normalmente en APA 7. |

### 4.3 Portada / bloque de título (primera página, sin hoja de portada aparte)
| Elemento | Valor |
|---|---|
| Banda de título | Rectángulo de ancho completo (491 pt) × ≈1,65 cm (47 pt) de alto, relleno **#EECA8C** |
| Texto de la banda | `SCANDALO` en mayúsculas, Poppins **Bold 24 pt**, color **#2B2C26**, centrado |
| Subtítulo (nombre de la etapa) | Debajo de la banda, centrado, Poppins **Bold 13 pt**, color **#E49514** (ej. “Objetivos”, “Estudio de Mercado”, “Análisis de Riesgo”). Banda y subtítulo en todas las etapas, sin hoja de portada aparte. |
| Luego | Comienza directamente la sección 1 |

### 4.4 Títulos
| Nivel | Formato |
|---|---|
| **Sección (nivel 1)** | **Barra de color de ancho completo**: relleno **#E49514**, alto 21 pt. Texto Poppins **Bold 13 pt** **blanco (#FFFFFF)**, con dos espacios iniciales: `  1. Introducción`. Numeración arábiga correlativa `1.`, `2.`… **La conclusión también va numerada** (ej. `5. Conclusión`). Los anexos van en barra sin número (`Anexo. …`). |
| **Subsección (nivel 2)** | Sin barra. Poppins **Bold 11,5 pt**, color **#B87900** (dorado oscuro), numerada `4.1`, `5.2`… |
| Espaciado | 16 pt antes de cada barra, 8 pt entre barra y primer párrafo; subsección 10 pt antes y 6 pt después |

### 4.5 Cuerpo de texto
| Elemento | Valor |
|---|---|
| Párrafo | Poppins Regular **10 pt**, color **#252321**, alineado a la izquierda, interlineado mínimo 16 pt, 6 pt de espacio después, sin sangría |
| Énfasis | Negrita Poppins Bold; nombre del proyecto **Scandalo** puede ir en negrita |
| Viñetas | Viñeta `•` en Poppins Bold color **#D99000**, sangría izquierda 16 pt con sangría francesa de 8 pt, 3 pt de espacio después |
| Viñeta con rótulo | Rótulo inicial en **Poppins Bold color #3D4400** (verde oliva oscuro) terminado en dos puntos y la descripción en Regular. Ej.: **R1. Deficiencias en el motor de reconocimiento (OCR):** Que la herramienta… |
| Frases destacadas | Poppins Bold 10 pt #3D4400 (ej. “Esta delimitación estratégica está plenamente justificada por…”) |
| Nota destacada | Párrafo en cursiva con sombreado #EECA8C de ancho completo (ej. “8.4 Próximos pasos” del Estudio de mercado) |

### 4.6 Tablas
| Elemento | Valor |
|---|---|
| Ancho | Ancho completo de texto (o casi), columnas proporcionales al contenido |
| Fila de encabezado | Relleno **#D99000**, texto Poppins **Bold 10 pt blanco**, centrado vertical y horizontal; se repite en cada página |
| Filas de datos | Poppins Regular **9 pt** #252321; filas **alternadas** **#EEF0E5** (verde grisáceo claro) y **#F7F4EE** (fondo), empezando por #EEF0E5 |
| Primera columna | Siempre en Poppins **Bold** (rótulo de la fila) |
| Bordes | 1 pt color **#77736D** (gris) |
| Celdas | Alineación vertical superior, margen interno 3,5 pt arriba/abajo y 5 pt a los lados |
| Uso típico | Marco lógico (Objetivo específico / Resultado esperado / Tareas), segmentos, competencia, matriz de riesgos (ID / Amenaza / Probabilidad / Impacto / Nivel / Postura), comercialización |

### 4.7 Estructura estándar de un documento de etapa
1. Banda `SCANDALO` + subtítulo con el nombre de la etapa.
2. `1. Introducción` (qué es la etapa según la cátedra/bibliografía y para qué sirve en Scandalo).
3. Secciones numeradas siguiendo el capítulo equivalente de FaltaUno (§6) y el material de cátedra (§7).
4. `Conclusión` (relaciona el resultado con las demás etapas).
5. `Referencias` (APA 7, sin número) cuando la etapa cita fuentes.
6. Anexos cuando corresponda (ej. `Anexo. Encuesta utilizada`).

---

## 5. Entregables: carpeta por etapa + .docx + .pdf

- **Carpeta**: una por etapa, dentro de `Documentacion/Parte 1/` o `Documentacion/Parte 2/`, numerada según el orden del proyecto (§6): `1.1 Conceptualizaciones básicas` … `1.11 Impacto ambiental`, `2.1 Dominio y requerimientos` … `2.4 Manual de usuario` (decisión del usuario, 2026-12-14). Ej. `Documentacion/Parte 1/1.5 Inversión/`. El generador la toma de `CARPETA` en `etapas/<etapa>.py`.
- **Archivos dentro**: `<Etapa> - Scandalo.docx` y `<Etapa> - Scandalo.pdf` (mismo patrón de nombre que `Documentacion/`), con contenido idéntico, y `Decisiones - <Etapa>.md`.
- **Archivo de decisiones (`Decisiones - <Etapa>.md`)**: registro breve en Markdown, no es parte del entregable formal. Sirve para que las etapas siguientes se mantengan coherentes. Estructura:
  1. **Resumen de la etapa**: qué se analizó y qué resultado dejó, en 2–4 líneas.
  2. **Decisiones tomadas**: una tabla con *Decisión*, *Alternativas consideradas*, *Justificación* y *Quién la confirmó* (usuario, o “propuesta, a confirmar”).
  3. **Datos y supuestos clave**: cifras, fuentes, segmentos y nombres de módulos que otras etapas deben reutilizar tal cual.
  4. **Relación con otras etapas**: qué toma de las anteriores y qué impacta en las siguientes (ej. Localización → Inversión, Costos → Rentabilidad).
  5. **Pendientes y preguntas abiertas**: lo que quedó sin definir o se consultó al usuario.
  Fecha de cada decisión en formato absoluto (AAAA-MM-DD). Antes de escribir una etapa nueva, leer los `Decisiones - *.md` de las etapas anteriores.
- **Generación**: usar siempre el generador `Documentacion/_generador/`:
  1. Crear `etapas/<etapa>.py` con `ETAPA`, `CARPETA`, `ARCHIVO` y `construir(DocScandalo)`, usando los bloques `seccion`, `subseccion`, `parrafo` (opciones `destacado` y `nota_destacada`), `vineta` (opción `rotulo`), `tabla` y notas al pie (`{"nota": ...}`). Tomar como ejemplo las etapas existentes.
  2. Agregar el nombre del módulo a `ETAPAS` en `generar.py`.
  3. Ejecutar `python generar.py <etapa>` desde `Documentacion/_generador` con el Python del entorno virtual (ver `_generador/README.md`). Genera el `.docx` y lo convierte a `.pdf` con LibreOffice, así ambos quedan iguales. `generar.py` busca LibreOffice solo; si no lo encuentra, usa la variable de entorno `SOFFICE`. Sin argumentos regenera todas las etapas y el Excel. Al terminar, borrar las carpetas `__pycache__`.
- **Fuente Poppins**: tiene que estar instalada en el sistema; hay una copia en `_generador/fuentes/`. Si el PDF sale con otra fuente, `generar.py` lo avisa.
- **Verificación**: después de generar, renderizar páginas del PDF a imagen y compararlas visualmente con `Documentacion/Parte 1/1.1 Conceptualizaciones básicas/Objetivos/Objetivos - Scandalo.pdf` (colores, barras, tablas, encabezado/pie, notas al pie). Si no coincide, corregir antes de entregar.
- **Modificar una etapa existente**: editar su `etapas/<etapa>.py` y regenerar; no editar el `.docx` a mano (se pisaría al regenerar).
- Herramientas Python: usar un entorno virtual **fuera de la carpeta del proyecto** (no instalar en el sistema) con `requirements.txt` (`python-docx`, `openpyxl`, `pymupdf`, `matplotlib`).
- **Diagramas y figuras** (desde Dominio y requerimientos): se dibujan con código en `_generador/diagramas.py` (casos de uso, secuencia, comunicación, objetos, bocetos de pantallas) y se insertan con `d.figura(ruta_png, epígrafe)`, que numera "Figura N." sola. No usar imágenes hechas a mano: así se regeneran igual que el texto.
- **Excel anexo de Costos**: `python generar.py excel` (o `python costos_excel.py "../Parte 1/1.6 Costos/Anexo - Costos Scandalo.xlsx"`). Si cambia un precio, editar `costos_datos.py` y regenerar **el Excel y el documento**, así ambos coinciden.
- **Al terminar**: completar `Decisiones - <Etapa>.md`, actualizar `Documentacion/Pendientes.md` (sumar lo nuevo y pasar lo resuelto a "Resueltos recientemente") y hacer commit + push al repositorio (regla 7).

---

## 6. Proyecto de referencia: FaltaUno

`Proyectos Pasados/Proyecto Final - faltauno.pdf` — UTN FRD, profesores Gobbe y Tua, alumnos Carello, Fernandez, Gaido, Saccone (2020). App móvil para organizar partidos de fútbol. Se usa **como guía de qué lleva cada etapa**. Índice (página de inicio en el PDF):

**PARTE 1 — Formulación del Proyecto**
| Cap. | Etapa | Secciones | Estado en Scandalo |
|---|---|---|---|
| 1 | Conceptualizaciones básicas (p. 8) | Resumen ejecutivo, Objetivo general, Objetivos específicos, Diagnóstico de situación, Población objetivo, Factibilidad operativa, Marco lógico, Cronograma de tareas, Monto del proyecto, Dirección del proyecto, Marco institucional | Hecho (2026-12-08) |
| 2 | Estudio de mercado (p. 16) | Introducción, Oferta (internacional, Mercosur, Argentina, conclusión), Demanda, Balance, Conclusión | Hecho |
| 3 | Tecnología (p. 29) | Introducción, Tecnologías disponibles (lenguajes y frameworks, base de datos, APIs), Tecnología seleccionada (conclusiones por rubro) | Hecho (2026-12-08) |
| 4 | Localización (p. 58) | Introducción, Factores locacionales, Macrolocalización, Microlocalización, Conclusión | Hecho |
| 5 | Inversión (p. 64) | Introducción, Definición (activos, pasivos, capital de trabajo), Cálculo de la inversión, Conclusión | Hecho (2026-12-08) |
| 6 | Costos (p. 69) | Introducción, Definición (directo, indirecto), Métodos de costeo, Detalle de los costos, Conclusión | Hecho (2026-12-04; pendientes cerrados 2026-12-08) |
| 7 | Financiamiento (p. 75) | Introducción, Fuentes de financiación, Determinación de la financiación necesaria, Conclusión | Hecho (2026-12-08) |
| 8 | Rentabilidad (p. 80) | Introducción, Métodos (Payback, TPR, VAN, TIR), Cálculo (caso realista, pesimista, optimista), Conclusión | Hecho (2026-12-08) |
| 9 | Responsabilidad legal (p. 90) | Introducción, Marco jurídico y leyes aplicables, Tipos de licenciamiento/contratos, Modelo de contrato, Conclusión | Hecho (2026-12-04) |
| 10 | Análisis de riesgos (p. 98) | Introducción, Identificación, Determinación, Medidas de control, Planes de contingencia, Conclusión | Hecho |
| 11 | Impacto ambiental (p. 105) | Introducción, Aspectos ambientales, Evaluación de impactos y controles operacionales, Salud ocupacional, Plan de contingencia, Conclusión | Hecho (2026-12-04) |

**PARTE 2 — Construcción del Proyecto**
| Cap. | Etapa | Secciones | Estado en Scandalo |
|---|---|---|---|
| 12 | Dominio y requerimientos (p. 113) | Resumen ejecutivo, Alcance y restricciones, Ingeniería de requisitos, Públicos relacionados, Determinación de requisitos (glosario, funcionalidad, usuarios, arquitectura, dependencias, requisitos futuros, de interfaces, funcionales, no funcionales, atributos — estilo IEEE 29148), Casos de uso (diagramas y especificación detallada), Diagramas de secuencia, Diagramas de comunicación, Mock-ups y navegación, Diagrama de objetos | Hecho (2026-12-09) |
| 13 | Diseño (p. 187) | Patrones intervinientes, Diagrama de clases, Diagrama de datos | Hecho (2026-12-14) |
| 14 | Arquitectura (p. 193) | Modelo arquitectónico, Diagramas de componentes, Diagrama de despliegue, Plan de pruebas (casos funcionales, automatización) | Hecho (2026-12-14) |
| 15 | Manual de usuario (p. 211) | Uso de la aplicación paso a paso | Hecho (2026-12-14) |
| — | Referencias y Bibliografía (p. 220) | Normas y fuentes | — |

Para cada etapa nueva: leer el capítulo de FaltaUno correspondiente (páginas indicadas) con la herramienta de PDF, tomar su estructura y profundidad, y desarrollarlo con los datos de Scandalo.

---

## 7. Material de cátedra (usar como marco teórico de cada etapa)

| Archivo | Contenido |
|---|---|
| `Diapositivas/Estudio_de_mercado.pdf` | Consumidor, demanda actual/proyectada, competencia, oferta, mercados proveedor/competidor/distribuidor/externo, fuentes primarias y secundarias, encuestas. |
| `Diapositivas/Análisis de riesgos.pdf` | Definición de riesgo (ISO 31000), contexto y partes interesadas, evaluación, probabilidad × gravedad, niveles del factor de riesgo y acciones. |
| `Diapositivas/Localización.pdf` | Fuerzas locacionales, macro y microlocalización, métodos de descarte/inclusión y de ponderación. |
| `Diapositivas/Tecnologías.pdf` | Invención e innovación, proceso de innovación y ciclo de vida de las tecnologías (ciclo 2025). |
| `Diapositivas/Costos.pdf` | Definición, costo de desarrollo de software y métodos de estimación de costos de software. |
| `Diapositivas/Inversión.pdf` | Variables de una inversión, criterios subjetivos/objetivos, sensibilidad, período de recuperación, rotación del capital, flujo descontado, VAN, TIR. |
| `Diapositivas/Financiamiento.pdf` | Planeamiento financiero, cobertura y administración de necesidades, modelos, ejemplos y fondos adicionales necesarios. **Leer antes de escribir Financiamiento.** |
| `Diapositivas/Rentabilidad.pdf` | Inversión fija, diferida, capital de trabajo, depreciación y amortización (sirve también para Inversión). |
| `Diapositivas/Responsabilidad legal.pdf` | Introducción (controversias jurídicas en Internet), datos personales (Ley 25.326, AAIP) y delitos informáticos (Ley 26.388). |
| `Diapositivas/Impacto ambiental.pdf` | Medio ambiente, aspecto e impacto ambiental; caracterización (consumos, generaciones, emergencias); evaluación severidad × frecuencia (significativo ≥ 30); controles operacionales. Las tablas están como imagen (diapositivas 10 a 12). |
| Bibliografía citada | Sapag Chain, N. y R. — *Preparación y Evaluación de Proyectos*. |

---

## 8. Puntos pendientes / decisiones a confirmar con el usuario

Consultar estos puntos **antes de generar el primer documento nuevo**, y actualizar este archivo con la respuesta:

- [x] **Push a repositorio** (2026-12-14): `https://github.com/scandalo-ecosystem/Documentacion.git`, rama `main`, privado. Se sube toda la carpeta, material de consulta incluido (decisión del usuario, 2026-12-14).
- [x] **Formato oficial** (confirmado por el usuario, 2026-12-04): estilo **Scandalo** (§4), el de los documentos de `Documentacion/`.
- [x] **Variante de página** (confirmado, 2026-12-04): **A4**, encabezado `Scandalo - <Etapa>` a la izquierda y pie `Página N` a la izquierda (como Objetivos, Localización y Riesgos). La variante Carta / `Página N de M` del Estudio de mercado **no se usa**.
- [x] **Decisiones de las etapas ya hechas** (confirmado, 2026-12-04): `Decisiones - <Etapa>.md` se crea **solo para las etapas nuevas**. Objetivos, Estudio de mercado, Localización y Análisis de riesgos no llevan este archivo; para ellas la fuente de verdad son sus PDF en `Documentacion/` (§1).
- [x] **MG Gastronómico** (confirmado, 2026-12-04): es material viejo; se desestima por completo.
- [x] **Estandarización** (2026-12-04): el usuario pidió tomar un documento como referencia y unificar el resto sin cambiar el contenido. Referencia: Objetivos. Colores secundarios, viñetas, tablas y numeración (conclusión numerada) quedaron como en §4. Los PDF anteriores están en `Documentacion/_originales/`.
- [x] **Citas** (2026-12-08, primera revisión del Ing. Gobbe): APA 7, lista de Referencias al final de cada etapa, citas en el texto en lugar de notas al pie. **Excepción** (usuario, 2026-12-08): el material de la cátedra va en Referencias, pero en el texto no lleva cita entre paréntesis; se nombra como "la cátedra". Ver `Documentacion/Revisiones/Revisión 1 - Ing. Gobbe.txt`.
- [x] **FaltaUno fuera de los entregables** (usuario, 2026-12-08): se quitaron todas sus menciones y su entrada de Referencias en todas las etapas; se sigue usando solo como guía interna de estructura (regla 3).
- [x] **Ubicación de las carpetas** (2026-12-04; reorganizada el 2026-12-14 a pedido del usuario): dentro de `Documentacion/Parte 1/` y `Parte 2/`, numeradas en el orden del proyecto (1.1 … 1.11, 2.1 … 2.4). Objetivos queda dentro de `1.1 Conceptualizaciones básicas/`.
- [x] **Fuente Poppins** (2026-12-04): descargada del repositorio oficial de Google Fonts (licencia OFL). Desde el traspaso (2026-12-08) hay una copia en `Documentacion/_generador/fuentes/` (Regular, Bold, Italic, BoldItalic, Medium, SemiBold) para instalar en cada equipo.
- [x] **Datos del equipo** (confirmado, 2026-12-04): 6 integrantes (ver §1). Roles individuales sin definir: consultar si hacen falta para “Dirección del proyecto”.
