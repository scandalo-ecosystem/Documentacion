"""Diseño - Scandalo (cap. 13, segunda etapa de la Parte 2).

Decisiones (2026-12-14):
- Estructura: patrones intervinientes, diagrama de clases y diagrama de datos (modelo físico en PostgreSQL), con
  diccionario de datos.
- El usuario eligió completar el DER de la propuesta técnica (15 tablas): se suman INVITACIONES, COMPROBANTE_ITEMS,
  VENTAS e HISTORIAL_COSTOS_PLATO, se definen las columnas de TAREAS_OCR y se agregan las columnas que piden los
  requisitos de Dominio (precio_carta, estado y tipo del comprobante, plan y umbral del negocio, etc.). FACTURAS
  pasa a llamarse COMPROBANTES porque también guarda remitos. Todo lo agregado se dibuja en verde oliva y queda
  como propuesta a confirmar.

Fuentes internas: propuesta técnica (DER), Tecnología (capas, JDBC, cola TAREAS_OCR, DeepSeek), Dominio y
requerimientos (RF, RNF y casos de uso) y las pantallas de Figma (datos de ejemplo).
"""

import os
import tempfile

import diagramas as G
from referencias import Citador

ETAPA = "Diseño"
CARPETA = "Parte 2/2.2 Diseño"
ARCHIVO = "Diseño - Scandalo"

B = {"b": True}

# ====================================================================== modelo de datos (fuente única)
# columna: (clave, nombre, tipo, nuevo)  — nuevo=True: agregado o renombrado respecto de la propuesta técnica
ID = ("PK", "id", "uuid", False)
NEG = ("FK", "negocio_id", "uuid", False)
M = "numeric(14,2)"   # montos (RNF-11)
Q = "numeric(12,3)"   # cantidades (RNF-11)
P = "numeric(5,2)"    # porcentajes
TS = "timestamptz"

TABLAS = {
    # ---------------- Identidad y acceso
    "NEGOCIOS": ("Identidad y acceso", False, [
        ID, ("", "nombre", "varchar(120)", False), ("", "tipo_rubro", "varchar(20)", False),
        ("", "cuit_rut", "varchar(13)", False), ("", "moneda_defecto", "char(3)", False),
        ("", "plan", "varchar(10)", True), ("", "umbral_aumento_pct", P, True), ("", "resumen_diario", "boolean", True),
        ("", "alerta_precio", "boolean", True), ("", "alerta_margen", "boolean", True),
        ("", "alerta_stock", "boolean", True), ("", "created_at", TS, True)],
        "Cada local gastronómico (inquilino). Guarda el plan contratado, el umbral de aumento de precio, qué avisos "
        "están activos y si envía el resumen diario.", "plan: BASICO, AVANZADO; umbral entre 0 y 100 (5 por defecto); alerta_precio, "
        "alerta_margen y alerta_stock verdaderas por defecto. SG-2, SG-8, AN-4."),
    "USUARIOS": ("Identidad y acceso", False, [
        ("PK", "id", "uuid", False), ("UQ", "email", "varchar(254)", False), ("", "nombre", "varchar(120)", False),
        ("", "foto_url", "text", True), ("", "consentimiento_at", TS, True), ("", "recibe_resumen", "boolean", True),
        ("", "created_at", TS, True)],
        "Personas que usan Scandalo. El id es el mismo que asigna Supabase Auth; la contraseña nunca se guarda aquí.",
        "email único. consentimiento_at: aceptación de los Términos y la Política de Privacidad. SG-1, SG-7, AN-3."),
    "USUARIO_NEGOCIOS": ("Identidad y acceso", False, [
        ID, ("FK", "usuario_id", "uuid", False), NEG, ("", "rol", "varchar(10)", False), ("", "created_at", TS, True)],
        "Membresía de un usuario en un negocio, con su rol.",
        "Único (usuario_id, negocio_id); rol: DUENO, ENCARGADO, COCINERO; al menos un Dueño por negocio. SG-5, SG-6."),
    "INVITACIONES": ("Identidad y acceso", True, [
        ID, NEG, ("", "email", "varchar(254)", True), ("", "rol", "varchar(10)", True),
        ("UQ", "token", "varchar(64)", True), ("", "estado", "varchar(10)", True), ("", "vence_at", TS, True),
        ("FK", "invitado_por", "uuid", True), ("", "created_at", TS, True)],
        "Invitaciones del Dueño a nuevos usuarios por correo (plan avanzado).",
        "estado: PENDIENTE, ACEPTADA, VENCIDA, CANCELADA; vence a los 7 días; hasta 5 usuarios por local. SG-6."),
    "INTENTOS_INGRESO": ("Identidad y acceso", True, [
        ID, ("UQ", "email", "varchar(254)", True), ("", "intentos_fallidos", "smallint", True),
        ("", "bloqueado_hasta", TS, True), ("", "ultimo_intento_at", TS, True)],
        "Intentos fallidos de ingreso con correo y contraseña, por correo (tabla técnica, sin clase de dominio).",
        "email único; al quinto intento fallido seguido, bloqueado_hasta = ahora + 15 minutos; un ingreso correcto "
        "reinicia el contador. SG-3.1."),
    # ---------------- Notificaciones
    "ALERTAS": ("Notificaciones", False, [
        ID, NEG, ("FK", "usuario_id", "uuid", False), ("", "tipo_alerta", "varchar(20)", False),
        ("", "nivel_severidad", "varchar(10)", False), ("", "titulo", "varchar(120)", False),
        ("", "mensaje", "text", False), ("", "entidad_tipo", "varchar(12)", False), ("", "entidad_id", "uuid", False),
        ("", "leida", "boolean", False), ("", "resuelta", "boolean", False), ("", "created_at", TS, False)],
        "Avisos generados por el sistema, con enlace a la entidad que los originó.",
        "tipo: AUMENTO_PRECIO, MARGEN_EN_RIESGO, STOCK_BAJO, OCR_PENDIENTE; severidad: INFO, WARNING, CRITICAL; "
        "entidad_tipo: INGREDIENTE, PLATO, COMPROBANTE; usuario_id nulo = para todos los roles habilitados. AN-1 a AN-5."),
    # ---------------- Compras, proveedores y lectura
    "PROVEEDORES": ("Compras y proveedores", False, [
        ID, NEG, ("", "razon_social", "varchar(150)", False), ("", "cuit", "varchar(13)", True),
        ("", "telefono_whatsapp", "varchar(20)", False), ("", "email_pedidos", "varchar(254)", False),
        ("", "rubro", "varchar(60)", True), ("", "observaciones", "varchar(300)", True),
        ("", "activo", "boolean", True)],
        "Proveedores de cada negocio.", "Un proveedor con comprobantes no se borra: se desactiva; rubro (texto libre) y "
        "observaciones opcionales. PP-1, PP-4."),
    "PROVEEDORES_INGREDIENTES": ("Compras y proveedores", False, [
        ID, ("FK", "proveedor_id", "uuid", True), ("FK", "ingrediente_id", "uuid", False),
        ("", "activo", "boolean", True)],
        "Qué ingredientes vende cada proveedor (relación muchos a muchos).",
        "Único (proveedor_id, ingrediente_id); se completa sola al confirmar comprobantes. PP-2."),
    "TAREAS_OCR": ("Procesamiento OCR", False, [
        ("PK", "id", "uuid", True), ("FK", "negocio_id", "uuid", True), ("FK", "usuario_id", "uuid", True),
        ("", "tipo_documento", "varchar(12)", True), ("", "ruta_archivo", "text", True),
        ("", "estado", "varchar(12)", True), ("", "intentos", "smallint", True), ("", "texto_extraido", "text", True),
        ("", "resultado", "jsonb", True), ("", "error", "text", True), ("", "created_at", TS, True),
        ("", "updated_at", TS, True)],
        "Cola de lectura: una fila por archivo subido, que consume el servicio OCR.",
        "tipo: COMPROBANTE, MENU; estado: PENDIENTE, EN_PROCESO, TERMINADA, ERROR; hasta 3 intentos; índice por "
        "(estado, created_at). ID-2, PC-6."),
    "COMPROBANTES": ("Compras y proveedores", False, [
        ID, NEG, ("FK", "proveedor_id", "uuid", False), ("FK", "tarea_ocr_id", "uuid", True),
        ("FK", "pedido_id", "uuid", True), ("", "tipo", "varchar(8)", True),
        ("", "numero_comprobante", "varchar(30)", False), ("", "fecha_emision", "date", False),
        ("", "monto_total", M, False), ("", "estado", "varchar(12)", True), ("", "origen", "varchar(6)", True),
        ("", "ruta_archivo", "text", True), ("FK", "confirmado_por", "uuid", True), ("", "confirmado_at", TS, True),
        ("", "created_at", TS, True)],
        "Facturas y remitos (antes FACTURAS), cargados con foto o a mano.",
        "tipo: FACTURA, REMITO; estado: EN_PROCESO, POR_REVISAR, CONFIRMADO, CON_ERROR, ANULADO; origen: OCR, "
        "MANUAL; único (negocio, proveedor, tipo, número) entre los confirmados. ID-1 a ID-5, PP-5."),
    "COMPROBANTE_ITEMS": ("Compras y proveedores", True, [
        ID, ("FK", "comprobante_id", "uuid", True), ("FK", "ingrediente_id", "uuid", True),
        ("", "descripcion", "varchar(200)", True), ("", "cantidad", Q, True), ("", "unidad", "varchar(6)", True),
        ("", "precio_unitario", M, True), ("", "subtotal", M, True), ("", "dudoso", "boolean", True)],
        "Renglones leídos de cada comprobante, vinculados a un ingrediente al revisarlo.",
        "ingrediente_id nulo hasta la revisión; dudoso marca los campos a controlar. Se borran con su comprobante. ID-3."),
    "HISTORIAL_PRECIOS": ("Compras y proveedores", False, [
        ID, ("FK", "ingrediente_id", "uuid", False), ("FK", "comprobante_id", "uuid", True),
        ("", "precio_unitario", M, False), ("", "fecha_registro", TS, False), ("", "origen", "varchar(14)", True),
        ("FK", "usuario_id", "uuid", True), ("", "anulado", "boolean", True)],
        "Cada precio que tuvo un ingrediente, con su origen.",
        "origen: FACTURA, AJUSTE_MANUAL; anulado = true cuando se anula el comprobante (el costo vuelve al "
        "anterior). IN-2, IN-3, ID-5, RNF-12."),
    # ---------------- Costeo
    "INGREDIENTES": ("Costeo", False, [
        ID, NEG, ("", "nombre", "varchar(120)", False), ("", "categoria", "varchar(20)", True),
        ("", "unidad_medida", "varchar(6)", False),
        ("", "costo_unitario_actual", M, False), ("", "stock_actual", Q, False), ("", "stock_minimo", Q, False),
        ("", "stock_deseado_optimo", Q, False)],
        "Insumos del negocio con su costo vigente y su stock.",
        "Único (negocio_id, nombre); unidad: KG, G, L, ML, UNIDAD; categoria: CARNES, PESCADOS, LACTEOS, VERDURAS, H"
        "UEVOS, ACEITES, DESPENSA, BEBIDAS, OTROS (por defecto); no se borra si está en una receta. IN-1, IN-4."),
    "PLATOS": ("Costeo", False, [
        ID, NEG, ("", "nombre", "varchar(120)", False), ("", "categoria", "varchar(20)", True),
        ("", "activo", "boolean", True), ("", "ruta_foto", "text", True), ("", "rendimiento_porciones", "integer", False),
        ("", "costo_base_calculado", M, False), ("", "margen_objetivo_pct", P, False),
        ("", "precio_venta_sugerido", M, False), ("", "precio_carta", M, True)],
        "Platos de la carta con el resultado del escandallo.",
        "Único (negocio_id, nombre); rendimiento > 0; margen entre 0 y 95; precio_carta y ruta_foto "
        "opcionales; activo verdadero por defecto; categoria: ENTRADAS, PRINCIPALES, GUARNICIONES, POSTRES, BEBIDAS, OTROS "
        "(por defecto). PC-1, PC-3, PC-5."),
    "PLATO_ITEMS": ("Costeo", False, [
        ID, ("FK", "plato_id", "uuid", True), ("FK", "ingrediente_id", "uuid", False),
        ("", "cantidad_bruta", Q, False), ("", "unidad", "varchar(6)", True), ("", "porcentaje_merma", P, False),
        ("", "costo_calculado_item", M, False)],
        "Renglones de la receta (escandallo) de cada plato.",
        "cantidad_bruta > 0; merma entre 0 y 99; unidad convertible a la del ingrediente. Se borran con su plato. "
        "PC-2, IN-7."),
    "HISTORIAL_COSTOS_PLATO": ("Costeo", True, [
        ID, ("FK", "plato_id", "uuid", True), ("", "costo_porcion", M, True), ("", "precio_carta", M, True),
        ("", "margen_real_pct", P, True), ("", "fecha_registro", TS, True)],
        "Foto del costo y del margen de un plato cada vez que se recalcula.",
        "Solo se agregan filas. Alimenta la evolución de costos y márgenes. RD-2."),
    # ---------------- Inventario y reabastecimiento
    "VENTAS": ("Inventario y reabastecimiento", True, [
        ID, NEG, ("FK", "plato_id", "uuid", True), ("", "fecha", "date", True), ("", "cantidad", "integer", True),
        ("FK", "usuario_id", "uuid", True), ("", "created_at", TS, True)],
        "Unidades vendidas de cada plato en el día (plan avanzado).",
        "cantidad > 0; cada venta genera las salidas de stock de su receta. IN-5."),
    "MOVIMIENTOS_STOCK": ("Inventario y reabastecimiento", False, [
        ID, NEG, ("FK", "ingrediente_id", "uuid", False), ("FK", "comprobante_id", "uuid", True),
        ("FK", "venta_id", "uuid", True), ("", "tipo_movimiento", "varchar(16)", False), ("", "cantidad", Q, False),
        ("", "stock_resultante", Q, False), ("", "motivo", "varchar(120)", True), ("FK", "usuario_id", "uuid", True),
        ("", "fecha", TS, False)],
        "Entradas, salidas y ajustes de stock, con el stock que dejó cada uno.",
        "tipo: ENTRADA_COMPRA, SALIDA_VENTA, AJUSTE_MERMA, AJUSTE_RECUENTO, REVERSION_COMPRA; un origen "
        "(comprobante, venta o motivo). IN-4, IN-6, RNF-12."),
    "PEDIDOS_PROVEEDOR": ("Inventario y reabastecimiento", False, [
        ID, NEG, ("FK", "proveedor_id", "uuid", False), ("", "estado", "varchar(10)", False),
        ("", "canal_envio", "varchar(8)", False), ("", "total_estimado", M, False), ("", "fecha_entrega", "date", True),
        ("", "forma_pago", "varchar(20)", True), ("", "observaciones", "varchar(300)", True), ("", "fecha_envio", TS, True),
        ("", "fecha_recepcion", TS, True), ("FK", "creado_por", "uuid", True), ("", "created_at", TS, True)],
        "Pedidos de reposición a proveedores (plan avanzado).",
        "estado: BORRADOR, ENVIADO, COMPLETADO; canal: WHATSAPP, EMAIL, nulo mientras es borrador; "
        "forma_pago: EFECTIVO, TRANSFERENCIA, CUENTA_CORRIENTE, OTRA; fecha_entrega, forma_pago y observaciones "
        "opcionales. PP-3 a PP-5."),
    "PEDIDO_ITEMS": ("Inventario y reabastecimiento", False, [
        ID, ("FK", "pedido_id", "uuid", False), ("FK", "ingrediente_id", "uuid", False),
        ("", "cantidad_solicitada", Q, False), ("", "cantidad_recibida", Q, False),
        ("", "precio_unitario_estimado", M, False)],
        "Renglones de cada pedido, con lo pedido y lo recibido.",
        "cantidad_solicitada > 0; cantidad_recibida nula hasta la recepción. Se borran con su pedido. PP-3, PP-5."),
}

