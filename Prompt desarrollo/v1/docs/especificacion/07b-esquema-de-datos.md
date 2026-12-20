# Esquema de datos (columnas de las 20 tablas)

Exportado de `etapas/diseno.py`, la misma fuente que dibuja el diagrama de datos de Diseño (sección 4). «Nueva» marca lo que Diseño o Arquitectura agregaron a la propuesta técnica del equipo. Las claves foráneas apuntan a la tabla que indica el nombre de la columna (por ejemplo, `proveedor_id` → PROVEEDORES); `invitado_por`, `confirmado_por` y `creado_por` → USUARIOS. La obligatoriedad de cada columna sale de los requisitos y del diccionario de datos (Diseño 4.6); si no está clara, se consulta.

## Identidad y acceso

### NEGOCIOS

Cada local gastronómico (inquilino). Guarda el plan contratado, el umbral de aumento de precio, qué avisos están activos y si envía el resumen diario.

| Clave | Columna | Tipo | Nueva |
|---|---|---|---|
| PK | `id` | `uuid` |  |
|  | `nombre` | `varchar(120)` |  |
|  | `tipo_rubro` | `varchar(20)` |  |
|  | `cuit_rut` | `varchar(13)` |  |
|  | `moneda_defecto` | `char(3)` |  |
|  | `plan` | `varchar(10)` | sí |
|  | `umbral_aumento_pct` | `numeric(5,2)` | sí |
|  | `resumen_diario` | `boolean` | sí |
|  | `alerta_precio` | `boolean` | sí |
|  | `alerta_margen` | `boolean` | sí |
|  | `alerta_stock` | `boolean` | sí |
|  | `created_at` | `timestamptz` | sí |

**Restricciones:** plan: BASICO, AVANZADO; umbral entre 0 y 100 (5 por defecto); alerta_precio, alerta_margen y alerta_stock verdaderas por defecto. SG-2, SG-8, AN-4.

### USUARIOS

Personas que usan Scandalo. El id es el mismo que asigna Supabase Auth; la contraseña nunca se guarda aquí.

| Clave | Columna | Tipo | Nueva |
|---|---|---|---|
| PK | `id` | `uuid` |  |
| UQ | `email` | `varchar(254)` |  |
|  | `nombre` | `varchar(120)` |  |
|  | `foto_url` | `text` | sí |
|  | `consentimiento_at` | `timestamptz` | sí |
|  | `recibe_resumen` | `boolean` | sí |
|  | `created_at` | `timestamptz` | sí |

**Restricciones:** email único. consentimiento_at: aceptación de los Términos y la Política de Privacidad. SG-1, SG-7, AN-3.

### USUARIO_NEGOCIOS

Membresía de un usuario en un negocio, con su rol.

| Clave | Columna | Tipo | Nueva |
|---|---|---|---|
| PK | `id` | `uuid` |  |
| FK | `usuario_id` | `uuid` |  |
| FK | `negocio_id` | `uuid` |  |
|  | `rol` | `varchar(10)` |  |
|  | `created_at` | `timestamptz` | sí |

**Restricciones:** Único (usuario_id, negocio_id); rol: DUENO, ENCARGADO, COCINERO; al menos un Dueño por negocio. SG-5, SG-6.

### INVITACIONES (nueva)

Invitaciones del Dueño a nuevos usuarios por correo (plan avanzado).

| Clave | Columna | Tipo | Nueva |
|---|---|---|---|
| PK | `id` | `uuid` |  |
| FK | `negocio_id` | `uuid` |  |
|  | `email` | `varchar(254)` | sí |
|  | `rol` | `varchar(10)` | sí |
| UQ | `token` | `varchar(64)` | sí |
|  | `estado` | `varchar(10)` | sí |
|  | `vence_at` | `timestamptz` | sí |
| FK | `invitado_por` | `uuid` | sí |
|  | `created_at` | `timestamptz` | sí |

**Restricciones:** estado: PENDIENTE, ACEPTADA, VENCIDA, CANCELADA; vence a los 7 días; hasta 5 usuarios por local. SG-6.

