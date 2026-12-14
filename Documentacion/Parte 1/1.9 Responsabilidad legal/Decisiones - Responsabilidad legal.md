# Decisiones - Responsabilidad legal

## 1. Resumen de la etapa

Se identificó el marco jurídico aplicable a **Scandalo**:
- Ley 25.326 y Decreto 1558/2001, sobre protección de datos personales.
- Ley 26.388, sobre delitos informáticos.
- Ley 11.723, sobre propiedad intelectual.
- Ley 22.362, sobre marcas.
- Ley 24.240 y Código Civil y Comercial, sobre consumidor y contratación electrónica.

También se definieron la licencia del producto y los contratos con terceros, y se propuso un modelo resumido de Términos y Condiciones y de Política de Privacidad.

La estructura se basa en el capítulo 9 de FaltaUno y en las diapositivas de cátedra (Ley 25.326 y Ley 26.388).

## 2. Decisiones tomadas

| Decisión | Alternativas consideradas | Justificación | Quién la confirmó |
|---|---|---|---|
| Se incluye un **modelo resumido** de Términos y Condiciones y de Política de Privacidad | "No aplica", como FaltaUno (9.4) | Scandalo cobra una suscripción y custodia información comercial de los locales | Usuario (2026-12-04) |
| Código **propietario (cerrado)**; los clientes reciben una licencia de uso no exclusiva e intransferible por suscripción (SaaS) | Código abierto (MIT, AGPL) | Coherente con el modelo de ingresos del Estudio de mercado: suscripción mensual por local, con plan básico y avanzado | Usuario (2026-12-04) |
| **Región de la base de datos: São Paulo** (usuario, 2026-12-09). Igual es transferencia internacional: la Política de Privacidad pide el consentimiento expreso para la transferencia internacional (art. 12 de la ley y del decreto) | São Paulo; Estados Unidos | Todavía no se definió en la etapa de Tecnología | Usuario (2026-12-04) |
| A DeepSeek se le envía el **texto extraído de facturas y remitos** (incluye razón social, CUIT y domicilio del proveedor) **y los menús**; nunca las imágenes originales ni los datos de las cuentas. El tratamiento de los datos del proveedor no requiere consentimiento (art. 5, inc. 2, c); la transferencia a China se informa y el cliente la consiente en la Política de Privacidad | Solo imágenes de menús (decisión original del 2026-12-04) | El flujo de ingesta de la propuesta técnica usa agentes de IA para validar e interpretar las facturas | Usuario (2026-12-08); revisión de un abogado pendiente |
| La Política de Privacidad suma al **proveedor de email transaccional** (dirección del proveedor y detalle del pedido); los pedidos por **WhatsApp** (enlace wa.me) los envía el usuario desde su cuenta, sin compartir datos con ese servicio. Brevo y WhatsApp se agregan a la tabla de servicios de terceros | — | Decisión de mensajería tomada en Costos y Tecnología | Usuario (2026-12-08) |
| Inscribir la base en el **Registro Nacional de Bases de Datos de la AAIP** como buena práctica | No inscribirla (interpretación de FaltaUno sobre el art. 21) | El art. 21 obliga solo a las bases destinadas a dar informes, pero inscribirla da transparencia | Usuario (2026-12-09) |
| Aplicar los resguardos de consumo aunque el local quizás no sea "destinatario final": revocación en 10 días (art. 1110 del CCyC) y baja por el mismo medio (art. 10 ter de la Ley 24.240) | Tratar a los clientes solo como empresas | Muchos clientes son pequeños emprendimientos; reduce el riesgo legal | Usuario (2026-12-14) |
| Jurisdicción: tribunales ordinarios del **Departamento Judicial Zárate-Campana**, sin perjuicio de los derechos de consumo del cliente | Ciudad de Buenos Aires; domicilio del cliente | Coherente con la microlocalización (Campana) y con el domicilio del equipo | Usuario (2026-12-09) |

## 3. Datos y supuestos clave

- **Titular del servicio:** la sociedad de hecho (Sección IV de la Ley 19.550) que forman los 6 integrantes (ver Costos).
- **Datos personales tratados:**
  - Cuentas de usuario: nombre, correo y contraseña, gestionados con Supabase Auth.
  - Datos de proveedores que figuran en las facturas: razón social, CUIT y domicilio.
  - No se tratan datos sensibles.
