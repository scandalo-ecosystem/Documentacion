# Pendientes - Scandalo

Lista consolidada de lo que falta definir, confirmar o hacer en la documentación del Proyecto Final. Se arma a partir de las secciones "Pendientes" y de las decisiones "Propuesta, a confirmar" de cada `Decisiones - <Etapa>.md`. Se actualiza al cerrar cada etapa.

Última actualización: **2026-12-21**.

---

## 1. Decisiones que debe tomar el equipo

Datos que bloquean o cambian cifras de otras etapas.

| # | Pendiente | Etapa de origen | Qué impacta si se resuelve |
|---|---|---|---|
| 1 | **Responder al Ing. Gobbe** con la decisión de citas (APA 7, Referencias al final de cada etapa y todas juntas al final del integrador). Borrador listo en `Revisiones/Respuesta 1 - Ing. Gobbe.txt`; lo envía el equipo cuando decida | Primera revisión | — |
| 2 | **Corregir ejemplos de Figma que contradicen los requisitos:** Nuevo pedido (dice «mínimo más el consumo de una semana»; PP-3 es deseado menos actual), Insumos (perejil por «atado»; IN-1 solo admite kg, g, L, ml o unidad), Escandallo («Sal y condimentos» con costo fijo; PC-2 pide cantidad) y Alertas («5 precios actualizados esta semana» no es un tipo de AN-1), Ingresar (casilla «Recordarme»; SG-3 mantiene siempre la sesión) y Revisar comprobante («dejalo sin vincular»; CP-05.4 no deja confirmar hasta vincularlo o dejarlo afuera) | Dominio | Reexportar pantallas; regenerar Dominio, Manual, integrador y paquete |
| 3 | **Dashboard:** la pantalla muestra recomendaciones y promedios que RD-1 no menciona. Decidir si se suman al requisito o se sacan de la pantalla, antes de la iteración 7 | Dominio | RD-1 o la pantalla |

Supuestos cerrados el 2026-12-14 (usuario): reuniones presenciales una vez por semana, notebooks de 150 W (tope conservador) y responsables de módulo sin nombres (se asignan en las reuniones).

## 2. Propuestas a confirmar

No queda ninguna: el usuario confirmó todas el 2026-12-14 (ver Resueltos).

## 3. Revisiones externas

No queda ninguna. La revisión del abogado figura en Responsabilidad legal como parte del plan; como el proyecto es hipotético, no se hace.

## 4. Etapas que faltan documentar

Siguen el orden de FaltaUno (CLAUDE.md §6).

**Parte 1: próximos 4 capítulos, en este orden** (definido el 2026-12-08)

1. [x] **Inversión (cap. 5).** Hecha el 2026-12-08. Inversión total USD 43.109,23 = aporte no dinerario de los socios USD 33.497,37 + a desembolsar USD 9.611,86 (diferida USD 33,33 + capital de trabajo de 12 meses USD 8.704,72 + imprevistos 10% USD 873,81). Ver `Parte 1/1.5 Inversión/Decisiones - Inversión.md`.
2. [x] **Financiamiento (cap. 7).** Hecha el 2026-12-08. 100% aporte propio de los 6 socios en partes iguales: 5 cuotas mensuales de USD 320,40 por socio durante la construcción; caja al lanzamiento USD 9.578,67. Sin deuda. Ver `Parte 1/1.7 Financiamiento/Decisiones - Financiamiento.md`.
3. [x] **Rentabilidad (cap. 8).** Hecha el 2026-12-08. Precios USD 20 / 40 (promedio USD 26), clientes con crecimiento continuo 10/50/100/150/200 (realista), tasa 10%, sin impuestos. Realista con inversión total: VAN +USD 16.654,91, TIR 17,9%; con el dinero de los socios: VAN +USD 50.152,28, TIR 59,0%. Pesimista con inversión total: VAN −USD 26.865,93. Capital de trabajo verificado (déficit máximo realista USD 7.935,30). Ver `Parte 1/1.8 Rentabilidad/Decisiones - Rentabilidad.md`.
4. [x] **Conceptualizaciones básicas (cap. 1).** Hecha el 2026-12-08. Absorbe Objetivos sin cambios (la carpeta Objetivos queda). Población: 8.091 sociedades gastronómicas (CABA 5.823 + PBA 2.268, padrón CIIU 561019). Cronograma de 5 meses derivado de Costos (740 h). Dirección compartida. Ver `Parte 1/1.1 Conceptualizaciones básicas/Decisiones - Conceptualizaciones básicas.md`.