### INTENTOS_INGRESO (nueva)

Intentos fallidos de ingreso con correo y contraseña, por correo (tabla técnica, sin clase de dominio).

| Clave | Columna | Tipo | Nueva |
|---|---|---|---|
| PK | `id` | `uuid` |  |
| UQ | `email` | `varchar(254)` | sí |
|  | `intentos_fallidos` | `smallint` | sí |
|  | `bloqueado_hasta` | `timestamptz` | sí |
|  | `ultimo_intento_at` | `timestamptz` | sí |

**Restricciones:** email único; al quinto intento fallido seguido, bloqueado_hasta = ahora + 15 minutos; un ingreso correcto reinicia el contador. SG-3.1.

## Notificaciones

### ALERTAS

Avisos generados por el sistema, con enlace a la entidad que los originó.

| Clave | Columna | Tipo | Nueva |
|---|---|---|---|
| PK | `id` | `uuid` |  |
| FK | `negocio_id` | `uuid` |  |
| FK | `usuario_id` | `uuid` |  |
|  | `tipo_alerta` | `varchar(20)` |  |
|  | `nivel_severidad` | `varchar(10)` |  |
|  | `titulo` | `varchar(120)` |  |
|  | `mensaje` | `text` |  |
|  | `entidad_tipo` | `varchar(12)` |  |
|  | `entidad_id` | `uuid` |  |
|  | `leida` | `boolean` |  |
|  | `resuelta` | `boolean` |  |
|  | `created_at` | `timestamptz` |  |

**Restricciones:** tipo: AUMENTO_PRECIO, MARGEN_EN_RIESGO, STOCK_BAJO, OCR_PENDIENTE; severidad: INFO, WARNING, CRITICAL; entidad_tipo: INGREDIENTE, PLATO, COMPROBANTE; usuario_id nulo = para todos los roles habilitados. AN-1 a AN-5.

## Procesamiento OCR

### TAREAS_OCR

Cola de lectura: una fila por archivo subido, que consume el servicio OCR.

| Clave | Columna | Tipo | Nueva |
|---|---|---|---|
| PK | `id` | `uuid` | sí |
| FK | `negocio_id` | `uuid` | sí |
| FK | `usuario_id` | `uuid` | sí |
|  | `tipo_documento` | `varchar(12)` | sí |
|  | `ruta_archivo` | `text` | sí |
|  | `estado` | `varchar(12)` | sí |
|  | `intentos` | `smallint` | sí |
|  | `texto_extraido` | `text` | sí |
|  | `resultado` | `jsonb` | sí |
|  | `error` | `text` | sí |
|  | `created_at` | `timestamptz` | sí |
|  | `updated_at` | `timestamptz` | sí |

**Restricciones:** tipo: COMPROBANTE, MENU; estado: PENDIENTE, EN_PROCESO, TERMINADA, ERROR; hasta 3 intentos; índice por (estado, created_at). ID-2, PC-6.

## Compras y proveedores

### PROVEEDORES

Proveedores de cada negocio.

| Clave | Columna | Tipo | Nueva |
|---|---|---|---|
| PK | `id` | `uuid` |  |
| FK | `negocio_id` | `uuid` |  |
|  | `razon_social` | `varchar(150)` |  |
|  | `cuit` | `varchar(13)` | sí |
|  | `telefono_whatsapp` | `varchar(20)` |  |
|  | `email_pedidos` | `varchar(254)` |  |
|  | `rubro` | `varchar(60)` | sí |
|  | `observaciones` | `varchar(300)` | sí |
|  | `activo` | `boolean` | sí |

**Restricciones:** Un proveedor con comprobantes no se borra: se desactiva; rubro (texto libre) y observaciones opcionales. PP-1, PP-4.

### PROVEEDORES_INGREDIENTES

Qué ingredientes vende cada proveedor (relación muchos a muchos).

| Clave | Columna | Tipo | Nueva |
|---|---|---|---|
| PK | `id` | `uuid` |  |
| FK | `proveedor_id` | `uuid` | sí |
| FK | `ingrediente_id` | `uuid` |  |
|  | `activo` | `boolean` | sí |

