# Dominio y requerimientos

## 1. Introducción

Con la Parte 1 se formuló el proyecto y se demostró que es viable: el Estudio de mercado identificó la necesidad, Tecnología eligió las herramientas, Costos, Inversión, Financiamiento y Rentabilidad midieron su conveniencia económica, y Análisis de riesgos, Responsabilidad legal e Impacto ambiental fijaron sus límites. Esta etapa abre la Parte 2, la construcción del proyecto, y responde una pregunta concreta: qué tiene que hacer exactamente **Scandalo** y bajo qué condiciones.

Para eso se delimita el alcance del sistema, se identifican sus usuarios y se especifican los requisitos funcionales y no funcionales. Después se modelan con el Lenguaje Unificado de Modelado (UML) (Object Management Group, 2017): casos de uso, su especificación detallada, diagramas de secuencia y de comunicación, las pantallas diseñadas en Figma con su navegación y un diagrama de objetos. Este documento es la base de las etapas que siguen: Diseño (clases y datos), Arquitectura (componentes, despliegue y plan de pruebas) y Manual de usuario.

## 2. Resumen ejecutivo

Se desarrollará una aplicación web, adaptable a computadoras y celulares, para la gestión de costos y márgenes de negocios gastronómicos del AMBA: restaurantes, bares, cafeterías, rotiserías, food trucks y servicios de viandas. Está dirigida a dueños, encargados y cocineros que enfrentan alguna de estas situaciones:

- Los precios de los ingredientes cambian seguido y las facturas y remitos se acumulan sin cargar.
- Las recetas no están estandarizadas y no se conoce el costo real de cada plato.
- Los precios de la carta se fijan sin saber qué margen deja cada plato.

La solución lee los comprobantes de compra con reconocimiento óptico de caracteres (OCR) e inteligencia artificial, actualiza el costo de los ingredientes, recalcula el escandallo de cada plato y avisa cuando un aumento pone en riesgo el margen. Según lo definido en Tecnología, el frontend se construye con Angular (Vercel), el núcleo de negocio con Java y Spring Boot (Render), la lectura de documentos con un servicio en Python con docTR y pdfminer.six (Render), los datos, los archivos y la autenticación en Supabase (PostgreSQL, región São Paulo) y la interpretación de los textos con DeepSeek.

## 3. Alcance y restricciones

El sistema se comercializa con el nombre **Scandalo** como un servicio por suscripción mensual por local, con un plan básico de USD 20 y un plan avanzado de USD 40, como se definió en Rentabilidad. Se usa desde el navegador, sin instalar nada.

### 3.1 El proyecto incluye

- Registro e inicio de sesión con correo y contraseña o con una cuenta de Google, y gestión de negocios, usuarios y roles.
- Carga de facturas y remitos por foto o PDF, lectura automática con OCR e IA, revisión y confirmación.
- Gestión de proveedores y de ingredientes, con su costo vigente y su historial de precios.
- Recetas (escandallos) con cálculo del costo, el margen y el precio sugerido, e importación de la carta desde una foto del menú.
- Alertas por aumento de precio, margen en riesgo, stock bajo y comprobantes por revisar, con un resumen diario por correo.
- Dashboard con los indicadores del negocio.
- En el plan avanzado: pedidos a proveedores por WhatsApp o correo, control de stock (ventas del día, mermas y ajustes), reportes históricos con exportación a Excel y hasta 5 usuarios por local.

### 3.2 El proyecto no incluye

- Facturación a los clientes del local, punto de venta, cobros ni reservas.
- Contabilidad, liquidación de impuestos o de sueldos.
- Integración automática con sistemas de punto de venta o con los catálogos de los proveedores.
- Cobro automático de la suscripción dentro de la aplicación.
- Aplicación nativa para Android o iOS.
- Subrecetas (un plato como ingrediente de otro) y elaboraciones intermedias.

### 3.3 Forma de implementación

Scandalo es una aplicación web publicada en Internet: el usuario entra desde el navegador de su computadora o de su celular y, para cargar comprobantes, usa la cámara del celular a través del propio navegador. No requiere instalación ni equipos especiales en el local.

## 4. Ingeniería de requisitos

La norma ISO/IEC/IEEE 29148 define la ingeniería de requisitos como la función interdisciplinaria que media entre quien adquiere un sistema y quien lo provee, para establecer y mantener los requisitos que el sistema debe cumplir (ISO, 2018). Seguimos su enfoque: cada requisito se escribe como una condición verificable (“el sistema deberá…”), con un identificador único que permite rastrearlo hasta los casos de uso y, más adelante, hasta las pruebas de Arquitectura.

Las fuentes de los requisitos son las etapas de la Parte 1: el problema y los objetivos de Conceptualizaciones básicas, las necesidades relevadas en la encuesta del Estudio de mercado, el flujo de lectura de comprobantes y el modelo de datos de la propuesta técnica del equipo, las medidas de control del Análisis de riesgos (R1 a R5) y las obligaciones de Responsabilidad legal. El prototipo, que costea las pizzas de una pizzería, sirvió para validar el cálculo del escandallo; sus datos se reutilizan en el diagrama de objetos.

## 5. Públicos relacionados con el sistema

De acuerdo con la población objetivo de Conceptualizaciones básicas, quienes usan la aplicación son las personas que gestionan el local, en general mayores de edad. Alrededor del sistema intervienen además otros públicos, directos e indirectos:

| Público | Relación con el sistema | Qué espera |
|---|---|---|
| Dueños de locales gastronómicos | Usuarios directos (rol Dueño) | Conocer el costo y el margen de cada plato y fijar precios con datos. |
| Encargados y responsables de compras | Usuarios directos (rol Encargado) | Cargar comprobantes rápido, controlar el stock y hacer pedidos. |
| Cocineros | Usuarios directos (rol Cocinero) | Consultar recetas estandarizadas y registrar mermas. |
| Proveedores | Indirectos: reciben pedidos y emiten los comprobantes | Pedidos claros por WhatsApp o correo. |
| Clientes de los locales | Indirectos | Precios estables y razonables en la carta. |
| Equipo de Scandalo | Desarrollo, operación y soporte | Un sistema mantenible; acceso a los datos de un cliente solo cuando lo pide para resolver un problema. |
| Proveedores de servicios | Vercel, Render, Supabase, DeepSeek, Brevo, WhatsApp y Google | Uso conforme a sus términos de servicio. |

## 6. Determinación de requisitos

Esta sección sigue la estructura de la especificación de requisitos de software de la norma: glosario, funcionalidad, usuarios, arquitectura, dependencias, requisitos futuros, de interfaces, funcionales y no funcionales.

### 6.1 Glosario

| Término | Definición |
|---|---|
| Negocio (local) | Cliente de Scandalo: un local gastronómico con su suscripción. Todos los datos pertenecen a un negocio. |
| Usuario | Persona con cuenta en Scandalo. Puede pertenecer a uno o más negocios, con un rol en cada uno. |
| Rol | Permisos del usuario en un negocio: Dueño, Encargado o Cocinero. |
| Plan | Básico o avanzado; define qué funciones tiene habilitadas el negocio. |
| Comprobante | Factura o remito de compra que se carga en el sistema. |
| Factura | Comprobante con precios: actualiza costos e historial de precios. |
| Remito | Comprobante de entrega sin precios: registra la entrada de mercadería. |
| Menú (carta) | Lista de platos del local con sus precios de venta. |
| OCR | Reconocimiento óptico de caracteres: convierte una imagen en texto. |
| Tarea de lectura | Registro de un comprobante pendiente de procesar por el servicio OCR. |
| Ingrediente (insumo) | Materia prima que se compra y se usa en las recetas, con su unidad de medida. |
| Costo unitario vigente | Último precio pagado por una unidad del ingrediente. |
| Historial de precios | Registro de cada precio pagado por un ingrediente, con fecha y comprobante. |
| Plato | Producto que vende el local, con su receta, porciones, margen objetivo y precio de carta. |
| Escandallo | Receta valorizada: detalle de ingredientes y cantidades de un plato con su costo. |
| Cantidad bruta | Cantidad del ingrediente tal como se compra, antes de limpiarlo o cocinarlo. |
| Merma | Porcentaje que se pierde de la cantidad bruta al limpiar, pelar o cocinar. |
| Costo por porción | Costo del plato dividido por las porciones que rinde la receta. |
| Margen objetivo | Porcentaje del precio de venta que el negocio quiere que quede como ganancia bruta. |
| Precio sugerido | Precio que respeta el margen objetivo: costo por porción ÷ (1 − margen objetivo). |
| Precio de carta | Precio al que el local vende el plato. |
| Margen real | (Precio de carta − costo por porción) ÷ precio de carta. |
| Stock mínimo y deseado | Cantidad por debajo de la cual se avisa y cantidad a la que se quiere reponer. |
| Movimiento de stock | Entrada por compra, salida por venta o ajuste por merma o recuento. |
| Pedido | Solicitud de mercadería a un proveedor: Borrador, Enviado o Completado. |
| Alerta | Aviso del sistema: aumento de precio, margen en riesgo, stock bajo o comprobante por revisar. |
| Severidad | Importancia de la alerta: informativa (INFO), advertencia (WARNING) o crítica (CRITICAL). |