**Parte 2** (completa)
- [x] **Dominio y requerimientos (cap. 12).** Hecha el 2026-12-09: 7 módulos, 42 requisitos funcionales, 12 no funcionales, 31 casos de uso (11 detallados), 8 diagramas de secuencia y 8 de comunicación, mock-ups (10 pantallas de Figma), navegación y diagrama de objetos (41 páginas). El 2026-12-14 se sumaron las pantallas de Figma: 4 del equipo (dashboard, insumos, menú, facturas) y 6 diseñadas por Claude en el mismo archivo (ingresar, cargar comprobante en celular, revisar factura, escandallo, nuevo pedido, reportes y alertas), exportadas a `Documentacion/Pantallas de Figma/`. Ya no quedan bocetos. Ese mismo día, a pedido del usuario: el margen del Salmón grillado se corrigió a 52,7% (decía 47,3%, que es el food cost), se agregó **Proveedores** al menú lateral de todas las pantallas ("Proveedores y pedidos" no entra en una línea) y se conectó el prototipo: cada ítem del menú y los botones principales navegan, incluido Reportes y alertas, que antes no llevaba a ningún lado. Hay un segundo punto de inicio, "Ingreso". Ver `Parte 2/2.1 Dominio y requerimientos/Decisiones - Dominio y requerimientos.md`.
- [x] **Diseño (cap. 13).** Hecha el 2026-12-14: 12 patrones, diagrama de clases en 3 figuras y diagrama de datos en 3 figuras, con diccionario. El DER pasa de 15 a 19 tablas (INVITACIONES, COMPROBANTE_ITEMS, VENTAS, HISTORIAL_COSTOS_PLATO) y suma `precio_carta`. Ver `Parte 2/2.2 Diseño/Decisiones - Diseño.md`.
- [x] **Arquitectura (cap. 14).** Hecha el 2026-12-14: modelo arquitectónico, 3 diagramas de componentes, despliegue con entornos, y plan de pruebas con 12 pruebas funcionales (CP-01 a CP-12) y una herramienta por capa. Ingreso con correo por el backend (tabla INTENTOS_INGRESO, el modelo pasa a 20 tablas) y RLS sin políticas. Ver `Parte 2/2.3 Arquitectura/Decisiones - Arquitectura.md`.
- El proyecto es **hipotético** (usuario, 2026-12-14): la revisión del abogado, la integración continua con GitHub Actions, el lote de comprobantes, la inscripción en la AAIP y el dominio scandalo.com.ar forman parte del plan que describen los documentos, pero no son tareas reales del equipo.
- [x] **Manual de usuario (cap. 15).** Hecha el 2026-12-14: 13 secciones en el orden del menú, 15 pantallas de Figma y tabla de mensajes y solución de problemas. Ver `Parte 2/2.4 Manual de usuario/Decisiones - Manual de usuario.md`.
- [x] **Pantallas faltantes en Figma** (2026-12-14): registro, alta del negocio, proveedores, perfil y usuarios, diseñadas y sumadas a Dominio y al Manual.
- [x] **Dirección web** (2026-12-14): **scandalo.com.ar**, decisión del usuario.

## 5. Configuración

- [x] **Traspaso a otra computadora** (cerrado 2026-12-08): entorno virtual en `%USERPROFILE%\venv-scandalo` (Python 3.11), LibreOffice 26.8.3 (winget) y Poppins instalada para el usuario. Nombres con tilde reparados (el zip los había descomprimido como `Localizaci├│n`, `An├ílisis`, `Tecnolog├¡a`, etc.). Los 8 `.docx` y el Excel regenerados coinciden exactamente con los entregados; `generar.py objetivos` da el mismo texto y las mismas 3 páginas, con corrimientos de 1–2 pt por la versión de LibreOffice.
- [x] **Repositorio** (2026-12-14): `https://github.com/scandalo-ecosystem/Documentacion.git`, rama `main`. Primer push hecho.