**Restricciones:** Único (proveedor_id, ingrediente_id); se completa sola al confirmar comprobantes. PP-2.

### COMPROBANTES

Facturas y remitos (antes FACTURAS), cargados con foto o a mano.

| Clave | Columna | Tipo | Nueva |
|---|---|---|---|
| PK | `id` | `uuid` |  |
| FK | `negocio_id` | `uuid` |  |
| FK | `proveedor_id` | `uuid` |  |
| FK | `tarea_ocr_id` | `uuid` | sí |
| FK | `pedido_id` | `uuid` | sí |
|  | `tipo` | `varchar(8)` | sí |
|  | `numero_comprobante` | `varchar(30)` |  |
|  | `fecha_emision` | `date` |  |
|  | `monto_total` | `numeric(14,2)` |  |
|  | `estado` | `varchar(12)` | sí |
|  | `origen` | `varchar(6)` | sí |
|  | `ruta_archivo` | `text` | sí |
| FK | `confirmado_por` | `uuid` | sí |
|  | `confirmado_at` | `timestamptz` | sí |
|  | `created_at` | `timestamptz` | sí |

**Restricciones:** tipo: FACTURA, REMITO; estado: EN_PROCESO, POR_REVISAR, CONFIRMADO, CON_ERROR, ANULADO; origen: OCR, MANUAL; único (negocio, proveedor, tipo, número) entre los confirmados. ID-1 a ID-5, PP-5.

### COMPROBANTE_ITEMS (nueva)

Renglones leídos de cada comprobante, vinculados a un ingrediente al revisarlo.

| Clave | Columna | Tipo | Nueva |
|---|---|---|---|
| PK | `id` | `uuid` |  |
| FK | `comprobante_id` | `uuid` | sí |
| FK | `ingrediente_id` | `uuid` | sí |
|  | `descripcion` | `varchar(200)` | sí |
|  | `cantidad` | `numeric(12,3)` | sí |
|  | `unidad` | `varchar(6)` | sí |
|  | `precio_unitario` | `numeric(14,2)` | sí |
|  | `subtotal` | `numeric(14,2)` | sí |
|  | `dudoso` | `boolean` | sí |

**Restricciones:** ingrediente_id nulo hasta la revisión; dudoso marca los campos a controlar. Se borran con su comprobante. ID-3.

### HISTORIAL_PRECIOS

Cada precio que tuvo un ingrediente, con su origen.

| Clave | Columna | Tipo | Nueva |
|---|---|---|---|
| PK | `id` | `uuid` |  |
| FK | `ingrediente_id` | `uuid` |  |
| FK | `comprobante_id` | `uuid` | sí |
|  | `precio_unitario` | `numeric(14,2)` |  |
|  | `fecha_registro` | `timestamptz` |  |
|  | `origen` | `varchar(14)` | sí |
| FK | `usuario_id` | `uuid` | sí |
|  | `anulado` | `boolean` | sí |

**Restricciones:** origen: FACTURA, AJUSTE_MANUAL; anulado = true cuando se anula el comprobante (el costo vuelve al anterior). IN-2, IN-3, ID-5, RNF-12.

## Costeo

### INGREDIENTES

Insumos del negocio con su costo vigente y su stock.

| Clave | Columna | Tipo | Nueva |
|---|---|---|---|
| PK | `id` | `uuid` |  |
| FK | `negocio_id` | `uuid` |  |
|  | `nombre` | `varchar(120)` |  |
|  | `categoria` | `varchar(20)` | sí |
|  | `unidad_medida` | `varchar(6)` |  |
|  | `costo_unitario_actual` | `numeric(14,2)` |  |
|  | `stock_actual` | `numeric(12,3)` |  |
|  | `stock_minimo` | `numeric(12,3)` |  |
|  | `stock_deseado_optimo` | `numeric(12,3)` |  |