### 6.2 Funcionalidad del producto

La funcionalidad se organiza en los mismos módulos del diagrama de componentes de Tecnología, más el módulo de seguridad y cuentas, que se apoya en Supabase Auth. El séptimo componente de Tecnología, la aplicación web, es la interfaz desde la que se usan todos ellos. Cada módulo tiene un código que encabeza los identificadores de sus requisitos:

| Código | Módulo | Funciones | Plan |
|---|---|---|---|
| SG | Seguridad y cuentas | Registro, inicio de sesión (correo o Google), alta del negocio, usuarios y roles, perfil y baja de la cuenta. | Ambos (usuarios adicionales: avanzado) |
| ID | Ingesta de documentos | Carga de facturas y remitos por foto o PDF, lectura con OCR e IA, revisión y confirmación, carga manual y listado de comprobantes. | Ambos |
| PP | Proveedores y Pedidos | Alta de proveedores e ingredientes que provee cada uno; armado, envío y recepción de pedidos. | Proveedores: ambos. Pedidos: avanzado |
| IN | Ingredientes | Costo unitario vigente, historial de precios, stock, ventas del día y mermas. | Costos e historial: ambos. Stock: avanzado |
| PC | Platos y costeo | Recetas (escandallos), cálculo del costo, el margen y el precio sugerido, precio de carta e importación de la carta desde un menú. | Ambos |
| AN | Alertas y Notificaciones | Avisos por aumento de precio, margen en riesgo, stock bajo y comprobantes por revisar; resumen diario por correo. | Ambos (stock bajo: avanzado) |
| RD | Reportes y Dashboard | Indicadores del negocio, evolución de costos y márgenes, compras por proveedor y exportación. | Dashboard: ambos. Reportes: avanzado |

### 6.3 Características de los usuarios

Cada usuario tiene un rol en cada negocio al que pertenece, guardado en la relación entre usuarios y negocios del modelo de datos. Los roles se ordenan de menor a mayor alcance: el Encargado puede hacer todo lo del Cocinero y el Dueño todo lo del Encargado.

- **Dueño:** crea el negocio y administra todo: datos del negocio, plan, usuarios y roles, márgenes objetivo y precios de carta, configuración de alertas y reportes.
- **Encargado:** opera el día a día: carga y confirma comprobantes, gestiona proveedores, ingredientes, recetas, stock y pedidos, y consulta alertas y reportes. No modifica precios de carta ni márgenes objetivo, ni administra usuarios.
- **Cocinero:** consulta las recetas, sin costos ni precios, y registra mermas y ajustes de stock.

Los permisos de cada rol y las funciones de cada plan se resumen en las tablas siguientes. En el plan básico el negocio tiene un solo usuario, su Dueño; los roles Encargado y Cocinero se usan en el plan avanzado.

| Función | Dueño | Encargado | Cocinero |
|---|---|---|---|
| Datos del negocio, plan y usuarios | Sí | — | — |
| Cargar, revisar y confirmar comprobantes | Sí | Sí | — |
| Proveedores y pedidos | Sí | Sí | — |
| Ingredientes y costos | Sí | Sí | Consulta, sin costos |
| Recetas (escandallos) | Sí | Sí | Consulta, sin costos |
| Margen objetivo y precio de carta | Sí | Consulta | — |
| Ventas del día, mermas y ajustes de stock | Sí | Sí | Mermas y ajustes |
| Alertas | Todas | Todas, salvo margen | — |
| Dashboard y reportes | Sí | Sí | — |

| Función | Plan básico (USD 20) | Plan avanzado (USD 40) |
|---|---|---|
| Comprobantes con OCR e IA, carga manual | Sí | Sí |
| Proveedores, ingredientes e historial de precios | Sí | Sí |
| Platos, escandallo, precio sugerido e importación de la carta | Sí | Sí |
| Alertas de precio, margen y comprobantes; resumen por correo | Sí | Sí |
| Dashboard | Sí | Sí |
| Usuarios | 1 (Dueño) | Hasta 5, con roles |
| Pedidos a proveedores | — | Sí |
| Control de stock, ventas del día, mermas y alerta de stock bajo | — | Sí |
| Reportes históricos y exportación a Excel | — | Sí |

### 6.4 Descripción de la arquitectura

Según la etapa de Tecnología, el sistema sigue una arquitectura en capas. La aplicación web en Angular, publicada en Vercel, consume una API REST con HTTPS del Backend Core en Java con Spring Boot, alojado en Render, que concentra las reglas de negocio y el cálculo de costos. La lectura de comprobantes corre en un servicio separado en Python, también en Render, que toma las tareas de una cola en la base de datos. Supabase provee la base PostgreSQL, el almacenamiento de archivos y la autenticación, que emite los tokens JWT que el backend valida en cada solicitud. DeepSeek interpreta los textos y Brevo envía los correos. El detalle de componentes y despliegue se desarrolla en la etapa de Arquitectura.

### 6.5 Superposiciones y dependencias

Para funcionar, el sistema depende de que los siguientes servicios externos estén disponibles. Las consecuencias de una falla y sus controles están en el Análisis de riesgos (R3 y R4):

- **Vercel:** publicación de la aplicación web.
- **Render:** ejecución del Backend Core y del servicio de lectura de comprobantes.
- **Supabase:** base de datos, archivos de los comprobantes, autenticación y copias de seguridad.
- **DeepSeek:** validación e interpretación del texto de comprobantes y menús. Si no responde, los comprobantes quedan en espera y se ofrece la carga manual.
- **Brevo:** envío de correos (verificación, invitaciones, pedidos y resumen de alertas).
- **WhatsApp:** envío de pedidos mediante enlaces wa.me, desde la cuenta del propio usuario.
- **Google:** inicio de sesión con cuenta de Google, integrado en Supabase Auth (Supabase, s.f.).

### 6.6 Requisitos futuros

Quedan fuera de esta versión, pero el diseño debe permitir incorporarlos más adelante:

- Aplicación nativa para Android e iOS reutilizando el código Angular.
- Integración con sistemas de punto de venta para descontar el stock con las ventas reales.
- Descarga automática de las facturas electrónicas emitidas a nombre del negocio.
- Carga de comprobantes reenviándolos por correo o por WhatsApp.
- Subrecetas y elaboraciones intermedias (salsas, masas, fondos).
- Consolidación de varios locales de un mismo dueño y sugerencias de compra según el consumo histórico.

### 6.7 Requisitos de interfaces

- **Interfaz de usuario:** aplicación web adaptable a pantallas desde 360 píxeles de ancho; la cámara se usa desde el selector de archivos del navegador del celular.
- **Interfaces de software:** API REST con JSON sobre HTTPS entre la aplicación web y el backend; Supabase Auth (correo y Google mediante OAuth 2.0); almacenamiento compatible con S3; PostgreSQL mediante JDBC; API de DeepSeek; API de Brevo; enlaces wa.me.
- **Interfaces de hardware:** no requiere equipos especiales; para fotografiar comprobantes alcanza con un celular con cámara.
- **Comunicaciones:** conexión a Internet; todo el tráfico cifrado con HTTPS.

### 6.8 Requisitos funcionales

Se presentan los requisitos funcionales de cada módulo. Los subrequisitos (por ejemplo, SG-1.1) describen variantes y mensajes de error del requisito principal.

**Módulo Seguridad y cuentas (SG)**