## 6. Resueltos recientemente

- 2026-12-21: **Estudio de mercado sin pendientes** (usuario): el relevamiento figura como realizado, se quitó «Próximos pasos» y las menciones a resultados preliminares (también en Conceptualizaciones). Los incisos con raya pasaron a comas o paréntesis. Las propiedades de los .docx y .pdf llevan ahora los autores y el título, no los valores de python-docx. Respuesta a Gobbe reescrita más corta, con el compromiso de rendir en febrero o en mesa especial de marzo; se adjunta solo el integrador.
- 2026-12-20: **Plato inactivo** confirmado (usuario): conserva receta e historial, no genera alertas ni se ofrece en las ventas del día (PC-1).
- 2026-12-20: **12 columnas nuevas** en 5 tablas (usuario), para datos que mostraban las pantallas y el Manual y no estaban en las tablas. Regenerados Dominio, Diseño, Manual, integrador (182 páginas) y paquete.
- 2026-12-20: **Carpeta de trabajo de la IA de desarrollo** (usuario): `C:\Users\anche\scandalo`, copia del paquete `v1` con la ruta completada.
- 2026-12-20: **OpenSpec incluido en el paquete de desarrollo** (usuario): la IA propone cada cambio por escrito antes de programarlo. Configuración en `Prompt desarrollo/v1/openspec/config.yaml` y guía en `docs/OPENSPEC.md`. No cambia ningún entregable.
- 2026-12-15: **Supuestos técnicos revisados por el equipo:** los 54 aprobados sin cambios. Se descartó cambiar pdfminer.six por MuPDF (licencia AGPL o comercial; Scandalo es software propietario). Se quitó la carpeta `Revisión del equipo` y se creó `Modificaciones/Modificaciones.md` para anotar cambios.
- 2026-12-14: **Paquete para la IA de desarrollo v1** en `Prompt desarrollo/v1/` (CLAUDE.md, metodología, servicios, estado, permisos, reglas y especificación en Markdown). **Supuestos técnicos revisados:** se sumaron 9 que faltaban (54 en total) y una pregunta prioritaria sobre las regiones (8).
- 2026-12-14: **Todo el proyecto es hipotético** (usuario): no se registra el dominio, no se consulta a un abogado, no se hace el trámite de la AAIP ni se redacta un contrato de la sociedad. Esas acciones quedan como parte del plan descripto en los documentos, que no cambian. Solo queda responder al Ing. Gobbe (borrador en `Revisiones/Respuesta 1 - Ing. Gobbe.txt`).
- 2026-12-14: **Integración continua y lote de comprobantes** definidos (usuario): GitHub Actions en scandalo-ecosystem (plan gratuito, USD 12/mes de cómputo, citado en APA) y lote de al menos 50 comprobantes de al menos 5 proveedores. Arquitectura queda en 16 páginas y el integrador en 179.
- 2026-12-14: **Revisión del abogado** (usuario): se hace antes del lanzamiento, como ya dice Responsabilidad legal; deja de ser un pendiente de la entrega y pasa a la etapa de construcción. Los documentos no cambian.
- 2026-12-14: **Costo de la AAIP**: las páginas oficiales de argentina.gob.ar dicen «Gratuito» tanto para inscribir al responsable como para registrar la base; la inscripción no vence. Responsabilidad legal lo cita (AAIP, s.f.-a y s.f.-b, acceso 14/12/2026).
- 2026-12-14: **Supuestos cerrados** (usuario): una reunión presencial por semana en Campana, 150 W por notebook y responsables de módulo sin nombres. Los documentos no cambian.
- 2026-12-14: **Propuestas confirmadas por el usuario**, todas sin cambios: Inversión (depreciación y amortización en Rentabilidad), Financiamiento (modelo de caja, cuota redondeada, marca en el mes 1, IA en 5 meses), Rentabilidad (rampa lineal de clientes), Conceptualizaciones (usuarios mayores de edad), Responsabilidad legal (resguardos de la Ley 24.240), Dominio (módulo SG, 5 usuarios, 10 MB y 10 archivos, umbrales de alertas, fórmulas, bloqueo de 15 minutos, valores de los no funcionales, `precio_carta`, cobro fuera de la app, Excel), Diseño, Arquitectura, Manual y el documento integrador. Único cambio: Rentabilidad ahora explica en 3.2 que el mantenimiento y el soporte no se imputan y cuánto bajaría el VAN si se pagaran (realista con la inversión total: USD -7.227,04). Integrador: 178 páginas.
- 2026-12-14: **Ubicación de las Referencias** (usuario): en el integrador van todas juntas al final, en una sola lista alfabética (62 fuentes, 6 páginas), con las letras APA asignadas para todo el documento; en los documentos por etapa siguen al final de cada etapa. El integrador queda en 177 páginas. Solo falta comunicárselo al Ing. Gobbe.
- 2026-12-14: **Dirección web scandalo.com.ar** (usuario). Figura en Costos (dominio de NIC Argentina, también en el Excel), Responsabilidad legal (objeto de los Términos y Condiciones), Arquitectura (entorno de producción) y Manual (2.1). La decisión de citas ya está aplicada y el usuario la confirmó; solo falta enviarle la respuesta al Ing. Gobbe.
- 2026-12-14: **Pantallas faltantes en Figma**, a pedido del usuario: Registro, Alta del negocio, Proveedores, Perfil y Usuarios del negocio, con el estilo de las demás y conectadas en el prototipo. Las 15 pantallas se renumeraron en el orden del Manual (01 Registro … 15 Usuarios del negocio). Dominio y requerimientos queda en 45 páginas, el Manual en 18 y el integrador en 179.
- 2026-12-14: **Todo el material al repositorio**, a pedido del usuario: Diapositivas, Proyectos Pasados, Estudio de Mercado y Analisis de Riesgos viejos. El repositorio es privado. El `.gitignore` queda solo con temporales.
- 2026-12-14: **Pantallas de Figma** en `Documentacion/Pantallas de Figma/`, numeradas en el orden del menú (01 Ingresar … 10 Reportes y alertas), a pedido del usuario; el generador las lee de ahí (`pantallas.py`). Se descartó una exportación vieja del dashboard (variante delivery, con el margen del Salmón en 47,3%).
- 2026-12-14: **Carpetas reorganizadas por parte**, a pedido del usuario: `Parte 1/1.1 Conceptualizaciones básicas` … `1.11 Impacto ambiental` y `Parte 2/2.1 Dominio y requerimientos` … `2.4 Manual de usuario`, en el orden del proyecto. Objetivos queda dentro de 1.1. Logo del prototipo en la portada del integrador.
- 2026-12-14: **Repositorio configurado** y primer push (112 archivos). Se sube todo menos el material de terceros (FaltaUno, Diapositivas de la cátedra y las copias viejas de Estudio de Mercado y Análisis de riesgos), a pedido del usuario.
- 2026-12-14: **Documento integrador** `Proyecto Final/Proyecto Final - Scandalo` (.docx y .pdf, 174 páginas). Tiene portada, índice con páginas, Parte 1 (caps. 1–11) y Parte 2 (caps. 12–15). Secciones y figuras se numeran por capítulo y cada capítulo conserva sus Referencias. La revisión de coherencia salió sin diferencias en inversión, desembolso, OPEX, VAN/TIR, horas, población, precios, usuarios y tablas.
- 2026-12-14: **Alertas de ejemplo de la pantalla Reportes y alertas (Figma)** alineadas con AN-1, a pedido del usuario. El aumento del 12,5% de la mozzarella pasó a Media, porque recién es crítico desde el 15%. El Salmón grillado queda en Alta con margen objetivo de 65% (12,3 puntos debajo); antes decía 55%, que daba advertencia. Se reordenaron las alertas por severidad y se actualizaron los contadores (Alta 1, Media 3, Baja 2). La pantalla se reexportó a `Documentacion/Pantallas de Figma/10 Reportes y alertas.png` (2x) y se regeneraron Dominio y requerimientos (42 páginas) y Manual de usuario (16).
- 2026-12-14: **Manual de usuario** hecho (16 páginas). Con él se completa la Parte 2. En Arquitectura se ajustaron CP-05.4 (un ítem sin vincular se puede dejar afuera) y CP-10.1 (stock 4 kg, mínimo 10 kg, deseado 16 kg) para que coincidan con las pantallas.
- 2026-12-14: **Arquitectura** hecha (15 páginas). Decisiones del usuario: el ingreso con correo y contraseña pasa por el Backend Core, que cuenta los intentos fallidos y bloquea 15 minutos (Supabase solo ofrece el hook por usuario en Teams y Enterprise); RLS activado sin políticas en todas las tablas; una herramienta de prueba por capa. Resuelve los dos pendientes de Diseño (bloqueo y RLS). Se actualizaron CU-02 en Dominio (42 páginas) y el modelo de Diseño con INTENTOS_INGRESO (16 páginas).
- 2026-12-14: **Diseño** hecha (15 páginas). El usuario eligió completar el DER de la propuesta técnica: 4 tablas nuevas, columnas de TAREAS_OCR y `precio_carta` en PLATOS (pendiente de Dominio, resuelto).
- 2026-12-14: **diagramas de Dominio y requerimientos** corregidos tras la revisión del usuario. En los casos de uso, los «include» y «extend» ya no tapan elipses y las líneas de los actores no atraviesan otros casos. En secuencia y comunicación, las etiquetas tienen fondo y no las cruzan líneas; hay más espacio después de cada recuadro «alt».
- 2026-12-14: **Poppins** estaba copiada pero no registrada en Windows, y los PDF salían sin ella. Se resolvió con `_generador/instalar_fuentes.ps1`. Objetivos y Dominio y requerimientos se regeneraron; los 13 PDF entregables están en Poppins.