- **Información comercial confidencial (no personal):** insumos, precios, recetas, costos, márgenes y menús.
- **Scandalo como prestador de servicios informatizados (art. 25)** respecto de los datos de proveedores: no puede usarlos para otro fin y debe destruirlos cuando el cliente da de baja el servicio.
- **Plazos de los derechos del titular:**
  - Acceso: 10 días corridos (art. 14).
  - Rectificación o supresión: 5 días hábiles (art. 16).
- **Licencias de terceros:**
  - docTR (OCR): Apache 2.0; pdfminer.six: MIT.
  - Angular: MIT; Spring Boot: Apache 2.0.
  - PostgreSQL: PostgreSQL License.
  - Vercel, Render, Supabase y DeepSeek: términos de servicio de cada uno.
- **La Ley 25.326 sigue vigente** al 2026-12-04. Hay proyectos de reforma en el Congreso, pero no fueron aprobados.

### Fuentes

- Ley 25.326: https://www.argentina.gob.ar/normativa/nacional/64790/texto
- Decreto 1558/2001: https://www.argentina.gob.ar/normativa/nacional/70368/texto
- Ley 26.388: https://servicios.infoleg.gob.ar/infolegInternet/anexos/140000-144999/141790/norma.htm
- Ley 11.723: https://servicios.infoleg.gob.ar/infolegInternet/anexos/40000-44999/42755/texact.htm
- Ley 22.362: https://www.argentina.gob.ar/normativa/nacional/18803/texto
- Ley 24.240: https://servicios.infoleg.gob.ar/infolegInternet/anexos/0-4999/638/texact.htm
- Código Civil y Comercial: https://www.argentina.gob.ar/normativa/nacional/235975/texto
- AAIP, trámites de bases de datos: https://www.argentina.gob.ar/aaip/datospersonales/tramites
- DeepSeek, política de privacidad: https://cdn.deepseek.com/policies/en-US/deepseek-privacy-policy.html
- DeepSeek, términos de la plataforma: https://cdn.deepseek.com/policies/en-US/deepseek-open-platform-terms-of-service.html
- Supabase, regiones: https://supabase.com/docs/guides/platform/regions
- Reforma de la ley de datos (IAPP, junio de 2026): https://iapp.org/news/a/se-impulsa-un-nuevo-proyecto-de-reforma-del-r-gimen-de-protecci-n-de-datos-en-argentina

## 4. Relación con otras etapas

**Toma de etapas anteriores:**
- **Estudio de mercado:** el modelo de suscripción y la prueba gratuita.
- **Localización:** Campana define la jurisdicción.
- **Costos:** la sociedad de hecho, el registro de marca en el INPI (clase 42) y los servicios en la nube.
- **Análisis de riesgos:**
  - R1: validación humana de lo que extraen el OCR y la IA.
  - R2: seguridad de los datos.
  - R3: ataques que interrumpen el servicio.
  - R4: código modular para poder cambiar de proveedor de IA.

**Impacta en etapas siguientes:**
- **Tecnología:** elegir la región de la base de datos y diseñar las funciones de descargar, corregir y eliminar la cuenta.
- **Dominio y requerimientos:** consentimiento al registrarse, baja por el mismo medio y revocación en 10 días.

## 5. Pendientes y preguntas abiertas

- ~~Región de la base de datos~~: resuelto el 2026-12-09, São Paulo (Brasil).
- ~~Ingreso con Google~~: incorporado el 2026-12-09 a partir de Dominio y requerimientos. Con Google, Scandalo recibe nombre, correo y foto de perfil (nunca la contraseña); figura en la tabla de datos (2.1), en servicios de terceros (3.2) y en la Política de Privacidad (4.2).
- **Revisión por un abogado antes del lanzamiento** (usuario, 2026-12-14: no bloquea la entrega; el documento ya la planifica): Términos y Condiciones, Política de Privacidad, base legal del envío a DeepSeek de los datos de proveedores y cláusula del cliente al cargar datos de terceros.
- ~~**Costo de inscribir la base en la AAIP.**~~ Resuelto el 2026-12-14: es gratuito (inscripción del responsable y de la base, sin vencimiento), según las páginas oficiales de argentina.gob.ar, citadas en el documento. Para inscribir al responsable hay que adjuntar el contrato o estatuto de la sociedad.
- **Jurisdicción Zárate-Campana:** confirmar con el equipo.
- **Push al repositorio:** pendiente hasta que el usuario indique la URL.