| ID | Requisito | Descripción |
|---|---|---|
| SG-1 | Registro | El sistema deberá permitir crear una cuenta con correo electrónico y contraseña (mínimo 8 caracteres, con letras y números) o con una cuenta de Google. En ambos casos el usuario deberá aceptar de forma expresa los Términos y Condiciones y la Política de Privacidad.<br>SG-1.1 Con correo: se enviará un correo de verificación y la cuenta quedará pendiente hasta confirmarlo.<br>SG-1.2 Con Google: se importarán solo el nombre, el correo y la foto de perfil.<br>SG-1.3 Correo ya registrado: mensaje “Ya existe una cuenta con ese correo. Iniciá sesión o recuperá tu contraseña.”<br>SG-1.4 Error con Google (permiso no concedido o falla de conexión): mensaje “No pudimos ingresar con Google. Intentá nuevamente.” |
| SG-2 | Alta del negocio | En el primer ingreso, el sistema deberá pedir los datos del negocio: nombre (obligatorio), rubro (restaurante, bar, cafetería, rotisería, food truck, viandas u otro), CUIT (opcional, validado con su dígito verificador), moneda (pesos argentinos por defecto) y plan (básico o avanzado). Quien lo crea queda con el rol Dueño. |
| SG-3 | Inicio de sesión | El sistema deberá permitir ingresar con correo y contraseña o con Google, y mantener la sesión iniciada en el dispositivo hasta que el usuario la cierre.<br>SG-3.1 Datos incorrectos: mensaje “Correo o contraseña incorrectos.” Después de 5 intentos fallidos seguidos, el ingreso se bloquea por 15 minutos.<br>SG-3.2 Cuenta sin verificar: mensaje con la opción de reenviar el correo de verificación. |
| SG-4 | Recuperación de contraseña | El sistema deberá enviar al correo registrado un enlace para definir una contraseña nueva, válido por una hora. |
| SG-5 | Selección de negocio | Si el usuario pertenece a más de un negocio, el sistema deberá mostrar la lista para elegir con cuál trabajar. Todas las operaciones posteriores se filtran por el negocio elegido y por el rol que el usuario tiene en él. |
| SG-6 | Usuarios del negocio (plan avanzado) | El Dueño podrá invitar usuarios por correo con el rol Encargado o Cocinero, cambiarles el rol o quitarles el acceso. La invitación vence a los 7 días. El plan avanzado admite hasta 5 usuarios por local. Un negocio siempre debe tener al menos un Dueño. |
| SG-7 | Perfil y baja de la cuenta | El sistema deberá permitir modificar el nombre y la contraseña, descargar los datos personales y eliminar la cuenta (derechos de acceso y supresión de la Ley 25.326). Si el usuario es el único Dueño de un negocio, antes deberá eliminar el negocio o asignar otro Dueño. |
| SG-8 | Plan del negocio | El sistema deberá mostrar el plan vigente y habilitar o bloquear las funciones del plan avanzado (sección 6.3). Si el negocio pasa al plan básico, los datos de stock, pedidos y reportes se conservan, pero quedan solo para consulta. |
| SG-9 | Cierre de sesión | El sistema deberá permitir cerrar la sesión desde cualquier pantalla. |

**Módulo Ingesta de documentos (ID)**

| ID | Requisito | Descripción |
|---|---|---|
| ID-1 | Carga de comprobante | El sistema deberá permitir subir facturas y remitos como foto (desde la cámara del celular) o como archivo JPG, PNG o PDF, de hasta 10 MB cada uno y hasta 10 archivos por carga.<br>ID-1.1 Formato o tamaño no admitido: mensaje “El archivo debe ser JPG, PNG o PDF de hasta 10 MB.”<br>ID-1.2 Carga correcta: el comprobante queda “En proceso” y el usuario puede seguir usando la aplicación. |
| ID-2 | Procesamiento automático | Por cada archivo, el sistema deberá registrar una tarea de lectura y procesarla en segundo plano: si es un PDF nativo extrae el texto con pdfminer.six; si es una imagen o un PDF escaneado, lo reconoce con docTR. Con el texto (nunca con la imagen), la IA valida que se trate de una factura o un remito e identifica proveedor, CUIT, número, fecha, ítems (descripción, cantidad, unidad y precio unitario) y total.<br>ID-2.1 Documento no válido: queda marcado “No parece una factura ni un remito”; el usuario puede descartarlo o cargarlo a mano.<br>ID-2.2 Error de lectura o servicio de IA no disponible: el sistema reintenta hasta 3 veces; si sigue fallando, avisa y ofrece la carga manual (ID-4). |
| ID-3 | Revisión y confirmación | El sistema deberá mostrar el comprobante junto a los datos extraídos, resaltando los campos dudosos, y permitir corregirlos. Cada ítem se vincula a un ingrediente existente (con una sugerencia según el nombre y las compras anteriores al mismo proveedor) o a uno nuevo. Ningún dato modifica costos ni stock sin la confirmación del usuario. Al confirmar, en una sola operación:<br>• registra el comprobante y el historial de precios (solo facturas);<br>• actualiza el costo unitario de los ingredientes;<br>• registra la entrada de stock (plan avanzado);<br>• recalcula los platos afectados (PC-4) y evalúa las alertas (AN-1).<br>ID-3.1 Comprobante repetido (mismo proveedor y número): mensaje “Este comprobante ya fue cargado el dd/mm/aaaa” y no se permite confirmar.<br>ID-3.2 El total no coincide con la suma de los ítems: aviso, que no impide confirmar. |
| ID-4 | Carga manual | El sistema deberá permitir registrar una factura o un remito completando un formulario, sin archivo. |
| ID-5 | Listado de comprobantes | El sistema deberá listar los comprobantes con filtros por fecha, proveedor y estado (en proceso, por revisar, confirmado, con error, anulado), y mostrar su detalle y el archivo original. Anular un comprobante confirmado revierte la entrada de stock y vuelve al costo anterior del ingrediente. |

**Módulo Proveedores y Pedidos (PP)**

| ID | Requisito | Descripción |
|---|---|---|
| PP-1 | Proveedores | El sistema deberá permitir dar de alta, modificar y desactivar proveedores con razón social, CUIT, teléfono de WhatsApp, correo para pedidos, rubro y observaciones (los dos últimos, opcionales). También se crean desde la revisión de un comprobante. Un proveedor con comprobantes no se elimina: se desactiva. |
| PP-2 | Ingredientes por proveedor | El sistema deberá registrar qué ingredientes provee cada proveedor; la relación se completa sola al confirmar comprobantes y también puede editarse. |
| PP-3 | Armado de pedido (plan avanzado) | El sistema deberá sugerir, para el proveedor elegido, los ingredientes con stock por debajo del mínimo y una cantidad igual al stock deseado menos el actual, con el último precio pagado como precio estimado. El usuario puede agregar, quitar o modificar ítems, e indicar la fecha de entrega, la forma de pago (efectivo, transferencia, cuenta corriente u otra) y observaciones, que son opcionales. El pedido queda en estado Borrador. |
| PP-4 | Envío de pedido (plan avanzado) | El sistema deberá enviar el pedido por WhatsApp (abre un enlace wa.me con el mensaje armado, que el usuario envía desde su propia cuenta) o por correo al proveedor. El mensaje incluye los ítems y, si se cargaron, la entrega, la forma de pago y las observaciones. El pedido pasa a Enviado con la fecha y el canal.<br>PP-4.1 Proveedor sin teléfono o sin correo: se pide completar el dato antes de enviar.<br>PP-4.2 Falla el envío del correo: mensaje “No pudimos enviar el correo. Probá de nuevo o usá WhatsApp.” y el pedido sigue en Borrador. |
| PP-5 | Recepción (plan avanzado) | Al confirmar el remito o la factura de un pedido, el sistema deberá registrar las cantidades recibidas, mostrar las diferencias con lo pedido y pasar el pedido a Completado. |

**Módulo Ingredientes (IN)**

