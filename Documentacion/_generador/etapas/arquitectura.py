"""Arquitectura - Scandalo (cap. 14, tercera etapa de la Parte 2).

Decisiones del usuario (2026-12-14):
- El ingreso con correo y contraseña pasa por el Backend Core, que cuenta los intentos fallidos y bloquea la cuenta
  15 minutos al quinto (SG-3.1). El hook de Supabase que lo permitiría (Password Verification Attempt) solo existe en
  los planes Teams y Enterprise. El ingreso con Google sigue directo con Supabase Auth.
- Row Level Security activado sin políticas en todas las tablas; el backend usa un rol propio que lo saltea.
- Plan de pruebas con una herramienta por capa: JUnit y Mockito, pytest, Vitest (runner por defecto de Angular),
  Postman y Playwright. Integración continua con GitHub Actions en la organización scandalo-ecosystem (usuario,
  2026-12-14); lote de al menos 50 comprobantes reales de al menos 5 proveedores para medir RNF-02 y RNF-03.

Hallazgo: el correo propio de Supabase Auth admite 2 mensajes por hora y no sirve para producción; los correos de
verificación y recuperación salen por Brevo como SMTP propio.
"""

import os
import tempfile

import diagramas as G
from referencias import Citador

ETAPA = "Arquitectura"
CARPETA = "Parte 2/2.3 Arquitectura"
ARCHIVO = "Arquitectura - Scandalo"

B = {"b": True}

# ====================================================================== datos
MODULOS = [("SG", "Seguridad y cuentas"), ("ID", "Ingesta de documentos"), ("PP", "Proveedores y pedidos"),
           ("IN", "Ingredientes"), ("PC", "Platos y costeo"), ("AN", "Alertas y notificaciones"),
           ("RD", "Reportes y dashboard")]

ENDPOINTS = [
    ("SG", "POST /auth/ingresar", "Ingreso con correo y contraseña; controla los intentos fallidos.", "CU-02"),
    ("SG", "GET /me/negocios", "Negocios del usuario y su rol en cada uno.", "CU-02"),
    ("SG", "POST /negocios/{id}/invitaciones", "Invita a un usuario con un rol (plan avanzado).", "CU-05"),
    ("ID", "POST /comprobantes", "Sube uno o más archivos y crea las tareas de lectura (202 Aceptado).", "CU-08"),
    ("ID", "GET /comprobantes/{id}", "Datos extraídos, archivo original y sugerencias de vinculación.", "CU-10"),
    ("ID", "POST /comprobantes/{id}/confirmar", "Confirma en una transacción (409 si está repetido).", "CU-10"),
    ("ID", "POST /comprobantes/{id}/anular", "Revierte stock y costo.", "CU-12"),
    ("PP", "POST /pedidos/sugerido", "Arma el borrador con los ingredientes bajo el mínimo.", "CU-14"),
    ("PP", "POST /pedidos/{id}/enviar", "Envía por correo o devuelve el enlace wa.me.", "CU-15"),
    ("IN", "GET /ingredientes?buscar=", "Ingredientes con su costo vigente.", "CU-17, CU-21"),
    ("IN", "POST /ventas, POST /ajustes", "Ventas del día y ajustes o mermas (plan avanzado).", "CU-19, CU-20"),
    ("PC", "POST /platos, PUT /platos/{id}", "Alta y edición del escandallo; devuelve costo y precio sugerido.",
     "CU-21"),
    ("PC", "POST /cartas/importar", "Crea la tarea de lectura de un menú.", "CU-24"),
    ("AN", "GET /alertas, PATCH /alertas/{id}", "Bandeja de alertas; marcar como leída o resuelta.", "CU-27"),
    ("RD", "GET /dashboard, GET /reportes/{tipo}", "Indicadores y reportes; ?formato=xlsx para Excel.",
     "CU-29 a CU-31"),
]

ENTORNOS = [
    ("Local", "Computadora de cada integrante", "Angular, Spring Boot y el servicio OCR en la misma máquina, "
     "contra un proyecto de Supabase de desarrollo.", "Programar y correr las pruebas unitarias."),
    ("Desarrollo y pruebas", "Planes gratuitos de Vercel, Render y Supabase", "Los servicios gratuitos de Render "
     "se suspenden tras 15 minutos sin tráfico; el backend despierta al servicio OCR con una solicitud al crear "
     "una tarea.", "Pruebas de integración, de API y de punta a punta; demostraciones a la cátedra."),
    ("Producción", "Vercel Pro, Render Pro y Supabase Pro (São Paulo)", "Aplicación web en el dominio scandalo.com.ar (NIC Argentina, apuntado a Vercel). Backend Core 0,5 CPU / 512 MB; servicio "
     "OCR 1 CPU / 2 GB como servicio en segundo plano; backups diarios con 7 días de retención.",
     "Atender a los locales desde el lanzamiento (Costos y Rentabilidad)."),
]

NIVELES = [
    ("Unitarias", "Clases y funciones aisladas: cálculo del escandallo, conversión de unidades, umbrales de "
     "alerta, bloqueo por intentos.", "JUnit y Mockito (backend); pytest (OCR); Vitest (web)", "En cada cambio"),
    ("Integración", "Repositorios contra una base PostgreSQL de prueba, restricciones, transacciones y la cola.",
     "JUnit (backend); pytest (OCR)", "En cada cambio del acceso a datos"),
    ("API", "Respuestas, códigos de estado, permisos por rol y aislamiento por negocio.", "Postman",
     "Antes de cada versión"),
    ("Interfaz (punta a punta)", "Flujos completos en el navegador, en computadora y celular.", "Playwright",
     "Antes de cada versión"),
    ("Precisión y tiempos", "Lectura de comprobantes reales y tiempos de respuesta.", "pytest y JUnit",
     "Al cambiar el OCR o la IA, y antes del lanzamiento"),
    ("Aceptación", "Casos funcionales de la sección 5.2 con usuarios de locales.", "Manual, con planilla de "
     "resultados", "Antes del lanzamiento"),
]

