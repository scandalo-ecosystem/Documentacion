# Decisiones - Costos

## 1. Resumen de la etapa

Se identificaron, clasificaron (directos/indirectos, CAPEX/OPEX, fijos/variables) y cuantificaron los costos de **Scandalo** con el método de descomposición (Bottom-Up) sobre las tareas del Marco lógico. Resultado: **CAPEX USD 33,33** (5 meses de construcción, con planes gratuitos de la nube; USD 543,33 si se usaran los pagos) y **OPEX USD 725,39/mes (USD 8.704,72/año)**. Notebooks, mano de obra, mantenimiento y soporte se valorizan pero no se imputan (aporte del equipo). Partió del borrador del equipo (`Costos.docx` + `Costos Scandalo.xlsx`), con errores corregidos y precios actualizados a fuentes oficiales.

## 2. Decisiones tomadas

| Decisión | Alternativas consideradas | Justificación | Quién la confirmó |
|---|---|---|---|
| Moneda: todo en USD, tipo de cambio $1.530 (2026-12-04) | Pesos; cotización oficial del día | Las cifras no pierden vigencia con la inflación | Usuario (2026-12-04) |
| Alquiler (USD 400), energía (USD 80) e internet (USD 35) se muestran como identificados pero **excluidos** | Eliminarlos sin mencionarlos | Coherencia con Localización (home office + reuniones en Campana); se deja constancia del ahorro (USD 515/mes) | Usuario dio ambas opciones (2026-12-04); se eligió mostrarlos y excluirlos |
| Notebooks (6) y mano de obra del desarrollo (740 h) se **calculan pero no se imputan** al CAPEX: aporte del equipo valorizado en USD 33.497,37 | Imputarlos (como FaltaUno) | Los integrantes harán el desarrollo con sus propios equipos; no hay desembolso | Usuario (2026-12-04) |
| Mantenimiento (5 h) y soporte técnico (16 h) mensuales se **calculan pero no se imputan** al OPEX (USD 525/mes) | Dejarlos en el OPEX | Las tareas las realiza el propio equipo, coherente con la mano de obra del desarrollo | Usuario (2026-12-04) |
| Infraestructura según diagrama de despliegue: Vercel Pro (frontend), Render Pro + 2 instancias (Backend Core 0,5 CPU/512 MB y Procesamiento OCR 1 CPU/2 GB), Supabase Pro (BD, bucket, Auth) | Solo Supabase (borrador original) | El diagrama de arquitectura enviado por el usuario incluye estos servicios | Usuario (diagrama, 2026-12-04) |
| Infraestructura: **planes gratuitos** de Vercel, Render y Supabase durante el desarrollo (CAPEX USD 0) y **planes pagos en producción** (OPEX USD 102/mes). **Confirmada** | Planes pagos desde el inicio (CAPEX USD 543,33); gratuitos también en producción | Sin clientes, los planes gratuitos (uso personal o no comercial) alcanzan; en producción los pagos dan backups diarios y disponibilidad (R3) | Usuario (2026-12-08); confirmada el 2026-12-09 |
| **Tokens de IA en producción atados a las facturas por escenario:** facturas × 2.000 tokens × 1,10 (10% por menús). 1,32 / 6,6 / 13,2 millones de tokens (USD 0,69 / 3,47 / 6,93 por mes). El OPEX usa el escenario de consolidación | 5 millones/mes fijos (versión anterior) | La IA procesa ahora cada factura y remito; el escenario de consolidación es el más prudente | Usuario (2026-12-08) |
| **Mensajería:** enlace wa.me de WhatsApp + plan gratuito de email transaccional (referencia: Brevo, 300 correos/día). OPEX USD 0, fila variable | WhatsApp Business API (cobro por conversación); proveedor de email pago | Sin costo y suficiente para el volumen de pedidos | Usuario (2026-12-08) |
| IA: DeepSeek modelo `deepseek-flash`, tarifa pico (USD 0,30 input / USD 1,20 output por 1M tokens) | DeepSeek V4 del borrador (precios desactualizados) | Precios oficiales vigentes; se toma la tarifa pico por prudencia | Usuario (2026-12-09) |
| OCR: **docTR** (Apache 2.0) + **pdfminer.six** (MIT) para PDF nativos, costo 0 (corre en la instancia OCR de Render) | Tesseract (versión anterior de este documento); OCR pago por lectura | Es el motor de la propuesta técnica del equipo; ver Tecnología | Usuario (2026-12-08) |
| Valores hora del equipo: Ingeniero en Sistemas y Arquitecto USD 35, Desarrollador USD 25, UX/UI USD 20, PM USD 30 | Aranceles profesionales (CPCILaR, La Rioja, abr-2026: ≈ USD 55–67/h); salarios de mercado (Sysarmy 2026.1, semi-senior: ≈ USD 10/h) | No hay tabla oficial para PBA; los valores del equipo quedan entre ambas referencias | Usuario (2026-12-04) |
| **Respaldo de los valores hora** (2026-12-09): la *Tabla de referencia de honorarios* del Consejo Profesional de Ciencias Informáticas de la Provincia de Buenos Aires (actualización diciembre 2026) va **solo en Referencias**, sin cita en el texto. A TC $1.530, los valores del equipo caen dentro de sus rangos por hora (mínimo–máximo): Ingenieros 29,6–64,8 (equipo 35); Arquitecto de Software 29,4–64,3 (35); Líder/Jefe de Proyectos 28,8–62,9 (30); Programador .net/java junior a senior 16,3–55,8 (25); Diseñador de Usabilidad UX 19,9–43,6 (20) | Encuesta de sueldos de Sysarmy (sueldos en relación de dependencia, no valores hora); tabla del consejo de La Rioja | Es el consejo profesional de la jurisdicción del proyecto y publica valores por hora por rol | Usuario (2026-12-09) |
| Mano de obra: se agrega el Ingeniero en Sistemas (108 h) → 740 h y USD 20.400 | 632 h del borrador | El borrador omitía ese perfil en la lista de costos directos aunque figuraba en el Excel | Corrección de error |
| Mantenimiento redefinido para web (navegadores, librerías, servicios externos) | "Android/iOS" del borrador | Scandalo es una aplicación web | Corrección de error |
| Forma jurídica: **sociedad de hecho** (hoy sociedad de la Sección IV de la Ley 19.550, arts. 21 a 26), costo $0 | SAS (Ley 27.349, ≈ USD 185,65; propuesta inicial descartada), SRL, SA | Es la forma que usó FaltaUno; no requiere inscripción registral ni tasas (solo CUIT ante ARCA, gratuito). Contrapartida: los socios responden mancomunadamente y por partes iguales (art. 24) | Usuario (2026-12-04) |
| Nota al pie de la notebook sin enlace a la publicación específica | Agregar el link de Mercado Libre | Pedido del usuario | Usuario (2026-12-04) |
| Registro de marca INPI en 1 clase (clase 42) | Varias clases | Servicios de software; mínimo necesario | Usuario (2026-12-09) |
| No se incluye "Métodos de costeo" de FaltaUno; se mantiene el "Método de análisis de costos" del equipo | Agregar la sección de FaltaUno | Pedido del usuario (documento no muy extenso) | Usuario (2026-12-04) |