AREAS = ["Identidad y acceso", "Notificaciones", "Procesamiento OCR", "Compras y proveedores", "Costeo",
         "Inventario y reabastecimiento"]

CAMBIOS = [
    ("FACTURAS pasa a COMPROBANTES", "La tabla guarda facturas y remitos; se agregan tipo, estado, origen, archivo, tarea "
     "de lectura, pedido y quién lo confirmó.", "ID-1 a ID-5, PP-5"),
    ("COMPROBANTE_ITEMS (nueva)", "Los renglones leídos deben revisarse y vincularse uno por uno a un ingrediente "
     "antes de confirmar.", "ID-3"),
    ("TAREAS_OCR (columnas)", "La propuesta solo nombraba la tabla; se definen archivo, estado, intentos, texto y "
     "resultado para que funcione como cola.", "ID-2, PC-6, RNF-02"),
    ("INVITACIONES (nueva)", "Las invitaciones vencen a los 7 días y no siempre corresponden a un usuario ya "
     "registrado.", "SG-6"),
    ("INTENTOS_INGRESO (nueva)", "El bloqueo por intentos fallidos no puede hacerse con Supabase Auth en el plan "
     "Pro; el ingreso con correo pasa por el backend, que cuenta los intentos (ver Arquitectura).", "SG-3.1"),
    ("VENTAS (nueva)", "Las salidas de stock por venta necesitan un registro de qué se vendió y cuándo.",
     "IN-5, RNF-12"),
    ("HISTORIAL_COSTOS_PLATO (nueva)", "Sin una foto de cada recálculo no puede mostrarse la evolución del costo y "
     "del margen de los platos.", "RD-2"),
    ("INGREDIENTES.categoria, PLATOS.categoria", "Las pantallas de Insumos y Menú filtran por categoría, y Facturas "
     "resume el gasto del mes por categoría.", "IN-1, PC-1"),
    ("PLATOS.activo, ruta_foto", "Un plato puede salir de la carta sin perder su receta ni su historial, y se "
     "reconoce por su foto.", "PC-1"),
    ("PLATOS.precio_carta", "Margen real y alerta de margen en riesgo se calculan contra el precio de carta.",
     "PC-1, PC-3, PC-5, AN-1"),
    ("NEGOCIOS.plan, umbral_aumento_pct, resumen_diario", "Habilitar funciones por plan y configurar las alertas del "
     "negocio.", "SG-8, AN-4"),
    ("NEGOCIOS.alerta_precio, alerta_margen, alerta_stock", "El Dueño activa o desactiva cada tipo de aviso.",
     "AN-4"),
    ("USUARIOS.foto_url, consentimiento_at, recibe_resumen", "Datos de Google, prueba del consentimiento y baja "
     "individual del resumen por correo.", "SG-1, RNF-06, AN-3"),
    ("PROVEEDORES.cuit, activo", "El proveedor se identifica por CUIT y se desactiva en lugar de borrarse.", "PP-1"),
    ("PROVEEDORES.rubro, observaciones", "Qué vende cada proveedor y datos útiles para comprarle, como los días de "
     "reparto.", "PP-1"),
    ("HISTORIAL_PRECIOS.origen, usuario_id, anulado", "Distinguir ajustes manuales y poder volver al costo anterior "
     "al anular.", "IN-2, ID-5"),
    ("PLATO_ITEMS.unidad", "La receta puede expresarse en otra unidad que el ingrediente (g y kg, ml y L).", "IN-7"),
    ("MOVIMIENTOS_STOCK.venta_id, motivo, usuario_id y dos tipos nuevos", "Rastrear cada movimiento hasta su origen; "
     "recuentos físicos y reversión por anulación.", "IN-6, ID-5, RNF-12"),
    ("PEDIDOS_PROVEEDOR.fecha_envio, fecha_recepcion, creado_por", "Registrar cuándo y cómo avanzó el pedido.",
     "PP-4, PP-5"),
    ("PEDIDOS_PROVEEDOR.fecha_entrega, forma_pago, observaciones", "Son datos del pedido que viajan en el mensaje al "
     "proveedor.", "PP-3, PP-4"),
    ("Nombres corregidos", "PLATO_ITEMS.receta_id pasa a plato_id, provedor_id a proveedor_id y active a activo; "
     "entidad_tipo usa INGREDIENTE, PLATO y COMPROBANTE.", "Coherencia con Dominio"),
]