**Restricciones:** Único (negocio_id, nombre); unidad: KG, G, L, ML, UNIDAD; categoria: CARNES, PESCADOS, LACTEOS, VERDURAS, HUEVOS, ACEITES, DESPENSA, BEBIDAS, OTROS (por defecto); no se borra si está en una receta. IN-1, IN-4.

### PLATOS

Platos de la carta con el resultado del escandallo.

| Clave | Columna | Tipo | Nueva |
|---|---|---|---|
| PK | `id` | `uuid` |  |
| FK | `negocio_id` | `uuid` |  |
|  | `nombre` | `varchar(120)` |  |
|  | `categoria` | `varchar(20)` | sí |
|  | `activo` | `boolean` | sí |
|  | `ruta_foto` | `text` | sí |
|  | `rendimiento_porciones` | `integer` |  |
|  | `costo_base_calculado` | `numeric(14,2)` |  |
|  | `margen_objetivo_pct` | `numeric(5,2)` |  |
|  | `precio_venta_sugerido` | `numeric(14,2)` |  |
|  | `precio_carta` | `numeric(14,2)` | sí |

**Restricciones:** Único (negocio_id, nombre); rendimiento > 0; margen entre 0 y 95; precio_carta y ruta_foto opcionales; activo verdadero por defecto; categoria: ENTRADAS, PRINCIPALES, GUARNICIONES, POSTRES, BEBIDAS, OTROS (por defecto). PC-1, PC-3, PC-5.

### PLATO_ITEMS

Renglones de la receta (escandallo) de cada plato.

| Clave | Columna | Tipo | Nueva |
|---|---|---|---|
| PK | `id` | `uuid` |  |
| FK | `plato_id` | `uuid` | sí |
| FK | `ingrediente_id` | `uuid` |  |
|  | `cantidad_bruta` | `numeric(12,3)` |  |
|  | `unidad` | `varchar(6)` | sí |
|  | `porcentaje_merma` | `numeric(5,2)` |  |
|  | `costo_calculado_item` | `numeric(14,2)` |  |

**Restricciones:** cantidad_bruta > 0; merma entre 0 y 99; unidad convertible a la del ingrediente. Se borran con su plato. PC-2, IN-7.

### HISTORIAL_COSTOS_PLATO (nueva)

Foto del costo y del margen de un plato cada vez que se recalcula.

| Clave | Columna | Tipo | Nueva |
|---|---|---|---|
| PK | `id` | `uuid` |  |
| FK | `plato_id` | `uuid` | sí |
|  | `costo_porcion` | `numeric(14,2)` | sí |
|  | `precio_carta` | `numeric(14,2)` | sí |
|  | `margen_real_pct` | `numeric(5,2)` | sí |
|  | `fecha_registro` | `timestamptz` | sí |

**Restricciones:** Solo se agregan filas. Alimenta la evolución de costos y márgenes. RD-2.

## Inventario y reabastecimiento

### VENTAS (nueva)

Unidades vendidas de cada plato en el día (plan avanzado).

| Clave | Columna | Tipo | Nueva |
|---|---|---|---|
| PK | `id` | `uuid` |  |
| FK | `negocio_id` | `uuid` |  |
| FK | `plato_id` | `uuid` | sí |
|  | `fecha` | `date` | sí |
|  | `cantidad` | `integer` | sí |
| FK | `usuario_id` | `uuid` | sí |
|  | `created_at` | `timestamptz` | sí |

**Restricciones:** cantidad > 0; cada venta genera las salidas de stock de su receta. IN-5.

### MOVIMIENTOS_STOCK

Entradas, salidas y ajustes de stock, con el stock que dejó cada uno.

| Clave | Columna | Tipo | Nueva |
|---|---|---|---|
| PK | `id` | `uuid` |  |
| FK | `negocio_id` | `uuid` |  |
| FK | `ingrediente_id` | `uuid` |  |
| FK | `comprobante_id` | `uuid` | sí |
| FK | `venta_id` | `uuid` | sí |
|  | `tipo_movimiento` | `varchar(16)` |  |
|  | `cantidad` | `numeric(12,3)` |  |
|  | `stock_resultante` | `numeric(12,3)` |  |
|  | `motivo` | `varchar(120)` | sí |
| FK | `usuario_id` | `uuid` | sí |
|  | `fecha` | `timestamptz` |  |