- 2026-12-09: **Dominio y requerimientos** hecha. Roles Dueño, Encargado y Cocinero; planes diferenciados por funciones; ingreso con correo o con Google; diagramas completos para los casos clave (decisiones del usuario). **Responsabilidad legal** actualizada con el ingreso con Google: tabla de datos (2.1), tabla de servicios de terceros (3.2) y Política de Privacidad (4.2).

- 2026-12-09: **revisión documento por documento** con el usuario. Se confirmaron sin cambios: Sapag 5.ª ed. (2008); contingencia de R3 con backup diario; DeepSeek con tarifa pico; marca en la clase 42; software como inversión fija intangible y capital de trabajo solo caja; ante caja baja, primero nuevos aportes; mezcla 70/30, sin valor residual y costos fijos constantes por encima de 100 locales; población con el padrón de sociedades; reparto de horas del cronograma; dirección sin responsables nominales; jurisdicción Zárate-Campana; inscripción en la AAIP; a la IA solo texto; reuniones semanales y notebooks de 150 W; método y decisiones de Impacto ambiental. Único cambio: **región de la base de datos São Paulo** (Tecnología y Responsabilidad legal regenerados).
- 2026-12-09: **Estudio de mercado** tiene ahora "1. Introducción" (marco de la cátedra y relación con las demás etapas); la sección "Qué es Scandalo" quedó dentro de ella.
- 2026-12-09: **Localización**: el dato de locales pasa a la cifra del Gobierno porteño de 2026 (más de 7.000 locales y 75.000 empleos, vía Turismo de Bolsillo); La Nación (2017) queda solo para la concentración en siete barrios. **Ley 6.392** verificada en el Boletín Oficial: sancionada el 10/12/2020, publicada el 08/01/2021, exención de Ingresos Brutos (art. 18); referencia corregida.