## 3. Datos y supuestos clave (reutilizar tal cual)

- **Equipo (6):** Ancherama Ignacio, Trotta Milagros, Della Vecchia Priscila, Sanchez Agustín, Gonzalez Tomás, Vazquez Julián.
- **Plazo de construcción:** 5 meses.
- **Valores hora (USD, estimación del equipo, confirmada 2026-12-04):** Ingeniero en Sistemas 35, Arquitecto 35, Desarrollador 25, UX/UI 20, PM 30.
- **Horas por rol:** Arquitecto 76, Desarrollador 408, UX/UI 68, PM 80, Ingeniero en Sistemas 108 → **740 h / USD 20.400**.
- **Notebook:** Banghó GM-15Z13 (i7, 16 GB, 1 TB, RTX 3050) $3.339.830 = USD 2.182,90 c/u; 6 unidades = USD 13.097,37.
- **Infraestructura:** Vercel Pro 20 + Render Pro 25 + Backend 7 + OCR 25 + Supabase Pro 25 = **USD 102/mes** en producción. En desarrollo, planes gratuitos: USD 0 (con planes pagos serían USD 510; confirmado el 2026-12-09). Dominio .com.ar $8.500/año (USD 0,46/mes); SSL incluido en Vercel.
- **Supabase Pro:** 100.000 MAU, 8 GB BD, 100 GB almacenamiento, 250 GB transferencia, **backups diarios (retención 7 días)**.
- **IA:** 1.500 + 500 tokens por llamada; 50 pruebas/día × 20 días × 5 meses = 5.000 pruebas = 10M tokens → USD 5,25. Producción: facturas del escenario × 2.000 tokens × 1,10 → lanzamiento 1,32M (USD 0,69), crecimiento 6,6M (USD 3,47), consolidación 13,2M (**USD 6,93/mes**, la que usa el OPEX).
- **OCR:** 500 lecturas en desarrollo; producción 60 facturas/cliente/mes; escenarios 10 / 50 / 100 locales → 600 / 3.000 / 6.000 lecturas.
- **INPI:** 100 UMAPI × $429,68 = $42.968 = USD 28,08.
- **Sociedad de hecho:** constitución $0 (sin inscripción registral; CUIT ante ARCA gratuito). Socios: los 6 integrantes.
- **Marketing:** Meta Ads USD 600/mes. **Figma Professional** USD 16/mes; Trello gratuito.
- **Mensajería:** wa.me + email gratuito (Brevo como referencia) → USD 0/mes.
- **Mantenimiento** 5 h y **soporte** 16 h/mes a USD 25/h (USD 525/mes, valorizados pero no imputados).
- **CAPEX:** valorizado USD 33.530,71 − aportes del equipo USD 33.497,37 = **USD 33,33** (marca INPI USD 28,08 + IA USD 5,25). Con planes pagos en desarrollo: USD 543,33.
- **OPEX:** valorizado USD 1.250,39 − aportes del equipo USD 525 = **USD 725,39/mes** (**USD 8.704,72/año**; fijo USD 718,46 = 99,0%; variable USD 6,93; marketing 82,7%).
- Fuente única de cifras: `Documentacion/_generador/costos_datos.py`. Anexo editable con fórmulas: `Anexo - Costos Scandalo.xlsx`.

