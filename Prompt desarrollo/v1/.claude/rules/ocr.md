---
paths:
  - "scandalo-ocr/**"
---
# Reglas del servicio OCR (Python)

- Consume la cola `TAREAS_OCR` con `SELECT … FOR UPDATE SKIP LOCKED`; hasta **3 intentos**, después queda en error y el usuario carga a mano (ID-2, CP-04.4).
- **Estrategia** para extraer texto: `ExtractorPdf` (pdfminer.six) si el PDF tiene texto, `ExtractorImagen` (docTR) para fotos y escaneos. Los modelos de docTR se cargan **una sola vez** al iniciar.
- **Adaptador** `AsistenteIA` con `DeepSeekAdapter` (API compatible con OpenAI). A la IA va **solo el texto extraído**: nunca la imagen ni datos de la cuenta (RNF-06, Responsabilidad legal). Respuesta en JSON validada con un esquema; si no valida, cuenta como intento fallido.
- Agentes de Tecnología: validador (¿es factura o remito?), identificador (proveedor, ítems, cantidades, precios) y monitor. Las cartas de menú usan el mismo flujo (PC-6).
- La clave de DeepSeek llega por variable de entorno. Sin clave, las pruebas usan un **doble** con respuestas JSON guardadas.
- En desarrollo es un servicio web que el backend despierta con una solicitud HTTP; en producción, un servicio en segundo plano. Medir memoria y tiempo por comprobante y anotarlos en `docs/ESTADO.md`.
- Pruebas con pytest; nunca subir comprobantes reales al repositorio.
