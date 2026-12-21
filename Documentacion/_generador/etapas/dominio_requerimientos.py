"""Dominio y requerimientos - Scandalo (cap. 12, primera etapa de la Parte 2).

Decisiones del usuario (2026-12-09):
- Roles por negocio: Dueño, Encargado y Cocinero (rol guardado en USUARIO_NEGOCIOS).
- Planes por funciones: el básico incluye carga de comprobantes con OCR e IA, ingredientes, platos y costeo, alertas
  y dashboard; el avanzado suma pedidos a proveedores, control de stock, reportes históricos y varios usuarios.
- Inicio de sesión con correo y contraseña o con una cuenta de Google (Supabase Auth).
- Diagramas: casos de uso de todo el sistema; especificación detallada, secuencia y comunicación de los casos
  principales; mock-ups de Figma; diagrama de objetos. Se dibujan con diagramas.py (matplotlib).

Fuentes internas: propuesta técnica (DER, flujo de ingesta), Tecnología (módulos y capas), Análisis de riesgos (R1 a
R5), Responsabilidad legal (Ley 25.326) y el prototipo (datos de ejemplo de la pizzería).
"""

import os
import tempfile

import diagramas as G
import pantallas
from referencias import Citador

ETAPA = "Dominio y requerimientos"
CARPETA = "Parte 2/2.1 Dominio y requerimientos"
ARCHIVO = "Dominio y requerimientos - Scandalo"

B = {"b": True}
OL = {"b": True, "color": "3D4400"}

# ------------------------------------------------------------------ módulos (mismos nombres que Tecnología)
MODULOS = [
    ("SG", "Seguridad y cuentas", "Registro, inicio de sesión (correo o Google), alta del negocio, usuarios y roles, "
                                  "perfil y baja de la cuenta.", "Ambos (usuarios adicionales: avanzado)"),
    ("ID", "Ingesta de documentos", "Carga de facturas y remitos por foto o PDF, lectura con OCR e IA, revisión y "
                                    "confirmación, carga manual y listado de comprobantes.", "Ambos"),
    ("PP", "Proveedores y Pedidos", "Alta de proveedores e ingredientes que provee cada uno; armado, envío y "
                                    "recepción de pedidos.", "Proveedores: ambos. Pedidos: avanzado"),
    ("IN", "Ingredientes", "Costo unitario vigente, historial de precios, stock, ventas del día y mermas.",
     "Costos e historial: ambos. Stock: avanzado"),
    ("PC", "Platos y costeo", "Recetas (escandallos), cálculo del costo, el margen y el precio sugerido, precio de "
                              "carta e importación de la carta desde un menú.", "Ambos"),
    ("AN", "Alertas y Notificaciones", "Avisos por aumento de precio, margen en riesgo, stock bajo y comprobantes "
                                       "por revisar; resumen diario por correo.", "Ambos (stock bajo: avanzado)"),
    ("RD", "Reportes y Dashboard", "Indicadores del negocio, evolución de costos y márgenes, compras por proveedor "
                                   "y exportación.", "Dashboard: ambos. Reportes: avanzado"),
]

# ------------------------------------------------------------------ requisitos funcionales
RF = {
    "SG": [
        ("SG-1", "Registro",
         "El sistema deberá permitir crear una cuenta con correo electrónico y contraseña (mínimo 8 caracteres, con "
         "letras y números) o con una cuenta de Google. En ambos casos el usuario deberá aceptar de forma expresa los "
         "Términos y Condiciones y la Política de Privacidad.\n"
         "SG-1.1 Con correo: se enviará un correo de verificación y la cuenta quedará pendiente hasta confirmarlo.\n"
         "SG-1.2 Con Google: se importarán solo el nombre, el correo y la foto de perfil.\n"
         "SG-1.3 Correo ya registrado: mensaje “Ya existe una cuenta con ese correo. Iniciá sesión o recuperá tu "
         "contraseña.”\n"
         "SG-1.4 Error con Google (permiso no concedido o falla de conexión): mensaje “No pudimos ingresar con "
         "Google. Intentá nuevamente.”"),
        ("SG-2", "Alta del negocio",
         "En el primer ingreso, el sistema deberá pedir los datos del negocio: nombre (obligatorio), rubro "
         "(restaurante, bar, cafetería, rotisería, food truck, viandas u otro), CUIT (opcional, validado con su "
         "dígito verificador), moneda (pesos argentinos por defecto) y plan (básico o avanzado). Quien lo crea "
         "queda con el rol Dueño."),
        ("SG-3", "Inicio de sesión",
         "El sistema deberá permitir ingresar con correo y contraseña o con Google, y mantener la sesión iniciada en "
         "el dispositivo hasta que el usuario la cierre.\n"
         "SG-3.1 Datos incorrectos: mensaje “Correo o contraseña incorrectos.” Después de 5 intentos fallidos "
         "seguidos, el ingreso se bloquea por 15 minutos.\n"
         "SG-3.2 Cuenta sin verificar: mensaje con la opción de reenviar el correo de verificación."),
        ("SG-4", "Recuperación de contraseña",
         "El sistema deberá enviar al correo registrado un enlace para definir una contraseña nueva, válido por "
         "una hora."),
        ("SG-5", "Selección de negocio",
         "Si el usuario pertenece a más de un negocio, el sistema deberá mostrar la lista para elegir con cuál "
         "trabajar. Todas las operaciones posteriores se filtran por el negocio elegido y por el rol que el usuario "
         "tiene en él."),
        ("SG-6", "Usuarios del negocio (plan avanzado)",
         "El Dueño podrá invitar usuarios por correo con el rol Encargado o Cocinero, cambiarles el rol o quitarles "
         "el acceso. La invitación vence a los 7 días. El plan avanzado admite hasta 5 usuarios por local. Un "
         "negocio siempre debe tener al menos un Dueño."),
        ("SG-7", "Perfil y baja de la cuenta",
         "El sistema deberá permitir modificar el nombre y la contraseña, descargar los datos personales y eliminar "
         "la cuenta (derechos de acceso y supresión de la Ley 25.326). Si el usuario es el único Dueño de un "
         "negocio, antes deberá eliminar el negocio o asignar otro Dueño."),
        ("SG-8", "Plan del negocio",
         "El sistema deberá mostrar el plan vigente y habilitar o bloquear las funciones del plan avanzado "
         "(sección 6.3). Si el negocio pasa al plan básico, los datos de stock, pedidos y reportes se conservan, "
         "pero quedan solo para consulta."),
        ("SG-9", "Cierre de sesión", "El sistema deberá permitir cerrar la sesión desde cualquier pantalla."),
    ],
    "ID": [
        ("ID-1", "Carga de comprobante",
         "El sistema deberá permitir subir facturas y remitos como foto (desde la cámara del celular) o como "
         "archivo JPG, PNG o PDF, de hasta 10 MB cada uno y hasta 10 archivos por carga.\n"
         "ID-1.1 Formato o tamaño no admitido: mensaje “El archivo debe ser JPG, PNG o PDF de hasta 10 MB.”\n"
         "ID-1.2 Carga correcta: el comprobante queda “En proceso” y el usuario puede seguir usando la aplicación."),
        ("ID-2", "Procesamiento automático",
         "Por cada archivo, el sistema deberá registrar una tarea de lectura y procesarla en segundo plano: si es un "
         "PDF nativo extrae el texto con pdfminer.six; si es una imagen o un PDF escaneado, lo reconoce con docTR. "
         "Con el texto (nunca con la imagen), la IA valida que se trate de una factura o un remito e identifica "
         "proveedor, CUIT, número, fecha, ítems (descripción, cantidad, unidad y precio unitario) y total.\n"
         "ID-2.1 Documento no válido: queda marcado “No parece una factura ni un remito”; el usuario puede "
         "descartarlo o cargarlo a mano.\n"
         "ID-2.2 Error de lectura o servicio de IA no disponible: el sistema reintenta hasta 3 veces; si sigue "
         "fallando, avisa y ofrece la carga manual (ID-4)."),
        ("ID-3", "Revisión y confirmación",
         "El sistema deberá mostrar el comprobante junto a los datos extraídos, resaltando los campos dudosos, y "
         "permitir corregirlos. Cada ítem se vincula a un ingrediente existente (con una sugerencia según el nombre "
         "y las compras anteriores al mismo proveedor) o a uno nuevo. Ningún dato modifica costos ni stock sin la "
         "confirmación del usuario. Al confirmar, en una sola operación:\n"
         "• registra el comprobante y el historial de precios (solo facturas);\n"
         "• actualiza el costo unitario de los ingredientes;\n"
         "• registra la entrada de stock (plan avanzado);\n"
         "• recalcula los platos afectados (PC-4) y evalúa las alertas (AN-1).\n"
         "ID-3.1 Comprobante repetido (mismo proveedor y número): mensaje “Este comprobante ya fue cargado el "
         "dd/mm/aaaa” y no se permite confirmar.\n"
         "ID-3.2 El total no coincide con la suma de los ítems: aviso, que no impide confirmar."),
        ("ID-4", "Carga manual",
         "El sistema deberá permitir registrar una factura o un remito completando un formulario, sin archivo."),
        ("ID-5", "Listado de comprobantes",
         "El sistema deberá listar los comprobantes con filtros por fecha, proveedor y estado (en proceso, por "
         "revisar, confirmado, con error, anulado), y mostrar su detalle y el archivo original. Anular un "
         "comprobante confirmado revierte la entrada de stock y vuelve al costo anterior del ingrediente."),
    ],
    "PP": [
        ("PP-1", "Proveedores",
         "El sistema deberá permitir dar de alta, modificar y desactivar proveedores con razón social, CUIT, "
         "teléfono de WhatsApp, correo para pedidos, rubro y observaciones (los dos últimos, opcionales). También se crean desde la revisión de un comprobante. Un "
         "proveedor con comprobantes no se elimina: se desactiva."),
        ("PP-2", "Ingredientes por proveedor",
         "El sistema deberá registrar qué ingredientes provee cada proveedor; la relación se completa sola al "
         "confirmar comprobantes y también puede editarse."),
        ("PP-3", "Armado de pedido (plan avanzado)",
         "El sistema deberá sugerir, para el proveedor elegido, los ingredientes con stock por debajo del mínimo y "
         "una cantidad igual al stock deseado menos el actual, con el último precio pagado como precio estimado. El "
         "usuario puede agregar, quitar o modificar ítems, e indicar la fecha de entrega, la forma de pago (efectivo, "
         "transferencia, cuenta corriente u otra) y observaciones, que son opcionales. El pedido queda en estado "
         "Borrador."),
        ("PP-4", "Envío de pedido (plan avanzado)",
         "El sistema deberá enviar el pedido por WhatsApp (abre un enlace wa.me con el mensaje armado, que el "
         "usuario envía desde su propia cuenta) o por correo al proveedor. El mensaje incluye los ítems y, si se "
         "cargaron, la entrega, la forma de pago y las observaciones. El pedido pasa a Enviado con la fecha y "
         "el canal.\n"
         "PP-4.1 Proveedor sin teléfono o sin correo: se pide completar el dato antes de enviar.\n"
         "PP-4.2 Falla el envío del correo: mensaje “No pudimos enviar el correo. Probá de nuevo o usá WhatsApp.” "
         "y el pedido sigue en Borrador."),
        ("PP-5", "Recepción (plan avanzado)",
         "Al confirmar el remito o la factura de un pedido, el sistema deberá registrar las cantidades recibidas, "
         "mostrar las diferencias con lo pedido y pasar el pedido a Completado."),
    ],
    "IN": [
        ("IN-1", "Ingredientes",
         "El sistema deberá permitir dar de alta, modificar y eliminar ingredientes con nombre, categoría (carnes, "
         "pescados, lácteos, verduras, huevos, aceites, despensa, bebidas u otros), unidad de medida (kg, g, L, ml "
         "o unidad), costo unitario, stock mínimo y stock deseado. Un ingrediente usado en algún plato "
         "no se elimina: se avisa en qué platos está. El listado se filtra por categoría; si no se elige una, queda "
         "en otros."),
        ("IN-2", "Costo unitario vigente",
         "El costo unitario deberá actualizarse con el último precio de cada factura confirmada. Si el usuario lo "
         "modifica a mano, el cambio queda en el historial como ajuste manual."),
        ("IN-3", "Historial de precios",
         "El sistema deberá mostrar, por ingrediente, la evolución del precio en una tabla y un gráfico, con la "
         "variación porcentual y el proveedor de cada compra."),
        ("IN-4", "Stock (plan avanzado)",
         "El stock actual deberá actualizarse con cada movimiento: entrada por compra, salida por venta y ajuste por "
         "merma o recuento, guardando el stock resultante."),
        ("IN-5", "Ventas del día (plan avanzado)",
         "El sistema deberá permitir registrar cuántas unidades de cada plato se vendieron en el día y descontar del "
         "stock la cantidad bruta de cada ingrediente de la receta."),
        ("IN-6", "Ajustes y mermas (plan avanzado)",
         "El sistema deberá permitir registrar pérdidas (vencimiento, rotura u otras) y recuentos físicos, con su "
         "motivo."),
        ("IN-7", "Conversión de unidades",
         "El sistema deberá convertir automáticamente entre g y kg y entre ml y L cuando la unidad de la receta o del "
         "comprobante difiere de la del ingrediente."),
    ],
    "PC": [
        ("PC-1", "Platos",
         "El sistema deberá permitir dar de alta, modificar y eliminar platos con nombre, categoría (entradas, platos "
         "principales, guarniciones, postres, bebidas u otros), rendimiento en porciones, margen objetivo (entre 0% "
         "y 95%), precio de carta (opcional) y foto (opcional, JPG o PNG de hasta 10 MB). Un plato puede marcarse "
         "como inactivo cuando sale de la carta: conserva su receta y su historial, pero no genera alertas ni se "
         "ofrece en las ventas del día. El listado se filtra por categoría."),
        ("PC-2", "Escandallo",
         "El sistema deberá permitir armar la receta agregando ingredientes con su cantidad bruta (mayor que cero) y "
         "el porcentaje de merma (entre 0% y 99%), y mostrar el costo de cada ítem mientras se carga."),
        ("PC-3", "Cálculo del costo y del precio",
         "El sistema deberá calcular, con aritmética decimal exacta y redondeo final a dos decimales:\n"
         "• costo del ítem = cantidad bruta × costo unitario vigente;\n"
         "• costo del plato = suma de los ítems; costo por porción = costo del plato ÷ rendimiento;\n"
         "• precio sugerido = costo por porción ÷ (1 − margen objetivo);\n"
         "• margen real = (precio de carta − costo por porción) ÷ precio de carta;\n"
         "• cantidad neta = cantidad bruta × (1 − merma), como dato informativo del rendimiento."),
        ("PC-4", "Recálculo automático",
         "Cuando cambia el costo de un ingrediente, el sistema deberá recalcular todos los platos que lo usan y "
         "evaluar sus márgenes (AN-1)."),
        ("PC-5", "Fijación del precio de carta",
         "El Dueño podrá adoptar el precio sugerido como precio de carta o fijar otro; el sistema mostrará el margen "
         "real resultante."),
        ("PC-6", "Importar la carta desde un menú",
         "El sistema deberá permitir subir una foto o un PDF del menú del local; la IA extrae los nombres y precios "
         "de los platos y, después de la revisión del usuario, se crean los platos con su precio de carta y sin "
         "receta, para completarla."),
        ("PC-7", "Consulta de recetas",
         "El sistema deberá mostrar al Cocinero los ingredientes y las cantidades de cada receta, sin costos ni "
         "precios."),
    ],
    "AN": [
        ("AN-1", "Generación de alertas",
         "El sistema deberá generar alertas de cuatro tipos:\n"
         "• Aumento de precio: advertencia si el costo de un ingrediente sube un 5% o más respecto del anterior "
         "(umbral configurable); crítica si sube el triple del umbral.\n"
         "• Margen en riesgo: advertencia si el margen real de un plato queda por debajo del objetivo; crítica si "
         "queda más de 10 puntos por debajo.\n"
         "• Stock bajo (plan avanzado): advertencia si el stock actual queda por debajo del mínimo.\n"
         "• Comprobante por revisar: aviso informativo cuando termina la lectura; advertencia si hubo error.\n"
         "Cada alerta guarda título, mensaje, severidad y el enlace al ingrediente, plato o comprobante."),
        ("AN-2", "Bandeja de alertas",
         "El sistema deberá listar las alertas por severidad, con filtros por tipo y estado, un contador de no "
         "leídas en el menú y la opción de marcarlas como leídas o resueltas."),
        ("AN-3", "Resumen por correo",
         "El sistema deberá enviar una vez por día, al Dueño y a los Encargados, un correo con las alertas críticas "
         "nuevas. Cada usuario puede desactivarlo."),
        ("AN-4", "Configuración",
         "El Dueño podrá modificar el umbral de aumento de precio, activar o desactivar los avisos de aumento de "
         "precio, de margen en riesgo y de stock bajo (activos por defecto) y activar o desactivar el resumen por "
         "correo del negocio. Los avisos de comprobantes están siempre activos."),
        ("AN-5", "Alertas por rol",
         "El Cocinero no recibe alertas de precios ni de márgenes; el Encargado recibe todas, salvo las de margen."),
    ],
    "RD": [
        ("RD-1", "Dashboard",
         "El sistema deberá mostrar al ingresar: el costo promedio por plato, el food cost promedio, el precio "
         "promedio de venta y la cantidad de platos analizados, cada uno con su variación respecto del mes "
         "anterior; la evolución del costo de los ingredientes; los platos con mejor margen; las últimas alertas, "
         "y recomendaciones para los platos con margen real por debajo del objetivo (el precio que lo alcanza, "
         "según PC-3) o afectados por un aumento de precio. En el plan avanzado suma los ingredientes con stock "
         "bajo."),
        ("RD-2", "Evolución de costos y márgenes (plan avanzado)",
         "El sistema deberá mostrar, para un período elegido, la evolución del costo y del margen de cada plato y "
         "del precio de cada ingrediente, en gráfico y en tabla."),
        ("RD-3", "Compras por proveedor (plan avanzado)",
         "El sistema deberá resumir lo comprado a cada proveedor en un período: montos, cantidades y variación de "
         "precios."),
        ("RD-4", "Exportación (plan avanzado)", "El sistema deberá permitir descargar los reportes en Excel."),
    ],
}