### Fuentes

- Vercel: https://vercel.com/pricing · Render: https://render.com/pricing · Supabase: https://supabase.com/pricing
- DeepSeek: https://api-docs.deepseek.com/quick_start/pricing · docTR: https://github.com/mindee/doctr · pdfminer.six: https://github.com/pdfminer/pdfminer.six · Figma: https://www.figma.com/pricing
- INPI aranceles: https://portaltramites.inpi.gob.ar/InfoPortal/Aranceles
- Ley 19.550 (texto actualizado, Sección IV): https://servicios.infoleg.gob.ar/infolegInternet/anexos/25000-29999/25553/texact.htm
- NIC Argentina: https://nic.ar (arancel tomado de fuentes secundarias; la página oficial no respondió)
- Tipo de cambio: fijado por el equipo; referencia BNA https://www.bna.com.ar/Personas

## 4. Relación con otras etapas

- **Toma de Objetivos:** las tareas del Marco lógico son la base de la estimación Bottom-Up.
- **Toma de Localización:** el home office justifica excluir alquiler, energía e internet; la expansión a Parque Patricios los reincorporaría.
- **Toma de Análisis de riesgos:** la elección entre planes pagos y gratuitos de hosting afecta a R3; costos de API bajos y OCR open source reducen R4.
- **Impacta en Inversión:** el CAPEX imputado (USD 33,33; con planes pagos sería USD 543,33, solo como referencia) es la inversión inicial a desembolsar; las notebooks y la mano de obra (USD 33.497,37) son aportes de los socios, que Inversión puede mostrar como aporte no dinerario.
- **Impacta en Financiamiento:** monto a cubrir. La sociedad de hecho no emite acciones: el ingreso de inversores externos requeriría transformarla en un tipo societario (p. ej. SAS).
- **Impacta en Rentabilidad:** OPEX mensual/anual para el flujo de fondos (VAN, TIR, Payback).
- **Impacta en Responsabilidad legal:** forma jurídica sociedad de hecho (Sección IV, Ley 19.550) y registro de marca INPI.

## 5. Pendientes y preguntas abiertas

- ~~Planes de infraestructura~~: confirmado el 2026-12-09, planes gratuitos en desarrollo y pagos en producción. Los documentos ya no dicen "pendiente de revisión"; la cifra con planes pagos queda solo como referencia.
- ~~Incoherencia con Análisis de riesgos (backups cada 12 horas)~~: resuelto el 2026-12-08, R3 ahora dice backups diarios con 7 días de retención (Supabase Pro).
- ~~Tokens de IA en producción~~: resuelto el 2026-12-08, atados a las facturas por escenario.
- ~~Mensajería~~: resuelto el 2026-12-08, wa.me + email gratuito (USD 0).
- **Tarifa de IA:** se usó la tarifa pico; fuera de pico cuesta la mitad.
- **Push al repositorio:** pendiente hasta que el usuario indique la URL (regla 7 de CLAUDE.md).
- **Dirección web (2026-12-14, usuario):** el dominio presupuestado es **scandalo.com.ar** (NIC Argentina, mismo arancel; las cifras no cambian).