**Restricciones:** tipo: ENTRADA_COMPRA, SALIDA_VENTA, AJUSTE_MERMA, AJUSTE_RECUENTO, REVERSION_COMPRA; un origen (comprobante, venta o motivo). IN-4, IN-6, RNF-12.

### PEDIDOS_PROVEEDOR

Pedidos de reposición a proveedores (plan avanzado).

| Clave | Columna | Tipo | Nueva |
|---|---|---|---|
| PK | `id` | `uuid` |  |
| FK | `negocio_id` | `uuid` |  |
| FK | `proveedor_id` | `uuid` |  |
|  | `estado` | `varchar(10)` |  |
|  | `canal_envio` | `varchar(8)` |  |
|  | `total_estimado` | `numeric(14,2)` |  |
|  | `fecha_entrega` | `date` | sí |
|  | `forma_pago` | `varchar(20)` | sí |
|  | `observaciones` | `varchar(300)` | sí |
|  | `fecha_envio` | `timestamptz` | sí |
|  | `fecha_recepcion` | `timestamptz` | sí |
| FK | `creado_por` | `uuid` | sí |
|  | `created_at` | `timestamptz` | sí |

**Restricciones:** estado: BORRADOR, ENVIADO, COMPLETADO; canal: WHATSAPP, EMAIL, nulo mientras es borrador; forma_pago: EFECTIVO, TRANSFERENCIA, CUENTA_CORRIENTE, OTRA; fecha_entrega, forma_pago y observaciones opcionales. PP-3 a PP-5.

### PEDIDO_ITEMS

Renglones de cada pedido, con lo pedido y lo recibido.

| Clave | Columna | Tipo | Nueva |
|---|---|---|---|
| PK | `id` | `uuid` |  |
| FK | `pedido_id` | `uuid` |  |
| FK | `ingrediente_id` | `uuid` |  |
|  | `cantidad_solicitada` | `numeric(12,3)` |  |
|  | `cantidad_recibida` | `numeric(12,3)` |  |
|  | `precio_unitario_estimado` | `numeric(14,2)` |  |

**Restricciones:** cantidad_solicitada > 0; cantidad_recibida nula hasta la recepción. Se borran con su pedido. PP-3, PP-5.

## Enumeraciones (varchar con CHECK)

| Enumeración | Valores |
|---|---|
| Rol | DUENO, ENCARGADO, COCINERO |
| Plan | BASICO, AVANZADO |
| EstadoInvitacion | PENDIENTE, ACEPTADA, VENCIDA, CANCELADA |
| UnidadMedida | KG, G, L, ML, UNIDAD |
| CategoriaIngrediente | CARNES, PESCADOS, LACTEOS, VERDURAS, HUEVOS, ACEITES, DESPENSA, BEBIDAS, OTROS |
| CategoriaPlato | ENTRADAS, PRINCIPALES, GUARNICIONES, POSTRES, BEBIDAS, OTROS |
| TipoComprobante | FACTURA, REMITO |
| EstadoComprobante | EN_PROCESO, POR_REVISAR, CONFIRMADO, CON_ERROR, ANULADO |
| EstadoTarea | PENDIENTE, EN_PROCESO, TERMINADA, ERROR |
| OrigenPrecio | FACTURA, AJUSTE_MANUAL |
| EstadoPedido | BORRADOR, ENVIADO, COMPLETADO |
| CanalEnvio | WHATSAPP, EMAIL |
| FormaPago | EFECTIVO, TRANSFERENCIA, CUENTA_CORRIENTE, OTRA |
| TipoMovimiento | ENTRADA_COMPRA, SALIDA_VENTA, AJUSTE_MERMA, AJUSTE_RECUENTO, REVERSION_COMPRA |
| TipoAlerta | AUMENTO_PRECIO, MARGEN_EN_RIESGO, STOCK_BAJO, OCR_PENDIENTE |
| Severidad | INFO, WARNING, CRITICAL |