# ------------------------------------------------------------------ requisitos no funcionales
RNF = [
    ("RNF-01", "Rendimiento",
     "El 95% de las pantallas deberá cargar en menos de 2 segundos con una conexión 4G. El recálculo de todos los "
     "platos después de confirmar un comprobante deberá tardar menos de 5 segundos para un negocio con 200 platos."),
    ("RNF-02", "Procesamiento de comprobantes",
     "El 90% de los comprobantes deberá quedar listo para revisar en menos de 60 segundos desde la carga."),
    ("RNF-03", "Precisión de la lectura",
     "En comprobantes legibles, al menos el 90% de los campos deberá extraerse correctamente; se mide en el plan "
     "de pruebas con comprobantes reales de proveedores (control de R1)."),
    ("RNF-04", "Disponibilidad y respaldo",
     "Disponibilidad mensual del 99%. Copias de seguridad diarias con 7 días de retención; pérdida máxima de datos "
     "ante una falla grave: un día (control y contingencia de R3)."),
    ("RNF-05", "Seguridad",
     "Comunicaciones cifradas con HTTPS; contraseñas administradas por Supabase Auth, nunca guardadas por el "
     "backend; tokens JWT con vencimiento; cada solicitud se autoriza por negocio y rol, y los datos de cada "
     "negocio quedan aislados por su identificador; claves de servicios externos en variables de entorno (R2)."),
    ("RNF-06", "Privacidad",
     "Cumplimiento de la Ley 25.326: consentimiento expreso, acceso, rectificación y supresión de los datos. A la "
     "IA solo se le envía el texto extraído de los comprobantes y menús."),
    ("RNF-07", "Usabilidad",
     "Interfaz en español rioplatense, adaptable a pantallas desde 360 píxeles de ancho; cargar un comprobante "
     "desde el celular no deberá requerir más de 3 pasos; los mensajes de error indican cómo resolver el problema."),
    ("RNF-08", "Compatibilidad",
     "Últimas dos versiones de Chrome, Edge, Firefox y Safari, en computadoras y en celulares."),
    ("RNF-09", "Mantenibilidad",
     "Módulos separados según la sección 6.2; el motor de OCR y el proveedor de IA detrás de interfaces "
     "reemplazables (control de R1 y R4); pruebas automatizadas del cálculo de costos; código versionado."),
    ("RNF-10", "Escalabilidad",
     "La infraestructura presupuestada en Costos deberá atender 200 locales, el escenario realista del quinto "
     "año de Rentabilidad."),
    ("RNF-11", "Exactitud monetaria",
     "Montos con dos decimales y cantidades con tres, calculados con decimales exactos (BigDecimal), en la moneda "
     "del negocio."),
    ("RNF-12", "Trazabilidad",
     "Cada costo vigente y cada movimiento de stock deberán poder rastrearse hasta el comprobante, la venta o el "
     "ajuste que lo originó."),
]

# ------------------------------------------------------------------ casos de uso
CASOS = [
    ("CU-01", "Registrarse", "Usuario, Google", "SG", "Ambos"),
    ("CU-02", "Iniciar sesión", "Usuario, Google", "SG", "Ambos"),
    ("CU-03", "Recuperar la contraseña", "Usuario, Servicio de correo", "SG", "Ambos"),
    ("CU-04", "Dar de alta el negocio", "Usuario", "SG", "Ambos"),
    ("CU-05", "Gestionar usuarios del negocio", "Dueño, Servicio de correo", "SG", "Avanzado"),
    ("CU-06", "Administrar la cuenta", "Usuario", "SG", "Ambos"),
    ("CU-07", "Cerrar sesión", "Usuario", "SG", "Ambos"),
    ("CU-08", "Cargar comprobante", "Encargado", "ID", "Ambos"),
    ("CU-09", "Procesar comprobante", "Servicio OCR, DeepSeek", "ID", "Ambos"),
    ("CU-10", "Revisar y confirmar comprobante", "Encargado", "ID", "Ambos"),
    ("CU-11", "Cargar comprobante a mano", "Encargado", "ID", "Ambos"),
    ("CU-12", "Consultar y anular comprobantes", "Encargado", "ID", "Ambos"),
    ("CU-13", "Gestionar proveedores", "Encargado", "PP", "Ambos"),
    ("CU-14", "Armar pedido", "Encargado", "PP", "Avanzado"),
    ("CU-15", "Enviar pedido", "Encargado, Proveedor, Servicio de correo, WhatsApp", "PP", "Avanzado"),
    ("CU-16", "Registrar la recepción del pedido", "Encargado", "PP", "Avanzado"),
    ("CU-17", "Gestionar ingredientes", "Encargado", "IN", "Ambos"),
    ("CU-18", "Consultar el historial de precios", "Encargado", "IN", "Ambos"),
    ("CU-19", "Registrar las ventas del día", "Encargado", "IN", "Avanzado"),
    ("CU-20", "Registrar ajuste o merma", "Cocinero", "IN", "Avanzado"),
    ("CU-21", "Crear o editar plato (escandallo)", "Encargado", "PC", "Ambos"),
    ("CU-22", "Recalcular costos", "Sistema", "PC", "Ambos"),
    ("CU-23", "Fijar el precio de carta", "Dueño", "PC", "Ambos"),
    ("CU-24", "Importar la carta desde un menú", "Dueño, DeepSeek", "PC", "Ambos"),
    ("CU-25", "Consultar receta", "Cocinero", "PC", "Ambos"),
    ("CU-26", "Generar alertas", "Sistema, Servicio de correo", "AN", "Ambos"),
    ("CU-27", "Consultar y resolver alertas", "Encargado", "AN", "Ambos"),
    ("CU-28", "Configurar alertas", "Dueño", "AN", "Ambos"),
    ("CU-29", "Consultar el dashboard", "Encargado", "RD", "Ambos"),
    ("CU-30", "Consultar reportes", "Encargado", "RD", "Avanzado"),
    ("CU-31", "Exportar reporte", "Encargado", "RD", "Avanzado"),
]