# Casos de prueba funcionales: (id, nombre, requisito, dependencias, objetivo, tipo, técnica, casos)
PRUEBAS = [
    ("CP-01", "Ingreso con correo y contraseña", "SG-3, SG-5", "CU-01 (cuenta creada)",
     "Ingresar con correo y contraseña y bloquear la cuenta tras 5 intentos fallidos seguidos.", "Caja negra",
     "Partición de equivalencia y valor límite (cantidad de intentos)", [
         ("CP-01.1", "Correo y clave correctos; cuenta verificada con un negocio.", "Se abre el dashboard del "
          "negocio."),
         ("CP-01.2", "Clave incorrecta (primer intento).", "Mensaje “Correo o contraseña incorrectos.”; el "
          "contador queda en 1."),
         ("CP-01.3", "Cuatro intentos fallidos y después la clave correcta.", "Ingresa; el contador vuelve a 0."),
         ("CP-01.4", "Quinto intento fallido seguido.", "La cuenta queda bloqueada 15 minutos; aun con la clave "
          "correcta se rechaza el ingreso y se informa cuándo reintentar."),
         ("CP-01.5", "Clave correcta 15 minutos después del bloqueo.", "Ingresa."),
         ("CP-01.6", "Cuenta sin verificar.", "Mensaje con la opción de reenviar el correo de verificación."),
         ("CP-01.7", "Usuario con dos negocios.", "Se muestra la lista para elegir el negocio."),
     ]),
    ("CP-02", "Ingreso con Google", "SG-1.2, SG-1.4", "—", "Registrarse e ingresar con una cuenta de Google.",
     "Caja negra", "Partición de equivalencia", [
         ("CP-02.1", "Cuenta de Google nueva; acepta los permisos.", "Se crea la cuenta con nombre, correo y foto; "
          "se piden la aceptación de los Términos y el alta del negocio."),
         ("CP-02.2", "El usuario no concede los permisos.", "Mensaje “No pudimos ingresar con Google. Intentá "
          "nuevamente.”"),
         ("CP-02.3", "Falla la conexión durante el ingreso.", "El mismo mensaje; no se crea ninguna cuenta."),
     ]),
    ("CP-03", "Carga de comprobantes", "ID-1", "CP-01", "Aceptar solo archivos JPG, PNG o PDF de hasta 10 MB y "
     "hasta 10 por carga.", "Caja negra", "Valor límite", [
         ("CP-03.1", "Una foto JPG de 10 MB.", "El comprobante queda “En proceso”."),
         ("CP-03.2", "Un PDF de 10,1 MB.", "Mensaje “El archivo debe ser JPG, PNG o PDF de hasta 10 MB.”"),
         ("CP-03.3", "Un archivo .docx.", "El mismo mensaje; no se crea ninguna tarea."),
         ("CP-03.4", "Diez archivos válidos.", "Se crean diez tareas de lectura."),
         ("CP-03.5", "Once archivos válidos.", "Se rechaza la carga y se indica el máximo de 10 archivos."),
     ]),
    ("CP-04", "Procesamiento automático", "ID-2, RNF-02", "CP-03", "Leer el comprobante con el motor que "
     "corresponde y dejarlo listo para revisar.", "Caja negra", "Ruta básica y prueba de condición", [
         ("CP-04.1", "Factura en PDF con texto.", "Se extrae con pdfminer.six; queda “Por revisar” en menos de 60 "
          "segundos."),
         ("CP-04.2", "Foto de una factura tomada con el celular.", "Se reconoce con docTR; queda “Por revisar”."),
         ("CP-04.3", "Foto de una carta de restaurante subida como comprobante.", "Queda marcada “No parece una "
          "factura ni un remito”."),
         ("CP-04.4", "Servicio de IA no disponible.", "Tres intentos; después, aviso de error y opción de carga "
          "manual."),
     ]),
    ("CP-05", "Revisión y confirmación", "ID-3, IN-2, PP-2", "CP-04",
     "Confirmar un comprobante y actualizar costos, historial y stock en una sola operación.", "Caja negra",
     "Partición de equivalencia", [
         ("CP-05.1", "Factura MM-002154 de Mayorista Central ($32.150): harina, aceite, arroz y sal, cada ítem "
          "vinculado.", "Comprobante confirmado; costo de los cuatro ingredientes actualizado, historial de precios "
          "y entrada de stock registrados; platos recalculados."),
         ("CP-05.2", "Otra factura MM-002154 del mismo proveedor.", "Mensaje “Este comprobante ya fue cargado el "
          "dd/mm/aaaa”; no se permite confirmar."),
         ("CP-05.3", "Total del comprobante distinto de la suma de los ítems.", "Aviso de diferencia; se permite "
          "confirmar."),
         ("CP-05.4", "Un ítem sin vincular a ningún ingrediente.", "Queda marcado “Sin vincular: revisar”; no se "
          "permite confirmar hasta vincularlo, crear el ingrediente o dejarlo afuera."),
     ]),
    ("CP-06", "Anulación de un comprobante", "ID-5, RNF-12", "CP-05",
     "Anular un comprobante confirmado sin perder la trazabilidad.", "Caja negra", "Ruta básica", [
         ("CP-06.1", "Anular la factura confirmada en CP-05.1.", "Estado “Anulado”; el stock se revierte con un "
          "movimiento de reversión y cada ingrediente vuelve a su costo anterior."),
     ]),
    ("CP-07", "Validación del escandallo", "PC-1, PC-2", "CP-01", "Rechazar valores fuera de rango al crear un "
     "plato.", "Caja negra", "Valor límite", [
         ("CP-07.1", "Margen objetivo 0% y 95%.", "Se aceptan."),
         ("CP-07.2", "Margen objetivo −1% y 95,01%.", "El campo se marca como inválido y no se guarda."),
         ("CP-07.3", "Merma 0% y 99%.", "Se aceptan."),
         ("CP-07.4", "Merma 100%.", "El campo se marca como inválido."),
         ("CP-07.5", "Cantidad bruta 0 y 0,001.", "Se rechaza 0; se acepta 0,001."),
         ("CP-07.6", "Rendimiento 0 porciones.", "El campo se marca como inválido."),
     ]),
    ("CP-08", "Cálculo del costo y del precio", "PC-3, IN-7, RNF-11", "CP-07",
     "Calcular el escandallo con decimales exactos.", "Caja negra (automatizada en JUnit)",
     "Casos con resultado conocido", [
         ("CP-08.1", "Milanesa napolitana: nueve ingredientes, rendimiento 1.", "Costo del plato $3.820,00."),
         ("CP-08.2", "Margen objetivo 65%.", "Precio sugerido $3.820 ÷ 0,35 = $10.914,29."),
         ("CP-08.3", "Precio de carta $12.500.", "Margen real 69,44%."),
         ("CP-08.4", "Precio de carta $13.500.", "Margen real 71,70%."),
         ("CP-08.5", "200 g de carne en la receta; el ingrediente está en kg a $8.400.", "Costo del ítem $1.680,00 "
          "(conversión de g a kg)."),
         ("CP-08.6", "0,250 kg de papas con 20% de merma.", "Cantidad neta 0,200 kg (informativa); el costo se "
          "calcula sobre la cantidad bruta."),
     ]),
    ("CP-09", "Recálculo y alertas", "PC-4, AN-1", "CP-05, CP-08",
     "Generar la alerta correcta cuando cambia un costo o un margen.", "Caja negra", "Valor límite", [
         ("CP-09.1", "El costo de un ingrediente sube 4,99% (umbral 5%).", "No se genera alerta."),
         ("CP-09.2", "Sube 5,00%.", "Alerta de aumento de precio, advertencia."),
         ("CP-09.3", "Sube 15,00%.", "Alerta de aumento de precio, crítica."),
         ("CP-09.4", "Margen real 64,9% con objetivo 65%.", "Alerta de margen en riesgo, advertencia."),
         ("CP-09.5", "Margen real 55,0% (10 puntos por debajo).", "Advertencia."),
         ("CP-09.6", "Margen real 54,9%.", "Alerta crítica."),
     ]),
    ("CP-10", "Armado y envío de un pedido", "PP-3, PP-4", "CP-05 (plan avanzado)",
     "Sugerir la cantidad a pedir y enviar el pedido.", "Caja negra", "Ruta básica y partición de equivalencia", [
         ("CP-10.1", "Mozzarella con stock actual 4 kg, mínimo 10 kg y deseado 16 kg; último precio $6.330.",
          "Se sugieren 12 kg a $6.330, subtotal $75.960; el pedido queda en Borrador."),
         ("CP-10.2", "Enviar por WhatsApp.", "Se abre el enlace wa.me con el mensaje armado; el pedido pasa a "
          "Enviado con la fecha y el canal."),
         ("CP-10.3", "Proveedor sin teléfono.", "Se pide completar el teléfono antes de enviar."),
         ("CP-10.4", "Falla el envío por correo.", "Mensaje “No pudimos enviar el correo. Probá de nuevo o usá "
          "WhatsApp.”; el pedido sigue en Borrador."),
     ]),
    ("CP-11", "Permisos por rol y por plan", "PC-7, AN-5, SG-8", "CP-01",
     "Mostrar a cada rol y a cada plan solo lo que le corresponde.", "Caja negra", "Partición de equivalencia", [
         ("CP-11.1", "El Cocinero abre la receta de un plato.", "Ve ingredientes y cantidades, sin costos ni precios."),
         ("CP-11.2", "El Cocinero pide el plato directamente a la API.", "La respuesta no incluye costos ni "
          "precios."),
         ("CP-11.3", "Un negocio en plan básico entra a Proveedores para armar un pedido.", "La función aparece "
          "bloqueada con la indicación del plan avanzado; la API responde 403."),
         ("CP-11.4", "Se genera una alerta de margen.", "La ven el Dueño; no la ven el Encargado ni el Cocinero."),
     ]),
    ("CP-12", "Aislamiento entre negocios", "RNF-05", "CP-01", "Impedir que un negocio vea datos de otro.",
     "Caja negra (seguridad)", "Prueba de condición", [
         ("CP-12.1", "Un usuario del negocio A pide un comprobante del negocio B por su identificador.",
          "Respuesta 404, sin revelar que existe."),
         ("CP-12.2", "Un usuario indica como negocio activo uno al que no pertenece.", "Respuesta 403."),
         ("CP-12.3", "Consulta directa a una tabla con la clave pública de Supabase.", "Sin acceso (RLS sin "
          "políticas)."),
     ]),
]

