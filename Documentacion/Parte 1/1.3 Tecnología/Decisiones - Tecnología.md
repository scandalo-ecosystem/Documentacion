# Decisiones - Tecnología

## 1. Resumen de la etapa

Se analizaron las alternativas tecnológicas por rubro siguiendo el capítulo 3 de FaltaUno: frontend, backend, base de datos, OCR, IA e infraestructura. Para cada una se compararon ventajas y desventajas y se justificó la elección.

Fuente del stack: la propuesta técnica del equipo, `Scandalo Propuesta Técnica- proyecto final (1).pdf` (raíz del proyecto). De ahí se tomaron los diagramas de arquitectura, despliegue, componentes, entidad-relación y secuencia.

Resultado: arquitectura en capas con:
- Angular en Vercel.
- Java con Spring Boot en Render.
- Servicio OCR en Python (docTR y pdfminer.six) en Render.
- PostgreSQL, bucket y autenticación en Supabase.
- DeepSeek para interpretar documentos.

El documento tiene 10 páginas.

## 2. Decisiones tomadas

| Decisión | Alternativas consideradas | Justificación | Quién la confirmó |
|---|---|---|---|
| **Stack de la propuesta técnica** como fuente de verdad | Stack del prototipo (FastAPI + SQLite + Pico.css) | El prototipo es solo una demo; la propuesta define la solución definitiva | Usuario (2026-12-08) |
| Frontend **Angular** (TypeScript), aplicación web adaptable, desplegada en **Vercel** | React, Vue.js; apps nativas | Framework completo para formularios y validaciones, estilo homogéneo entre los 6 integrantes; sin app nativa, la cámara del celular se usa desde la web | Usuario (propuesta técnica) |
| Backend Core **Java con Spring Boot** en **Render**, API REST con HTTPS y JWT, acceso a la BD por JDBC | Node.js con NestJS, Python con FastAPI | BigDecimal para cálculos monetarios, transacciones, Spring Security | Usuario (propuesta técnica) |
| **Servicio OCR separado en Python**, en su propia instancia de Render, que consume una **cola en tabla** (`TAREAS_OCR`) | OCR dentro del backend | Bibliotecas de OCR propias de Python; aísla el consumo de memoria; motor reemplazable (control de R1) | Usuario (propuesta técnica) |
| OCR **docTR** (Apache 2.0) + **pdfminer.six** (MIT) para PDF nativos | Tesseract; Google Cloud Vision o AWS Textract; MuPDF en lugar de pdfminer.six (descartado por el usuario el 2026-12-15: licencia AGPL o comercial) | Mejor precisión en fotos y tablas; sin costo por lectura; los comprobantes no salen a un tercero para el OCR | Usuario (2026-12-08). Se corrigieron Costos y Legal, que decían Tesseract |
| Base de datos **PostgreSQL** en **Supabase**, con bucket compatible con S3 y **Supabase Auth** (JWT) | MySQL, MongoDB, Firebase | Datos financieros y relacionales (ACID), como recomienda el criterio de FaltaUno | Usuario (propuesta técnica) |
| Multicliente: todas las tablas de negocio llevan `negocio_id`; un usuario puede operar varios negocios con un rol (`USUARIO_NEGOCIOS`) | Una base por cliente | Así lo define el DER de la propuesta | Usuario (propuesta técnica) |
| IA **DeepSeek**: valida e interpreta el texto de facturas y remitos (agente validador, agente de identificación y agente monitor) y los menús | OpenAI, Gemini | Bajo costo por token; API compatible con OpenAI, lo que permite migrar (R4) | Usuario (2026-12-08). Se corrigió Legal, que decía "solo imágenes de menús" |
| A la IA solo llega el **texto extraído**; las imágenes originales de los comprobantes nunca se envían | Enviar la imagen | Minimiza los datos transferidos a China | Usuario (2026-12-09) |
| **Backups diarios con 7 días de retención** (plan Pro de Supabase) | Backups cada 12 horas (PITR, add-on pago) | Es lo que incluye el plan presupuestado | Usuario (2026-12-08). Se corrigió R3 en Análisis de riesgos |
| **Mensajería:** enlace **wa.me** de WhatsApp (el usuario envía el pedido desde su cuenta) + **plan gratuito de email transaccional** (referencia: Brevo, 300 correos/día). Costo USD 0 | WhatsApp Business API (cobro por conversación y verificación del negocio); email pago | Sin costo y suficiente para el volumen previsto; el proveedor de email se suma a la Política de Privacidad | Usuario (2026-12-08) |

## 3. Datos y supuestos clave

**Capas y despliegue**

| Capa | Tecnología | Despliegue |
|---|---|---|
| Frontend | Angular | Vercel |
| Backend Core | Java + Spring Boot | Render, 0,5 CPU / 512 MB |
| Procesamiento OCR | Python + docTR + pdfminer.six | Render, 1 CPU / 2 GB |
| Base de datos, bucket y autenticación | PostgreSQL, bucket S3, Supabase Auth | Supabase Pro |
| IA | DeepSeek | Servicio externo |
| Mensajería | wa.me + email transaccional (Brevo, plan gratuito) | Servicio externo |

Los mismos valores están en Costos.

**Flujo de ingesta (diagrama de secuencia)**
1. Se detecta el formato.
2. Si es imagen, va a docTR. Si es PDF:
   - nativo: el texto se extrae con pdfminer.six;
   - escaneado o foto: va a docTR.
3. El agente de IA valida que sea una factura o un remito.
4. Otro agente identifica proveedor, ingrediente, cantidad, unidad y precios (si es factura) y prepara la consulta.
5. El agente monitor supervisa los pasos 3 y 4.
6. El usuario revisa los datos.
7. Se actualiza la BD: factura, historial de precios y movimientos de stock.