# Especificación detallada de los casos principales: (id, nombre, filas de la tabla)
ESPECIFICACIONES = [
    ("CU-01", "Registrarse", [
        ("Actores", "Usuario (principal), Google (secundario, solo si elige esa opción)."),
        ("Tipo", "Básico."),
        ("Propósito", "Crear la cuenta con la que la persona accede a Scandalo."),
        ("Resumen", "La persona se registra con correo y contraseña o con su cuenta de Google y acepta los "
                    "documentos legales. Al terminar, continúa con el alta del negocio (CU-04)."),
        ("Precondiciones", "La persona no tiene cuenta con ese correo."),
        ("Flujo principal", "1. El usuario abre la pantalla de registro.\n2. Elige “Crear cuenta con correo” "
                            "(S-1) o “Continuar con Google” (S-2).\n3. Marca la aceptación de los Términos y "
                            "Condiciones y de la Política de Privacidad.\n4. El sistema crea la cuenta y lo lleva "
                            "al alta del negocio (CU-04)."),
        ("Subflujos", "S-1 Con correo: completa nombre, correo y contraseña; el sistema envía el correo de "
                      "verificación y la cuenta se activa al confirmarlo.\nS-2 Con Google: el sistema redirige a "
                      "Google, que pide permiso para compartir nombre, correo y foto; al volver, la cuenta queda "
                      "activa."),
        ("Excepciones", "E-1 Correo ya registrado (SG-1.3).\nE-2 Contraseña que no cumple las reglas: se indica "
                        "qué falta.\nE-3 Error o permiso denegado en Google (SG-1.4).\nE-4 No acepta los "
                        "documentos legales: el botón “Crear cuenta” queda deshabilitado."),
        ("Postcondiciones", "Existe la cuenta en Supabase Auth y el usuario en la tabla de usuarios."),
    ]),
    ("CU-02", "Iniciar sesión", [
        ("Actores", "Usuario (principal), Google (secundario)."),
        ("Tipo", "Básico."),
        ("Propósito", "Acceder de forma segura a los datos del negocio."),
        ("Resumen", "El usuario se identifica con correo y contraseña o con Google; el sistema obtiene sus "
                    "negocios y roles y abre el dashboard del negocio elegido."),
        ("Precondiciones", "El usuario tiene una cuenta verificada."),
        ("Flujo principal", "1. El usuario ingresa correo y contraseña, o toca “Ingresar con Google” (S-1).\n"
                            "2. Con correo, el backend verifica que la cuenta no esté bloqueada y Supabase Auth valida "
                            "las credenciales y entrega el token de sesión; con Google, la validación la hace Supabase "
                            "Auth.\n3. El sistema "
                            "busca los negocios del usuario y su rol en cada uno.\n4. Si tiene un solo negocio, "
                            "abre su dashboard (CU-29); si tiene varios, ejecuta S-2."),
        ("Subflujos", "S-1 Con Google: autenticación en la pantalla de Google y regreso a Scandalo.\nS-2 Varios "
                      "negocios: el usuario elige uno de la lista (SG-5)."),
        ("Excepciones", "E-1 Credenciales incorrectas (SG-3.1): se suma un intento fallido; al quinto "
                        "seguido, la cuenta queda bloqueada 15 minutos.\nE-2 Cuenta sin verificar (SG-3.2).\nE-3 Usuario "
                        "sin negocio: se lo lleva al alta del negocio (CU-04)."),
        ("Postcondiciones", "Sesión iniciada, asociada a un negocio y a un rol."),
    ]),
    ("CU-05", "Gestionar usuarios del negocio", [
        ("Actores", "Dueño (principal), Servicio de correo (secundario)."),
        ("Tipo", "Básico. Solo en el plan avanzado."),
        ("Propósito", "Que el personal del local use Scandalo con permisos acordes a su tarea."),
        ("Resumen", "El Dueño invita a una persona por correo con un rol, y puede cambiarle el rol o quitarle el "
                    "acceso."),
        ("Precondiciones", "Sesión iniciada con rol Dueño; negocio con plan avanzado y menos de 5 usuarios."),
        ("Flujo principal", "1. El Dueño abre “Usuarios”.\n2. Toca “Invitar”, ingresa el correo y elige Encargado "
                            "o Cocinero.\n3. El sistema envía la invitación por correo.\n4. Cuando la persona "
                            "acepta (iniciando sesión o registrándose con ese correo), queda asociada al negocio "
                            "con el rol elegido."),
        ("Subflujos", "S-1 Cambiar rol: elige otro rol y confirma.\nS-2 Quitar acceso: confirma y la persona deja "
                      "de ver el negocio en su próximo ingreso."),
        ("Excepciones", "E-1 Límite de usuarios alcanzado: se ofrece quitar a alguien.\nE-2 La persona ya "
                        "pertenece al negocio.\nE-3 Invitación vencida (7 días): se puede reenviar.\nE-4 Quitar al "
                        "único Dueño: no se permite."),
        ("Postcondiciones", "Registro en la tabla que relaciona usuarios y negocios, con su rol."),
    ]),
    ("CU-08", "Cargar comprobante", [
        ("Actores", "Encargado (principal; también el Dueño)."),
        ("Tipo", "Básico."),
        ("Propósito", "Digitalizar una factura o un remito de compra sin tipear sus datos."),
        ("Resumen", "El usuario saca una foto o elige un archivo; el sistema lo guarda y lo deja en la cola de "
                    "lectura (CU-09)."),
        ("Precondiciones", "Sesión iniciada con rol Dueño o Encargado."),
        ("Flujo principal", "1. El usuario toca “Cargar comprobante”.\n2. Saca una foto o elige uno o más archivos "
                            "(S-1).\n3. Toca “Subir”.\n4. El sistema guarda cada archivo y crea su tarea de "
                            "lectura.\n5. Muestra el comprobante como “En proceso”."),
        ("Subflujos", "S-1 Proveedor conocido: puede indicar el proveedor para ayudar a la lectura."),
        ("Excepciones", "E-1 Formato o tamaño no admitido (ID-1.1).\nE-2 Sin conexión: el archivo no se sube y se "
                        "pide reintentar."),
        ("Postcondiciones", "Archivo guardado en el bucket y tarea de lectura en estado Pendiente."),
    ]),
    ("CU-09", "Procesar comprobante", [
        ("Actores", "Servicio OCR (principal), DeepSeek (secundario)."),
        ("Tipo", "Inclusión (lo dispara CU-08). Proceso automático, sin intervención del usuario."),
        ("Propósito", "Convertir el archivo en datos estructurados listos para revisar."),
        ("Resumen", "El servicio toma la tarea, obtiene el texto con pdfminer.six o docTR y la IA valida e "
                    "interpreta el documento; el resultado queda por revisar."),
        ("Precondiciones", "Tarea de lectura en estado Pendiente."),
        ("Flujo principal", "1. El servicio toma la tarea pendiente más antigua y la marca En proceso.\n2. Descarga "
                            "el archivo del bucket.\n3. Obtiene el texto (S-1 o S-2).\n4. El agente validador de la "
                            "IA confirma que es una factura o un remito.\n5. El agente de identificación extrae "
                            "proveedor, ítems, cantidades, unidades y precios.\n6. El agente monitor controla "
                            "totales y formatos.\n7. Guarda el resultado, marca la tarea Por revisar y genera el "
                            "aviso (AN-1)."),
        ("Subflujos", "S-1 PDF nativo: extrae el texto con pdfminer.six.\nS-2 Imagen o PDF escaneado: reconoce el "
                      "texto con docTR."),
        ("Excepciones", "E-1 No es factura ni remito (ID-2.1).\nE-2 Texto ilegible o IA no disponible: hasta 3 "
                        "reintentos y luego estado Con error (ID-2.2)."),
        ("Postcondiciones", "Datos extraídos guardados; tarea Por revisar o Con error."),
    ]),
    ("CU-10", "Revisar y confirmar comprobante", [
        ("Actores", "Encargado (principal; también el Dueño)."),
        ("Tipo", "Básico. Incluye CU-22 y CU-26."),
        ("Propósito", "Validar los datos leídos antes de que impacten en costos y stock (control de R1)."),
        ("Resumen", "El usuario controla los datos junto a la imagen, los corrige, vincula los ítems a "
                    "ingredientes y confirma."),
        ("Precondiciones", "Comprobante en estado Por revisar."),
        ("Flujo principal", "1. El usuario abre el comprobante desde la lista o desde el aviso.\n2. El sistema "
                            "muestra la imagen y los datos extraídos, con los campos dudosos resaltados.\n3. El "
                            "usuario corrige lo necesario y confirma el proveedor (S-1).\n4. Vincula cada ítem a un "
                            "ingrediente (S-2).\n5. Toca “Confirmar”.\n6. El sistema registra el comprobante, el "
                            "historial de precios y los movimientos de stock, actualiza los costos, recalcula los "
                            "platos (CU-22) y evalúa las alertas (CU-26)."),
        ("Subflujos", "S-1 Proveedor nuevo: se crea con los datos leídos.\nS-2 Ingrediente nuevo: se crea con el "
                      "nombre y la unidad del ítem."),
        ("Excepciones", "E-1 Comprobante repetido (ID-3.1).\nE-2 Total que no coincide (ID-3.2).\nE-3 Ítem sin "
                        "vincular: no se puede confirmar hasta vincularlo o descartarlo."),
        ("Postcondiciones", "Costos, historial y stock actualizados; platos recalculados; alertas generadas."),
    ]),
    ("CU-14", "Armar pedido", [
        ("Actores", "Encargado (principal; también el Dueño)."),
        ("Tipo", "Básico. Solo en el plan avanzado."),
        ("Propósito", "Reponer insumos a tiempo a partir del stock."),
        ("Resumen", "El sistema propone los ítems con stock bajo del proveedor elegido; el usuario ajusta y guarda "
                    "el pedido."),
        ("Precondiciones", "Proveedor con ingredientes asociados."),
        ("Flujo principal", "1. El usuario toca “Nuevo pedido” y elige el proveedor.\n2. El sistema propone los "
                            "ingredientes con stock bajo y la cantidad sugerida, con el último precio.\n3. El usuario "
                            "ajusta cantidades o agrega ítems, y completa la entrega, el pago y las "
                            "observaciones si hace falta.\n4. Toca “Guardar” y el pedido queda en Borrador "
                            "con el total estimado."),
        ("Subflujos", "S-1 Sin ingredientes con stock bajo: el pedido empieza vacío."),
        ("Excepciones", "E-1 Cantidad cero o negativa: no se acepta."),
        ("Postcondiciones", "Pedido en estado Borrador. Continúa con CU-15."),
    ]),
    ("CU-15", "Enviar pedido", [
        ("Actores", "Encargado (principal), Proveedor, Servicio de correo y WhatsApp (secundarios)."),
        ("Tipo", "Extensión de CU-14. Solo en el plan avanzado."),
        ("Propósito", "Hacerle llegar el pedido al proveedor por el canal que usa."),
        ("Resumen", "El usuario elige WhatsApp o correo; el sistema arma el mensaje y lo envía o abre WhatsApp."),
        ("Precondiciones", "Pedido en Borrador."),
        ("Flujo principal", "1. El usuario toca “Enviar” y elige el canal (S-1 o S-2).\n2. El sistema arma el "
                            "mensaje con los ítems, las cantidades, la entrega, el pago, las "
                            "observaciones y los datos del negocio.\n3. Envía el pedido y lo "
                            "pasa a Enviado con la fecha y el canal."),
        ("Subflujos", "S-1 WhatsApp: se abre WhatsApp con el mensaje escrito y el usuario lo envía desde su "
                      "cuenta.\nS-2 Correo: el sistema lo envía al correo del proveedor."),
        ("Excepciones", "E-1 Proveedor sin teléfono o correo (PP-4.1).\nE-2 Falla del correo (PP-4.2)."),
        ("Postcondiciones", "Pedido Enviado. La recepción se registra con CU-16."),
    ]),
    ("CU-21", "Crear o editar plato (escandallo)", [
        ("Actores", "Encargado (principal; también el Dueño)."),
        ("Tipo", "Básico. Incluye CU-22."),
        ("Propósito", "Conocer el costo real de cada plato y el precio que respeta el margen buscado."),
        ("Resumen", "El usuario arma la receta con ingredientes, cantidades y mermas; el sistema calcula el costo, "
                    "el costo por porción y el precio sugerido."),
        ("Precondiciones", "Ingredientes cargados con costo vigente."),
        ("Flujo principal", "1. El usuario toca “Nuevo plato” (o abre uno existente).\n2. Completa nombre, "
                            "categoría, porciones y margen objetivo, y suma una foto si quiere.\n3. Agrega cada ingrediente con cantidad bruta y merma; el "
                            "sistema muestra el costo de cada ítem.\n4. Toca “Guardar”.\n5. El sistema calcula y "
                            "guarda el costo, el costo por porción y el precio sugerido (PC-3)."),
        ("Subflujos", "S-1 Ingrediente inexistente: se crea en el momento (CU-17).\nS-2 Precio de carta: el Dueño "
                      "lo fija en CU-23."),
        ("Excepciones", "E-1 Valores fuera de rango (cantidad, merma o margen).\nE-2 Plato sin ingredientes: se "
                        "guarda, pero sin costo ni precio sugerido."),
        ("Postcondiciones", "Plato y receta guardados con su costo y precio sugerido."),
    ]),
    ("CU-27", "Consultar y resolver alertas", [
        ("Actores", "Encargado (principal; también el Dueño)."),
        ("Tipo", "Básico."),
        ("Propósito", "Enterarse a tiempo de aumentos, márgenes en riesgo y faltantes para actuar."),
        ("Resumen", "El usuario abre la bandeja, revisa las alertas por severidad, va a la entidad afectada y las "
                    "marca como resueltas."),
        ("Precondiciones", "Alertas generadas por CU-26."),
        ("Flujo principal", "1. El usuario toca “Alertas” (el menú muestra las no leídas).\n2. El sistema lista "
                            "las alertas, primero las críticas.\n3. El usuario abre una y va al ingrediente, plato o "
                            "comprobante.\n4. Toma la acción (por ejemplo, actualizar el precio de carta) y marca la "
                            "alerta como resuelta."),
        ("Subflujos", "S-1 Filtrar por tipo o estado.\nS-2 Marcar todas como leídas."),
        ("Excepciones", "E-1 Sin alertas: mensaje “No tenés alertas pendientes.”"),
        ("Postcondiciones", "Alertas leídas o resueltas."),
    ]),
    ("CU-29", "Consultar el dashboard", [
        ("Actores", "Encargado (principal; también el Dueño)."),
        ("Tipo", "Básico."),
        ("Propósito", "Ver de un vistazo la situación de costos y márgenes del negocio."),
        ("Resumen", "Al ingresar, el sistema muestra los indicadores del negocio (RD-1)."),
        ("Precondiciones", "Sesión iniciada en un negocio."),
        ("Flujo principal", "1. El usuario abre “Inicio”.\n2. El sistema calcula y muestra los indicadores, el "
                            "gráfico de evolución y las últimas alertas.\n3. El usuario toca un indicador y va al "
                            "listado correspondiente."),
        ("Subflujos", "S-1 Plan avanzado: se suma el indicador de stock bajo."),
        ("Excepciones", "E-1 Negocio sin datos: se muestran los primeros pasos (cargar un comprobante, crear un "
                        "plato)."),
        ("Postcondiciones", "Ninguna (solo consulta)."),
    ]),
]