AUTOMATIZACION = [
    ("Backend: unitarias", "JUnit y Mockito", "Plato e ItemReceta (CP-08), umbrales de alerta (CP-09), conversión "
     "de unidades, bloqueo por intentos (CP-01) y servicios con repositorios simulados.", "PC-3, AN-1, SG-3.1"),
    ("Backend: integración", "JUnit con PostgreSQL de prueba", "Restricciones CHECK y únicas (CP-05.2), "
     "transacciones de confirmar y anular (CP-06), dos consumidores de la cola sin tomar la misma tarea, y el "
     "recálculo de 200 platos en menos de 5 segundos.", "ID-3, ID-5, RNF-01"),
    ("API", "Postman", "Colección con un token por rol: códigos 202, 200, 403, 404 y 409; permisos (CP-11) y "
     "aislamiento (CP-12).", "RNF-05, PC-7"),
    ("Servicio OCR", "pytest", "Elección del extractor, reintentos, y un lote de comprobantes reales "
     "anonimizados para medir la precisión (90% de los campos) y el tiempo (90% en menos de 60 s).",
     "ID-2, RNF-02, RNF-03"),
    ("Aplicación web", "Vitest", "Componentes, guardas de ruta e interceptor JWT.", "SG-8, RNF-07"),
    ("Punta a punta", "Playwright", "CP-01, CP-03, CP-05, CP-07 y CP-10 en Chromium, Firefox y WebKit, con "
     "pantalla de computadora y de 360 píxeles.", "RNF-07, RNF-08"),
]