PATRONES = [
    ("Arquitectura en capas", "Backend Core", "Separar la presentación, la lógica y el acceso a datos para cambiar "
     "una capa sin tocar las demás.", "RNF-09"),
    ("Capa de servicio", "Backend Core", "Un punto único por caso de uso que coordina las reglas y la transacción.",
     "ID-3, PC-4"),
    ("Modelo de dominio", "Backend Core", "Las reglas de cálculo (costo, precio sugerido, margen) viven en las "
     "clases Plato e ItemReceta.", "PC-3, RNF-11"),
    ("Objeto de transferencia (DTO)", "Backend y web", "La API expone solo lo que cada rol puede ver.",
     "PC-7, RNF-05"),
    ("Repositorio", "Backend Core", "Aislar el SQL (JDBC) del resto del código.", "RNF-09"),
    ("Unidad de trabajo (transacción)", "Backend Core", "Confirmar o anular un comprobante como una sola operación.",
     "ID-3, ID-5"),
    ("Observador (eventos)", "Backend Core", "Recalcular platos y evaluar alertas cuando cambia un costo, sin acoplar "
     "los módulos.", "PC-4, AN-1"),
    ("Productor-consumidor (cola en tabla)", "Backend y servicio OCR", "Procesar los comprobantes en segundo plano, con "
     "reintentos.", "ID-2, RNF-02"),
    ("Estrategia", "Servicio OCR", "Elegir pdfminer.six o docTR según el archivo.", "ID-2, R1"),
    ("Adaptador", "Servicio OCR y backend", "Reemplazar el proveedor de IA o de correo sin cambiar el resto.",
     "RNF-09, R4"),
    ("Multicliente por columna", "Base de datos", "Aislar los datos de cada negocio en una base compartida.",
     "RNF-05, RNF-10"),
    ("Componentes, servicios, interceptor y guardas", "Aplicación web", "Reutilizar pantallas, centralizar las "
     "llamadas a la API, adjuntar el JWT y ocultar lo que el rol o el plan no permite.", "SG-8, RNF-07"),
]

# ====================================================================== clases
ENUMS = [
    ("Rol", ["DUENO", "ENCARGADO", "COCINERO"]),
    ("Plan", ["BASICO", "AVANZADO"]),
    ("EstadoInvitacion", ["PENDIENTE", "ACEPTADA", "VENCIDA", "CANCELADA"]),
    ("UnidadMedida", ["KG", "G", "L", "ML", "UNIDAD"]),
    ("CategoriaIngrediente", ["CARNES", "PESCADOS", "LACTEOS", "VERDURAS", "HUEVOS",
                              "ACEITES", "DESPENSA", "BEBIDAS", "OTROS"]),
    ("CategoriaPlato", ["ENTRADAS", "PRINCIPALES", "GUARNICIONES", "POSTRES", "BEBIDAS", "OTROS"]),
    ("TipoComprobante", ["FACTURA", "REMITO"]),
    ("EstadoComprobante", ["EN_PROCESO", "POR_REVISAR", "CONFIRMADO", "CON_ERROR", "ANULADO"]),
    ("EstadoTarea", ["PENDIENTE", "EN_PROCESO", "TERMINADA", "ERROR"]),
    ("OrigenPrecio", ["FACTURA", "AJUSTE_MANUAL"]),
    ("EstadoPedido", ["BORRADOR", "ENVIADO", "COMPLETADO"]),
    ("CanalEnvio", ["WHATSAPP", "EMAIL"]),
    ("FormaPago", ["EFECTIVO", "TRANSFERENCIA", "CUENTA_CORRIENTE", "OTRA"]),
    ("TipoMovimiento", ["ENTRADA_COMPRA", "SALIDA_VENTA", "AJUSTE_MERMA", "AJUSTE_RECUENTO", "REVERSION_COMPRA"]),
    ("TipoAlerta", ["AUMENTO_PRECIO", "MARGEN_EN_RIESGO", "STOCK_BAJO", "OCR_PENDIENTE"]),
    ("Severidad", ["INFO", "WARNING", "CRITICAL"]),
]

RESPONSABILIDADES = [
    ("Negocio", "Inquilino del sistema: define el plan y la configuración de alertas.",
     "habilita(funcion), cantidadUsuarios()", "SG-2, SG-8, AN-4"),
    ("Membresia", "Une un usuario con un negocio y decide qué puede hacer según el rol.", "puede(permiso)",
     "SG-5, AN-5, PC-7"),
    ("Invitacion", "Alta de usuarios por correo con vencimiento.", "aceptar(usuario), vencida()", "SG-6"),
    ("Comprobante", "Factura o remito: se confirma o se anula como una unidad.",
     "confirmar(usuario), anular(), coincideTotal()", "ID-3, ID-5"),
    ("TareaOcr", "Lectura en segundo plano de un archivo, con hasta 3 intentos.", "reintentar(), finalizar(resultado)",
     "ID-2"),
    ("Ingrediente", "Costo vigente y stock; registra cada cambio de precio.",
     "actualizarCosto(precio, origen), stockBajo(), cantidadASugerir()", "IN-2, IN-4, PP-3"),
    ("Plato", "Escandallo: calcula costo, precio sugerido y margen real con BigDecimal.",
     "recalcular(), costoPorPorcion(), precioSugerido(), margenReal(), enRiesgo()", "PC-3, PC-4, AN-1"),
    ("ItemReceta", "Renglón de receta: costo del ítem y cantidad neta.", "costo(), cantidadNeta()", "PC-2, PC-3"),
    ("Pedido", "Reposición a un proveedor: sugiere, envía y recibe.",
     "sugerirItems(), enviar(canal), registrarRecepcion(comprobante)", "PP-3 a PP-5"),
    ("Venta", "Unidades vendidas; genera las salidas de stock de la receta.", "descontarStock()", "IN-5"),
    ("Alerta", "Aviso con severidad y enlace a su origen, filtrado por rol.",
     "marcarLeida(), resolver(), visiblePara(rol)", "AN-1, AN-2, AN-5"),
]


def _alto_clase(c, paso=2.9):
    cab = 7.2 if c.get("estereotipo") else 5.2
    if c.get("resumida"):
        return cab
    secs = [c.get("attrs", []), c.get("metodos", [])]
    secs = [s for s in secs if s or not c.get("sin_vacios")]
    return cab + sum(len(s) * paso + 1.6 for s in secs)


def _alto_tabla(t, paso=2.9):
    return 5.2 + (len(t["cols"]) * paso + 1.2 if t["cols"] else 0)


def _apilar(cajas, columnas, top, alto_fn, gap=7):
    """columnas: [(x, w, [claves])]. Coloca las cajas una debajo de otra y devuelve la altura usada."""
    fondo = top
    for x, w, claves in columnas:
        y = top
        for k in claves:
            if isinstance(k, (int, float)):  # espacio libre en la columna
                y -= k
                continue
            cajas[k].update(x=x, w=w, y=y)
            y -= alto_fn(cajas[k]) + gap
        fondo = min(fondo, y + gap)
    return top - fondo


def _r(a, b, fa_tipo, fb_tipo, ma=None, mb=None, **kw):
    return dict(a=a, b=b, fin_a=fa_tipo, fin_b=fb_tipo, ma=ma, mb=mb, **kw)