# ------------------------------------------------------------------ diagramas de secuencia (y de comunicación)
U, W, BK, AU, DB, ST, OCR, IA, MAIL, WA, GO = ("u", "w", "b", "a", "db", "s", "o", "ia", "m", "wa", "g")
APP = (W, "Aplicación web\n(Angular)", "objeto")
BACK = (BK, "Backend Core\n(Spring Boot)", "objeto")
BASE = (DB, "Base de datos\n(PostgreSQL)", "objeto")

SECUENCIAS = [
    ("CU-02 Iniciar sesión", [(U, "Usuario", "actor"), APP, (AU, "Supabase Auth", "objeto"), (GO, "Google", "objeto"),
                              BACK, BASE], [
        (U, W, "Ingresa sus datos o elige Google"),
        {"frag": "alt [correo y contraseña]"},
        (W, BK, "POST /auth/ingresar (correo, clave)"),
        (BK, DB, "¿Cuenta bloqueada?"),
        (BK, AU, "Valida correo y clave"),
        (AU, BK, "← sesión (JWT)"),
        (BK, DB, "Reinicia o suma intentos fallidos"),
        (BK, W, "← sesión (JWT)"),
        {"sino": "[con Google]"},
        (W, AU, "signInWithOAuth(google)"),
        (AU, GO, "Pantalla de consentimiento"),
        (GO, AU, "← código de autorización"),
        (AU, W, "← sesión (JWT)"),
        {"fin": True},
        (W, BK, "GET /me/negocios (JWT)"),
        (BK, BK, "Valida la firma del JWT"),
        (BK, DB, "Negocios y roles del usuario"),
        (DB, BK, "← lista"),
        (BK, W, "← negocios y roles"),
        (W, U, "← Dashboard o lista de negocios"),
    ], {U: (14, 58), W: (55, 58), AU: (108, 58), GO: (155, 58), BK: (108, 16), DB: (155, 16)}),
    ("CU-08 Cargar comprobante", [(U, "Encargado", "actor"), APP, BACK, (ST, "Bucket\n(Supabase Storage)", "objeto"),
                                  BASE], [
        (U, W, "Saca la foto o elige el archivo y toca Subir"),
        (W, W, "Controla formato y tamaño"),
        (W, BK, "POST /comprobantes (archivo, JWT)"),
        (BK, BK, "Verifica negocio y rol"),
        (BK, ST, "Guarda el archivo original"),
        (ST, BK, "← ruta del archivo"),
        (BK, DB, "Crea la tarea de lectura (Pendiente)"),
        (BK, W, "← 202 Aceptado"),
        (W, U, "← “Estamos leyendo tu comprobante”"),
    ], {U: (14, 58), W: (58, 58), BK: (106, 58), ST: (155, 58), DB: (106, 14)}),
    ("CU-09 Procesar comprobante", [(OCR, "Servicio OCR\n(Python)", "objeto"), BASE, (ST, "Bucket", "objeto"),
                                    (IA, "DeepSeek", "objeto")], [
        (OCR, DB, "Toma la tarea pendiente más antigua"),
        (OCR, ST, "Descarga el archivo"),
        (ST, OCR, "← archivo"),
        {"frag": "alt [PDF nativo]"},
        (OCR, OCR, "Extrae el texto (pdfminer.six)"),
        {"sino": "[imagen o PDF escaneado]"},
        (OCR, OCR, "Reconoce el texto (docTR)"),
        {"fin": True},
        (OCR, IA, "Valida: ¿factura o remito? (solo texto)"),
        (IA, OCR, "← tipo de documento"),
        (OCR, IA, "Identifica proveedor, ítems y precios"),
        (IA, OCR, "← datos estructurados"),
        (OCR, OCR, "Agente monitor: controla totales"),
        (OCR, DB, "Guarda el resultado; tarea Por revisar"),
        (OCR, DB, "Crea el aviso de comprobante por revisar"),
    ], {OCR: (86, 58), DB: (86, 14), ST: (22, 58), IA: (150, 58)}),
    ("CU-10 Revisar y confirmar comprobante", [(U, "Encargado", "actor"), APP, BACK, BASE], [
        (U, W, "Abre el comprobante por revisar"),
        (W, BK, "GET /comprobantes/{id}"),
        (BK, W, "← datos, imagen y sugerencias"),
        (U, W, "Corrige y vincula ítems a ingredientes"),
        (U, W, "Toca Confirmar"),
        (W, BK, "POST /comprobantes/{id}/confirmar"),
        (BK, DB, "¿Mismo proveedor y número?"),
        {"frag": "alt [no está repetido]"},
        (BK, DB, "Factura, historial de precios y stock (una transacción)"),
        (BK, DB, "Actualiza el costo de los ingredientes"),
        (BK, BK, "Recalcula platos (CU-22) y evalúa alertas (CU-26)"),
        (BK, W, "← 200 Confirmado"),
        {"sino": "[repetido]"},
        (BK, W, "← 409 “Este comprobante ya fue cargado”"),
        {"fin": True},
    ], {U: (14, 58), W: (58, 58), BK: (118, 58), DB: (118, 14)}),
    ("CU-21 Crear plato (escandallo)", [(U, "Encargado", "actor"), APP, BACK, BASE], [
        (U, W, "Nombre, porciones y margen objetivo"),
        (U, W, "Agrega ingredientes, cantidad bruta y merma"),
        (W, BK, "GET /ingredientes?buscar=…"),
        (BK, W, "← ingredientes con costo vigente"),
        (W, W, "Muestra el costo de cada ítem"),
        (U, W, "Toca Guardar"),
        (W, BK, "POST /platos (receta)"),
        (BK, BK, "Calcula costo, costo por porción y precio sugerido"),
        (BK, DB, "Guarda el plato y sus ítems"),
        (BK, W, "← plato con costo y precio sugerido"),
        (W, U, "← Muestra el escandallo"),
    ], {U: (14, 58), W: (58, 58), BK: (118, 58), DB: (118, 14)}),
    ("CU-14 y CU-15 Armar y enviar pedido", [(U, "Encargado", "actor"), APP, BACK, BASE,
                                             (MAIL, "Correo\n(Brevo)", "objeto"), (WA, "WhatsApp", "objeto")], [
        (U, W, "Elige proveedor: Nuevo pedido"),
        (W, BK, "GET /pedidos/sugerencia"),
        (BK, DB, "Ingredientes del proveedor con stock bajo"),
        (BK, W, "← ítems y cantidades sugeridas"),
        (U, W, "Ajusta y elige el canal"),
        (W, BK, "POST /pedidos/{id}/enviar"),
        {"frag": "alt [WhatsApp]"},
        (BK, W, "← enlace wa.me con el mensaje"),
        (W, WA, "Abre WhatsApp"),
        (U, WA, "Envía el mensaje al proveedor"),
        {"sino": "[correo]"},
        (BK, MAIL, "Envía el correo al proveedor"),
        (MAIL, BK, "← aceptado"),
        {"fin": True},
        (BK, DB, "Pedido Enviado (fecha y canal)"),
    ], {U: (14, 58), W: (58, 58), BK: (112, 58), DB: (112, 14), MAIL: (155, 58), WA: (58, 14)}),
    ("CU-26 y CU-27 Alertas", [(BK, "Backend Core\n(Spring Boot)", "objeto"), BASE, (MAIL, "Correo\n(Brevo)", "objeto"),
                               (U, "Dueño", "actor"), APP], [
        (BK, DB, "Compara el costo nuevo con el anterior"),
        {"frag": "alt [aumento ≥ umbral]"},
        (BK, DB, "Crea alerta de aumento de precio"),
        {"fin": True},
        (BK, DB, "Platos con margen real < objetivo"),
        (BK, DB, "Crea alertas de margen en riesgo"),
        (BK, MAIL, "Resumen diario de alertas críticas"),
        (U, W, "Abre Alertas"),
        (W, BK, "GET /alertas?leida=false"),
        (BK, W, "← alertas por severidad"),
        (U, W, "Marca una como resuelta"),
        (W, BK, "PATCH /alertas/{id}"),
        (BK, DB, "resuelta = true"),
    ], {U: (14, 58), W: (58, 58), BK: (108, 58), MAIL: (155, 58), DB: (108, 14)}),
    ("CU-29 Consultar el dashboard", [(U, "Dueño", "actor"), APP, BACK, BASE], [
        (U, W, "Abre Inicio"),
        (W, BK, "GET /dashboard (JWT)"),
        (BK, DB, "Indicadores del mes y su variación"),
        (BK, DB, "Evolución de costos y mejores márgenes"),
        (BK, DB, "Últimas alertas y recomendaciones"),
        {"frag": "alt [plan avanzado]"},
        (BK, DB, "Ingredientes con stock bajo"),
        {"fin": True},
        (BK, W, "← indicadores"),
        (W, U, "← Tarjetas, gráfico y alertas"),
    ], {U: (14, 58), W: (58, 58), BK: (118, 58), DB: (118, 14)}),
]