- 2026-12-09: **planes gratuitos en desarrollo confirmados** por el usuario (pagos en producción). Se quitó "pendiente de revisión" de Costos (sección 5.3 y conclusión), Inversión, Financiamiento, Tecnología y el Excel; las cifras con planes pagos quedan solo como referencia.
- 2026-12-09: **Costos 5.9**, nota con * en la tabla de OPEX (última fila, para que no se separe de la tabla) que explica la resta de mantenimiento y soporte (USD 525) y el total anual (USD 725,39 × 12 = USD 8.704,72).

- 2026-12-09: **Costos 5.8**, nota con * debajo del resumen de CAPEX que explica la resta de los aportes del equipo (notebooks + mano de obra = USD 33.497,37) y cómo se llega a la referencia con planes pagos (USD 33,33 − 0 + 102 × 5 = USD 543,33).

- 2026-12-09: **Costos**, los valores hora de la mano de obra (5.2) tienen respaldo: la tabla de honorarios de referencia del Consejo Profesional de Ciencias Informáticas de la Provincia de Buenos Aires (diciembre 2026) se agregó solo a Referencias; los valores del equipo caen dentro de sus rangos.

- 2026-12-08: **Conceptualizaciones básicas** hecha; Objetivos no se modificó (su contenido se reutiliza desde `objetivos.py`, ahora en constantes, con salida idéntica).