def _fig_tablas(ruta, columnas, rels, refs=(), parciales=None, alto=None):
    t = {}
    for _, _, claves in columnas:
        for k in claves:
            if not isinstance(k, str):
                continue
            cols = TABLAS[k][2]
            if k in refs:
                cols = [c for c in cols if c[0] == "PK" or (parciales and c[1] in parciales.get(k, ()))]
            t[k] = dict(nombre=k, cols=cols, nueva=TABLAS[k][1] and k not in refs, ref=k in refs)
    usado = _apilar(t, columnas, 400, _alto_tabla)
    alto = alto or usado + 11
    for v in t.values():
        v["y"] -= 400 - (alto - 3)
    return G.tablas(ruta, t, rels, alto)


def _fig_clases(ruta, cajas, columnas, rels, extra_top=0, notas=()):
    usado = _apilar(cajas, columnas, 400, _alto_clase)
    alto = usado + 6 + extra_top
    for v in cajas.values():
        v["y"] -= 400 - (alto - 3 - extra_top)
    return G.clases(ruta, cajas, rels, alto, notas=notas)


def _figuras(carpeta):
    f = {}
    j = lambda n: os.path.join(carpeta, n + ".png")  # noqa: E731
    f["capas"] = G.capas(j("capas"))

    # ---------------------------------------------------------- patrones (Estrategia, Adaptador, Observador)
    c = {
        "ext": dict(titulo="ExtractorTexto", estereotipo="interface", metodos=["+ extraer(archivo): str"],
                    sin_vacios=True),
        "pdf": dict(titulo="ExtractorPdf", metodos=["+ extraer(archivo): str", "  (pdfminer.six)"], sin_vacios=True),
        "img": dict(titulo="ExtractorImagen", metodos=["+ extraer(archivo): str", "  (docTR)"], sin_vacios=True),
        "proc": dict(titulo="ProcesadorComprobantes", attrs=["- intentosMaximos = 3"],
                     metodos=["+ procesar(tarea: TareaOcr)", "- elegirExtractor(archivo)"]),
        "ia": dict(titulo="AsistenteIA", estereotipo="interface",
                   metodos=["+ validarDocumento(texto)", "+ identificarDatos(texto)", "+ extraerCarta(texto)"],
                   sin_vacios=True),
        "ds": dict(titulo="DeepSeekAdapter", attrs=["- clave: variable de entorno"],
                   metodos=["+ validarDocumento(texto)", "+ identificarDatos(texto)", "+ extraerCarta(texto)"]),
        "svc": dict(titulo="ServicioComprobantes", metodos=["+ confirmar(id, datos)", "+ anular(id)"],
                    sin_vacios=True),
        "ev": dict(titulo="CostoIngredienteActualizado", estereotipo="event",
                   attrs=["- ingredienteId: UUID", "- costoAnterior: BigDecimal", "- costoNuevo: BigDecimal"],
                   sin_vacios=True),
        "cost": dict(titulo="ServicioCosteo", metodos=["+ alActualizarCosto(e)"], sin_vacios=True),
        "ale": dict(titulo="ServicioAlertas", metodos=["+ alActualizarCosto(e)", "+ alRecalcularPlato(e)"],
                    sin_vacios=True),
        "msj": dict(titulo="CanalMensajeria", estereotipo="interface", metodos=["+ enviar(pedido): Resultado"],
                    sin_vacios=True),
        "mail": dict(titulo="CorreoBrevo", metodos=["+ enviar(pedido)"], sin_vacios=True),
        "wa": dict(titulo="EnlaceWhatsapp", metodos=["+ enviar(pedido)"], sin_vacios=True),
    }
    pos = {"ext": (2, 40, 105), "pdf": (2, 30, 83), "img": (36, 30, 83), "proc": (62, 46, 105),
           "ia": (128, 43, 105), "ds": (128, 43, 79),
           "svc": (2, 40, 45), "ev": (56, 50, 45), "cost": (46, 34, 15), "ale": (88, 38, 15),
           "msj": (134, 37, 45), "mail": (130, 20, 21), "wa": (152, 20, 21)}
    for k, (x, w, y) in pos.items():
        c[k].update(x=x, w=w, y=y)
    c["mail"]["w"], c["wa"]["w"] = 20, 20
    rels = [
        dict(a="pdf", b="ext", la="t", lb="b", fa=0.5, fb=0.25, fin_b="gen", estilo="--"),
        dict(a="img", b="ext", la="t", lb="b", fa=0.5, fb=0.75, fin_b="gen", estilo="--"),
        dict(a="proc", b="ext", la="l", lb="r", fa=0.55, fb=0.6, fin_b="nav", etiqueta="usa"),
        dict(a="proc", b="ia", la="r", lb="l", fa=0.55, fb=0.5, fin_b="nav", etiqueta="usa"),
        dict(a="ds", b="ia", la="t", lb="b", fin_b="gen", estilo="--"),
        dict(a="svc", b="ev", la="r", lb="l", fa=0.5, fb=0.4, fin_b="nav", estilo="--", etiqueta="publica"),
        dict(a="cost", b="ev", la="t", lb="b", fb=0.3, fin_b="nav", estilo="--", etiqueta="escucha"),
        dict(a="ale", b="ev", la="t", lb="b", fb=0.75, fin_b="nav", estilo="--", etiqueta="escucha"),
        dict(a="mail", b="msj", la="t", lb="b", fb=0.3, fin_b="gen", estilo="--"),
        dict(a="wa", b="msj", la="t", lb="b", fb=0.75, fin_b="gen", estilo="--"),
    ]
    notas = [(2, 112, "Servicio OCR (Python): Estrategia y Adaptador"),
             (2, 51, "Backend Core (Java): Observador y Adaptador de mensajería")]
    f["patrones"] = G.clases(j("patrones"), c, rels, 115, notas=notas)

    # ---------------------------------------------------------- clases: identidad y acceso
    c = {
        "usu": dict(titulo="Usuario", attrs=["- id: UUID", "- email: String", "- nombre: String",
                                             "*- fotoUrl: String", "*- consentimientoEn: Instant",
                                             "*- recibeResumen: boolean"],
                    metodos=["+ negocios(): List<Membresia>", "+ exportarDatos(): Archivo", "+ eliminarCuenta()"]),
        "mem": dict(titulo="Membresia", attrs=["- id: UUID", "- rol: Rol"], metodos=["+ puede(permiso): boolean"]),
        "neg": dict(titulo="Negocio", attrs=["- id: UUID", "- nombre: String", "- tipoRubro: String",
                                             "- cuit: String", "- monedaDefecto: String", "*- plan: Plan",
                                             "*- umbralAumentoPct: BigDecimal", "*- resumenDiario: boolean",
                                             "*- alertaPrecio: boolean", "*- alertaMargen: boolean",
                                             "*- alertaStock: boolean"],
                    metodos=["+ habilita(funcion): boolean", "+ cantidadUsuarios(): int"]),
        "inv": dict(titulo="Invitacion", nuevo=True,
                    attrs=["- id: UUID", "- email: String", "- rol: Rol", "- token: String",
                           "- estado: EstadoInvitacion", "- venceEn: Instant"],
                    metodos=["+ aceptar(u: Usuario): Membresia", "+ vencida(): boolean"]),
        "rol": dict(titulo="Rol", estereotipo="enumeration", attrs=["DUENO", "ENCARGADO", "COCINERO"],
                    sin_vacios=True),
        "plan": dict(titulo="Plan", estereotipo="enumeration", attrs=["BASICO", "AVANZADO"], sin_vacios=True),
        "einv": dict(titulo="EstadoInvitacion", estereotipo="enumeration", nuevo=True,
                     attrs=["PENDIENTE", "ACEPTADA", "VENCIDA", "CANCELADA"], sin_vacios=True),
    }
    cols = [(2, 42, ["usu"]), (52, 34, ["mem", "rol"]), (94, 42, ["neg", "plan"]), (142, 30, ["inv", "einv"])]
    rels = [_r("usu", "mem", None, None, "1", "0..*", fa=0.3, fb=0.4),
            _r("mem", "neg", None, None, "0..*", "1", fa=0.4, fb=0.2),
            _r("neg", "inv", "comp", None, "1", "0..*", fa=0.25, fb=0.3)]
    f["c_ident"] = _fig_clases(j("c_ident"), c, cols, rels)

    # ---------------------------------------------------------- clases: compras, lectura y costeo
    c = {
        "prov": dict(titulo="Proveedor", attrs=["- id: UUID", "- razonSocial: String", "*- cuit: String",
                                                "- telefonoWhatsapp: String", "- emailPedidos: String",
                                                "*- rubro: String", "*- observaciones: String",
                                                "*- activo: boolean"],
                     metodos=["+ desactivar()", "+ ingredientes(): List"]),
        "ocr": dict(titulo="TareaOcr", attrs=["*- id: UUID", "*- tipoDocumento: String", "*- rutaArchivo: String",
                                              "*- estado: EstadoTarea", "*- intentos: int",
                                              "*- textoExtraido: String", "*- resultado: Json"],
                    metodos=["*+ reintentar(): boolean", "*+ finalizar(resultado)"]),
        "comp": dict(titulo="Comprobante", attrs=["- id: UUID", "*- tipo: TipoComprobante", "- numero: String",
                                                  "- fechaEmision: LocalDate", "- montoTotal: BigDecimal",
                                                  "*- estado: EstadoComprobante", "*- origen: String"],
                     metodos=["+ totalItems(): BigDecimal", "+ coincideTotal(): boolean", "+ confirmar(u: Usuario)",
                              "+ anular()"]),
        "item": dict(titulo="ItemComprobante", nuevo=True,
                     attrs=["- descripcion: String", "- cantidad: BigDecimal", "- unidad: UnidadMedida",
                            "- precioUnitario: BigDecimal", "- dudoso: boolean"],
                     metodos=["+ subtotal(): BigDecimal", "+ vincular(i: Ingrediente)"]),
        "ing": dict(titulo="Ingrediente", attrs=["- id: UUID", "- nombre: String", "*- categoria: CategoriaIngrediente",
                                                 "- unidadMedida: UnidadMedida",
                                                 "- costoUnitarioActual: BigDecimal", "- stockActual: BigDecimal",
                                                 "- stockMinimo: BigDecimal", "- stockDeseadoOptimo: BigDecimal"],
                    metodos=["+ actualizarCosto(precio, origen)", "+ variacion(): BigDecimal",
                             "+ stockBajo(): boolean", "+ cantidadASugerir(): BigDecimal"]),
        "hp": dict(titulo="PrecioHistorico", attrs=["- precioUnitario: BigDecimal", "- fechaRegistro: Instant",
                                                    "*- origen: OrigenPrecio", "*- anulado: boolean"],
                   metodos=[], sin_vacios=True),
        "plato": dict(titulo="Plato", attrs=["- id: UUID", "- nombre: String", "*- categoria: CategoriaPlato",
                                             "*- activo: boolean", "*- rutaFoto: String", "- rendimientoPorciones: int",
                                             "- costoBaseCalculado: BigDecimal", "- margenObjetivoPct: BigDecimal",
                                             "- precioVentaSugerido: BigDecimal", "*- precioCarta: BigDecimal"],
                      metodos=["+ recalcular()", "+ costoPorPorcion(): BigDecimal", "+ precioSugerido(): BigDecimal",
                               "+ margenReal(): BigDecimal", "+ enRiesgo(): boolean"]),
        "rec": dict(titulo="ItemReceta", attrs=["- cantidadBruta: BigDecimal", "- porcentajeMerma: BigDecimal",
                                                "*- unidad: UnidadMedida", "- costoCalculado: BigDecimal"],
                    metodos=["+ costo(): BigDecimal", "+ cantidadNeta(): BigDecimal"]),
        "hcp": dict(titulo="CostoPlatoHistorico", nuevo=True,
                    attrs=["- fecha: Instant", "- costoPorcion: BigDecimal", "- precioCarta: BigDecimal",
                           "- margenRealPct: BigDecimal"], metodos=[], sin_vacios=True),
    }
    cols = [(2, 36, ["prov", "ocr"]), (44, 37, ["comp", "item"]), (87, 37, ["ing", "hp"]),
            (131, 35, ["plato", "rec", "hcp"])]
    rels = [_r("comp", "prov", None, None, "0..*", "1", la="l", lb="r", fa=0.15, fb=0.15),
            _r("comp", "ocr", None, None, "0..1", "1", la="l", lb="r", fa=0.85, fb=0.3),
            _r("comp", "item", "comp", None, "1", "1..*", fa=0.4, fb=0.4),
            _r("item", "ing", None, None, "0..*", "0..1", la="r", lb="l", fa=0.3, fb=0.85),
            _r("ing", "hp", "comp", None, "1", "0..*", fa=0.4, fb=0.4),
            _r("plato", "rec", "comp", None, "1", "1..*", fa=0.4, fb=0.4),
            _r("rec", "ing", None, None, "0..*", "1", la="l", lb="r", fa=0.4, fb=0.45),
            _r("plato", "hcp", None, None, "1", "0..*", la="r", lb="r", fa=0.6, fb=0.5, medio=169.5),
            _r("prov", "ing", None, None, "0..*", "0..*", la="t", lb="t", fa=0.5, fb=0.5, etiqueta="provee",
               medio=None)]
    f["c_costeo"] = _fig_clases(j("c_costeo"), c, cols, rels, extra_top=7)
    # ---------------------------------------------------------- clases: inventario, pedidos y alertas
    c = {
        "ped": dict(titulo="Pedido", attrs=["- id: UUID", "- estado: EstadoPedido", "- canalEnvio: CanalEnvio",
                                            "- totalEstimado: BigDecimal", "*- fechaEntrega: LocalDate",
                                            "*- formaPago: FormaPago", "*- observaciones: String", "*- fechaEnvio: Instant",
                                            "*- fechaRecepcion: Instant"],
                    metodos=["+ sugerirItems()", "+ enviar(canal): String", "+ registrarRecepcion(c)",
                             "+ diferencias(): List<ItemPedido>"]),
        "ip": dict(titulo="ItemPedido", attrs=["- cantidadSolicitada: BigDecimal", "- cantidadRecibida: BigDecimal",
                                               "- precioUnitarioEstimado: BigDecimal"],
                   metodos=["+ subtotal(): BigDecimal", "+ diferencia(): BigDecimal"]),
        "prov": dict(titulo="Proveedor", resumida=True),
        "ing": dict(titulo="Ingrediente", resumida=True),
        "comp": dict(titulo="Comprobante", resumida=True),
        "mov": dict(titulo="MovimientoStock", attrs=["- tipo: TipoMovimiento", "- cantidad: BigDecimal",
                                                     "- stockResultante: BigDecimal", "- fecha: Instant",
                                                     "*- motivo: String"], metodos=[], sin_vacios=True),
        "ven": dict(titulo="Venta", nuevo=True, attrs=["- fecha: LocalDate", "- cantidad: int"],
                    metodos=["+ descontarStock(): List"]),
        "plato": dict(titulo="Plato", resumida=True),
        "ale": dict(titulo="Alerta", attrs=["- tipo: TipoAlerta", "- severidad: Severidad", "- titulo: String",
                                            "- mensaje: String", "- entidadTipo: String", "- entidadId: UUID",
                                            "- leida: boolean", "- resuelta: boolean"],
                    metodos=["+ marcarLeida()", "+ resolver()", "+ visiblePara(rol): boolean"]),
        "neg": dict(titulo="Negocio", resumida=True),
    }
    cols = [(2, 40, ["ped", "ip"]), (56, 26, ["prov", "ing", "comp"]), (96, 36, ["mov", "ven"]),
            (142, 30, ["plato", "ale", "neg"])]
    rels = [_r("ped", "prov", None, None, "0..*", "1", fa=0.1, fb=0.5),
            _r("ped", "ip", "comp", None, "1", "1..*", fa=0.4, fb=0.4),
            _r("ip", "ing", None, None, "0..*", "1", la="r", lb="l", fa=0.3, fb=0.5),
            _r("ped", "comp", None, None, "0..1", "0..*", la="r", lb="l", fa=0.85, fb=0.5),
            _r("mov", "ing", None, None, "0..*", "1", la="l", lb="r", fa=0.2, fb=0.5),
            _r("mov", "comp", None, None, "0..*", "0..1", la="l", lb="r", fa=0.75, fb=0.5),
            _r("mov", "ven", None, None, "0..*", "0..1", la="b", lb="t", fa=0.5, fb=0.5),
            _r("ven", "plato", None, None, "0..*", "1", la="r", lb="l", fa=0.4, fb=0.5),
            _r("ale", "neg", None, None, "0..*", "1", la="b", lb="t")]
    f["c_inv"] = _fig_clases(j("c_inv"), c, cols, rels)

    # ---------------------------------------------------------- tablas
    X, W = (2, 64.5, 127), 40
    f["t_ident"] = _fig_tablas(j("t_ident"), [
        (X[0], W, ["USUARIOS", "ALERTAS"]), (X[1], W, ["USUARIO_NEGOCIOS", "INVITACIONES", "INTENTOS_INGRESO"]),
        (X[2], W, ["NEGOCIOS"])], [
        _r("USUARIO_NEGOCIOS", "USUARIOS", "0..N", "1", la="l", lb="r", fa=0.5, fb=0.3),
        _r("USUARIO_NEGOCIOS", "NEGOCIOS", "0..N", "1", la="r", lb="l", fa=0.5, fb=0.25),
        _r("INVITACIONES", "NEGOCIOS", "0..N", "1", la="r", lb="l", fa=0.3, fb=0.75),
        _r("INVITACIONES", "USUARIOS", "0..N", "1", la="l", lb="r", fa=0.75, fb=0.8),
        _r("ALERTAS", "USUARIOS", "0..N", "0..1", la="t", lb="b"),
        _r("ALERTAS", "NEGOCIOS", "0..N", "1", la="b", lb="b", fa=0.5, fb=0.5, medio=3.5)])
    f["t_compras"] = _fig_tablas(j("t_compras"), [
        (X[0], W, ["PROVEEDORES", "TAREAS_OCR", "PEDIDOS_PROVEEDOR"]),
        (X[1], W, ["PROVEEDORES_INGREDIENTES", 8, "COMPROBANTES"]),
        (X[2], W, ["INGREDIENTES", "COMPROBANTE_ITEMS", "HISTORIAL_PRECIOS"])], [
        _r("PROVEEDORES_INGREDIENTES", "PROVEEDORES", "0..N", "1", la="l", lb="r", fa=0.5, fb=0.3),
        _r("PROVEEDORES_INGREDIENTES", "INGREDIENTES", "0..N", "1", la="r", lb="l", fa=0.5, fb=0.5),
        _r("COMPROBANTES", "PROVEEDORES", "0..N", "0..1", la="l", lb="r", fa=0.1, fb=0.8, medio=53),
        _r("COMPROBANTES", "TAREAS_OCR", "0..1", "0..1", la="l", lb="r", fa=0.4, fb=0.4, medio=53),
        _r("COMPROBANTES", "PEDIDOS_PROVEEDOR", "0..N", "0..1", la="l", lb="r", fa=0.85, fb=0.5, medio=53),
        _r("COMPROBANTE_ITEMS", "COMPROBANTES", "N", "1", la="l", lb="r", fa=0.3, fb=0.25, medio=116),
        _r("COMPROBANTE_ITEMS", "INGREDIENTES", "0..N", "0..1", la="t", lb="b"),
        _r("HISTORIAL_PRECIOS", "COMPROBANTES", "0..N", "0..1", la="l", lb="r", fa=0.3, fb=0.75, medio=116),
        _r("HISTORIAL_PRECIOS", "INGREDIENTES", "0..N", "1", la="r", lb="r", fa=0.3, fb=0.4, medio=171.5)],
        refs=("INGREDIENTES", "PEDIDOS_PROVEEDOR"), parciales={"INGREDIENTES": ("nombre", "costo_unitario_actual"),
                                                               "PEDIDOS_PROVEEDOR": ("estado",)})
    f["t_costeo"] = _fig_tablas(j("t_costeo"), [
        (X[0], W, ["PROVEEDORES", "PEDIDOS_PROVEEDOR", "PEDIDO_ITEMS"]),
        (X[1], W, ["INGREDIENTES", "MOVIMIENTOS_STOCK", "COMPROBANTES"]),
        (X[2], W, ["HISTORIAL_COSTOS_PLATO", "PLATOS", "PLATO_ITEMS", "VENTAS"])], [
        _r("PEDIDOS_PROVEEDOR", "PROVEEDORES", "0..N", "1", la="t", lb="b"),
        _r("PEDIDO_ITEMS", "PEDIDOS_PROVEEDOR", "N", "1", la="t", lb="b"),
        _r("PEDIDO_ITEMS", "INGREDIENTES", "0..N", "1", la="r", lb="l", fa=0.4, fb=0.6),
        _r("MOVIMIENTOS_STOCK", "INGREDIENTES", "0..N", "1", la="t", lb="b"),
        _r("MOVIMIENTOS_STOCK", "COMPROBANTES", "0..N", "0..1", la="b", lb="t"),
        _r("MOVIMIENTOS_STOCK", "VENTAS", "0..N", "0..1", la="r", lb="l", fa=0.6, fb=0.5, medio=111),
        _r("PLATO_ITEMS", "INGREDIENTES", "0..N", "1", la="l", lb="r", fa=0.4, fb=0.4, medio=119),
        _r("PLATO_ITEMS", "PLATOS", "N", "1", la="t", lb="b"),
        _r("VENTAS", "PLATOS", "0..N", "1", la="r", lb="r", fa=0.4, fb=0.5, medio=171.5),
        _r("HISTORIAL_COSTOS_PLATO", "PLATOS", "0..N", "1", la="b", lb="t")],
        refs=("PROVEEDORES", "COMPROBANTES"), parciales={"PROVEEDORES": ("razon_social",),
                                                         "COMPROBANTES": ("numero_comprobante",)})
    return f