# ------------------------------------------------------------------ figuras
def _figuras(carpeta):
    f = {}
    # Actores y generalización
    L = G.Lienzo(40)
    xs = [22, 62, 102, 142]
    for x, n in zip(xs, ["Usuario", "Cocinero", "Encargado", "Dueño"]):
        L.actor(x, 30, n)
    for a, b in zip(xs[1:], xs[:-1]):
        L.linea((a - 6, 24), (b + 6, 24), color=G.OLIVA, hueca=True)
    L.texto(86.5, 4, "Cada rol hereda los casos de uso del rol de su izquierda.", size=6, i=True, color=G.GRIS)
    f["actores"] = L.guardar(os.path.join(carpeta, "actores.png"))

    f["cu_sg"] = G.casos_de_uso(
        os.path.join(carpeta, "cu_sg.png"), "Seguridad y cuentas (SG)",
        {"u": ("Usuario", "izq", 82), "d": ("Dueño", "izq", 32), "g": ("Google", "der", 76),
         "m": ("Servicio de correo", "der", 50)},
        {"01": ("CU-01 Registrarse", 62, 100), "02": ("CU-02 Iniciar sesión", 62, 86),
         "03": ("CU-03 Recuperar la contraseña", 62, 72), "06": ("CU-06 Administrar la cuenta", 62, 58),
         "07": ("CU-07 Cerrar sesión", 62, 44), "05": ("CU-05 Gestionar usuarios del negocio", 62, 26),
         "04": ("CU-04 Dar de alta el negocio", 120, 100)},
        [("u", "01"), ("u", "02"), ("u", "03"), ("u", "06"), ("u", "07"), ("d", "05"), ("g", "01"), ("g", "02"),
         ("m", "03"), ("m", "05")], [("01", "04", "«include»")], alto=114)

    f["cu_id"] = G.casos_de_uso(
        os.path.join(carpeta, "cu_id.png"), "Ingesta de documentos (ID)",
        {"e": ("Encargado", "izq", 70), "o": ("Servicio OCR", "der", 86), "ia": ("DeepSeek", "der", 46)},
        {"08": ("CU-08 Cargar comprobante", 62, 86), "09": ("CU-09 Procesar comprobante", 120, 86),
         "10": ("CU-10 Revisar y confirmar comprobante", 62, 66), "11": ("CU-11 Cargar comprobante a mano", 62, 46),
         "12": ("CU-12 Consultar y anular comprobantes", 62, 28), "22": ("CU-22 Recalcular costos", 120, 62),
         "26": ("CU-26 Generar alertas", 120, 42)},
        [("e", "08"), ("e", "10"), ("e", "11"), ("e", "12"), ("o", "09"), ("ia", "09")],
        [("08", "09", "«include»"), ("10", "22", "«include»"), ("10", "26", "«include»")], alto=100)

    f["cu_pp"] = G.casos_de_uso(
        os.path.join(carpeta, "cu_pp.png"), "Proveedores y Pedidos (PP) e Ingredientes (IN)",
        {"e": ("Encargado", "izq", 84), "c": ("Cocinero", "izq", 30), "p": ("Proveedor", "der", 122),
         "m": ("Servicio de correo", "der", 92), "wa": ("WhatsApp", "der", 60)},
        {"13": ("CU-13 Gestionar proveedores", 62, 114), "14": ("CU-14 Armar pedido", 62, 100),
         "16": ("CU-16 Registrar la recepción del pedido", 62, 86), "17": ("CU-17 Gestionar ingredientes", 62, 72),
         "18": ("CU-18 Consultar el historial de precios", 62, 58), "19": ("CU-19 Registrar las ventas del día", 62, 44),
         "20": ("CU-20 Registrar ajuste o merma", 62, 26), "15": ("CU-15 Enviar pedido", 120, 100)},
        [("e", "13"), ("e", "14"), ("e", "17"), ("e", "18"), ("e", "16"), ("e", "19"), ("c", "20"), ("p", "15"),
         ("m", "15"), ("wa", "15")], [("15", "14", "«extend»")], alto=128)

    f["cu_pc"] = G.casos_de_uso(
        os.path.join(carpeta, "cu_pc.png"), "Platos y costeo (PC), Alertas (AN) y Reportes (RD)",
        {"d": ("Dueño", "izq", 122), "e": ("Encargado", "izq", 72), "c": ("Cocinero", "izq", 30),
         "ia": ("DeepSeek", "der", 108), "m": ("Servicio de correo", "der", 72)},
        {"23": ("CU-23 Fijar el precio de carta", 62, 130), "28": ("CU-28 Configurar alertas", 62, 116),
         "24": ("CU-24 Importar la carta desde un menú", 62, 102), "21": ("CU-21 Crear o editar plato", 62, 86),
         "27": ("CU-27 Consultar y resolver alertas", 62, 72), "29": ("CU-29 Consultar el dashboard", 62, 58),
         "30": ("CU-30 Consultar reportes", 62, 44), "25": ("CU-25 Consultar receta", 62, 26),
         "22": ("CU-22 Recalcular costos", 120, 86), "26": ("CU-26 Generar alertas", 120, 66),
         "31": ("CU-31 Exportar reporte", 120, 44)},
        [("d", "23"), ("d", "24"), ("d", "28"), ("e", "21"), ("e", "27"), ("e", "29"), ("e", "30"), ("c", "25"),
         ("ia", "24"), ("m", "26")],
        [("21", "22", "«include»"), ("31", "30", "«extend»")], alto=144)

    for i, (titulo, part, msgs, pos) in enumerate(SECUENCIAS):
        f[f"seq{i}"] = G.secuencia(os.path.join(carpeta, f"seq{i}.png"), part, msgs)
        f[f"com{i}"] = G.comunicacion(os.path.join(carpeta, f"com{i}.png"), part, msgs, pos, alto=88)

    # Mapa de navegación
    L = G.Lienzo(84)
    cajas = {"login": ("Ingresar / Crear cuenta", 4, 60), "neg": ("Alta o elección del negocio", 4, 36),
             "ini": ("Inicio (dashboard)", 64, 36),
             "comp": ("Facturas", 124, 70), "rev": ("Revisar factura", 124, 56),
             "ing": ("Insumos", 124, 42), "pla": ("Menú (escandallo)", 124, 28),
             "prov": ("Proveedores (pedidos)", 124, 14), "ale": ("Alertas", 64, 60), "rep": ("Reportes", 64, 12),
             "cta": ("Cuenta y usuarios", 4, 12)}
    for k, (t, x, y) in cajas.items():
        L.caja(x, y, 45, 9, t, relleno=G.BANDA if k == "ini" else G.BLANCO, borde=G.DORADO, size=6.2, b=k == "ini")
    def c(k, lado):
        _, x, y = cajas[k]
        return {"der": (x + 45, y + 4.5), "izq": (x, y + 4.5), "arr": (x + 22.5, y + 9), "aba": (x + 22.5, y)}[lado]
    L.linea(c("login", "aba"), c("neg", "arr"), color=G.GRIS, flecha="fin")
    L.linea(c("neg", "der"), c("ini", "izq"), color=G.GRIS, flecha="fin")
    L.linea(c("ini", "arr"), c("ale", "aba"), color=G.GRIS, flecha="ambas")
    L.linea(c("ini", "aba"), c("rep", "arr"), color=G.GRIS, flecha="ambas")
    L.linea((cajas["ini"][1] + 22.5, 36), (cajas["cta"][1] + 45, 16.5), color=G.GRIS, flecha="ambas")
    for k in ("comp", "ing", "pla", "prov"):
        L.linea(c("ini", "der"), c(k, "izq"), color=G.GRIS, flecha="fin")
    L.linea(c("comp", "aba"), c("rev", "arr"), color=G.GRIS, flecha="fin")
    L.linea((cajas["ale"][1] + 45, 64.5), (124, 60.5), color=G.GRIS, flecha="fin", estilo=(0, (3, 2)))
    L.texto(86, 3, "Las líneas punteadas indican accesos directos desde una alerta.", size=5.8, i=True, color=G.GRIS)
    f["nav"] = L.guardar(os.path.join(carpeta, "nav.png"))

    # Diagrama de objetos: estado después de confirmar la factura del queso (datos del prototipo)
    x1, x2, x3, x4, w = 1, 44.5, 88, 131.5, 41
    f["obj"] = G.objetos(os.path.join(carpeta, "obj.png"), {
        "usr": ("usuario1: Usuario", ['email = "dueno@ejemplo.com"', 'nombre = "Usuario de ejemplo"'], x1, 110, w),
        "rol": ("rol1: UsuarioNegocio", ['rol = "DUENO"'], x2, 110, w),
        "neg": ("pizzeria: Negocio", ['nombre = "Pizzería de ejemplo"', 'tipo_rubro = "Restaurante"',
                                      'moneda_defecto = "ARS"'], x3, 110, w),
        "ale": ("alerta1: Alerta", ['tipo_alerta = "MARGEN_EN_RIESGO"', 'nivel_severidad = "WARNING"',
                                    'entidad_tipo = "RECETA"', "leida = false", "resuelta = false"], x4, 110, w),
        "prv": ("lacteos: Proveedor", ['razon_social = "Distribuidora', '   Láctea de ejemplo"',
                                       'email_pedidos = "pedidos@…"'], x1, 74, w),
        "fac": ("factura1: Factura", ['numero = "0003-00012345"', "fecha_emision = 02/12/2026",
                                      "monto_total = 40000,00"], x2, 74, w),
        "mov": ("mov1: MovimientoStock", ['tipo = "ENTRADA_COMPRA"', "cantidad = 5,000", "stock_resultante = 12,000"],
                x3, 74, w),
        "pla": ("muzza: Plato", ['nombre = "Pizza mozzarella"', "rendimiento_porciones = 1",
                                 "costo_base_calculado = 2999,50", "margen_objetivo_pct = 65",
                                 "precio_venta_sugerido = 8570,00", "precio_carta = 8450,00"], x4, 74, w),
        "his": ("hp1: HistorialPrecios", ["precio_unitario = 8000,00", "fecha_registro = 02/12/2026"], x1, 32, w),
        "que": ("queso: Ingrediente", ['nombre = "Queso mozzarella"', 'unidad_medida = "kg"',
                                       "costo_unitario_actual = 8000,00", "stock_actual = 12,000",
                                       "stock_minimo = 4,000"], x2, 32, w),
        "ite": ("item1: PlatoItem", ["cantidad_bruta = 0,250", "porcentaje_merma = 0",
                                     "costo_calculado_item = 2000,00"], x4, 32, w),
    }, [("usr", "rol", ""), ("rol", "neg", "pertenece a"), ("neg", "ale", "genera"), ("ale", "pla", "sobre"),
        ("prv", "fac", "emite"), ("prv", "neg", "provee a"), ("fac", "mov", "origina"), ("fac", "his", "registra"),
        ("his", "que", ""), ("mov", "que", ""), ("que", "ite", "se usa en"), ("ite", "pla", "compone"),
        ("pla", "neg", "")], alto=112)
    # Pantallas de Figma ("Scandalo - Prototipo"), en Documentacion/Pantallas de Figma (ver pantallas.py)
    for clave, archivo in [("f_dash", "dashboard-screen"), ("f_insumos", "insumos-screen"),
                           ("f_menu", "menu-screen"), ("f_facturas", "facturas-screen"),
                           ("f_login", "ingresar-screen"), ("f_cargar", "cargar-comprobante-mobile"),
                           ("f_revisar", "revisar-comprobante-screen"), ("f_plato", "plato-escandallo-screen"),
                           ("f_pedido", "pedido-screen"), ("f_alertas", "alertas-screen"),
                           ("f_registro", "registro-screen"), ("f_alta", "alta-negocio-screen"),
                           ("f_prov", "proveedores-screen"), ("f_perfil", "perfil-screen"),
                           ("f_usuarios", "usuarios-screen")]:
        f[clave] = pantallas.ruta(archivo)
    return f