| ID | Requisito | Descripción |
|---|---|---|
| IN-1 | Ingredientes | El sistema deberá permitir dar de alta, modificar y eliminar ingredientes con nombre, categoría (carnes, pescados, lácteos, verduras, huevos, aceites, despensa, bebidas u otros), unidad de medida (kg, g, L, ml o unidad), costo unitario, stock mínimo y stock deseado. Un ingrediente usado en algún plato no se elimina: se avisa en qué platos está. El listado se filtra por categoría; si no se elige una, queda en otros. |
| IN-2 | Costo unitario vigente | El costo unitario deberá actualizarse con el último precio de cada factura confirmada. Si el usuario lo modifica a mano, el cambio queda en el historial como ajuste manual. |
| IN-3 | Historial de precios | El sistema deberá mostrar, por ingrediente, la evolución del precio en una tabla y un gráfico, con la variación porcentual y el proveedor de cada compra. |
| IN-4 | Stock (plan avanzado) | El stock actual deberá actualizarse con cada movimiento: entrada por compra, salida por venta y ajuste por merma o recuento, guardando el stock resultante. |
| IN-5 | Ventas del día (plan avanzado) | El sistema deberá permitir registrar cuántas unidades de cada plato se vendieron en el día y descontar del stock la cantidad bruta de cada ingrediente de la receta. |
| IN-6 | Ajustes y mermas (plan avanzado) | El sistema deberá permitir registrar pérdidas (vencimiento, rotura u otras) y recuentos físicos, con su motivo. |
| IN-7 | Conversión de unidades | El sistema deberá convertir automáticamente entre g y kg y entre ml y L cuando la unidad de la receta o del comprobante difiere de la del ingrediente. |

**Módulo Platos y costeo (PC)**

| ID | Requisito | Descripción |
|---|---|---|
| PC-1 | Platos | El sistema deberá permitir dar de alta, modificar y eliminar platos con nombre, categoría (entradas, platos principales, guarniciones, postres, bebidas u otros), rendimiento en porciones, margen objetivo (entre 0% y 95%), precio de carta (opcional) y foto (opcional, JPG o PNG de hasta 10 MB). Un plato puede marcarse como inactivo cuando sale de la carta: conserva su receta y su historial, pero no genera alertas ni se ofrece en las ventas del día. El listado se filtra por categoría. |
| PC-2 | Escandallo | El sistema deberá permitir armar la receta agregando ingredientes con su cantidad bruta (mayor que cero) y el porcentaje de merma (entre 0% y 99%), y mostrar el costo de cada ítem mientras se carga. |
| PC-3 | Cálculo del costo y del precio | El sistema deberá calcular, con aritmética decimal exacta y redondeo final a dos decimales:<br>• costo del ítem = cantidad bruta × costo unitario vigente;<br>• costo del plato = suma de los ítems; costo por porción = costo del plato ÷ rendimiento;<br>• precio sugerido = costo por porción ÷ (1 − margen objetivo);<br>• margen real = (precio de carta − costo por porción) ÷ precio de carta;<br>• cantidad neta = cantidad bruta × (1 − merma), como dato informativo del rendimiento. |
| PC-4 | Recálculo automático | Cuando cambia el costo de un ingrediente, el sistema deberá recalcular todos los platos que lo usan y evaluar sus márgenes (AN-1). |
| PC-5 | Fijación del precio de carta | El Dueño podrá adoptar el precio sugerido como precio de carta o fijar otro; el sistema mostrará el margen real resultante. |
| PC-6 | Importar la carta desde un menú | El sistema deberá permitir subir una foto o un PDF del menú del local; la IA extrae los nombres y precios de los platos y, después de la revisión del usuario, se crean los platos con su precio de carta y sin receta, para completarla. |
| PC-7 | Consulta de recetas | El sistema deberá mostrar al Cocinero los ingredientes y las cantidades de cada receta, sin costos ni precios. |

**Módulo Alertas y Notificaciones (AN)**

| ID | Requisito | Descripción |
|---|---|---|
| AN-1 | Generación de alertas | El sistema deberá generar alertas de cuatro tipos:<br>• Aumento de precio: advertencia si el costo de un ingrediente sube un 5% o más respecto del anterior (umbral configurable); crítica si sube el triple del umbral.<br>• Margen en riesgo: advertencia si el margen real de un plato queda por debajo del objetivo; crítica si queda más de 10 puntos por debajo.<br>• Stock bajo (plan avanzado): advertencia si el stock actual queda por debajo del mínimo.<br>• Comprobante por revisar: aviso informativo cuando termina la lectura; advertencia si hubo error.<br>Cada alerta guarda título, mensaje, severidad y el enlace al ingrediente, plato o comprobante. |
| AN-2 | Bandeja de alertas | El sistema deberá listar las alertas por severidad, con filtros por tipo y estado, un contador de no leídas en el menú y la opción de marcarlas como leídas o resueltas. |
| AN-3 | Resumen por correo | El sistema deberá enviar una vez por día, al Dueño y a los Encargados, un correo con las alertas críticas nuevas. Cada usuario puede desactivarlo. |
| AN-4 | Configuración | El Dueño podrá modificar el umbral de aumento de precio, activar o desactivar los avisos de aumento de precio, de margen en riesgo y de stock bajo (activos por defecto) y activar o desactivar el resumen por correo del negocio. Los avisos de comprobantes están siempre activos. |
| AN-5 | Alertas por rol | El Cocinero no recibe alertas de precios ni de márgenes; el Encargado recibe todas, salvo las de margen. |

**Módulo Reportes y Dashboard (RD)**

| ID | Requisito | Descripción |
|---|---|---|
| RD-1 | Dashboard | El sistema deberá mostrar al ingresar: el costo promedio por plato, el food cost promedio, el precio promedio de venta y la cantidad de platos analizados, cada uno con su variación respecto del mes anterior; la evolución del costo de los ingredientes; los platos con mejor margen; las últimas alertas, y recomendaciones para los platos con margen real por debajo del objetivo (el precio que lo alcanza, según PC-3) o afectados por un aumento de precio. En el plan avanzado suma los ingredientes con stock bajo. |
| RD-2 | Evolución de costos y márgenes (plan avanzado) | El sistema deberá mostrar, para un período elegido, la evolución del costo y del margen de cada plato y del precio de cada ingrediente, en gráfico y en tabla. |
| RD-3 | Compras por proveedor (plan avanzado) | El sistema deberá resumir lo comprado a cada proveedor en un período: montos, cantidades y variación de precios. |
| RD-4 | Exportación (plan avanzado) | El sistema deberá permitir descargar los reportes en Excel. |

### 6.9 Requisitos no funcionales

Los requisitos no funcionales fijan las condiciones de calidad. Varios son las medidas de control del Análisis de riesgos, que así quedan como requisitos verificables:

| ID | Atributo | Requisito |
|---|---|---|
| RNF-01 | Rendimiento | El 95% de las pantallas deberá cargar en menos de 2 segundos con una conexión 4G. El recálculo de todos los platos después de confirmar un comprobante deberá tardar menos de 5 segundos para un negocio con 200 platos. |
| RNF-02 | Procesamiento de comprobantes | El 90% de los comprobantes deberá quedar listo para revisar en menos de 60 segundos desde la carga. |
| RNF-03 | Precisión de la lectura | En comprobantes legibles, al menos el 90% de los campos deberá extraerse correctamente; se mide en el plan de pruebas con comprobantes reales de proveedores (control de R1). |
| RNF-04 | Disponibilidad y respaldo | Disponibilidad mensual del 99%. Copias de seguridad diarias con 7 días de retención; pérdida máxima de datos ante una falla grave: un día (control y contingencia de R3). |
| RNF-05 | Seguridad | Comunicaciones cifradas con HTTPS; contraseñas administradas por Supabase Auth, nunca guardadas por el backend; tokens JWT con vencimiento; cada solicitud se autoriza por negocio y rol, y los datos de cada negocio quedan aislados por su identificador; claves de servicios externos en variables de entorno (R2). |
| RNF-06 | Privacidad | Cumplimiento de la Ley 25.326: consentimiento expreso, acceso, rectificación y supresión de los datos. A la IA solo se le envía el texto extraído de los comprobantes y menús. |
| RNF-07 | Usabilidad | Interfaz en español rioplatense, adaptable a pantallas desde 360 píxeles de ancho; cargar un comprobante desde el celular no deberá requerir más de 3 pasos; los mensajes de error indican cómo resolver el problema. |
| RNF-08 | Compatibilidad | Últimas dos versiones de Chrome, Edge, Firefox y Safari, en computadoras y en celulares. |
| RNF-09 | Mantenibilidad | Módulos separados según la sección 6.2; el motor de OCR y el proveedor de IA detrás de interfaces reemplazables (control de R1 y R4); pruebas automatizadas del cálculo de costos; código versionado. |
| RNF-10 | Escalabilidad | La infraestructura presupuestada en Costos deberá atender 200 locales, el escenario realista del quinto año de Rentabilidad. |
| RNF-11 | Exactitud monetaria | Montos con dos decimales y cantidades con tres, calculados con decimales exactos (BigDecimal), en la moneda del negocio. |
| RNF-12 | Trazabilidad | Cada costo vigente y cada movimiento de stock deberán poder rastrearse hasta el comprobante, la venta o el ajuste que lo originó. |