# ====================================================================== documento
def _md(texto):
    """Convierte **negrita** de un texto plano en la lista de runs que usa DocScandalo."""
    partes = texto.split("**")
    return [(t, {"b": True} if i % 2 else {}) for i, t in enumerate(partes) if t]


def construir(DocScandalo):
    d = DocScandalo(etapa=ETAPA)
    R = Citador()
    _parrafo = d.parrafo
    d.parrafo = lambda c, **kw: _parrafo(_md(c) if isinstance(c, str) and "**" in c else c, **kw)
    carpeta = tempfile.mkdtemp(prefix="scandalo_dis_")
    F = _figuras(carpeta)
    nuevas = [k for k, v in TABLAS.items() if v[1]]

    # 1 -------------------------------------------------------------
    d.seccion("1. Introducción")
    d.parrafo("Dominio y requerimientos definió qué tiene que hacer Scandalo: 42 requisitos funcionales, 12 no "
              "funcionales, 31 casos de uso y las pantallas diseñadas en Figma. Esta etapa responde la pregunta "
              "siguiente: cómo se organiza por dentro el software para cumplirlos. El diseño traduce los requisitos "
              "en una estructura concreta de clases y de tablas, y fija las soluciones probadas, los patrones de "
              "diseño, que se usan para resolver los problemas que se repiten en este tipo de sistema.")
    d.parrafo("El documento tiene tres partes. Primero se presentan los patrones que intervienen en cada componente "
              "de la arquitectura elegida en Tecnología (aplicación web en Angular, backend en Java con Spring Boot, "
              "servicio de lectura en Python y base PostgreSQL en Supabase) y el problema que resuelve cada uno. "
              f"Después se muestra el diagrama de clases del dominio, en notación UML 2.5.1 {R.c('uml')}. Por "
              "último se presenta el diagrama de datos: el modelo físico de la base, que parte del diagrama de "
              "entidad-relación de la propuesta técnica del equipo y lo completa con lo que piden los requisitos, "
              "con un diccionario de datos y las reglas de integridad.")
    d.parrafo("Para que se vea qué aporta esta etapa, en todas las figuras **lo que se agrega o cambia respecto de "
              "la propuesta técnica aparece en verde oliva**: clases y tablas nuevas con el encabezado verde, y "
              "atributos y columnas nuevos en negrita verde. Lo demás conserva el diseño original del equipo.")

    # 2 -------------------------------------------------------------
    d.seccion("2. Patrones intervinientes")
    d.parrafo(f"Un patrón de diseño describe un problema que aparece una y otra vez y el núcleo de su solución, de "
              f"manera que pueda reutilizarse sin rehacer el razonamiento cada vez {R.c('gof')}. En las "
              f"aplicaciones empresariales, que manejan muchos datos persistentes, muchos usuarios a la vez y reglas "
              f"de negocio, los patrones se agrupan además según la capa en la que actúan {R.c('fowler_peaa')}. "
              "Scandalo combina las dos familias: patrones de arquitectura para ordenar las capas y patrones de "
              "objetos para resolver puntos concretos, como la elección del motor de lectura o el aviso de que "
              "cambió un costo.")

    d.subseccion("2.1 Arquitectura en capas")
    d.parrafo(f"El patrón principal es la arquitectura en capas {R.c('fowler_peaa')}: cada capa usa solo los "
              "servicios de la capa inferior y no conoce las superiores. La Figura 1 muestra cómo se aplica en "
              "Scandalo. La aplicación web se comunica con el Backend Core solo por la API REST con el token JWT de "
              "Supabase Auth; dentro del backend, los controladores reciben las solicitudes, los servicios aplican "
              "las reglas, el modelo de dominio hace los cálculos y los repositorios hablan con la base. El "
              "servicio de lectura en Python no recibe llamadas del backend: toma el trabajo de una tabla que "
              "funciona como cola.")
    d.figura(F["capas"], "Arquitectura en capas de Scandalo y patrones de cada componente.")
    d.parrafo("Esta separación responde al requisito de mantenibilidad (RNF-09): se puede cambiar la base, el "
              "proveedor de IA o una pantalla sin reescribir el resto. También ordena las pruebas: el cálculo de "
              "costos, que es el corazón del producto, se prueba en la capa de dominio sin levantar la base ni la "
              "interfaz.")

    d.subseccion("2.2 Patrones del Backend Core")
    d.vineta("La capa de servicio define, para cada caso de uso, una operación del sistema que coordina las "
             f"reglas y la transacción {R.c('fowler_peaa')}. Por ejemplo, ServicioComprobantes.confirmar() "
             "registra el comprobante, el historial de precios y el stock, y actualiza los costos (ID-3).",
             rotulo="Capa de servicio:")
    d.vineta("Las reglas de cálculo viven en las clases del dominio y no en los controladores ni en SQL: Plato "
             "sabe calcular su costo por porción, su precio sugerido y su margen real, e ItemReceta su costo y su "
             "cantidad neta, siempre con BigDecimal (PC-3, RNF-11).", rotulo="Modelo de dominio:")
    d.vineta("La API nunca devuelve las clases del dominio, sino objetos de transferencia armados para cada "
             f"pantalla {R.c('fowler_peaa')}. Así el Cocinero recibe la receta sin costos ni precios (PC-7) y no "
             "viajan datos de más.", rotulo="Objeto de transferencia (DTO):")
    d.vineta(f"Un repositorio por agregado encapsula las consultas SQL hechas con JDBC {R.c('fowler_peaa')}. "
             "Cada método recibe el negocio activo y lo agrega como condición, de modo que ninguna consulta puede "
             "olvidar el filtro por negocio.", rotulo="Repositorio:")
    d.vineta("Confirmar o anular un comprobante toca cinco tablas; si una parte falla no puede quedar la mitad "
             "hecha. Esas operaciones se ejecutan en una única transacción de la base, que se confirma o se "
             "deshace completa (ID-3, ID-5).", rotulo="Unidad de trabajo (transacción):")
    d.vineta("Cuando cambia el costo de un ingrediente, el servicio de comprobantes publica un evento y los "
             "servicios de costeo y de alertas lo escuchan. Spring ofrece este mecanismo de eventos, que su "
             f"documentación presenta como el patrón Observador estándar {R.c('spring_eventos')}; el patrón lo "
             f"describen Gamma et al. {R.n('gof')}. El módulo de comprobantes no necesita conocer a los que reaccionan "
             "(PC-4, AN-1).", rotulo="Observador:")
    d.vineta("El envío de pedidos se hace a través de una interfaz CanalMensajeria con dos implementaciones, "
             "correo (Brevo) y enlace de WhatsApp. Cambiar de proveedor de correo, una dependencia externa "
             "identificada como riesgo R4, solo requiere una clase nueva.", rotulo="Adaptador de mensajería:")

    d.subseccion("2.3 Patrones del servicio de lectura")
    d.parrafo("La Figura 2 muestra las clases de los patrones de objetos que se usan en el servicio de lectura y "
              "en el Backend Core. Las flechas punteadas con triángulo indican que una clase implementa una "
              "interfaz; las flechas punteadas abiertas, que una clase publica o escucha un evento.")
    d.figura(F["patrones"], "Clases de los patrones Estrategia, Adaptador y Observador.", ancho_pt=470)
    d.vineta("El backend produce una tarea por archivo en la tabla TAREAS_OCR y el servicio en Python la "
             "consume. Para que dos instancias del servicio no tomen la misma tarea, se la reserva con SELECT … "
             "FOR UPDATE SKIP LOCKED, que la documentación de PostgreSQL indica para evitar la contención entre "
             f"varios consumidores de una tabla usada como cola {R.c('pg_select')}. Si la lectura falla, la tarea "
             "vuelve a quedar pendiente hasta 3 intentos (ID-2). Esta decisión evita sumar un servicio de colas al "
             "presupuesto de Costos.", rotulo="Productor-consumidor con cola en tabla:")
    d.vineta(f"La interfaz ExtractorTexto tiene dos estrategias intercambiables {R.c('gof')}: ExtractorPdf "
             "(pdfminer.six) para los PDF con texto y ExtractorImagen (docTR) para fotos y escaneos. El procesador "
             "elige una según el archivo; si en el futuro conviene otro motor, se agrega una estrategia nueva sin "
             "tocar el resto (control del riesgo R1).", rotulo="Estrategia:")
    d.vineta("Los tres agentes de IA de Tecnología (validador, identificador y monitor) se usan a través de la "
             "interfaz AsistenteIA; DeepSeekAdapter traduce esas llamadas a la API de DeepSeek. Cambiar de "
             "proveedor de IA, si sube el precio o falla el servicio (R4), es escribir otro adaptador. El "
             "adaptador recibe solo texto, nunca imágenes (RNF-06).", rotulo="Adaptador:")

    d.subseccion("2.4 Multicliente por columna")
    d.parrafo("Todos los negocios comparten una misma base de datos y cada tabla principal lleva la columna "
              "negocio_id. Es el modelo de base multicliente compartida, en el que cada tabla tiene una columna "
              f"que identifica al inquilino {R.c('ms_multitenant')}. Frente a una base por negocio, es el único "
              "modelo compatible con un solo proyecto de Supabase, que es lo presupuestado en Costos, y escala sin "
              "cambios a los 200 locales del escenario realista (RNF-10). El aislamiento lo garantiza el backend: "
              "el negocio activo sale de la membresía del usuario autenticado, nunca de un dato que mande la "
              "aplicación web sin validar (RNF-05). Las tablas de renglones (ítems de comprobantes, recetas y "
              "pedidos) heredan el negocio de su cabecera.")

    d.subseccion("2.5 Patrones de la aplicación web")
    d.parrafo("Angular organiza la interfaz en componentes, cada uno con su vista y su lógica de presentación. Las "
              "llamadas a la API se concentran en servicios que se inyectan en los componentes; la inyección de "
              f"dependencias es el patrón que Angular usa para compartir ese código {R.c('angular_di')}. Sobre "
              "esa base se agregan un interceptor, que adjunta el JWT a cada solicitud y redirige al ingreso si la "
              "sesión venció, y guardas de ruta, que ocultan las pantallas que el rol o el plan no habilitan "
              "(SG-8, AN-5). Las guardas mejoran la experiencia, pero no reemplazan el control del backend, que "
              "vuelve a verificar rol y plan en cada solicitud.")

    d.subseccion("2.6 Resumen de patrones")
    d.parrafo("La tabla siguiente resume los patrones, dónde se aplican y qué requisito o riesgo atienden.")
    d.tabla(["Patrón", "Dónde", "Problema que resuelve", "Requisito o riesgo"],
            [list(p) for p in PATRONES], [24, 16, 44, 16])

    # 3 -------------------------------------------------------------
    d.seccion("3. Diagrama de clases")
    d.parrafo("El diagrama de clases muestra las clases del dominio de Scandalo, sus atributos, sus operaciones "
              f"principales y cómo se relacionan {R.c('uml')}. Corresponde al modelo de dominio del Backend Core y "
              "toma los nombres del diagrama de objetos de Dominio y requerimientos. Para que entre en la página, "
              "se divide en tres figuras, una por área. Las clases que aparecen en más de una figura se repiten "
              "resumidas, solo con su nombre.")
    d.subseccion("3.1 Criterios")
    d.vineta("Los montos, cantidades y porcentajes son BigDecimal, para calcular con decimales exactos (RNF-11); "
             "las fechas usan LocalDate (día) o Instant (momento exacto).", rotulo="Tipos:")
    d.vineta("Los valores cerrados (roles, planes, estados, tipos) son enumeraciones, que se listan en la sección "
             "3.5.", rotulo="Enumeraciones:")
    d.vineta("El rombo negro indica composición: los renglones de un comprobante, de una receta o de un pedido no "
             "existen sin su cabecera y se borran con ella.", rotulo="Composición:")
    d.vineta("La clase Usuario no guarda la contraseña: la administra Supabase Auth (RNF-05). El atributo "
             "negocio de cada clase se omite en los diagramas porque todas pertenecen a un negocio (sección 2.4).",
             rotulo="Omisiones:")
    d.subseccion("3.2 Identidad, negocio y acceso")
    d.parrafo("Un usuario puede pertenecer a varios negocios y en cada uno tiene un rol (SG-5): por eso la relación "
              "entre Usuario y Negocio pasa por la clase Membresia, que decide qué puede hacer cada uno. Invitacion "
              "es nueva: guarda el correo y el rol ofrecidos hasta que la persona acepta o la invitación vence.")
    d.figura(F["c_ident"], "Diagrama de clases: identidad, negocio y acceso.")
    d.subseccion("3.3 Compras, lectura de comprobantes y costeo")
    d.parrafo("Es el núcleo del producto. Una TareaOcr lee un archivo y produce un Comprobante con sus ítems; al "
              "revisarlo, cada ItemComprobante se vincula a un Ingrediente. Al confirmar, el Ingrediente actualiza "
              "su costo y guarda un PrecioHistorico; los platos que lo usan, a través de sus ItemReceta, se "
              "recalculan y dejan un CostoPlatoHistorico. Plato suma precioCarta, el atributo que faltaba para "
              "calcular el margen real.")
    d.figura(F["c_costeo"], "Diagrama de clases: compras, lectura de comprobantes y costeo.", ancho_pt=455)
    d.parrafo("Con los datos de ejemplo de las pantallas, la milanesa napolitana tiene nueve ItemReceta que suman "
              "un costo de $3.820. Con un margen objetivo del 65%, precioSugerido() devuelve $3.820 ÷ (1 − 0,65) = "
              "$10.914; con un precio de carta de $12.500, margenReal() devuelve 69,4% y enRiesgo() es falso.")
    d.subseccion("3.4 Inventario, pedidos y alertas")
    d.parrafo("Estas clases corresponden en su mayoría al plan avanzado. Un Pedido arma sus ítems con la cantidad "
              "que sugiere cada Ingrediente (stock deseado menos stock actual) y, al recibirse, queda vinculado al "
              "comprobante que lo completa. Cada cambio de stock es un MovimientoStock que apunta a su origen: un "
              "comprobante, una Venta o un ajuste con motivo (RNF-12). Alerta guarda el tipo y el identificador de "
              "la entidad que la originó, por eso no tiene una asociación fija con una sola clase.")
    d.figura(F["c_inv"], "Diagrama de clases: inventario, pedidos y alertas.")
    d.subseccion("3.5 Responsabilidades y enumeraciones")
    d.parrafo("La tabla siguiente resume qué hace cada clase principal y qué requisitos cubre.")
    d.tabla(["Clase", "Responsabilidad", "Operaciones principales", "Requisitos"],
            [list(r) for r in RESPONSABILIDADES], [17, 34, 33, 16])
    d.parrafo("Las enumeraciones se guardan en la base como texto, con una restricción que admite solo sus "
              "valores:")
    d.tabla(["Enumeración", "Valores"], [[n, ", ".join(v)] for n, v in ENUMS], [24, 76], junta=True)

    # 4 -------------------------------------------------------------
    d.seccion("4. Diagrama de datos")
    d.parrafo(f"El modelo de entidad-relación representa los datos como entidades y relaciones entre ellas "
              f"{R.c('chen')}. La propuesta técnica del equipo ya tenía un diagrama de entidad-relación con 15 "
              "tablas agrupadas en seis áreas: identidad y acceso, costeo, compras y proveedores, inventario y "
              "reabastecimiento, notificaciones y procesamiento OCR. Esta sección lo lleva al modelo físico de "
              f"PostgreSQL y lo completa: el resultado tiene {len(TABLAS)} tablas, {len(nuevas)} de ellas nuevas.")
    d.subseccion("4.1 Criterios del modelo físico")
    d.vineta("Todas las claves primarias son uuid, como en la propuesta. Se pueden generar sin consultar la base y "
             "no revelan cuántos registros hay.", rotulo="Claves:")
    d.vineta("Montos numeric(14,2), cantidades numeric(12,3) y porcentajes numeric(5,2), que se leen como "
             "BigDecimal sin pérdida (RNF-11). Fechas y horas en timestamptz, para no depender de la zona horaria "
             "del servidor.", rotulo="Tipos:")
    d.vineta("Los estados y tipos son varchar con una restricción CHECK que admite solo los valores de la "
             "enumeración. Se prefiere a los tipos enumerados de PostgreSQL porque agregar un valor no requiere "
             "migrar el tipo.", rotulo="Valores cerrados:")
    d.vineta("Cada tabla principal tiene negocio_id (sección 2.4). Para no cargar los diagramas, esas claves "
             "foráneas hacia NEGOCIOS y las de auditoría hacia USUARIOS (quién confirmó, quién creó) no se dibujan "
             "salvo en la Figura 6.", rotulo="Negocio y auditoría:")
    d.vineta("Las relaciones usan la notación de pata de gallo: la raya indica uno, el círculo indica que puede no "
             "haber ninguno y el tridente indica muchos. Las tablas con borde punteado pertenecen a otra figura y "
             "aparecen solo como referencia.", rotulo="Notación:")
    d.subseccion("4.2 Identidad, acceso y notificaciones")
    d.parrafo("USUARIO_NEGOCIOS resuelve la relación muchos a muchos entre usuarios y negocios, con el rol de cada "
              "membresía. INVITACIONES guarda el token del enlace de invitación, su vencimiento y quién la envió. "
              "ALERTAS mantiene la estructura de la propuesta; el usuario es opcional y, cuando falta, la alerta es "
              "para todos los roles que pueden verla según AN-5. INTENTOS_INGRESO es una tabla técnica, sin clase "
              "de dominio: cuenta los intentos fallidos de ingreso por correo para cumplir el bloqueo de SG-3.1.")
    d.figura(F["t_ident"], "Diagrama de datos: identidad, acceso y notificaciones.")
    d.subseccion("4.3 Compras, proveedores y lectura de comprobantes")
    d.parrafo("La tabla FACTURAS pasa a llamarse COMPROBANTES porque también guarda remitos (ID-1), y suma el tipo, "
              "el estado del ciclo de revisión, el archivo original y la tarea de lectura que lo produjo. "
              "COMPROBANTE_ITEMS guarda cada renglón leído hasta que se vincula a un ingrediente. TAREAS_OCR, que "
              "en la propuesta no tenía columnas, queda definida como la cola de la sección 2.3.")
    d.figura(F["t_compras"], "Diagrama de datos: compras, proveedores y lectura de comprobantes.")
    d.subseccion("4.4 Costeo, inventario y pedidos")
    d.parrafo("INGREDIENTES y PLATOS suman la categoría con la que se filtran en pantalla, con una lista cerrada "
              "de valores, igual para todos los negocios. PLATOS guarda además si está activo y la ruta de su foto, "
              "que se almacena en un bucket privado como los comprobantes. PEDIDOS_PROVEEDOR incorpora la fecha de "
              "entrega, la forma de pago y las observaciones que viajan en el mensaje. También suman PLATOS el "
              "precio_carta y PLATO_ITEMS la unidad del renglón, para convertir entre gramos y "
              "kilogramos (IN-7). HISTORIAL_COSTOS_PLATO guarda una fila por recálculo y alimenta el reporte de "
              "evolución (RD-2). VENTAS registra lo vendido en el día, que genera las salidas de stock.")
    d.figura(F["t_costeo"], "Diagrama de datos: costeo, inventario y pedidos.")
    d.subseccion("4.5 Cambios respecto de la propuesta técnica")
    d.parrafo("La tabla siguiente justifica cada cambio con el requisito que lo pide.")
    d.tabla(["Cambio", "Motivo", "Requisito"], [list(c) for c in CAMBIOS], [30, 54, 16])
    d.subseccion("4.6 Diccionario de datos")
    d.parrafo("El diccionario resume el contenido de cada tabla y sus restricciones principales, ordenadas por "
              "área: identidad y acceso, notificaciones, procesamiento OCR, compras y proveedores, costeo e "
              "inventario y reabastecimiento. Las columnas y sus tipos están en las figuras 6 a 8.")
    filas = []
    for area in AREAS:
        for k, (a, _, _, cont, restr) in TABLAS.items():
            if a == area:
                filas.append([k, cont, restr])
    d.tabla(["Tabla", "Contenido", "Claves y restricciones"], filas, [32, 28, 40])
    d.subseccion("4.7 Integridad y rendimiento")
    d.vineta("Las claves foráneas impiden borrar lo que está en uso: no se elimina un ingrediente que está en una "
             "receta ni un proveedor con comprobantes (IN-1, PP-1). Solo los renglones se borran en cascada con "
             "su cabecera.", rotulo="Claves foráneas:")
    d.vineta("Un índice único parcial sobre (negocio_id, proveedor_id, tipo, numero_comprobante), limitado a los "
             "comprobantes confirmados, rechaza la confirmación de un comprobante repetido (ID-3.1), aunque se "
             "haya subido dos veces.", rotulo="Comprobantes repetidos:")
    d.vineta("Los rangos de los requisitos se controlan también en la base: margen objetivo entre 0 y 95, merma "
             "entre 0 y 99, cantidad bruta y rendimiento mayores que cero, intentos de lectura hasta 3.",
             rotulo="Restricciones CHECK:")
    d.vineta("Cada tabla principal tiene un índice que empieza por negocio_id, porque todas las consultas filtran "
             "por negocio; TAREAS_OCR tiene uno por (estado, created_at) para tomar la tarea pendiente más "
             "antigua. Con eso se apunta a los tiempos de RNF-01 y RNF-02.", rotulo="Índices:")
    d.vineta("Los costos y el stock vigentes se guardan en INGREDIENTES y PLATOS para leerlos rápido, pero siempre "
             "pueden reconstruirse desde HISTORIAL_PRECIOS y MOVIMIENTOS_STOCK, que solo agregan filas (RNF-12).",
             rotulo="Trazabilidad:")
    d.vineta("Supabase permite leer y escribir por su API pública cualquier tabla que no tenga Row Level Security "
             f"(RLS) {R.c('supa_rls')}. Por eso las {len(TABLAS)} tablas tienen RLS activado y ninguna política: "
             "desde el navegador no se accede a ninguna. El Backend Core se conecta con un rol propio de "
             "PostgreSQL que saltea RLS, y el aislamiento por negocio sigue a su cargo (sección 2.4).",
             rotulo="Row Level Security:")

    # 5 -------------------------------------------------------------
    d.seccion("5. Conclusión")
    d.parrafo("El diseño deja definido cómo se construye Scandalo. La arquitectura en capas, con una capa de "
              "servicio, repositorios y DTO, ordena el Backend Core; los patrones Estrategia y Adaptador dejan "
              "reemplazables el motor de lectura y el proveedor de IA, que son los riesgos R1 y R4; la cola en "
              "tabla procesa los comprobantes sin sumar servicios al presupuesto de Costos, y el modelo "
              "multicliente por columna aísla los datos de cada negocio en una sola base, como pide la seguridad "
              "acordada en Responsabilidad legal.")
    d.parrafo(f"El diagrama de clases y el diagrama de datos son coherentes entre sí y con Dominio y "
              f"requerimientos: cada requisito funcional tiene dónde guardarse. Para eso se completó el "
              f"diagrama de entidad-relación de la propuesta técnica con {len(nuevas)} tablas nuevas, las columnas "
              "de la cola de lectura y el precio de carta, entre otros cambios justificados uno por uno. La etapa "
              "siguiente, Arquitectura, toma estas clases y tablas para armar los diagramas de componentes y de "
              "despliegue y el plan de pruebas, que incluye las pruebas automatizadas del cálculo de costos.")

    d.referencias(R.lista())
    return d