# ------------------------------------------------------------------ documento
def _md(texto):
    """Convierte **negrita** de un texto plano en la lista de runs que usa DocScandalo."""
    partes = texto.split("**")
    return [(t, {"b": True} if i % 2 else {}) for i, t in enumerate(partes) if t]


def construir(DocScandalo):
    d = DocScandalo(etapa=ETAPA)
    R = Citador()
    _parrafo = d.parrafo
    d.parrafo = lambda c, **kw: _parrafo(_md(c) if isinstance(c, str) and "**" in c else c, **kw)
    carpeta = tempfile.mkdtemp(prefix="scandalo_dyr_")
    F = _figuras(carpeta)

    # 1 -------------------------------------------------------------
    d.seccion("1. Introducción")
    d.parrafo("Con la Parte 1 se formuló el proyecto y se demostró que es viable: el Estudio de mercado identificó "
              "la necesidad, Tecnología eligió las herramientas, Costos, Inversión, Financiamiento y Rentabilidad "
              "midieron su conveniencia económica, y Análisis de riesgos, Responsabilidad legal e Impacto ambiental "
              "fijaron sus límites. Esta etapa abre la Parte 2, la construcción del proyecto, y responde una "
              "pregunta concreta: qué tiene que hacer exactamente **Scandalo** y bajo qué condiciones.")
    d.parrafo("Para eso se delimita el alcance del sistema, se identifican sus usuarios y se especifican los "
              "requisitos funcionales y no funcionales. Después se modelan con el Lenguaje Unificado de Modelado "
              f"(UML) {R.c('uml')}: casos de uso, su especificación detallada, diagramas de secuencia y de "
              "comunicación, las pantallas diseñadas en Figma con su navegación y un diagrama de objetos. Este documento es "
              "la base de las etapas que siguen: Diseño (clases y datos), Arquitectura (componentes, despliegue y "
              "plan de pruebas) y Manual de usuario.")

    # 2 -------------------------------------------------------------
    d.seccion("2. Resumen ejecutivo")
    d.parrafo("Se desarrollará una aplicación web, adaptable a computadoras y celulares, para la gestión de "
              "costos y márgenes de negocios gastronómicos del AMBA: restaurantes, bares, cafeterías, rotiserías, "
              "food trucks y servicios de viandas. Está dirigida a dueños, encargados y cocineros que enfrentan "
              "alguna de estas situaciones:")
    for t in ["Los precios de los ingredientes cambian seguido y las facturas y remitos se acumulan sin cargar.",
              "Las recetas no están estandarizadas y no se conoce el costo real de cada plato.",
              "Los precios de la carta se fijan sin saber qué margen deja cada plato."]:
        d.vineta(t)
    d.parrafo("La solución lee los comprobantes de compra con reconocimiento óptico de caracteres (OCR) e "
              "inteligencia artificial, actualiza el costo de los ingredientes, recalcula el escandallo de cada "
              "plato y avisa cuando un aumento pone en riesgo el margen. Según lo definido en Tecnología, el "
              "frontend se construye con Angular (Vercel), el núcleo de negocio con Java y Spring Boot (Render), "
              "la lectura de documentos con un servicio en Python con docTR y pdfminer.six (Render), los datos, "
              "los archivos y la autenticación en Supabase (PostgreSQL, región São Paulo) y la interpretación de "
              "los textos con DeepSeek.")

    # 3 -------------------------------------------------------------
    d.seccion("3. Alcance y restricciones")
    d.parrafo("El sistema se comercializa con el nombre **Scandalo** como un servicio por suscripción mensual por "
              "local, con un plan básico de USD 20 y un plan avanzado de USD 40, como se definió en Rentabilidad. "
              "Se usa desde el navegador, sin instalar nada.")
    d.subseccion("3.1 El proyecto incluye")
    for t in ["Registro e inicio de sesión con correo y contraseña o con una cuenta de Google, y gestión de "
              "negocios, usuarios y roles.",
              "Carga de facturas y remitos por foto o PDF, lectura automática con OCR e IA, revisión y confirmación.",
              "Gestión de proveedores y de ingredientes, con su costo vigente y su historial de precios.",
              "Recetas (escandallos) con cálculo del costo, el margen y el precio sugerido, e importación de la "
              "carta desde una foto del menú.",
              "Alertas por aumento de precio, margen en riesgo, stock bajo y comprobantes por revisar, con un "
              "resumen diario por correo.",
              "Dashboard con los indicadores del negocio.",
              "En el plan avanzado: pedidos a proveedores por WhatsApp o correo, control de stock (ventas del día, "
              "mermas y ajustes), reportes históricos con exportación a Excel y hasta 5 usuarios por local."]:
        d.vineta(t)
    d.subseccion("3.2 El proyecto no incluye")
    for t in ["Facturación a los clientes del local, punto de venta, cobros ni reservas.",
              "Contabilidad, liquidación de impuestos o de sueldos.",
              "Integración automática con sistemas de punto de venta o con los catálogos de los proveedores.",
              "Cobro automático de la suscripción dentro de la aplicación.",
              "Aplicación nativa para Android o iOS.",
              "Subrecetas (un plato como ingrediente de otro) y elaboraciones intermedias."]:
        d.vineta(t)
    d.subseccion("3.3 Forma de implementación")
    d.parrafo("Scandalo es una aplicación web publicada en Internet: el usuario entra desde el navegador de su "
              "computadora o de su celular y, para cargar comprobantes, usa la cámara del celular a través del "
              "propio navegador. No requiere instalación ni equipos especiales en el local.")

    # 4 -------------------------------------------------------------
    d.seccion("4. Ingeniería de requisitos")
    d.parrafo([("La norma ISO/IEC/IEEE 29148 define la ingeniería de requisitos como la función "
                "interdisciplinaria que media entre quien adquiere un sistema y quien lo provee, para establecer y "
                "mantener los requisitos que el sistema debe cumplir " + R.c("iso_29148") + ". ", {}),
               ("Seguimos su enfoque: cada requisito se escribe como una condición verificable (“el sistema "
                "deberá…”), con un identificador único que permite rastrearlo hasta los casos de uso y, más "
                "adelante, hasta las pruebas de Arquitectura.", {})])
    d.parrafo("Las fuentes de los requisitos son las etapas de la Parte 1: el problema y los objetivos de "
              "Conceptualizaciones básicas, las necesidades relevadas en la encuesta del Estudio de mercado, el "
              "flujo de lectura de comprobantes y el modelo de datos de la propuesta técnica del equipo, las "
              "medidas de control del Análisis de riesgos (R1 a R5) y las obligaciones de Responsabilidad legal. "
              "El prototipo, que costea las pizzas de una pizzería, sirvió para validar el cálculo del escandallo; "
              "sus datos se reutilizan en el diagrama de objetos.")

    # 5 -------------------------------------------------------------
    d.seccion("5. Públicos relacionados con el sistema")
    d.parrafo("De acuerdo con la población objetivo de Conceptualizaciones básicas, quienes usan la aplicación son "
              "las personas que gestionan el local, en general mayores de edad. Alrededor del sistema intervienen "
              "además otros públicos, directos e indirectos:")
    d.tabla(["Público", "Relación con el sistema", "Qué espera"], [
        ["Dueños de locales gastronómicos", "Usuarios directos (rol Dueño)",
         "Conocer el costo y el margen de cada plato y fijar precios con datos."],
        ["Encargados y responsables de compras", "Usuarios directos (rol Encargado)",
         "Cargar comprobantes rápido, controlar el stock y hacer pedidos."],
        ["Cocineros", "Usuarios directos (rol Cocinero)", "Consultar recetas estandarizadas y registrar mermas."],
        ["Proveedores", "Indirectos: reciben pedidos y emiten los comprobantes",
         "Pedidos claros por WhatsApp o correo."],
        ["Clientes de los locales", "Indirectos", "Precios estables y razonables en la carta."],
        ["Equipo de Scandalo", "Desarrollo, operación y soporte",
         "Un sistema mantenible; acceso a los datos de un cliente solo cuando lo pide para resolver un problema."],
        ["Proveedores de servicios", "Vercel, Render, Supabase, DeepSeek, Brevo, WhatsApp y Google",
         "Uso conforme a sus términos de servicio."],
    ], anchos=[30, 34, 46])

    # 6 -------------------------------------------------------------
    d.seccion("6. Determinación de requisitos")
    d.parrafo("Esta sección sigue la estructura de la especificación de requisitos de software de la norma: "
              "glosario, funcionalidad, usuarios, arquitectura, dependencias, requisitos futuros, de interfaces, "
              "funcionales y no funcionales.")
    d.subseccion("6.1 Glosario")
    d.tabla(["Término", "Definición"], [
        ["Negocio (local)", "Cliente de Scandalo: un local gastronómico con su suscripción. Todos los datos "
                            "pertenecen a un negocio."],
        ["Usuario", "Persona con cuenta en Scandalo. Puede pertenecer a uno o más negocios, con un rol en cada uno."],
        ["Rol", "Permisos del usuario en un negocio: Dueño, Encargado o Cocinero."],
        ["Plan", "Básico o avanzado; define qué funciones tiene habilitadas el negocio."],
        ["Comprobante", "Factura o remito de compra que se carga en el sistema."],
        ["Factura", "Comprobante con precios: actualiza costos e historial de precios."],
        ["Remito", "Comprobante de entrega sin precios: registra la entrada de mercadería."],
        ["Menú (carta)", "Lista de platos del local con sus precios de venta."],
        ["OCR", "Reconocimiento óptico de caracteres: convierte una imagen en texto."],
        ["Tarea de lectura", "Registro de un comprobante pendiente de procesar por el servicio OCR."],
        ["Ingrediente (insumo)", "Materia prima que se compra y se usa en las recetas, con su unidad de medida."],
        ["Costo unitario vigente", "Último precio pagado por una unidad del ingrediente."],
        ["Historial de precios", "Registro de cada precio pagado por un ingrediente, con fecha y comprobante."],
        ["Plato", "Producto que vende el local, con su receta, porciones, margen objetivo y precio de carta."],
        ["Escandallo", "Receta valorizada: detalle de ingredientes y cantidades de un plato con su costo."],
        ["Cantidad bruta", "Cantidad del ingrediente tal como se compra, antes de limpiarlo o cocinarlo."],
        ["Merma", "Porcentaje que se pierde de la cantidad bruta al limpiar, pelar o cocinar."],
        ["Costo por porción", "Costo del plato dividido por las porciones que rinde la receta."],
        ["Margen objetivo", "Porcentaje del precio de venta que el negocio quiere que quede como ganancia bruta."],
        ["Precio sugerido", "Precio que respeta el margen objetivo: costo por porción ÷ (1 − margen objetivo)."],
        ["Precio de carta", "Precio al que el local vende el plato."],
        ["Margen real", "(Precio de carta − costo por porción) ÷ precio de carta."],
        ["Stock mínimo y deseado", "Cantidad por debajo de la cual se avisa y cantidad a la que se quiere reponer."],
        ["Movimiento de stock", "Entrada por compra, salida por venta o ajuste por merma o recuento."],
        ["Pedido", "Solicitud de mercadería a un proveedor: Borrador, Enviado o Completado."],
        ["Alerta", "Aviso del sistema: aumento de precio, margen en riesgo, stock bajo o comprobante por revisar."],
        ["Severidad", "Importancia de la alerta: informativa (INFO), advertencia (WARNING) o crítica (CRITICAL)."],
    ], anchos=[30, 80])

    d.subseccion("6.2 Funcionalidad del producto")
    d.parrafo("La funcionalidad se organiza en los mismos módulos del diagrama de componentes de Tecnología, más "
              "el módulo de seguridad y cuentas, que se apoya en Supabase Auth. El séptimo componente de "
              "Tecnología, la aplicación web, es la interfaz desde la que se usan todos ellos. Cada módulo tiene "
              "un código que encabeza los identificadores de sus requisitos:")
    d.tabla(["Código", "Módulo", "Funciones", "Plan"], [[c, n, f, p] for c, n, f, p in MODULOS],
            anchos=[11, 26, 60, 30])

    d.subseccion("6.3 Características de los usuarios")
    d.parrafo("Cada usuario tiene un rol en cada negocio al que pertenece, guardado en la relación entre usuarios "
              "y negocios del modelo de datos. Los roles se ordenan de menor a mayor alcance: el Encargado puede "
              "hacer todo lo del Cocinero y el Dueño todo lo del Encargado.")
    for rot, txt in [
        ("Dueño:", "crea el negocio y administra todo: datos del negocio, plan, usuarios y roles, márgenes "
                   "objetivo y precios de carta, configuración de alertas y reportes."),
        ("Encargado:", "opera el día a día: carga y confirma comprobantes, gestiona proveedores, ingredientes, "
                       "recetas, stock y pedidos, y consulta alertas y reportes. No modifica precios de carta ni "
                       "márgenes objetivo, ni administra usuarios."),
        ("Cocinero:", "consulta las recetas, sin costos ni precios, y registra mermas y ajustes de stock."),
    ]:
        d.vineta(txt, rotulo=rot)
    d.parrafo("Los permisos de cada rol y las funciones de cada plan se resumen en las tablas siguientes. En el "
              "plan básico el negocio tiene un solo usuario, su Dueño; los roles Encargado y Cocinero se usan en "
              "el plan avanzado.")
    si, no = "Sí", "—"
    d.tabla(["Función", "Dueño", "Encargado", "Cocinero"], [
        ["Datos del negocio, plan y usuarios", si, no, no],
        ["Cargar, revisar y confirmar comprobantes", si, si, no],
        ["Proveedores y pedidos", si, si, no],
        ["Ingredientes y costos", si, si, "Consulta, sin costos"],
        ["Recetas (escandallos)", si, si, "Consulta, sin costos"],
        ["Margen objetivo y precio de carta", si, "Consulta", no],
        ["Ventas del día, mermas y ajustes de stock", si, si, "Mermas y ajustes"],
        ["Alertas", "Todas", "Todas, salvo margen", no],
        ["Dashboard y reportes", si, si, no],
    ], anchos=[46, 18, 24, 24], junta=True)
    d.tabla(["Función", "Plan básico (USD 20)", "Plan avanzado (USD 40)"], [
        ["Comprobantes con OCR e IA, carga manual", si, si],
        ["Proveedores, ingredientes e historial de precios", si, si],
        ["Platos, escandallo, precio sugerido e importación de la carta", si, si],
        ["Alertas de precio, margen y comprobantes; resumen por correo", si, si],
        ["Dashboard", si, si],
        ["Usuarios", "1 (Dueño)", "Hasta 5, con roles"],
        ["Pedidos a proveedores", no, si],
        ["Control de stock, ventas del día, mermas y alerta de stock bajo", no, si],
        ["Reportes históricos y exportación a Excel", no, si],
    ], anchos=[56, 24, 26], junta=True)

    d.subseccion("6.4 Descripción de la arquitectura")
    d.parrafo("Según la etapa de Tecnología, el sistema sigue una arquitectura en capas. La aplicación web en "
              "Angular, publicada en Vercel, consume una API REST con HTTPS del Backend Core en Java con Spring "
              "Boot, alojado en Render, que concentra las reglas de negocio y el cálculo de costos. La lectura de "
              "comprobantes corre en un servicio separado en Python, también en Render, que toma las tareas de una "
              "cola en la base de datos. Supabase provee la base PostgreSQL, el almacenamiento de archivos y la "
              "autenticación, que emite los tokens JWT que el backend valida en cada solicitud. DeepSeek interpreta "
              "los textos y Brevo envía los correos. El detalle de componentes y despliegue se desarrolla en la "
              "etapa de Arquitectura.")

    d.subseccion("6.5 Superposiciones y dependencias")
    d.parrafo("Para funcionar, el sistema depende de que los siguientes servicios externos estén disponibles. Las "
              "consecuencias de una falla y sus controles están en el Análisis de riesgos (R3 y R4):")
    for rot, txt in [
        ("Vercel:", "publicación de la aplicación web."),
        ("Render:", "ejecución del Backend Core y del servicio de lectura de comprobantes."),
        ("Supabase:", "base de datos, archivos de los comprobantes, autenticación y copias de seguridad."),
        ("DeepSeek:", "validación e interpretación del texto de comprobantes y menús. Si no responde, los "
                      "comprobantes quedan en espera y se ofrece la carga manual."),
        ("Brevo:", "envío de correos (verificación, invitaciones, pedidos y resumen de alertas)."),
        ("WhatsApp:", "envío de pedidos mediante enlaces wa.me, desde la cuenta del propio usuario."),
        ("Google:", f"inicio de sesión con cuenta de Google, integrado en Supabase Auth {R.c('supa_google')}."),
    ]:
        d.vineta(txt, rotulo=rot)

    d.subseccion("6.6 Requisitos futuros")
    d.parrafo("Quedan fuera de esta versión, pero el diseño debe permitir incorporarlos más adelante:")
    for t in ["Aplicación nativa para Android e iOS reutilizando el código Angular.",
              "Integración con sistemas de punto de venta para descontar el stock con las ventas reales.",
              "Descarga automática de las facturas electrónicas emitidas a nombre del negocio.",
              "Carga de comprobantes reenviándolos por correo o por WhatsApp.",
              "Subrecetas y elaboraciones intermedias (salsas, masas, fondos).",
              "Consolidación de varios locales de un mismo dueño y sugerencias de compra según el consumo histórico."]:
        d.vineta(t)

    d.subseccion("6.7 Requisitos de interfaces")
    for rot, txt in [
        ("Interfaz de usuario:", "aplicación web adaptable a pantallas desde 360 píxeles de ancho; la cámara se "
                                 "usa desde el selector de archivos del navegador del celular."),
        ("Interfaces de software:", "API REST con JSON sobre HTTPS entre la aplicación web y el backend; Supabase "
                                    "Auth (correo y Google mediante OAuth 2.0); almacenamiento compatible con S3; "
                                    "PostgreSQL mediante JDBC; API de DeepSeek; API de Brevo; enlaces wa.me."),
        ("Interfaces de hardware:", "no requiere equipos especiales; para fotografiar comprobantes alcanza con un "
                                    "celular con cámara."),
        ("Comunicaciones:", "conexión a Internet; todo el tráfico cifrado con HTTPS."),
    ]:
        d.vineta(txt, rotulo=rot)

    d.subseccion("6.8 Requisitos funcionales")
    d.parrafo("Se presentan los requisitos funcionales de cada módulo. Los subrequisitos (por ejemplo, SG-1.1) "
              "describen variantes y mensajes de error del requisito principal.")
    for cod, nombre, _, _ in MODULOS:
        d.parrafo([(f"Módulo {nombre} ({cod})", OL)])
        d.tabla(["ID", "Requisito", "Descripción"], [[i, n, t] for i, n, t in RF[cod]], anchos=[11, 24, 92])

    d.subseccion("6.9 Requisitos no funcionales")
    d.parrafo("Los requisitos no funcionales fijan las condiciones de calidad. Varios son las medidas de control "
              "del Análisis de riesgos, que así quedan como requisitos verificables:")
    d.tabla(["ID", "Atributo", "Requisito"], [list(r) for r in RNF], anchos=[13, 24, 90])

    # 7 -------------------------------------------------------------
    d.seccion("7. Casos de uso")
    d.parrafo("Un caso de uso describe una interacción completa entre un actor y el sistema que le aporta un "
              "resultado. Los actores humanos son los tres roles, que heredan los casos de uso del rol de menor "
              "alcance (figura 1). Los actores externos son Google, el servicio OCR, DeepSeek, el servicio de "
              "correo, WhatsApp y el proveedor; el actor Sistema representa los procesos automáticos.")
    d.figura(F["actores"], "Actores humanos y su generalización.", ancho_pt=400)
    d.parrafo("Las figuras 2 a 5 muestran los casos de uso por módulo. Las relaciones «include» indican un caso "
              "que siempre se ejecuta dentro de otro; las «extend», uno que lo amplía de forma opcional.")
    d.figura(F["cu_sg"], "Casos de uso de Seguridad y cuentas.")
    d.figura(F["cu_id"], "Casos de uso de Ingesta de documentos.")
    d.figura(F["cu_pp"], "Casos de uso de Proveedores y Pedidos e Ingredientes.")
    d.figura(F["cu_pc"], "Casos de uso de Platos y costeo, Alertas y Reportes.")
    d.parrafo("La lista completa, con el actor principal y el plan en que está disponible cada caso, es la "
              "siguiente (el Dueño puede ejecutar todos los del Encargado y el Encargado los del Cocinero):")
    d.tabla(["ID", "Caso de uso", "Actores", "Módulo", "Plan"], [list(c) for c in CASOS], anchos=[11, 38, 38, 12, 15])

    # 8 -------------------------------------------------------------
    d.seccion("8. Especificación detallada de casos de uso")
    d.parrafo("Se especifican en detalle los once casos de uso principales, que cubren el recorrido central de "
              "Scandalo: entrar, cargar un comprobante, costear un plato, reponer insumos y controlar los "
              "márgenes. Cada especificación indica actores, tipo, propósito, precondiciones, flujo principal, "
              "subflujos, excepciones y postcondiciones.")
    for cid, nombre, filas in ESPECIFICACIONES:
        d.tabla([cid, nombre], [[k, v] for k, v in filas], anchos=[26, 100], junta=True)

    # 9 -------------------------------------------------------------
    d.seccion("9. Diagramas de secuencia")
    d.parrafo("Los diagramas de secuencia muestran, en orden temporal, los mensajes que intercambian el usuario y "
              "los componentes definidos en Tecnología para resolver cada caso de uso principal. Las flechas "
              "continuas son solicitudes y las punteadas, respuestas; los recuadros «alt» marcan caminos "
              "alternativos. El diagrama del procesamiento de comprobantes desarrolla el flujo de la propuesta "
              "técnica del equipo.")
    for i, (titulo, _, _, _) in enumerate(SECUENCIAS):
        d.figura(F[f"seq{i}"], f"Diagrama de secuencia: {titulo}.")

    # 10 ------------------------------------------------------------
    d.seccion("10. Diagramas de comunicación")
    d.parrafo("Los diagramas de comunicación representan los mismos intercambios, pero ordenados según qué "
              "componentes se conectan entre sí. Cada enlace lleva los mensajes que viajan por él, numerados en "
              "el orden de la secuencia; las respuestas se omiten. Permiten ver rápidamente qué componentes "
              "intervienen en cada caso y cuáles concentran la comunicación: el Backend Core y la base de datos.")
    for i, (titulo, _, _, _) in enumerate(SECUENCIAS):
        d.figura(F[f"com{i}"], f"Diagrama de comunicación: {titulo}.")

    # 11 ------------------------------------------------------------
    d.seccion("11. Mock-ups y navegación")
    d.parrafo("Los mock-ups muestran qué información y qué acciones tiene cada pantalla, a partir de los casos de "
              "uso. El equipo diseñó las pantallas en Figma, en el archivo «Scandalo - Prototipo», con la "
              "identidad visual de la aplicación: el logo, la paleta naranja y azul petróleo, tarjetas de fondo "
              "gris claro y un menú lateral fijo. En el celular, las mismas pantallas se apilan en una sola "
              "columna y el menú pasa a una barra inferior.")

    d.subseccion("11.1 Mapa de navegación")
    d.parrafo("Después de ingresar y elegir el negocio, el usuario llega al inicio, desde donde accede a cada "
              "módulo. Desde una alerta se puede ir directo a la pantalla afectada.")
    d.figura(F["nav"], "Mapa de navegación entre pantallas.")

    d.subseccion("11.2 Menú lateral y datos de ejemplo")
    d.parrafo("El menú lateral agrupa las secciones con nombres pensados para el usuario del local: **Insumos** "
              "corresponde al módulo Ingredientes, **Proveedores** a Proveedores y pedidos, **Menú** a Platos y "
              "costeo, **Facturas** a Ingesta de documentos y **Reportes y alertas** a los módulos AN y RD. Arriba del menú se listan los negocios del usuario (en el ejemplo, «Donato Resto» y «Donato "
              "Delivery»): elegir uno cambia todos los datos de la pantalla (SG-5). Los nombres, importes y "
              "porcentajes son de ejemplo y se repiten entre pantallas: el precio de un insumo es el mismo en la "
              "lista de insumos, en la factura que lo trajo y en el escandallo de los platos que lo usan.")

    d.subseccion("11.3 Pantallas")
    d.parrafo("El registro permite crear la cuenta con Google o con correo y contraseña, con la regla de la "
              "contraseña a la vista y la aceptación expresa de los Términos y Condiciones y la Política de "
              "Privacidad; avisa que se envía un correo de verificación (CU-01 y SG-1).")
    d.figura(F["f_registro"], "Crear una cuenta.", ancho_pt=390)
    d.parrafo("En el primer ingreso se da de alta el negocio: nombre, rubro, CUIT opcional, moneda y plan, con "
              "lo que incluye cada uno. Quien lo crea queda como Dueño (CU-04 y SG-2).")
    d.figura(F["f_alta"], "Dar de alta el negocio.", ancho_pt=390)
    d.parrafo("La pantalla de ingreso ofrece Google o el correo y la contraseña, y recuerda que al ingresar se "
              "aceptan los Términos y Condiciones y la Política de Privacidad (CU-02).")
    d.figura(F["f_login"], "Ingresar.", ancho_pt=390)
    d.parrafo("El dashboard muestra el costo promedio por plato, el food cost promedio, el precio promedio de "
              "venta y los platos analizados, con su variación respecto del mes anterior. Debajo están la "
              "evolución del costo de los insumos, las últimas alertas, los platos con mejor margen y "
              "recomendaciones de precio (CU-29 y RD-1). El diseño incluye una pantalla igual para el segundo "
              "negocio del ejemplo, que no se repite acá.")
    d.figura(F["f_dash"], "Dashboard del negocio.", ancho_pt=390)
    d.parrafo("La carga de comprobantes está pensada para el celular: se elige si es una factura, un remito o la "
              "carta y se saca la foto con un solo toque, o se elige un archivo JPG, PNG o PDF (CU-08). El "
              "proveedor es opcional, porque se detecta al leer el comprobante.")
    d.figura(F["f_cargar"], "Cargar comprobante (celular).", ancho_pt=190)
    d.parrafo("La pantalla de facturas permite subir un archivo y lista los comprobantes con su proveedor, CUIT, "
              "fecha, total, estado (procesado, pendiente o con errores) y origen (PDF o imagen). También resume "
              "el gasto del mes por categoría (CU-08 y CU-12).")
    d.figura(F["f_facturas"], "Facturas.", ancho_pt=390)
    d.parrafo("La revisión muestra la foto del comprobante junto a los datos leídos. Cada ítem se vincula a un "
              "insumo de la lista; el que no coincide con ninguno queda marcado para que el usuario lo elija o lo "
              "deje afuera. Antes de confirmar, un aviso indica qué precios van a cambiar y que se recalculan los "
              "platos afectados (CU-10).")
    d.figura(F["f_revisar"], "Revisar factura.", ancho_pt=390)
    d.parrafo("La pantalla de insumos lista cada ingrediente con su categoría, unidad, precio vigente, variación "
              "e historial reciente. Al costado resume cuántos precios subieron en los últimos 30 días y cuáles "
              "aumentaron más. Desde abajo se actualizan precios a mano, se importa una factura o se carga un "
              "insumo nuevo (CU-17 y CU-18).")
    d.figura(F["f_insumos"], "Insumos.", ancho_pt=390)
    d.parrafo("Proveedores lista cada proveedor con su CUIT, WhatsApp, cantidad de insumos, última compra y "
              "estado; el elegido muestra al costado sus datos de contacto, los insumos que se le compran y sus "
              "últimos comprobantes, y desde ahí se edita, se desactiva o se le arma un pedido (CU-13, PP-1 y "
              "PP-2). Un gráfico compara las compras del último mes por proveedor.")
    d.figura(F["f_prov"], "Proveedores.", ancho_pt=390)
    d.parrafo("El pedido propone las cantidades de los insumos que están debajo del stock mínimo, calcula el total "
              "con el último precio de cada uno y arma el mensaje para el proveedor, que se envía por WhatsApp o "
              "por correo (CU-14 y CU-15). Es una función del plan avanzado.")
    d.figura(F["f_pedido"], "Nuevo pedido.", ancho_pt=390)
    d.parrafo("El menú presenta los platos como tarjetas con su costo, precio y margen, filtrables por categoría, "
              "y destaca los de menor y mayor margen. Desde ahí se crea o duplica un plato y se importa la carta "
              "desde una imagen (CU-21, CU-23 y CU-24).")
    d.figura(F["f_menu"], "Menú.", ancho_pt=390)
    d.parrafo("El escandallo del plato detalla la cantidad y el costo de cada ingrediente por porción, el costo "
              "total, el precio de carta, el margen real y el precio sugerido según el margen objetivo. Un "
              "simulador muestra cómo cambiaría el margen con otro precio antes de aplicarlo (CU-21 y CU-23). El "
              "ejemplo es la milanesa napolitana: $ 3.820 de costo y $ 12.500 de precio, un margen de 69,4%.")
    d.figura(F["f_plato"], "Escandallo de un plato.", ancho_pt=390)
    d.parrafo("Reportes y alertas ordena los avisos por severidad (aumentos de precio, márgenes debajo del "
              "objetivo, stock bajo y facturas con errores), cada uno con un acceso directo a la pantalla "
              "afectada. Al costado se configuran los umbrales y el resumen diario por correo, y se descargan los "
              "reportes en Excel del plan avanzado (CU-27).")
    d.figura(F["f_alertas"], "Reportes y alertas.", ancho_pt=390)
    d.parrafo("El perfil reúne los datos personales, el cambio de contraseña, el resumen diario por correo, los "
              "negocios del usuario con su rol, la descarga de los datos personales y la baja de la cuenta, que "
              "queda bloqueada mientras el usuario sea el único Dueño de un negocio (CU-06 y SG-7).")
    d.figura(F["f_perfil"], "Perfil.", ancho_pt=390)
    d.parrafo("La configuración del negocio tiene las pestañas de datos, usuarios y plan. En «Usuarios» el Dueño "
              "ve quién trabaja en el negocio, cambia roles, quita accesos e invita a una persona como Encargado "
              "o Cocinero; la invitación pendiente muestra cuándo vence. Al costado se resume el plan vigente "
              "(CU-05, SG-6 y SG-8).")
    d.figura(F["f_usuarios"], "Usuarios del negocio.", ancho_pt=390)

    # 12 ------------------------------------------------------------
    d.seccion("12. Diagrama de objetos")
    d.parrafo("El diagrama de objetos muestra una instantánea del sistema en funcionamiento: los objetos concretos "
              "que existen en un momento dado y cómo se relacionan. Se toma el ejemplo de la pizzería del "
              "prototipo, justo después de confirmar una factura de 5 kg de queso mozzarella a $ 8.000 por kg (antes "
              "costaba $ 7.800).")
    d.figura(F["obj"], "Diagrama de objetos después de confirmar una factura.")
    d.parrafo("La factura registra el nuevo precio en el historial, actualiza el costo vigente del queso y genera "
              "la entrada de stock (de 7 a 12 kg). Como el queso se usa en la pizza mozzarella, el sistema "
              "recalcula el plato: el ítem pasa a costar $ 2.000 y el costo de la pizza, sumando los otros seis "
              "ingredientes, sube de $ 2.949,50 a $ 2.999,50. Con un margen objetivo del 65%, el precio sugerido "
              "es $ 2.999,50 ÷ 0,35 = $ 8.570. El precio de carta, $ 8.450, ahora deja un margen real del 64,5%, "
              "medio punto por debajo del objetivo, por lo que el sistema genera una alerta de margen en riesgo "
              "con severidad de advertencia. El aumento del queso (2,6%) no llega al umbral del 5%, así que no "
              "genera una alerta de aumento de precio.")
    d.parrafo("El ejemplo usa un atributo que el modelo de la propuesta técnica no tenía: el precio de carta del "
              "plato, necesario para calcular el margen real y la alerta de margen en riesgo. Se incorpora en la "
              "etapa de Diseño.", nota_destacada=True)

    # 13 ------------------------------------------------------------
    d.seccion("13. Conclusión")
    n_rf = sum(len(v) for v in RF.values())
    d.parrafo(f"Esta etapa traduce la formulación del proyecto en una especificación concreta. Scandalo queda "
              f"definido por {len(MODULOS)} módulos, {n_rf} requisitos funcionales, {len(RNF)} requisitos no "
              f"funcionales y {len(CASOS)} casos de uso, de los cuales los {len(ESPECIFICACIONES)} principales se "
              "especificaron en detalle; los recorridos centrales se modelaron con diagramas de secuencia y de "
              "comunicación, las pantallas diseñadas en Figma y un diagrama de objetos.")
    d.parrafo("Los requisitos mantienen la coherencia con la Parte 1: los módulos son los del diagrama de "
              "componentes de Tecnología; la división en planes respalda los precios de Rentabilidad; la revisión "
              "obligatoria antes de confirmar un comprobante, las copias diarias, el aislamiento por negocio y los "
              "servicios reemplazables convierten en requisitos las medidas de control de R1 a R4; y el "
              "consentimiento, el envío de solo texto a la IA y la baja de la cuenta responden a la Ley 25.326. "
              "El ingreso con Google suma un dato a la Política de Privacidad de Responsabilidad legal.")
    d.parrafo("A partir de acá, la etapa de Diseño definirá el diagrama de clases y el modelo de datos definitivo, "
              "incorporando el precio de carta; Arquitectura detallará los componentes, el despliegue y el plan de "
              "pruebas, que verificará cada requisito de esta etapa; y el Manual de usuario se apoyará en los "
              "casos de uso y las pantallas aquí definidos.")
    d.referencias(R.lista())
    return d