## 7. Casos de uso

Un caso de uso describe una interacción completa entre un actor y el sistema que le aporta un resultado. Los actores humanos son los tres roles, que heredan los casos de uso del rol de menor alcance (figura 1). Los actores externos son Google, el servicio OCR, DeepSeek, el servicio de correo, WhatsApp y el proveedor; el actor Sistema representa los procesos automáticos.

![Figura 1](figuras/06-dominio-y-requerimientos/figura-01.png)

*Figura 1. Actores humanos y su generalización.*

Las figuras 2 a 5 muestran los casos de uso por módulo. Las relaciones «include» indican un caso que siempre se ejecuta dentro de otro; las «extend», uno que lo amplía de forma opcional.

![Figura 2](figuras/06-dominio-y-requerimientos/figura-02.png)

*Figura 2. Casos de uso de Seguridad y cuentas.*

![Figura 3](figuras/06-dominio-y-requerimientos/figura-03.png)

*Figura 3. Casos de uso de Ingesta de documentos.*

![Figura 4](figuras/06-dominio-y-requerimientos/figura-04.png)

*Figura 4. Casos de uso de Proveedores y Pedidos e Ingredientes.*

![Figura 5](figuras/06-dominio-y-requerimientos/figura-05.png)

*Figura 5. Casos de uso de Platos y costeo, Alertas y Reportes.*

La lista completa, con el actor principal y el plan en que está disponible cada caso, es la siguiente (el Dueño puede ejecutar todos los del Encargado y el Encargado los del Cocinero):

| ID | Caso de uso | Actores | Módulo | Plan |
|---|---|---|---|---|
| CU-01 | Registrarse | Usuario, Google | SG | Ambos |
| CU-02 | Iniciar sesión | Usuario, Google | SG | Ambos |
| CU-03 | Recuperar la contraseña | Usuario, Servicio de correo | SG | Ambos |
| CU-04 | Dar de alta el negocio | Usuario | SG | Ambos |
| CU-05 | Gestionar usuarios del negocio | Dueño, Servicio de correo | SG | Avanzado |
| CU-06 | Administrar la cuenta | Usuario | SG | Ambos |
| CU-07 | Cerrar sesión | Usuario | SG | Ambos |
| CU-08 | Cargar comprobante | Encargado | ID | Ambos |
| CU-09 | Procesar comprobante | Servicio OCR, DeepSeek | ID | Ambos |
| CU-10 | Revisar y confirmar comprobante | Encargado | ID | Ambos |
| CU-11 | Cargar comprobante a mano | Encargado | ID | Ambos |
| CU-12 | Consultar y anular comprobantes | Encargado | ID | Ambos |
| CU-13 | Gestionar proveedores | Encargado | PP | Ambos |
| CU-14 | Armar pedido | Encargado | PP | Avanzado |
| CU-15 | Enviar pedido | Encargado, Proveedor, Servicio de correo, WhatsApp | PP | Avanzado |
| CU-16 | Registrar la recepción del pedido | Encargado | PP | Avanzado |
| CU-17 | Gestionar ingredientes | Encargado | IN | Ambos |
| CU-18 | Consultar el historial de precios | Encargado | IN | Ambos |
| CU-19 | Registrar las ventas del día | Encargado | IN | Avanzado |
| CU-20 | Registrar ajuste o merma | Cocinero | IN | Avanzado |
| CU-21 | Crear o editar plato (escandallo) | Encargado | PC | Ambos |
| CU-22 | Recalcular costos | Sistema | PC | Ambos |
| CU-23 | Fijar el precio de carta | Dueño | PC | Ambos |
| CU-24 | Importar la carta desde un menú | Dueño, DeepSeek | PC | Ambos |
| CU-25 | Consultar receta | Cocinero | PC | Ambos |
| CU-26 | Generar alertas | Sistema, Servicio de correo | AN | Ambos |
| CU-27 | Consultar y resolver alertas | Encargado | AN | Ambos |
| CU-28 | Configurar alertas | Dueño | AN | Ambos |
| CU-29 | Consultar el dashboard | Encargado | RD | Ambos |
| CU-30 | Consultar reportes | Encargado | RD | Avanzado |
| CU-31 | Exportar reporte | Encargado | RD | Avanzado |

## 8. Especificación detallada de casos de uso

Se especifican en detalle los once casos de uso principales, que cubren el recorrido central de Scandalo: entrar, cargar un comprobante, costear un plato, reponer insumos y controlar los márgenes. Cada especificación indica actores, tipo, propósito, precondiciones, flujo principal, subflujos, excepciones y postcondiciones.

| CU-01 | Registrarse |
|---|---|
| Actores | Usuario (principal), Google (secundario, solo si elige esa opción). |
| Tipo | Básico. |
| Propósito | Crear la cuenta con la que la persona accede a Scandalo. |
| Resumen | La persona se registra con correo y contraseña o con su cuenta de Google y acepta los documentos legales. Al terminar, continúa con el alta del negocio (CU-04). |
| Precondiciones | La persona no tiene cuenta con ese correo. |
| Flujo principal | 1. El usuario abre la pantalla de registro.<br>2. Elige “Crear cuenta con correo” (S-1) o “Continuar con Google” (S-2).<br>3. Marca la aceptación de los Términos y Condiciones y de la Política de Privacidad.<br>4. El sistema crea la cuenta y lo lleva al alta del negocio (CU-04). |
| Subflujos | S-1 Con correo: completa nombre, correo y contraseña; el sistema envía el correo de verificación y la cuenta se activa al confirmarlo.<br>S-2 Con Google: el sistema redirige a Google, que pide permiso para compartir nombre, correo y foto; al volver, la cuenta queda activa. |
| Excepciones | E-1 Correo ya registrado (SG-1.3).<br>E-2 Contraseña que no cumple las reglas: se indica qué falta.<br>E-3 Error o permiso denegado en Google (SG-1.4).<br>E-4 No acepta los documentos legales: el botón “Crear cuenta” queda deshabilitado. |
| Postcondiciones | Existe la cuenta en Supabase Auth y el usuario en la tabla de usuarios. |

| CU-02 | Iniciar sesión |
|---|---|
| Actores | Usuario (principal), Google (secundario). |
| Tipo | Básico. |
| Propósito | Acceder de forma segura a los datos del negocio. |
| Resumen | El usuario se identifica con correo y contraseña o con Google; el sistema obtiene sus negocios y roles y abre el dashboard del negocio elegido. |
| Precondiciones | El usuario tiene una cuenta verificada. |
| Flujo principal | 1. El usuario ingresa correo y contraseña, o toca “Ingresar con Google” (S-1).<br>2. Con correo, el backend verifica que la cuenta no esté bloqueada y Supabase Auth valida las credenciales y entrega el token de sesión; con Google, la validación la hace Supabase Auth.<br>3. El sistema busca los negocios del usuario y su rol en cada uno.<br>4. Si tiene un solo negocio, abre su dashboard (CU-29); si tiene varios, ejecuta S-2. |
| Subflujos | S-1 Con Google: autenticación en la pantalla de Google y regreso a Scandalo.<br>S-2 Varios negocios: el usuario elige uno de la lista (SG-5). |
| Excepciones | E-1 Credenciales incorrectas (SG-3.1): se suma un intento fallido; al quinto seguido, la cuenta queda bloqueada 15 minutos.<br>E-2 Cuenta sin verificar (SG-3.2).<br>E-3 Usuario sin negocio: se lo lleva al alta del negocio (CU-04). |
| Postcondiciones | Sesión iniciada, asociada a un negocio y a un rol. |