# ====================================================================== figuras
def _fig_componentes(ruta):
    L = G.Lienzo(132)
    # aplicación web
    G.componente(L, 4, 100, 40, 20, "Aplicación web", "Angular · Vercel", relleno=G.VERDE)
    # Backend Core
    L.caja(52, 60, 68, 68, relleno=G.FONDO, borde=G.DORADO, radio=1.5, lw=0.9, z=1, estilo="--")
    L.texto(55, 124.5, "Backend Core (Java + Spring Boot · Render)", size=5.8, b=True, ha="left", z=4)
    mods = [f"{c} · {n}" for c, n in MODULOS] + ["Acceso a datos (repositorios JDBC)"]
    for i, m in enumerate(mods):
        x = 55 if i % 2 == 0 else 87.5
        y = 106 - (i // 2) * 14
        G.componente(L, x, y, 30, 12, m, estereotipo=None, size=4.8)
    # Supabase
    L.caja(128, 70, 43, 58, relleno=G.FONDO, borde=G.DORADO, radio=1.5, lw=0.9, z=1, estilo="--")
    L.texto(131, 124.5, "Supabase (São Paulo)", size=5.8, b=True, ha="left", z=4)
    G.componente(L, 131, 104, 37, 15, "Supabase Auth", "correos por Brevo (SMTP) · Google", estereotipo=None,
                 size=5.2)
    G.componente(L, 131, 88, 37, 12, "PostgreSQL", "19 tablas + intentos · RLS", estereotipo=None, size=5.2)
    G.componente(L, 131, 73, 37, 12, "Almacenamiento", "bucket compatible con S3", estereotipo=None, size=5.2)
    # servicio OCR
    G.componente(L, 128, 40, 43, 20, "Servicio OCR", "Python · docTR · pdfminer.six · Render")
    # externos
    G.componente(L, 4, 6, 36, 14, "WhatsApp", "enlace wa.me", borde=G.BORDE, estereotipo="external", size=5.2)
    G.componente(L, 84, 6, 36, 14, "Brevo", "correo transaccional", borde=G.BORDE, estereotipo="external",
                 size=5.2)
    G.componente(L, 128, 6, 43, 14, "DeepSeek", "API de IA (solo texto)", borde=G.BORDE, estereotipo="external",
                 size=5.2)
    # dependencias
    G.uso(L, [(44, 112), (52, 112)])
    L.texto(48, 115.5, "REST + JWT", size=4.5, i=True, color=G.GRIS, z=6)
    G.uso(L, [(30, 120), (30, 129.5), (124.5, 129.5), (124.5, 115), (131, 115)], "ingreso con Google", pos=0.5)
    G.uso(L, [(24, 100), (24, 20)], "abre el enlace", pos=0.45)
    G.uso(L, [(120, 110), (131, 110)])
    L.texto(125.5, 107.6, "clave", size=4.3, i=True, color=G.GRIS, z=6)
    G.uso(L, [(120, 94), (131, 94)])
    L.texto(125.5, 91.6, "JDBC", size=4.3, i=True, color=G.GRIS, z=6)
    G.uso(L, [(120, 79), (131, 79)])
    L.texto(125.5, 76.6, "S3", size=4.3, i=True, color=G.GRIS, z=6)
    G.uso(L, [(102, 60), (102, 20)], "pedidos y resumen", pos=0.5)
    G.uso(L, [(149.5, 60), (149.5, 70)])
    L.texto(151, 65, "cola y archivos", size=4.5, i=True, color=G.GRIS, ha="left", z=6)
    G.uso(L, [(149.5, 40), (149.5, 20)], "texto", pos=0.5)
    return L.guardar(ruta)


def _fig_backend(ruta):
    L = G.Lienzo(100)
    G.componente(L, 4, 80, 165, 14, "SG · Seguridad y cuentas", "filtro JWT · negocio activo, rol y plan · "
                 "intentos de ingreso · usuarios e invitaciones", relleno=G.VERDE, estereotipo="component")
    caja = {"ID": (4, 50), "IN": (66, 50), "PC": (128, 50), "PP": (4, 20), "RD": (66, 20), "AN": (128, 20)}
    nombres = dict(MODULOS)
    for k, (x, y) in caja.items():
        G.componente(L, x, y, 41, 16, f"{k} · {nombres[k]}", estereotipo=None, size=5.2,
                     detalle="controlador · servicio · repositorio")
    for x in (24.5, 86.5, 148.5):
        G.uso(L, [(x, 66), (x, 80)])
    L.texto(171, 73, "todos los módulos usan SG", size=4.4, i=True, color=G.GRIS, ha="right", z=6)
    G.uso(L, [(45, 58), (66, 58)], "costo y stock", desplazar=(0, 2.4))
    G.uso(L, [(107, 58), (128, 58)], "evento: costo", desplazar=(0, 2.4))
    G.uso(L, [(148.5, 50), (148.5, 36)], "evento: plato recalculado", desplazar=(0, 0))
    G.uso(L, [(24.5, 50), (24.5, 36)], "proveedor y recepción", desplazar=(0, 0))
    G.uso(L, [(45, 31), (55, 31), (55, 54), (66, 54)], "stock y precios", pos=0.5, desplazar=(0, 0))
    G.uso(L, [(86.5, 36), (86.5, 50)], "lee", pos=0.5)
    G.uso(L, [(66, 25), (45, 25)], "lee")
    G.uso(L, [(107, 28), (117, 28), (117, 54), (128, 54)], "lee", pos=0.5)
    L.caja(4, 3, 165, 9, "Acceso a datos: repositorios JDBC sobre PostgreSQL (un rol propio que saltea RLS)",
           relleno=G.BLANCO, borde=G.BORDE, size=5.2, radio=0.8)
    for x in (24.5, 86.5, 148.5):
        G.uso(L, [(x, 20), (x, 12)])
    return L.guardar(ruta)


def _fig_web_ocr(ruta):
    L = G.Lienzo(92)
    # aplicación web
    L.caja(3, 3, 82, 86, relleno=G.FONDO, borde=G.DORADO, radio=1.5, lw=0.9, z=1, estilo="--")
    L.texto(6, 85, "Aplicación web (Angular)", size=5.8, b=True, ha="left", z=4)
    pantallas = ["Ingreso", "Dashboard", "Facturas", "Insumos", "Proveedores", "Menú", "Reportes y alertas",
                 "Configuración"]
    for i, p in enumerate(pantallas):
        x = 6 if i % 2 == 0 else 45
        y = 70 - (i // 2) * 10
        G.componente(L, x, y, 36, 8, p, estereotipo=None, size=4.8)
    G.componente(L, 6, 22, 76, 9, "Servicios de API (uno por módulo)", estereotipo=None, size=4.8)
    G.componente(L, 6, 7, 36, 10, "Interceptor JWT", estereotipo=None, size=4.8)
    G.componente(L, 45, 7, 37, 10, "Guardas de rol y plan", estereotipo=None, size=4.8)
    G.uso(L, [(44, 40), (44, 31)], "usan")
    G.uso(L, [(24, 22), (24, 17)])
    # servicio OCR
    L.caja(92, 3, 79, 86, relleno=G.FONDO, borde=G.DORADO, radio=1.5, lw=0.9, z=1, estilo="--")
    L.texto(95, 85, "Servicio OCR (Python)", size=5.8, b=True, ha="left", z=4)
    G.componente(L, 95, 66, 73, 12, "Consumidor de la cola", "toma la tarea pendiente más antigua (SKIP LOCKED)",
                 estereotipo=None, size=5)
    G.componente(L, 95, 46, 73, 12, "ProcesadorComprobantes", "hasta 3 intentos por tarea", estereotipo=None,
                 size=5)
    G.componente(L, 95, 24, 34, 14, "Extractores", "pdfminer.six · docTR", estereotipo=None, size=5)
    G.componente(L, 134, 24, 34, 14, "Agentes de IA", "validador · identificador · monitor", estereotipo=None,
                 size=5)
    G.componente(L, 95, 6, 73, 10, "Escritor de resultados", "resultado, estado y aviso", estereotipo=None, size=5)
    G.uso(L, [(131.5, 66), (131.5, 58)])
    G.uso(L, [(112, 46), (112, 38)])
    G.uso(L, [(151, 46), (151, 38)])
    G.uso(L, [(131.5, 46), (131.5, 16)])
    return L.guardar(ruta)


def _fig_despliegue(ruta):
    L = G.Lienzo(124)
    # dispositivo y Vercel
    G.nodo(L, 3, 84, 40, 32, "Celular o computadora", "device")
    G.nodo(L, 6, 87, 33, 20, "Navegador web", "executionEnvironment", relleno=G.BLANCO, prof=1.6)
    G.artefacto(L, 8, 89, 29, 9.5, "app Angular")
    G.nodo(L, 3, 4, 40, 28, "Vercel", "cloud")
    G.artefacto(L, 6, 8, 34, 13, "Archivos estáticos", "HTML, JS y CSS · CDN")
    # Render
    G.nodo(L, 58, 40, 52, 76, "Render", "cloud")
    G.nodo(L, 61, 80, 46, 26, "Contenedor Docker", "executionEnvironment", relleno=G.BLANCO, prof=1.6)
    G.artefacto(L, 63, 83, 41, 13, "Backend Core", "Java + Spring Boot · 0,5 CPU / 512 MB")
    G.nodo(L, 61, 44, 46, 28, "Servicio en segundo plano", "executionEnvironment", relleno=G.BLANCO, prof=1.6)
    G.artefacto(L, 63, 47, 41, 14, "Servicio OCR", "Python · docTR · pdfminer.six · 1 CPU / 2 GB")
    # Supabase
    G.nodo(L, 128, 62, 42, 54, "Supabase · São Paulo", "cloud")
    G.artefacto(L, 131, 98, 36, 9, "Supabase Auth")
    G.artefacto(L, 131, 83, 36, 11, "PostgreSQL", "backups diarios, 7 días")
    G.artefacto(L, 131, 67, 36, 11, "Almacenamiento", "archivos originales")
    # externos
    G.nodo(L, 128, 4, 42, 46, "Servicios externos", "cloud")
    for i, t in enumerate(["DeepSeek (IA)", "Brevo (correo y SMTP)", "Google (OAuth)", "WhatsApp (wa.me)"]):
        L.caja(131, 35 - i * 8, 36, 6.5, t, relleno=G.BLANCO, borde=G.BORDE, size=4.8, radio=0.5)

    def via(pts):
        L.ax.plot([p[0] for p in pts], [p[1] for p in pts], color=G.GRIS, lw=0.8, zorder=2)

    def et(x, y, t, ha="center"):
        L.texto(x, y, t, size=4.3, i=True, color=G.GRIS, ha=ha, fondo=True, z=6)
    via([(23, 84), (23, 32)])
    et(23, 60, "HTTPS")
    via([(43, 93), (63, 93)])
    et(51, 95.6, "HTTPS")
    et(51, 90.4, "REST + JWT")
    via([(20, 118.6), (20, 121.5), (120, 121.5), (120, 103), (131, 103)])
    et(75, 121.5, "HTTPS · ingreso con Google (OAuth)")
    via([(112.6, 90), (128, 90)])
    et(120.3, 92.6, "JDBC · S3")
    et(120.3, 87.6, "HTTPS (TLS)")
    via([(112.6, 46), (128, 46)])
    et(120.3, 48.4, "HTTPS")
    via([(149, 62), (149, 52.6)])
    et(150.5, 57.3, "SMTP", ha="left")
    via([(35, 84), (35, 36), (128, 36)])
    et(85, 36, "HTTPS · Google y enlace wa.me")
    return L.guardar(ruta)


# ====================================================================== documento
def _md(texto):
    partes = texto.split("**")
    return [(t, {"b": True} if i % 2 else {}) for i, t in enumerate(partes) if t]


def construir(DocScandalo):
    d = DocScandalo(etapa=ETAPA)
    # letras APA por orden alfabético de título (mismo autor, sin fecha)
    R = Citador(letras={"supa_hooks": "a", "supa_limites": "b", "supa_rls": "c", "supa_smtp": "d",
                        "render_free": "a", "render_deploys": "b", "render_lenguajes": "c"})
    _parrafo = d.parrafo
    d.parrafo = lambda c, **kw: _parrafo(_md(c) if isinstance(c, str) and "**" in c else c, **kw)
    _vineta = d.vineta
    d.vineta = lambda c, **kw: _vineta(_md(c) if isinstance(c, str) and "**" in c else c, **kw)
    carpeta = tempfile.mkdtemp(prefix="scandalo_arq_")
    F = {"comp": _fig_componentes(os.path.join(carpeta, "comp.png")),
         "back": _fig_backend(os.path.join(carpeta, "back.png")),
         "web": _fig_web_ocr(os.path.join(carpeta, "web.png")),
         "desp": _fig_despliegue(os.path.join(carpeta, "desp.png"))}

    # 1 -------------------------------------------------------------
    d.seccion("1. Introducción")
    d.parrafo("La arquitectura de un sistema es el conjunto de estructuras necesarias para razonar sobre él: sus "
              f"elementos, las relaciones entre ellos y las propiedades de ambos {R.c('bass')}. Si Diseño definió "
              "las clases y las tablas, esta etapa define en qué piezas ejecutables se agrupan, dónde corre cada "
              "una y cómo se comprueba que el conjunto cumple los requisitos.")
    d.parrafo(f"Se sigue la idea de describir la arquitectura con varias vistas complementarias {R.c('kruchten')}. "
              "La vista lógica ya está en Diseño (clases y patrones) y los escenarios, en Dominio y requerimientos "
              "(casos de uso, secuencia y comunicación). Este documento agrega las que faltan: la vista de "
              "desarrollo, con los diagramas de componentes, y la vista física, con el diagrama de despliegue. "
              "Cierra con el plan de pruebas, que traduce los requisitos en casos verificables y define qué se "
              "automatiza y con qué herramienta.")

    # 2 -------------------------------------------------------------
    d.seccion("2. Modelo arquitectónico")
    d.subseccion("2.1 Modelo elegido")
    d.parrafo("Scandalo usa una **arquitectura cliente-servidor en capas, con un servicio de procesamiento "
              "asíncrono y servicios gestionados en la nube**. El cliente es una aplicación web que corre en el "
              "navegador; el servidor es el Backend Core, que concentra las reglas de negocio detrás de una API "
              "REST; la lectura de comprobantes corre aparte, en un servicio que toma trabajo de una cola; y la "
              "base de datos, el almacenamiento de archivos y la autenticación son servicios administrados por "
              "Supabase. La tabla siguiente compara este modelo con las alternativas habituales.")
    d.tabla(["Modelo", "Ventajas", "Desventajas para Scandalo", "Decisión"], [
        ["Sin servidor propio (el cliente habla directo con la base)", "Menos código y menos servidores.",
         "Las reglas del escandallo, los permisos por rol y la transacción de confirmar un comprobante quedarían "
         "en el navegador o en reglas de la base; es difícil garantizar BigDecimal y aislamiento.", "Descartado"],
        ["Microservicios (un servicio por módulo)", "Escala y se despliega cada módulo por separado.",
         "Siete servicios, siete despliegues y comunicación entre ellos para un equipo de 6 personas y 200 "
         "locales: costo y complejidad que no se justifican (Costos, RNF-10).", "Descartado"],
        ["Monolito en capas + servicio OCR separado", "Una sola aplicación con módulos claros; el OCR, que "
         "consume memoria y tiempo, no afecta al resto.", "Hay que respetar la separación de módulos dentro del "
         "monolito (RNF-09).", "Elegido"],
    ], [22, 24, 40, 14])
    d.parrafo("El modelo elegido es el que ya proponía Tecnología, y se apoya en los patrones de Diseño: capas "
              "dentro del Backend Core, cola en tabla hacia el servicio OCR, y adaptadores hacia la IA y la "
              "mensajería. Los módulos del backend son los mismos siete de Dominio y requerimientos, de modo que "
              "si en el futuro uno necesitara escalar por separado, ya tiene sus límites definidos.")

    d.subseccion("2.2 Seguridad de la arquitectura")
    d.parrafo("Tres decisiones de esta etapa completan las medidas de seguridad de Dominio (RNF-05) y el control "
              "del riesgo R2:")
    d.vineta("Dominio pide bloquear el ingreso 15 minutos después de 5 intentos fallidos (SG-3.1). Supabase Auth "
             "limita los intentos por dirección IP, no por cuenta: por defecto, 150 solicitudes de ingreso cada 5 "
             f"minutos {R.c('supa_limites')}. El mecanismo para controlar los intentos de cada usuario, el hook de "
             f"verificación de contraseña, solo está disponible en los planes Teams y Enterprise {R.c('supa_hooks')}, "
             "y el presupuesto de Costos usa el plan Pro. Por eso **el ingreso con correo y contraseña pasa por el "
             "Backend Core**: verifica en la tabla INTENTOS_INGRESO que la cuenta no esté bloqueada, valida las "
             "credenciales contra Supabase Auth y actualiza el contador. La contraseña viaja cifrada y el backend "
             "nunca la guarda. El ingreso con Google sigue directo entre el navegador y Supabase Auth. Esta "
             "decisión cambió el diagrama de secuencia de CU-02 en Dominio y requerimientos y sumó una tabla al "
             "modelo de Diseño.", rotulo="Bloqueo por intentos fallidos:")
    d.vineta("Supabase expone las tablas por una API pública, y una tabla sin Row Level Security (RLS) puede "
             f"leerse y escribirse con la clave que usa el navegador {R.c('supa_rls')}. Se activa RLS en todas "
             "las tablas sin ninguna política, de modo que nadie accede desde afuera; el Backend Core se conecta "
             "con un rol propio de PostgreSQL que saltea RLS y sigue siendo el responsable del aislamiento por "
             "negocio.", rotulo="Base cerrada a la API pública:")
    d.vineta("El servicio de correo incluido en Supabase Auth admite 2 mensajes por hora y no está pensado para "
             f"producción {R.c('supa_smtp')}. Los correos de verificación de cuenta y de recuperación de "
             "contraseña salen por Brevo, configurado como servidor SMTP propio; es el mismo servicio gratuito "
             "que Tecnología eligió para los pedidos y el resumen diario.", rotulo="Correos de la cuenta:")
    d.parrafo("Las claves de Supabase, DeepSeek y Brevo se guardan como variables de entorno de cada servicio y "
              "nunca en el código ni en el navegador, que solo recibe la clave pública de Supabase para el "
              "ingreso con Google.")

    # 3 -------------------------------------------------------------
    d.seccion("3. Diagramas de componentes")
    d.parrafo(f"Un diagrama de componentes muestra las partes reemplazables del sistema y sus dependencias "
              f"{R.c('uml')}. Se presentan en dos niveles: primero el sistema completo y después el interior del "
              "Backend Core, de la aplicación web y del servicio OCR. Las flechas punteadas indican que un "
              "componente usa a otro.")
    d.subseccion("3.1 Vista general")
    d.parrafo("La Figura 1 muestra los componentes del sistema y los servicios externos. La aplicación web solo "
              "habla con el Backend Core, salvo para el ingreso con Google, que resuelve Supabase Auth, y para "
              "abrir el enlace de WhatsApp. El servicio OCR no recibe llamadas: toma las tareas de la base, lee "
              "los archivos del almacenamiento y le envía a DeepSeek solo el texto extraído.")
    d.figura(F["comp"], "Diagrama de componentes: vista general.")
    d.subseccion("3.2 Backend Core")
    d.parrafo("Cada módulo del backend tiene su controlador, su servicio y su repositorio (Diseño, sección 2.2). "
              "La Figura 2 muestra cómo dependen entre sí. Ingesta de documentos actualiza costos y stock en "
              "Ingredientes y registra proveedores y recepciones en Proveedores y pedidos; Platos y costeo y "
              "Alertas no se llaman directamente, sino que reaccionan a eventos (patrón Observador); Reportes "
              "solo lee. Seguridad y cuentas atraviesa a todos: su filtro valida el token, fija el negocio activo "
              "y controla el rol y el plan antes de cada solicitud.")
    d.figura(F["back"], "Diagrama de componentes del Backend Core.")
    d.parrafo("La API REST se organiza por módulo. La tabla siguiente resume los recursos principales; todas las "
              "solicitudes, salvo el ingreso, llevan el token de sesión y el negocio activo, que el backend valida "
              "contra la membresía del usuario.")
    d.tabla(["Módulo", "Recurso", "Qué hace", "Caso de uso"], [list(e) for e in ENDPOINTS], [10, 33, 42, 15])
    d.subseccion("3.3 Aplicación web y servicio OCR")
    d.parrafo("En la aplicación web, cada pantalla del menú lateral diseñado en Figma es un componente de Angular "
              "que usa un servicio de API por módulo; el interceptor adjunta el token a cada solicitud y las "
              "guardas ocultan lo que el rol o el plan no habilitan. En el servicio OCR, el consumidor toma una "
              "tarea, el procesador elige el extractor y llama a los agentes de IA, y el escritor guarda el "
              "resultado y genera el aviso de comprobante por revisar.")
    d.figura(F["web"], "Componentes de la aplicación web y del servicio OCR.")

    # 4 -------------------------------------------------------------
    d.seccion("4. Diagrama de despliegue")
    d.parrafo(f"El diagrama de despliegue muestra los nodos físicos o virtuales y qué se ejecuta en cada uno "
              f"{R.c('uml')}. En Scandalo todos los nodos son servicios en la nube, como se decidió en Localización "
              "y Tecnología, salvo el dispositivo del usuario.")
    d.figura(F["desp"], "Diagrama de despliegue en producción.")
    d.parrafo("La aplicación Angular se compila a archivos estáticos que Vercel sirve desde su red de "
              "distribución; una vez descargada, corre en el navegador del celular o la computadora. El Backend "
              "Core se publica en Render como imagen Docker, porque Render ejecuta Java solo a través de Docker "
              f"{R.c('render_lenguajes')}. El servicio OCR corre en Render como servicio en segundo plano, que no "
              "recibe tráfico de Internet y solo consume la cola. La base, el almacenamiento y la autenticación "
              "están en Supabase, en la región de São Paulo, como se definió en Responsabilidad legal.")
    d.subseccion("4.1 Entornos")
    d.parrafo("Costos estableció planes gratuitos durante el desarrollo y planes pagos en producción. Eso define "
              "tres entornos:")
    d.tabla(["Entorno", "Plataforma", "Características", "Uso"], [list(e) for e in ENTORNOS], [14, 22, 40, 24])
    d.parrafo("Los servicios gratuitos de Render se suspenden después de 15 minutos sin tráfico y tardan cerca de "
              f"un minuto en volver {R.c('render_free')}; por eso los tiempos de RNF-01 y RNF-02 se miden solo en "
              "producción o en un entorno con planes pagos.")
    d.subseccion("4.2 Publicación de versiones")
    d.parrafo("Cada servicio se publica desde su repositorio en la organización del equipo en GitHub "
              "(scandalo-ecosystem). Render reemplaza la versión en ejecución "
              f"sin cortar el servicio y permite configurar chequeos de salud {R.c('render_deploys')}: el Backend "
              "Core expone un recurso de estado que Render consulta antes de dirigirle tráfico a la versión nueva. "
              "Los cambios de la base se aplican con scripts de migración versionados junto al código, antes de "
              "publicar el backend que los usa. Una versión solo se publica si pasaron las pruebas de la sección "
              "5, que GitHub Actions corre en cada cambio (sección 5.3).")

    # 5 -------------------------------------------------------------
    d.seccion("5. Plan de pruebas")
    d.subseccion("5.1 Estrategia")
    d.parrafo("El plan de pruebas busca dar evidencia de que Scandalo cumple los requisitos de Dominio antes de "
              "llegar a los locales. Combina pruebas por nivel, de la más chica a la más completa, y prioriza lo "
              "que más daño haría si fallara: el cálculo de costos y márgenes, que es la promesa del producto; la "
              "lectura de comprobantes, que es el riesgo R1; y el aislamiento entre negocios, que es el riesgo R2.")
    d.tabla(["Nivel", "Qué se prueba", "Herramienta", "Cuándo"], [list(n) for n in NIVELES], [16, 42, 24, 18])
    d.parrafo("Los datos de prueba son los mismos de las pantallas de Figma y del diagrama de objetos: la "
              "milanesa napolitana, la factura MM-002154 de Mayorista Central y el pedido a Lácteos del Sur. Para "
              "medir la precisión y los tiempos de la lectura (RNF-02 y RNF-03) se arma además, durante la "
              "construcción, un lote de al menos 50 comprobantes reales de al menos 5 proveedores distintos, "
              "pedidos a locales que respondieron la encuesta del Estudio de mercado. El lote mezcla facturas A y "
              "B y remitos, en foto de celular y en PDF, y los datos personales van tachados.")

    d.subseccion("5.2 Casos de prueba funcionales")
    d.parrafo("Cada prueba indica el requisito que verifica, sus dependencias, el tipo y la técnica. Las pruebas "
              "de caja negra comprueban el comportamiento sin mirar el código; la partición de equivalencia "
              "agrupa entradas que deberían comportarse igual, y el análisis de valores límite prueba justo en "
              "los bordes de cada rango, donde aparecen la mayoría de los errores.")
    for (pid, nombre, req, dep, obj, tipo, tec, casos) in PRUEBAS:
        d.parrafo([(f"Prueba {pid}. {nombre}", {"b": True, "color": "3D4400"})])
        d.tabla(["Requisito", "Dependencias", "Tipo", "Técnica"], [[req, dep, tipo, tec]], [18, 22, 24, 36],
                junta=True)
        d.parrafo(f"**Objetivo:** {obj}")
        d.tabla(["Identificador", "Entradas al sistema", "Salida esperada"], [list(c) for c in casos],
                [16, 42, 42])

    d.subseccion("5.3 Automatización de pruebas")
    d.parrafo("Las pruebas que se repiten en cada cambio se automatizan, una herramienta por capa, para que "
              "correrlas no dependa de la memoria de nadie:")
    d.vineta(f"JUnit {R.c('junit')} y Mockito {R.c('mockito')} para el Backend Core. Las pruebas unitarias del "
             "cálculo del escandallo son las primeras que se escriben, porque cualquier error en ellas llega "
             "directo al precio de la carta.", rotulo="Backend:")
    d.vineta(f"pytest {R.c('pytest')} para el servicio OCR, con la IA simulada en las pruebas de cada cambio y "
             "real solo en las corridas de precisión, para no gastar tokens de más.", rotulo="Servicio OCR:")
    d.vineta(f"Vitest, el entorno de pruebas que Angular instala por defecto en los proyectos nuevos "
             f"{R.c('angular_testing')}.", rotulo="Aplicación web:")
    d.vineta(f"Colecciones de Postman con pruebas escritas sobre cada respuesta {R.c('postman')}, con un token "
             "por rol.", rotulo="API:")
    d.vineta(f"Playwright {R.c('playwright')}, que controla Chromium, Firefox y WebKit (el motor de Safari) con "
             "una misma prueba; cubre así los navegadores de RNF-08.", rotulo="Punta a punta:")
    d.tabla(["Capa", "Herramienta", "Qué se automatiza", "Requisitos"], [list(a) for a in AUTOMATIZACION],
            [16, 17, 50, 17])
    d.parrafo("Además, cada lenguaje se revisa con su analizador estático de código y cada cambio pasa por la "
              "revisión de otro integrante antes de integrarse.")
    d.parrafo(f"Las pruebas unitarias, de integración y de API se ejecutan solas en cada cambio con GitHub Actions "
              "(integración continua), en los repositorios privados de la organización scandalo-ecosystem: si "
              "alguna falla, el cambio no se integra ni se publica. El plan gratuito de GitHub para "
              "organizaciones incluye USD 12 por mes de cómputo para repositorios privados, unos 2.000 minutos "
              f"en un ejecutor Linux estándar a USD 0,006 el minuto {R.c('github_actions')}. Alcanza para el "
              "equipo, así que Costos no cambia. Las pruebas de punta a punta y las de precisión, más lentas, se "
              "corren antes de cada versión.")

    d.subseccion("5.4 Criterios de aceptación")
    d.vineta("Todos los casos de la sección 5.2 dan la salida esperada.", rotulo="Casos funcionales:")
    d.vineta("Todas las pruebas automatizadas pasan y el código del modelo de dominio y de los servicios tiene al "
             "menos un 80% de líneas cubiertas por pruebas.", rotulo="Automatización:")
    d.vineta("Precisión de lectura de al menos 90% de los campos (RNF-03) y 90% de los comprobantes listos en "
             "menos de 60 segundos (RNF-02), medidos con el lote de comprobantes reales.", rotulo="Lectura:")
    d.vineta("Ningún defecto abierto que impida usar una función o que muestre datos de otro negocio.",
             rotulo="Defectos:")

    # 6 -------------------------------------------------------------
    d.seccion("6. Conclusión")
    d.parrafo("La arquitectura de Scandalo es un monolito en capas con un servicio de lectura separado y servicios "
              "gestionados en la nube: el modelo más simple que cumple los requisitos con el presupuesto de "
              "Costos y un equipo de seis personas. Los diagramas de componentes muestran que los siete módulos "
              "de Dominio se mantienen separados dentro del backend, comunicados por eventos donde conviene "
              "desacoplarlos, y el diagrama de despliegue ubica cada pieza en Vercel, Render y Supabase, con los "
              "mismos planes e instancias que se presupuestaron.")
    d.parrafo("Esta etapa también resolvió dos pendientes de Diseño. El bloqueo por intentos fallidos pasa por el "
              "Backend Core, porque Supabase no lo ofrece en el plan Pro. Además, la base queda cerrada a la API "
              "pública con Row Level Security. El plan de pruebas cubre "
              f"con {len(PRUEBAS)} pruebas funcionales los flujos y los cálculos principales, y automatiza en cada "
              "capa las que se repiten. Con esto queda definida la construcción del sistema; la última etapa, "
              "Manual de usuario, explica cómo usarlo, pantalla por pantalla.")

    d.referencias(R.lista())
    return d