- 2026-12-08: se quitaron todas las menciones a **FaltaUno** de los entregables (texto, Referencias y Excel de Costos). Regla en CLAUDE.md (regla 3).

- 2026-12-08: Rentabilidad pasa de **meseta en 100 locales** (VAN realista −USD 3.149,23) a **crecimiento continuo** 10/50/100/150/200, como FaltaUno (VAN realista +USD 16.654,91, TIR 17,9%).

- 2026-12-08: **material de la cátedra sin cita en el texto** (pedido del usuario). Se quitaron las citas `(Gobbe y Tua, año)` del medio del texto en Análisis de riesgos, Estudio de mercado, Impacto ambiental, Inversión y Responsabilidad legal; ahora dice "la cátedra" o "el material de la cátedra". Las diapositivas siguen en Referencias. Regla en CLAUDE.md §4.2.

- 2026-12-08 (revisión general en el equipo nuevo): en **Análisis de riesgos** se corrigió "se programará copias" por "se programarán copias". En R2, la notificación a los usuarios ya no dice "obligatoria", porque la Ley 25.326 no la exige. La contingencia de R3 se alineó con Costos: ya no menciona un servidor secundario de respaldo (failover), y el cartel pasa a decir "Servicio temporalmente no disponible" en lugar de "Mantenimiento programado". Queda para Conceptualizaciones básicas: Estudio de mercado no tiene "1. Introducción" y Objetivos no tiene introducción ni conclusión.

- 2026-12-08 (cierre de Costos): **tokens de IA** atados a las facturas por escenario (13,2 millones/mes en consolidación, USD 6,93); **mensajería** wa.me + email gratuito (Brevo como referencia, USD 0), incorporada en Tecnología y en la Política de Privacidad; **planes gratuitos** en desarrollo y pagos en producción (queda en la sección 1 para revisar). CAPEX USD 33,33 y OPEX USD 725,39/mes; Excel anexo regenerado.
- 2026-12-08 (primera revisión, Ing. Gobbe): Riesgos sección 5 con plan de contingencia solo para R1–R3 y seguimiento/replanificación para R4–R5; numeración de la conclusión (6); citas en APA 7 con Referencias al final de cada etapa en todos los documentos. Detalle en `Revisiones/Revisión 1 - Ing. Gobbe.txt`.

- 2026-12-08: OCR Tesseract → **docTR + pdfminer.six**. Se corrigieron Costos, el Excel anexo y Responsabilidad legal.
- 2026-12-08: DeepSeek recibe también el **texto de facturas y remitos**. Se corrigió Responsabilidad legal (art. 5, inc. 2, c y art. 12).
- 2026-12-08: R3 pasa a **backups diarios con 7 días de retención**. Se corrigió Análisis de riesgos.
- 2026-12-08: R2 pasa a **aislamiento lógico por negocio** en una base compartida. Se corrigió Análisis de riesgos.