**Componentes (diagrama de componentes)**
- Internos:
  - Ingesta de documentos.
  - Proveedores y Pedidos.
  - Ingredientes (stock, precios).
  - Platos y costeo.
  - Alertas y Notificaciones.
  - Reportes y Dashboard.
  - Aplicación Web (Front-End).
- Externos:
  - Base de Datos.
  - Servicio OCR/IA.
  - Mensajería.

**Áreas y tablas del DER**

| Área | Tablas |
|---|---|
| Identidad y acceso | USUARIOS, USUARIO_NEGOCIOS, NEGOCIOS |
| Costeo | INGREDIENTES, PLATO_ITEMS, PLATOS |
| Compras y proveedores | PROVEEDORES, HISTORIAL_PRECIOS, FACTURAS, PROVEEDORES_INGREDIENTES |
| Inventario y reabastecimiento | PEDIDOS_PROVEEDOR, PEDIDO_ITEMS, MOVIMIENTOS_STOCK |
| Notificaciones | ALERTAS |
| Procesamiento OCR | TAREAS_OCR |

**Valores de los dominios del DER**
- Tipos de alerta: AUMENTO_PRECIO, MARGEN_EN_RIESGO, STOCK_BAJO, OCR_PENDIENTE.
- Severidad de las alertas: INFO, WARNING, CRITICAL.
- Estado del pedido: BORRADOR, ENVIADO, COMPLETADO.
- Canal de envío del pedido: WHATSAPP, EMAIL.
- Tipo de movimiento de stock: ENTRADA_COMPRA, SALIDA_VENTA, AJUSTE_MERMA.

**Licencias**
- Angular: MIT.
- Spring Boot: Apache 2.0.
- docTR: Apache 2.0.
- pdfminer.six: MIT.
- PostgreSQL: PostgreSQL License.

**Fuentes (verificadas el 2026-12-08)**
- Licencia de Angular: https://github.com/angular/angular/blob/main/LICENSE
- Licencia de Spring Boot: https://github.com/spring-projects/spring-boot/blob/main/LICENSE.txt
- docTR: https://github.com/mindee/doctr
- pdfminer.six: https://github.com/pdfminer/pdfminer.six
- Licencia de PostgreSQL: https://www.postgresql.org/about/licence/
- Backups de Supabase: https://supabase.com/docs/guides/platform/backups (Pro: diarios, 7 días de retención)
- Compatibilidad S3 del bucket: https://supabase.com/docs/guides/storage/s3/compatibility
- Tokens JWT de Supabase Auth: https://supabase.com/docs/guides/auth/jwts
- Precios de DeepSeek: https://api-docs.deepseek.com/quick_start/pricing

## 4. Relación con otras etapas

**Toma de:**
- **Objetivos:** el problema central (costos y márgenes por plato).
- **Costos:** las instancias y planes de Vercel, Render y Supabase, y la tarifa de DeepSeek.
- **Análisis de riesgos:**
  - R1: revisión humana y OCR reemplazable.
  - R2: HTTPS, autenticación delegada y separación por negocio.
  - R3: backups.
  - R4: IA intercambiable.
- **Responsabilidad legal:** la transferencia internacional y la región São Paulo (2026-12-09).
- **Localización:** trabajo remoto sobre plataformas en la nube.

**Corrigió (2026-12-08, con confirmación del usuario):**
- **Costos:** Tesseract pasa a docTR y pdfminer.six (las cifras no cambian). La IA ahora interpreta facturas, remitos y menús. Se regeneraron el documento y el Excel.
- **Responsabilidad legal:**
  - DeepSeek recibe el texto de facturas, remitos y menús (art. 5, inc. 2, c y art. 12).
  - En la tabla de licencias, docTR/pdfminer.six reemplazan a Tesseract y Angular/Spring Boot reemplazan a FastAPI/Pico.css.
  - Se actualizaron la Política de Privacidad y la conclusión.
- **Análisis de riesgos:** R3 pasa a backups diarios con 7 días de retención.
- **Análisis de riesgos:** R2 pasa a aislamiento lógico por negocio en una base compartida (multitenant).

**Impacta en:**
- **Inversión:** sin cambios en el CAPEX (la mensajería no tiene costo).
- **Rentabilidad:** OPEX con los tokens de IA atados a las facturas (USD 6,93/mes en consolidación).
- **Parte 2:**
  - Dominio y requerimientos.
  - Diseño: diagrama de clases y de datos sobre el DER.
  - Arquitectura: componentes, despliegue y plan de pruebas.

## 5. Pendientes y preguntas abiertas

- ~~Región de la base de datos~~: resuelto el 2026-12-09, São Paulo (Brasil); actualizados Tecnología y Responsabilidad legal.
- **Planes gratuitos** de Vercel, Render y Supabase: se usan en desarrollo y los pagos en producción (2026-12-08), confirmado el 2026-12-09, como en Costos.
- ~~Servicio de mensajería~~: resuelto el 2026-12-08 (wa.me + email gratuito, USD 0; agregado a la Política de Privacidad).
- ~~Tokens de IA en producción~~: resuelto el 2026-12-08, atados a las facturas por escenario (13,2 millones/mes en consolidación).
- ~~Riesgo R2 ("bases de datos aisladas por cliente")~~: resuelto el 2026-12-08 con la confirmación del usuario. R2 ahora dice aislamiento lógico por negocio dentro de una base compartida (`negocio_id` y filtro del backend según usuario y rol).
- **Push al repositorio:** pendiente hasta que el usuario indique la URL (regla 7 de CLAUDE.md).
