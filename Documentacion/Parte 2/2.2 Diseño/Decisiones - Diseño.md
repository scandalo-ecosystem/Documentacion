# Decisiones - Diseño

## 1. Resumen de la etapa

Segunda etapa de la Parte 2 (cap. 13). Define cómo se organiza el software por dentro:
- 12 patrones intervinientes, con una figura de capas y otra de clases de patrones;
- diagrama de clases del dominio, en tres figuras (identidad, compras y costeo, inventario y alertas), con tablas de responsabilidades y enumeraciones;
- diagrama de datos en PostgreSQL, en tres figuras, con la tabla de cambios, el diccionario de datos y las reglas de integridad.

El modelo pasa de las **15 tablas** del DER de la propuesta técnica a **19**, y después **20** con INTENTOS_INGRESO (Arquitectura, 2026-12-14). Todo lo agregado se dibuja en verde oliva. El documento tiene 16 páginas y 8 figuras, dibujadas con `diagramas.py` (`capas`, `clases`, `tablas`).

## 2. Decisiones tomadas

| Decisión | Alternativas consideradas | Justificación | Quién la confirmó |
|---|---|---|---|
| **Completar el DER** de la propuesta técnica: 4 tablas nuevas (INVITACIONES, COMPROBANTE_ITEMS, VENTAS, HISTORIAL_COSTOS_PLATO), columnas de TAREAS_OCR y columnas que piden los requisitos | Solo lo mínimo (precio_carta y TAREAS_OCR) | Cada requisito funcional de Dominio tiene que tener dónde guardarse | Usuario (2026-12-14) |
| FACTURAS pasa a llamarse **COMPROBANTES**, con tipo FACTURA o REMITO | Dos tablas separadas | ID-1 admite facturas y remitos con la misma estructura | Usuario (2026-12-14) |
| Arquitectura en capas en el Backend Core: controladores con DTO, servicios con transacción, modelo de dominio y repositorios sobre JDBC | Lógica en controladores; JPA | Mantenibilidad (RNF-09); Tecnología eligió JDBC | Usuario (2026-12-14) |
| Cola en la tabla TAREAS_OCR con `SELECT … FOR UPDATE SKIP LOCKED` y hasta 3 intentos | Servicio de colas externo | Sin costo extra; PostgreSQL lo documenta para colas | Usuario (2026-12-14) |
| Estrategia para el extractor (pdfminer.six o docTR); Adaptador para la IA (DeepSeek) y para la mensajería (Brevo, wa.me) | Llamadas directas | Reemplazables: control de R1 y R4 | Usuario (2026-12-14) |
| Observador (eventos de Spring) para recalcular platos y evaluar alertas cuando cambia un costo | Llamadas directas entre servicios | Desacopla los módulos ID, PC y AN | Usuario (2026-12-14) |
| Multicliente por columna `negocio_id` en una sola base; el backend toma el negocio de la membresía del usuario | Base o esquema por negocio | Un solo proyecto de Supabase (Costos); escala a 200 locales | Usuario (2026-12-14) |
| Tipos: uuid; montos `numeric(14,2)`, cantidades `numeric(12,3)`, porcentajes `numeric(5,2)`; `timestamptz`; valores cerrados como varchar con CHECK | Tipos enum de PostgreSQL | Agregar un valor no requiere migrar el tipo; BigDecimal sin pérdida (RNF-11) | Usuario (2026-12-14) |
| Índice único parcial (negocio, proveedor, tipo, número) solo entre comprobantes **confirmados** | Único en todos los estados | Permite subir dos veces el mismo archivo pero no confirmarlo dos veces (ID-3.1) | Usuario (2026-12-14) |
| Anular un comprobante marca `anulado` en HISTORIAL_PRECIOS y registra un movimiento REVERSION_COMPRA | Borrar filas | Trazabilidad (RNF-12); el costo vuelve al anterior (ID-5) | Usuario (2026-12-14) |
| ALERTAS.usuario_id nulo = alerta para todos los roles que pueden verla (AN-5); leída y resuelta son por alerta, no por usuario | Una fila por destinatario | Más simple; alcanza para locales chicos | Usuario (2026-12-14) |
| Nombres corregidos: `receta_id` pasa a `plato_id`, `provedor_id` a `proveedor_id`, `active` a `activo`; entidad_tipo pasa a INGREDIENTE / PLATO / COMPROBANTE | Mantenerlos | Coherencia con Dominio | Usuario (2026-12-14) |
| **12 columnas nuevas** para datos que mostraban las pantallas y el Manual sin lugar en las tablas: INGREDIENTES.categoria; PLATOS.categoria, activo, ruta_foto; PROVEEDORES.rubro, observaciones; PEDIDOS_PROVEEDOR.fecha_entrega, forma_pago, observaciones; NEGOCIOS.alerta_precio, alerta_margen, alerta_stock | Sacar esos datos de las pantallas | Lo detectó la IA de desarrollo; así coinciden pantallas, Manual, requisitos y tablas | Usuario (2026-12-20) |
| Categorías de insumos y platos como lista cerrada (varchar con CHECK), igual para todos | Categorías por negocio, con una tabla más | Más simple; mantiene ordenado el gasto por categoría | Usuario (2026-12-20) |