| CU-05 | Gestionar usuarios del negocio |
|---|---|
| Actores | Dueño (principal), Servicio de correo (secundario). |
| Tipo | Básico. Solo en el plan avanzado. |
| Propósito | Que el personal del local use Scandalo con permisos acordes a su tarea. |
| Resumen | El Dueño invita a una persona por correo con un rol, y puede cambiarle el rol o quitarle el acceso. |
| Precondiciones | Sesión iniciada con rol Dueño; negocio con plan avanzado y menos de 5 usuarios. |
| Flujo principal | 1. El Dueño abre “Usuarios”.<br>2. Toca “Invitar”, ingresa el correo y elige Encargado o Cocinero.<br>3. El sistema envía la invitación por correo.<br>4. Cuando la persona acepta (iniciando sesión o registrándose con ese correo), queda asociada al negocio con el rol elegido. |
| Subflujos | S-1 Cambiar rol: elige otro rol y confirma.<br>S-2 Quitar acceso: confirma y la persona deja de ver el negocio en su próximo ingreso. |
| Excepciones | E-1 Límite de usuarios alcanzado: se ofrece quitar a alguien.<br>E-2 La persona ya pertenece al negocio.<br>E-3 Invitación vencida (7 días): se puede reenviar.<br>E-4 Quitar al único Dueño: no se permite. |
| Postcondiciones | Registro en la tabla que relaciona usuarios y negocios, con su rol. |

| CU-08 | Cargar comprobante |
|---|---|
| Actores | Encargado (principal; también el Dueño). |
| Tipo | Básico. |
| Propósito | Digitalizar una factura o un remito de compra sin tipear sus datos. |
| Resumen | El usuario saca una foto o elige un archivo; el sistema lo guarda y lo deja en la cola de lectura (CU-09). |
| Precondiciones | Sesión iniciada con rol Dueño o Encargado. |
| Flujo principal | 1. El usuario toca “Cargar comprobante”.<br>2. Saca una foto o elige uno o más archivos (S-1).<br>3. Toca “Subir”.<br>4. El sistema guarda cada archivo y crea su tarea de lectura.<br>5. Muestra el comprobante como “En proceso”. |
| Subflujos | S-1 Proveedor conocido: puede indicar el proveedor para ayudar a la lectura. |
| Excepciones | E-1 Formato o tamaño no admitido (ID-1.1).<br>E-2 Sin conexión: el archivo no se sube y se pide reintentar. |
| Postcondiciones | Archivo guardado en el bucket y tarea de lectura en estado Pendiente. |

| CU-09 | Procesar comprobante |
|---|---|
| Actores | Servicio OCR (principal), DeepSeek (secundario). |
| Tipo | Inclusión (lo dispara CU-08). Proceso automático, sin intervención del usuario. |
| Propósito | Convertir el archivo en datos estructurados listos para revisar. |
| Resumen | El servicio toma la tarea, obtiene el texto con pdfminer.six o docTR y la IA valida e interpreta el documento; el resultado queda por revisar. |
| Precondiciones | Tarea de lectura en estado Pendiente. |
| Flujo principal | 1. El servicio toma la tarea pendiente más antigua y la marca En proceso.<br>2. Descarga el archivo del bucket.<br>3. Obtiene el texto (S-1 o S-2).<br>4. El agente validador de la IA confirma que es una factura o un remito.<br>5. El agente de identificación extrae proveedor, ítems, cantidades, unidades y precios.<br>6. El agente monitor controla totales y formatos.<br>7. Guarda el resultado, marca la tarea Por revisar y genera el aviso (AN-1). |
| Subflujos | S-1 PDF nativo: extrae el texto con pdfminer.six.<br>S-2 Imagen o PDF escaneado: reconoce el texto con docTR. |
| Excepciones | E-1 No es factura ni remito (ID-2.1).<br>E-2 Texto ilegible o IA no disponible: hasta 3 reintentos y luego estado Con error (ID-2.2). |
| Postcondiciones | Datos extraídos guardados; tarea Por revisar o Con error. |

| CU-10 | Revisar y confirmar comprobante |
|---|---|
| Actores | Encargado (principal; también el Dueño). |
| Tipo | Básico. Incluye CU-22 y CU-26. |
| Propósito | Validar los datos leídos antes de que impacten en costos y stock (control de R1). |
| Resumen | El usuario controla los datos junto a la imagen, los corrige, vincula los ítems a ingredientes y confirma. |
| Precondiciones | Comprobante en estado Por revisar. |
| Flujo principal | 1. El usuario abre el comprobante desde la lista o desde el aviso.<br>2. El sistema muestra la imagen y los datos extraídos, con los campos dudosos resaltados.<br>3. El usuario corrige lo necesario y confirma el proveedor (S-1).<br>4. Vincula cada ítem a un ingrediente (S-2).<br>5. Toca “Confirmar”.<br>6. El sistema registra el comprobante, el historial de precios y los movimientos de stock, actualiza los costos, recalcula los platos (CU-22) y evalúa las alertas (CU-26). |
| Subflujos | S-1 Proveedor nuevo: se crea con los datos leídos.<br>S-2 Ingrediente nuevo: se crea con el nombre y la unidad del ítem. |
| Excepciones | E-1 Comprobante repetido (ID-3.1).<br>E-2 Total que no coincide (ID-3.2).<br>E-3 Ítem sin vincular: no se puede confirmar hasta vincularlo o descartarlo. |
| Postcondiciones | Costos, historial y stock actualizados; platos recalculados; alertas generadas. |

| CU-14 | Armar pedido |
|---|---|
| Actores | Encargado (principal; también el Dueño). |
| Tipo | Básico. Solo en el plan avanzado. |
| Propósito | Reponer insumos a tiempo a partir del stock. |
| Resumen | El sistema propone los ítems con stock bajo del proveedor elegido; el usuario ajusta y guarda el pedido. |
| Precondiciones | Proveedor con ingredientes asociados. |
| Flujo principal | 1. El usuario toca “Nuevo pedido” y elige el proveedor.<br>2. El sistema propone los ingredientes con stock bajo y la cantidad sugerida, con el último precio.<br>3. El usuario ajusta cantidades o agrega ítems, y completa la entrega, el pago y las observaciones si hace falta.<br>4. Toca “Guardar” y el pedido queda en Borrador con el total estimado. |
| Subflujos | S-1 Sin ingredientes con stock bajo: el pedido empieza vacío. |
| Excepciones | E-1 Cantidad cero o negativa: no se acepta. |
| Postcondiciones | Pedido en estado Borrador. Continúa con CU-15. |

| CU-15 | Enviar pedido |
|---|---|
| Actores | Encargado (principal), Proveedor, Servicio de correo y WhatsApp (secundarios). |
| Tipo | Extensión de CU-14. Solo en el plan avanzado. |
| Propósito | Hacerle llegar el pedido al proveedor por el canal que usa. |
| Resumen | El usuario elige WhatsApp o correo; el sistema arma el mensaje y lo envía o abre WhatsApp. |
| Precondiciones | Pedido en Borrador. |
| Flujo principal | 1. El usuario toca “Enviar” y elige el canal (S-1 o S-2).<br>2. El sistema arma el mensaje con los ítems, las cantidades, la entrega, el pago, las observaciones y los datos del negocio.<br>3. Envía el pedido y lo pasa a Enviado con la fecha y el canal. |
| Subflujos | S-1 WhatsApp: se abre WhatsApp con el mensaje escrito y el usuario lo envía desde su cuenta.<br>S-2 Correo: el sistema lo envía al correo del proveedor. |
| Excepciones | E-1 Proveedor sin teléfono o correo (PP-4.1).<br>E-2 Falla del correo (PP-4.2). |
| Postcondiciones | Pedido Enviado. La recepción se registra con CU-16. |

| CU-21 | Crear o editar plato (escandallo) |
|---|---|
| Actores | Encargado (principal; también el Dueño). |
| Tipo | Básico. Incluye CU-22. |
| Propósito | Conocer el costo real de cada plato y el precio que respeta el margen buscado. |
| Resumen | El usuario arma la receta con ingredientes, cantidades y mermas; el sistema calcula el costo, el costo por porción y el precio sugerido. |
| Precondiciones | Ingredientes cargados con costo vigente. |
| Flujo principal | 1. El usuario toca “Nuevo plato” (o abre uno existente).<br>2. Completa nombre, categoría, porciones y margen objetivo, y suma una foto si quiere.<br>3. Agrega cada ingrediente con cantidad bruta y merma; el sistema muestra el costo de cada ítem.<br>4. Toca “Guardar”.<br>5. El sistema calcula y guarda el costo, el costo por porción y el precio sugerido (PC-3). |
| Subflujos | S-1 Ingrediente inexistente: se crea en el momento (CU-17).<br>S-2 Precio de carta: el Dueño lo fija en CU-23. |
| Excepciones | E-1 Valores fuera de rango (cantidad, merma o margen).<br>E-2 Plato sin ingredientes: se guarda, pero sin costo ni precio sugerido. |
| Postcondiciones | Plato y receta guardados con su costo y precio sugerido. |

| CU-27 | Consultar y resolver alertas |
|---|---|
| Actores | Encargado (principal; también el Dueño). |
| Tipo | Básico. |
| Propósito | Enterarse a tiempo de aumentos, márgenes en riesgo y faltantes para actuar. |
| Resumen | El usuario abre la bandeja, revisa las alertas por severidad, va a la entidad afectada y las marca como resueltas. |
| Precondiciones | Alertas generadas por CU-26. |
| Flujo principal | 1. El usuario toca “Alertas” (el menú muestra las no leídas).<br>2. El sistema lista las alertas, primero las críticas.<br>3. El usuario abre una y va al ingrediente, plato o comprobante.<br>4. Toma la acción (por ejemplo, actualizar el precio de carta) y marca la alerta como resuelta. |
| Subflujos | S-1 Filtrar por tipo o estado.<br>S-2 Marcar todas como leídas. |
| Excepciones | E-1 Sin alertas: mensaje “No tenés alertas pendientes.” |
| Postcondiciones | Alertas leídas o resueltas. |

| CU-29 | Consultar el dashboard |
|---|---|
| Actores | Encargado (principal; también el Dueño). |
| Tipo | Básico. |
| Propósito | Ver de un vistazo la situación de costos y márgenes del negocio. |
| Resumen | Al ingresar, el sistema muestra los indicadores del negocio (RD-1). |
| Precondiciones | Sesión iniciada en un negocio. |
| Flujo principal | 1. El usuario abre “Inicio”.<br>2. El sistema calcula y muestra los indicadores, el gráfico de evolución y las últimas alertas.<br>3. El usuario toca un indicador y va al listado correspondiente. |
| Subflujos | S-1 Plan avanzado: se suma el indicador de stock bajo. |
| Excepciones | E-1 Negocio sin datos: se muestran los primeros pasos (cargar un comprobante, crear un plato). |
| Postcondiciones | Ninguna (solo consulta). |

## 9. Diagramas de secuencia

Los diagramas de secuencia muestran, en orden temporal, los mensajes que intercambian el usuario y los componentes definidos en Tecnología para resolver cada caso de uso principal. Las flechas continuas son solicitudes y las punteadas, respuestas; los recuadros «alt» marcan caminos alternativos. El diagrama del procesamiento de comprobantes desarrolla el flujo de la propuesta técnica del equipo.

![Figura 6](figuras/06-dominio-y-requerimientos/figura-06.png)

*Figura 6. Diagrama de secuencia: CU-02 Iniciar sesión.*

![Figura 7](figuras/06-dominio-y-requerimientos/figura-07.png)

*Figura 7. Diagrama de secuencia: CU-08 Cargar comprobante.*

![Figura 8](figuras/06-dominio-y-requerimientos/figura-08.png)

*Figura 8. Diagrama de secuencia: CU-09 Procesar comprobante.*

![Figura 9](figuras/06-dominio-y-requerimientos/figura-09.png)

*Figura 9. Diagrama de secuencia: CU-10 Revisar y confirmar comprobante.*

![Figura 10](figuras/06-dominio-y-requerimientos/figura-10.png)

*Figura 10. Diagrama de secuencia: CU-21 Crear plato (escandallo).*

![Figura 11](figuras/06-dominio-y-requerimientos/figura-11.png)

*Figura 11. Diagrama de secuencia: CU-14 y CU-15 Armar y enviar pedido.*

![Figura 12](figuras/06-dominio-y-requerimientos/figura-12.png)

*Figura 12. Diagrama de secuencia: CU-26 y CU-27 Alertas.*

![Figura 13](figuras/06-dominio-y-requerimientos/figura-13.png)

*Figura 13. Diagrama de secuencia: CU-29 Consultar el dashboard.*

## 10. Diagramas de comunicación

Los diagramas de comunicación representan los mismos intercambios, pero ordenados según qué componentes se conectan entre sí. Cada enlace lleva los mensajes que viajan por él, numerados en el orden de la secuencia; las respuestas se omiten. Permiten ver rápidamente qué componentes intervienen en cada caso y cuáles concentran la comunicación: el Backend Core y la base de datos.

![Figura 14](figuras/06-dominio-y-requerimientos/figura-14.png)

*Figura 14. Diagrama de comunicación: CU-02 Iniciar sesión.*

![Figura 15](figuras/06-dominio-y-requerimientos/figura-15.png)

*Figura 15. Diagrama de comunicación: CU-08 Cargar comprobante.*

![Figura 16](figuras/06-dominio-y-requerimientos/figura-16.png)

*Figura 16. Diagrama de comunicación: CU-09 Procesar comprobante.*

![Figura 17](figuras/06-dominio-y-requerimientos/figura-17.png)

*Figura 17. Diagrama de comunicación: CU-10 Revisar y confirmar comprobante.*

![Figura 18](figuras/06-dominio-y-requerimientos/figura-18.png)

*Figura 18. Diagrama de comunicación: CU-21 Crear plato (escandallo).*

![Figura 19](figuras/06-dominio-y-requerimientos/figura-19.png)

*Figura 19. Diagrama de comunicación: CU-14 y CU-15 Armar y enviar pedido.*

![Figura 20](figuras/06-dominio-y-requerimientos/figura-20.png)

*Figura 20. Diagrama de comunicación: CU-26 y CU-27 Alertas.*

![Figura 21](figuras/06-dominio-y-requerimientos/figura-21.png)

*Figura 21. Diagrama de comunicación: CU-29 Consultar el dashboard.*

## 11. Mock-ups y navegación

Los mock-ups muestran qué información y qué acciones tiene cada pantalla, a partir de los casos de uso. El equipo diseñó las pantallas en Figma, en el archivo «Scandalo - Prototipo», con la identidad visual de la aplicación: el logo, la paleta naranja y azul petróleo, tarjetas de fondo gris claro y un menú lateral fijo. En el celular, las mismas pantallas se apilan en una sola columna y el menú pasa a una barra inferior.

### 11.1 Mapa de navegación

Después de ingresar y elegir el negocio, el usuario llega al inicio, desde donde accede a cada módulo. Desde una alerta se puede ir directo a la pantalla afectada.

![Figura 22](figuras/06-dominio-y-requerimientos/figura-22.png)

*Figura 22. Mapa de navegación entre pantallas.*

### 11.2 Menú lateral y datos de ejemplo

El menú lateral agrupa las secciones con nombres pensados para el usuario del local: **Insumos** corresponde al módulo Ingredientes, **Proveedores** a Proveedores y pedidos, **Menú** a Platos y costeo, **Facturas** a Ingesta de documentos y **Reportes y alertas** a los módulos AN y RD. Arriba del menú se listan los negocios del usuario (en el ejemplo, «Donato Resto» y «Donato Delivery»): elegir uno cambia todos los datos de la pantalla (SG-5). Los nombres, importes y porcentajes son de ejemplo y se repiten entre pantallas: el precio de un insumo es el mismo en la lista de insumos, en la factura que lo trajo y en el escandallo de los platos que lo usan.

### 11.3 Pantallas

El registro permite crear la cuenta con Google o con correo y contraseña, con la regla de la contraseña a la vista y la aceptación expresa de los Términos y Condiciones y la Política de Privacidad; avisa que se envía un correo de verificación (CU-01 y SG-1).

![Figura 23](figuras/06-dominio-y-requerimientos/figura-23.png)

*Figura 23. Crear una cuenta.*

En el primer ingreso se da de alta el negocio: nombre, rubro, CUIT opcional, moneda y plan, con lo que incluye cada uno. Quien lo crea queda como Dueño (CU-04 y SG-2).

![Figura 24](figuras/06-dominio-y-requerimientos/figura-24.png)

*Figura 24. Dar de alta el negocio.*

La pantalla de ingreso ofrece Google o el correo y la contraseña, y recuerda que al ingresar se aceptan los Términos y Condiciones y la Política de Privacidad (CU-02).

![Figura 25](figuras/06-dominio-y-requerimientos/figura-25.png)

*Figura 25. Ingresar.*