## 3. Datos y supuestos clave

- **Las 20 tablas, por área:**
  - Identidad y acceso: NEGOCIOS, USUARIOS, USUARIO_NEGOCIOS, INVITACIONES (nueva), INTENTOS_INGRESO (nueva, técnica; Arquitectura).
  - Notificaciones: ALERTAS.
  - Procesamiento OCR: TAREAS_OCR (columnas nuevas).
  - Compras y proveedores: PROVEEDORES, PROVEEDORES_INGREDIENTES, COMPROBANTES (antes FACTURAS), COMPROBANTE_ITEMS (nueva), HISTORIAL_PRECIOS.
  - Costeo: INGREDIENTES, PLATOS, PLATO_ITEMS, HISTORIAL_COSTOS_PLATO (nueva).
  - Inventario y reabastecimiento: VENTAS (nueva), MOVIMIENTOS_STOCK, PEDIDOS_PROVEEDOR, PEDIDO_ITEMS.
- **Columnas nuevas principales:**
  - PLATOS.precio_carta.
  - NEGOCIOS.plan, umbral_aumento_pct, resumen_diario.
  - USUARIOS.foto_url, consentimiento_at, recibe_resumen.
  - COMPROBANTES.tipo, estado, origen, ruta_archivo, tarea_ocr_id, pedido_id, confirmado_por, confirmado_at.
  - PLATO_ITEMS.unidad.
  - MOVIMIENTOS_STOCK.venta_id, motivo, usuario_id, y los tipos AJUSTE_RECUENTO y REVERSION_COMPRA.
- **Clases del dominio:**
  - Usuario, Membresia, Negocio, Invitacion;
  - Proveedor, Comprobante, ItemComprobante, TareaOcr;
  - Ingrediente, PrecioHistorico, Plato, ItemReceta, CostoPlatoHistorico;
  - Pedido, ItemPedido, MovimientoStock, Venta, Alerta.
  - Hay 16 enumeraciones (Rol, Plan, EstadoComprobante, TipoMovimiento, etc.); las 3 últimas son CategoriaIngrediente, CategoriaPlato y FormaPago (2026-12-20).
- **Clases de patrones:**
  - ExtractorTexto (ExtractorPdf, ExtractorImagen) y ProcesadorComprobantes;
  - AsistenteIA y DeepSeekAdapter;
  - CostoIngredienteActualizado, con ServicioCosteo y ServicioAlertas;
  - CanalMensajeria (CorreoBrevo, EnlaceWhatsapp).
- **Fuentes nuevas en `referencias.py`:**
  - gof (Gamma et al., 1994), fowler_peaa (Fowler, 2002), chen (Chen, 1976);
  - pg_select, ms_multitenant, angular_di, spring_eventos (verificadas el 2026-12-14).

## 4. Relación con otras etapas

- **Toma de:**
  - Tecnología: capas, JDBC, la cola TAREAS_OCR, DeepSeek, Brevo y wa.me.
  - Dominio y requerimientos: los RF y RNF, los casos de uso y el diagrama de objetos.
  - La propuesta técnica: el DER.
  - Análisis de riesgos: R1, R2 y R4.
  - Costos: un solo proyecto de Supabase.
  - Las pantallas de Figma: el ejemplo de la milanesa.
- **Impacta en:**
  - Arquitectura (cap. 14): componentes y despliegue a partir de la Figura 1, y plan de pruebas del cálculo de costos y de la cola.
  - Manual de usuario: los nombres de estados (En proceso, Por revisar, etc.).

## 5. Pendientes y preguntas abiertas

- Confirmar las propuestas de la tabla 2 (todas, salvo completar el DER).
- ~~Bloqueo tras 5 intentos fallidos (SG-3.1)~~ y ~~Row Level Security~~: resueltos en Arquitectura (2026-12-14). El ingreso con correo pasa por el backend y usa la tabla INTENTOS_INGRESO; RLS activado sin políticas y rol del backend con `bypassrls`.