El dashboard muestra el costo promedio por plato, el food cost promedio, el precio promedio de venta y los platos analizados, con su variación respecto del mes anterior. Debajo están la evolución del costo de los insumos, las últimas alertas, los platos con mejor margen y recomendaciones de precio (CU-29 y RD-1). El diseño incluye una pantalla igual para el segundo negocio del ejemplo, que no se repite acá.

![Figura 26](figuras/06-dominio-y-requerimientos/figura-26.png)

*Figura 26. Dashboard del negocio.*

La carga de comprobantes está pensada para el celular: se elige si es una factura, un remito o la carta y se saca la foto con un solo toque, o se elige un archivo JPG, PNG o PDF (CU-08). El proveedor es opcional, porque se detecta al leer el comprobante.

![Figura 27](figuras/06-dominio-y-requerimientos/figura-27.png)

*Figura 27. Cargar comprobante (celular).*

La pantalla de facturas permite subir un archivo y lista los comprobantes con su proveedor, CUIT, fecha, total, estado (procesado, pendiente o con errores) y origen (PDF o imagen). También resume el gasto del mes por categoría (CU-08 y CU-12).

![Figura 28](figuras/06-dominio-y-requerimientos/figura-28.png)

*Figura 28. Facturas.*

La revisión muestra la foto del comprobante junto a los datos leídos. Cada ítem se vincula a un insumo de la lista; el que no coincide con ninguno queda marcado para que el usuario lo elija o lo deje afuera. Antes de confirmar, un aviso indica qué precios van a cambiar y que se recalculan los platos afectados (CU-10).

![Figura 29](figuras/06-dominio-y-requerimientos/figura-29.png)

*Figura 29. Revisar factura.*

La pantalla de insumos lista cada ingrediente con su categoría, unidad, precio vigente, variación e historial reciente. Al costado resume cuántos precios subieron en los últimos 30 días y cuáles aumentaron más. Desde abajo se actualizan precios a mano, se importa una factura o se carga un insumo nuevo (CU-17 y CU-18).

![Figura 30](figuras/06-dominio-y-requerimientos/figura-30.png)

*Figura 30. Insumos.*

Proveedores lista cada proveedor con su CUIT, WhatsApp, cantidad de insumos, última compra y estado; el elegido muestra al costado sus datos de contacto, los insumos que se le compran y sus últimos comprobantes, y desde ahí se edita, se desactiva o se le arma un pedido (CU-13, PP-1 y PP-2). Un gráfico compara las compras del último mes por proveedor.

![Figura 31](figuras/06-dominio-y-requerimientos/figura-31.png)

*Figura 31. Proveedores.*

El pedido propone las cantidades de los insumos que están debajo del stock mínimo, calcula el total con el último precio de cada uno y arma el mensaje para el proveedor, que se envía por WhatsApp o por correo (CU-14 y CU-15). Es una función del plan avanzado.

![Figura 32](figuras/06-dominio-y-requerimientos/figura-32.png)

*Figura 32. Nuevo pedido.*

El menú presenta los platos como tarjetas con su costo, precio y margen, filtrables por categoría, y destaca los de menor y mayor margen. Desde ahí se crea o duplica un plato y se importa la carta desde una imagen (CU-21, CU-23 y CU-24).

![Figura 33](figuras/06-dominio-y-requerimientos/figura-33.png)

*Figura 33. Menú.*

El escandallo del plato detalla la cantidad y el costo de cada ingrediente por porción, el costo total, el precio de carta, el margen real y el precio sugerido según el margen objetivo. Un simulador muestra cómo cambiaría el margen con otro precio antes de aplicarlo (CU-21 y CU-23). El ejemplo es la milanesa napolitana: $ 3.820 de costo y $ 12.500 de precio, un margen de 69,4%.

![Figura 34](figuras/06-dominio-y-requerimientos/figura-34.png)

*Figura 34. Escandallo de un plato.*

Reportes y alertas ordena los avisos por severidad (aumentos de precio, márgenes debajo del objetivo, stock bajo y facturas con errores), cada uno con un acceso directo a la pantalla afectada. Al costado se configuran los umbrales y el resumen diario por correo, y se descargan los reportes en Excel del plan avanzado (CU-27).

![Figura 35](figuras/06-dominio-y-requerimientos/figura-35.png)

*Figura 35. Reportes y alertas.*

El perfil reúne los datos personales, el cambio de contraseña, el resumen diario por correo, los negocios del usuario con su rol, la descarga de los datos personales y la baja de la cuenta, que queda bloqueada mientras el usuario sea el único Dueño de un negocio (CU-06 y SG-7).

![Figura 36](figuras/06-dominio-y-requerimientos/figura-36.png)

*Figura 36. Perfil.*

La configuración del negocio tiene las pestañas de datos, usuarios y plan. En «Usuarios» el Dueño ve quién trabaja en el negocio, cambia roles, quita accesos e invita a una persona como Encargado o Cocinero; la invitación pendiente muestra cuándo vence. Al costado se resume el plan vigente (CU-05, SG-6 y SG-8).

![Figura 37](figuras/06-dominio-y-requerimientos/figura-37.png)

*Figura 37. Usuarios del negocio.*

## 12. Diagrama de objetos

El diagrama de objetos muestra una instantánea del sistema en funcionamiento: los objetos concretos que existen en un momento dado y cómo se relacionan. Se toma el ejemplo de la pizzería del prototipo, justo después de confirmar una factura de 5 kg de queso mozzarella a $ 8.000 por kg (antes costaba $ 7.800).

![Figura 38](figuras/06-dominio-y-requerimientos/figura-38.png)

*Figura 38. Diagrama de objetos después de confirmar una factura.*

La factura registra el nuevo precio en el historial, actualiza el costo vigente del queso y genera la entrada de stock (de 7 a 12 kg). Como el queso se usa en la pizza mozzarella, el sistema recalcula el plato: el ítem pasa a costar $ 2.000 y el costo de la pizza, sumando los otros seis ingredientes, sube de $ 2.949,50 a $ 2.999,50. Con un margen objetivo del 65%, el precio sugerido es $ 2.999,50 ÷ 0,35 = $ 8.570. El precio de carta, $ 8.450, ahora deja un margen real del 64,5%, medio punto por debajo del objetivo, por lo que el sistema genera una alerta de margen en riesgo con severidad de advertencia. El aumento del queso (2,6%) no llega al umbral del 5%, así que no genera una alerta de aumento de precio.

El ejemplo usa un atributo que el modelo de la propuesta técnica no tenía: el precio de carta del plato, necesario para calcular el margen real y la alerta de margen en riesgo. Se incorpora en la etapa de Diseño.

## 13. Conclusión

Esta etapa traduce la formulación del proyecto en una especificación concreta. Scandalo queda definido por 7 módulos, 42 requisitos funcionales, 12 requisitos no funcionales y 31 casos de uso, de los cuales los 11 principales se especificaron en detalle; los recorridos centrales se modelaron con diagramas de secuencia y de comunicación, las pantallas diseñadas en Figma y un diagrama de objetos.

Los requisitos mantienen la coherencia con la Parte 1: los módulos son los del diagrama de componentes de Tecnología; la división en planes respalda los precios de Rentabilidad; la revisión obligatoria antes de confirmar un comprobante, las copias diarias, el aislamiento por negocio y los servicios reemplazables convierten en requisitos las medidas de control de R1 a R4; y el consentimiento, el envío de solo texto a la IA y la baja de la cuenta responden a la Ley 25.326. El ingreso con Google suma un dato a la Política de Privacidad de Responsabilidad legal.

A partir de acá, la etapa de Diseño definirá el diagrama de clases y el modelo de datos definitivo, incorporando el precio de carta; Arquitectura detallará los componentes, el despliegue y el plan de pruebas, que verificará cada requisito de esta etapa; y el Manual de usuario se apoyará en los casos de uso y las pantallas aquí definidos.

## Referencias

International Organization for Standardization. (2018). ISO/IEC/IEEE 29148:2018. Systems and software engineering — Life cycle processes — Requirements engineering. Recuperado el 9 de diciembre de 2026 de https://www.iso.org/standard/72089.html

Object Management Group. (2017). OMG Unified Modeling Language (OMG UML), versión 2.5.1. Recuperado el 9 de diciembre de 2026 de https://www.omg.org/spec/UML/2.5.1

Supabase. (s.f.). Sign in with Google. Supabase Docs. Recuperado el 9 de diciembre de 2026 de https://supabase.com/docs/guides/auth/social-sign-in/auth-google
