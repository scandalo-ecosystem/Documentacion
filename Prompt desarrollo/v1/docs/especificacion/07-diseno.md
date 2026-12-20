# Diseño

## 1. Introducción

Dominio y requerimientos definió qué tiene que hacer Scandalo: 42 requisitos funcionales, 12 no funcionales, 31 casos de uso y las pantallas diseñadas en Figma. Esta etapa responde la pregunta siguiente: cómo se organiza por dentro el software para cumplirlos. El diseño traduce los requisitos en una estructura concreta de clases y de tablas, y fija las soluciones probadas, los patrones de diseño, que se usan para resolver los problemas que se repiten en este tipo de sistema.

El documento tiene tres partes. Primero se presentan los patrones que intervienen en cada componente de la arquitectura elegida en Tecnología (aplicación web en Angular, backend en Java con Spring Boot, servicio de lectura en Python y base PostgreSQL en Supabase) y el problema que resuelve cada uno. Después se muestra el diagrama de clases del dominio, en notación UML 2.5.1 (Object Management Group, 2017). Por último se presenta el diagrama de datos: el modelo físico de la base, que parte del diagrama de entidad-relación de la propuesta técnica del equipo y lo completa con lo que piden los requisitos, con un diccionario de datos y las reglas de integridad.

Para que se vea qué aporta esta etapa, en todas las figuras **lo que se agrega o cambia respecto de la propuesta técnica aparece en verde oliva**: clases y tablas nuevas con el encabezado verde, y atributos y columnas nuevos en negrita verde. Lo demás conserva el diseño original del equipo.

## 2. Patrones intervinientes

Un patrón de diseño describe un problema que aparece una y otra vez y el núcleo de su solución, de manera que pueda reutilizarse sin rehacer el razonamiento cada vez (Gamma et al., 1994). En las aplicaciones empresariales, que manejan muchos datos persistentes, muchos usuarios a la vez y reglas de negocio, los patrones se agrupan además según la capa en la que actúan (Fowler, 2002). Scandalo combina las dos familias: patrones de arquitectura para ordenar las capas y patrones de objetos para resolver puntos concretos, como la elección del motor de lectura o el aviso de que cambió un costo.

### 2.1 Arquitectura en capas

El patrón principal es la arquitectura en capas (Fowler, 2002): cada capa usa solo los servicios de la capa inferior y no conoce las superiores. La Figura 1 muestra cómo se aplica en Scandalo. La aplicación web se comunica con el Backend Core solo por la API REST con el token JWT de Supabase Auth; dentro del backend, los controladores reciben las solicitudes, los servicios aplican las reglas, el modelo de dominio hace los cálculos y los repositorios hablan con la base. El servicio de lectura en Python no recibe llamadas del backend: toma el trabajo de una tabla que funciona como cola.

![Figura 1](figuras/07-diseno/figura-01.png)

*Figura 1. Arquitectura en capas de Scandalo y patrones de cada componente.*

Esta separación responde al requisito de mantenibilidad (RNF-09): se puede cambiar la base, el proveedor de IA o una pantalla sin reescribir el resto. También ordena las pruebas: el cálculo de costos, que es el corazón del producto, se prueba en la capa de dominio sin levantar la base ni la interfaz.

### 2.2 Patrones del Backend Core

- **Capa de servicio:** La capa de servicio define, para cada caso de uso, una operación del sistema que coordina las reglas y la transacción (Fowler, 2002). Por ejemplo, ServicioComprobantes.confirmar() registra el comprobante, el historial de precios y el stock, y actualiza los costos (ID-3).
- **Modelo de dominio:** Las reglas de cálculo viven en las clases del dominio y no en los controladores ni en SQL: Plato sabe calcular su costo por porción, su precio sugerido y su margen real, e ItemReceta su costo y su cantidad neta, siempre con BigDecimal (PC-3, RNF-11).
- **Objeto de transferencia (DTO):** La API nunca devuelve las clases del dominio, sino objetos de transferencia armados para cada pantalla (Fowler, 2002). Así el Cocinero recibe la receta sin costos ni precios (PC-7) y no viajan datos de más.
- **Repositorio:** Un repositorio por agregado encapsula las consultas SQL hechas con JDBC (Fowler, 2002). Cada método recibe el negocio activo y lo agrega como condición, de modo que ninguna consulta puede olvidar el filtro por negocio.
- **Unidad de trabajo (transacción):** Confirmar o anular un comprobante toca cinco tablas; si una parte falla no puede quedar la mitad hecha. Esas operaciones se ejecutan en una única transacción de la base, que se confirma o se deshace completa (ID-3, ID-5).
- **Observador:** Cuando cambia el costo de un ingrediente, el servicio de comprobantes publica un evento y los servicios de costeo y de alertas lo escuchan. Spring ofrece este mecanismo de eventos, que su documentación presenta como el patrón Observador estándar (Spring Projects, s.f.); el patrón lo describen Gamma et al. (1994). El módulo de comprobantes no necesita conocer a los que reaccionan (PC-4, AN-1).
- **Adaptador de mensajería:** El envío de pedidos se hace a través de una interfaz CanalMensajeria con dos implementaciones, correo (Brevo) y enlace de WhatsApp. Cambiar de proveedor de correo, una dependencia externa identificada como riesgo R4, solo requiere una clase nueva.

### 2.3 Patrones del servicio de lectura

La Figura 2 muestra las clases de los patrones de objetos que se usan en el servicio de lectura y en el Backend Core. Las flechas punteadas con triángulo indican que una clase implementa una interfaz; las flechas punteadas abiertas, que una clase publica o escucha un evento.

![Figura 2](figuras/07-diseno/figura-02.png)

*Figura 2. Clases de los patrones Estrategia, Adaptador y Observador.*

- **Productor-consumidor con cola en tabla:** El backend produce una tarea por archivo en la tabla TAREAS_OCR y el servicio en Python la consume. Para que dos instancias del servicio no tomen la misma tarea, se la reserva con SELECT … FOR UPDATE SKIP LOCKED, que la documentación de PostgreSQL indica para evitar la contención entre varios consumidores de una tabla usada como cola (PostgreSQL Global Development Group, s.f.). Si la lectura falla, la tarea vuelve a quedar pendiente hasta 3 intentos (ID-2). Esta decisión evita sumar un servicio de colas al presupuesto de Costos.
- **Estrategia:** La interfaz ExtractorTexto tiene dos estrategias intercambiables (Gamma et al., 1994): ExtractorPdf (pdfminer.six) para los PDF con texto y ExtractorImagen (docTR) para fotos y escaneos. El procesador elige una según el archivo; si en el futuro conviene otro motor, se agrega una estrategia nueva sin tocar el resto (control del riesgo R1).
- **Adaptador:** Los tres agentes de IA de Tecnología (validador, identificador y monitor) se usan a través de la interfaz AsistenteIA; DeepSeekAdapter traduce esas llamadas a la API de DeepSeek. Cambiar de proveedor de IA, si sube el precio o falla el servicio (R4), es escribir otro adaptador. El adaptador recibe solo texto, nunca imágenes (RNF-06).

### 2.4 Multicliente por columna

Todos los negocios comparten una misma base de datos y cada tabla principal lleva la columna negocio_id. Es el modelo de base multicliente compartida, en el que cada tabla tiene una columna que identifica al inquilino (Microsoft, 2026). Frente a una base por negocio, es el único modelo compatible con un solo proyecto de Supabase, que es lo presupuestado en Costos, y escala sin cambios a los 200 locales del escenario realista (RNF-10). El aislamiento lo garantiza el backend: el negocio activo sale de la membresía del usuario autenticado, nunca de un dato que mande la aplicación web sin validar (RNF-05). Las tablas de renglones (ítems de comprobantes, recetas y pedidos) heredan el negocio de su cabecera.

### 2.5 Patrones de la aplicación web

Angular organiza la interfaz en componentes, cada uno con su vista y su lógica de presentación. Las llamadas a la API se concentran en servicios que se inyectan en los componentes; la inyección de dependencias es el patrón que Angular usa para compartir ese código (Google, s.f.). Sobre esa base se agregan un interceptor, que adjunta el JWT a cada solicitud y redirige al ingreso si la sesión venció, y guardas de ruta, que ocultan las pantallas que el rol o el plan no habilitan (SG-8, AN-5). Las guardas mejoran la experiencia, pero no reemplazan el control del backend, que vuelve a verificar rol y plan en cada solicitud.

### 2.6 Resumen de patrones

La tabla siguiente resume los patrones, dónde se aplican y qué requisito o riesgo atienden.

| Patrón | Dónde | Problema que resuelve | Requisito o riesgo |
|---|---|---|---|
| Arquitectura en capas | Backend Core | Separar la presentación, la lógica y el acceso a datos para cambiar una capa sin tocar las demás. | RNF-09 |
| Capa de servicio | Backend Core | Un punto único por caso de uso que coordina las reglas y la transacción. | ID-3, PC-4 |
| Modelo de dominio | Backend Core | Las reglas de cálculo (costo, precio sugerido, margen) viven en las clases Plato e ItemReceta. | PC-3, RNF-11 |
| Objeto de transferencia (DTO) | Backend y web | La API expone solo lo que cada rol puede ver. | PC-7, RNF-05 |
| Repositorio | Backend Core | Aislar el SQL (JDBC) del resto del código. | RNF-09 |
| Unidad de trabajo (transacción) | Backend Core | Confirmar o anular un comprobante como una sola operación. | ID-3, ID-5 |
| Observador (eventos) | Backend Core | Recalcular platos y evaluar alertas cuando cambia un costo, sin acoplar los módulos. | PC-4, AN-1 |
| Productor-consumidor (cola en tabla) | Backend y servicio OCR | Procesar los comprobantes en segundo plano, con reintentos. | ID-2, RNF-02 |
| Estrategia | Servicio OCR | Elegir pdfminer.six o docTR según el archivo. | ID-2, R1 |
| Adaptador | Servicio OCR y backend | Reemplazar el proveedor de IA o de correo sin cambiar el resto. | RNF-09, R4 |
| Multicliente por columna | Base de datos | Aislar los datos de cada negocio en una base compartida. | RNF-05, RNF-10 |
| Componentes, servicios, interceptor y guardas | Aplicación web | Reutilizar pantallas, centralizar las llamadas a la API, adjuntar el JWT y ocultar lo que el rol o el plan no permite. | SG-8, RNF-07 |

## 3. Diagrama de clases

El diagrama de clases muestra las clases del dominio de Scandalo, sus atributos, sus operaciones principales y cómo se relacionan (Object Management Group, 2017). Corresponde al modelo de dominio del Backend Core y toma los nombres del diagrama de objetos de Dominio y requerimientos. Para que entre en la página, se divide en tres figuras, una por área. Las clases que aparecen en más de una figura se repiten resumidas, solo con su nombre.

### 3.1 Criterios

- **Tipos:** Los montos, cantidades y porcentajes son BigDecimal, para calcular con decimales exactos (RNF-11); las fechas usan LocalDate (día) o Instant (momento exacto).
- **Enumeraciones:** Los valores cerrados (roles, planes, estados, tipos) son enumeraciones, que se listan en la sección 3.5.
- **Composición:** El rombo negro indica composición: los renglones de un comprobante, de una receta o de un pedido no existen sin su cabecera y se borran con ella.
- **Omisiones:** La clase Usuario no guarda la contraseña: la administra Supabase Auth (RNF-05). El atributo negocio de cada clase se omite en los diagramas porque todas pertenecen a un negocio (sección 2.4).

### 3.2 Identidad, negocio y acceso

Un usuario puede pertenecer a varios negocios y en cada uno tiene un rol (SG-5): por eso la relación entre Usuario y Negocio pasa por la clase Membresia, que decide qué puede hacer cada uno. Invitacion es nueva: guarda el correo y el rol ofrecidos hasta que la persona acepta o la invitación vence.

![Figura 3](figuras/07-diseno/figura-03.png)

*Figura 3. Diagrama de clases: identidad, negocio y acceso.*

### 3.3 Compras, lectura de comprobantes y costeo

Es el núcleo del producto. Una TareaOcr lee un archivo y produce un Comprobante con sus ítems; al revisarlo, cada ItemComprobante se vincula a un Ingrediente. Al confirmar, el Ingrediente actualiza su costo y guarda un PrecioHistorico; los platos que lo usan, a través de sus ItemReceta, se recalculan y dejan un CostoPlatoHistorico. Plato suma precioCarta, el atributo que faltaba para calcular el margen real.

![Figura 4](figuras/07-diseno/figura-04.png)

*Figura 4. Diagrama de clases: compras, lectura de comprobantes y costeo.*

Con los datos de ejemplo de las pantallas, la milanesa napolitana tiene nueve ItemReceta que suman un costo de $3.820. Con un margen objetivo del 65%, precioSugerido() devuelve $3.820 ÷ (1 − 0,65) = $10.914; con un precio de carta de $12.500, margenReal() devuelve 69,4% y enRiesgo() es falso.

### 3.4 Inventario, pedidos y alertas

Estas clases corresponden en su mayoría al plan avanzado. Un Pedido arma sus ítems con la cantidad que sugiere cada Ingrediente (stock deseado menos stock actual) y, al recibirse, queda vinculado al comprobante que lo completa. Cada cambio de stock es un MovimientoStock que apunta a su origen: un comprobante, una Venta o un ajuste con motivo (RNF-12). Alerta guarda el tipo y el identificador de la entidad que la originó, por eso no tiene una asociación fija con una sola clase.

![Figura 5](figuras/07-diseno/figura-05.png)

*Figura 5. Diagrama de clases: inventario, pedidos y alertas.*

### 3.5 Responsabilidades y enumeraciones

La tabla siguiente resume qué hace cada clase principal y qué requisitos cubre.

| Clase | Responsabilidad | Operaciones principales | Requisitos |
|---|---|---|---|
| Negocio | Inquilino del sistema: define el plan y la configuración de alertas. | habilita(funcion), cantidadUsuarios() | SG-2, SG-8, AN-4 |
| Membresia | Une un usuario con un negocio y decide qué puede hacer según el rol. | puede(permiso) | SG-5, AN-5, PC-7 |
| Invitacion | Alta de usuarios por correo con vencimiento. | aceptar(usuario), vencida() | SG-6 |
| Comprobante | Factura o remito: se confirma o se anula como una unidad. | confirmar(usuario), anular(), coincideTotal() | ID-3, ID-5 |
| TareaOcr | Lectura en segundo plano de un archivo, con hasta 3 intentos. | reintentar(), finalizar(resultado) | ID-2 |
| Ingrediente | Costo vigente y stock; registra cada cambio de precio. | actualizarCosto(precio, origen), stockBajo(), cantidadASugerir() | IN-2, IN-4, PP-3 |
| Plato | Escandallo: calcula costo, precio sugerido y margen real con BigDecimal. | recalcular(), costoPorPorcion(), precioSugerido(), margenReal(), enRiesgo() | PC-3, PC-4, AN-1 |
| ItemReceta | Renglón de receta: costo del ítem y cantidad neta. | costo(), cantidadNeta() | PC-2, PC-3 |
| Pedido | Reposición a un proveedor: sugiere, envía y recibe. | sugerirItems(), enviar(canal), registrarRecepcion(comprobante) | PP-3 a PP-5 |
| Venta | Unidades vendidas; genera las salidas de stock de la receta. | descontarStock() | IN-5 |
| Alerta | Aviso con severidad y enlace a su origen, filtrado por rol. | marcarLeida(), resolver(), visiblePara(rol) | AN-1, AN-2, AN-5 |

Las enumeraciones se guardan en la base como texto, con una restricción que admite solo sus valores:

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

## 4. Diagrama de datos

El modelo de entidad-relación representa los datos como entidades y relaciones entre ellas (Chen, 1976). La propuesta técnica del equipo ya tenía un diagrama de entidad-relación con 15 tablas agrupadas en seis áreas: identidad y acceso, costeo, compras y proveedores, inventario y reabastecimiento, notificaciones y procesamiento OCR. Esta sección lo lleva al modelo físico de PostgreSQL y lo completa: el resultado tiene 20 tablas, 5 de ellas nuevas.

### 4.1 Criterios del modelo físico

- **Claves:** Todas las claves primarias son uuid, como en la propuesta. Se pueden generar sin consultar la base y no revelan cuántos registros hay.
- **Tipos:** Montos numeric(14,2), cantidades numeric(12,3) y porcentajes numeric(5,2), que se leen como BigDecimal sin pérdida (RNF-11). Fechas y horas en timestamptz, para no depender de la zona horaria del servidor.
- **Valores cerrados:** Los estados y tipos son varchar con una restricción CHECK que admite solo los valores de la enumeración. Se prefiere a los tipos enumerados de PostgreSQL porque agregar un valor no requiere migrar el tipo.
- **Negocio y auditoría:** Cada tabla principal tiene negocio_id (sección 2.4). Para no cargar los diagramas, esas claves foráneas hacia NEGOCIOS y las de auditoría hacia USUARIOS (quién confirmó, quién creó) no se dibujan salvo en la Figura 6.
- **Notación:** Las relaciones usan la notación de pata de gallo: la raya indica uno, el círculo indica que puede no haber ninguno y el tridente indica muchos. Las tablas con borde punteado pertenecen a otra figura y aparecen solo como referencia.

### 4.2 Identidad, acceso y notificaciones

USUARIO_NEGOCIOS resuelve la relación muchos a muchos entre usuarios y negocios, con el rol de cada membresía. INVITACIONES guarda el token del enlace de invitación, su vencimiento y quién la envió. ALERTAS mantiene la estructura de la propuesta; el usuario es opcional y, cuando falta, la alerta es para todos los roles que pueden verla según AN-5. INTENTOS_INGRESO es una tabla técnica, sin clase de dominio: cuenta los intentos fallidos de ingreso por correo para cumplir el bloqueo de SG-3.1.

![Figura 6](figuras/07-diseno/figura-06.png)

*Figura 6. Diagrama de datos: identidad, acceso y notificaciones.*

### 4.3 Compras, proveedores y lectura de comprobantes

La tabla FACTURAS pasa a llamarse COMPROBANTES porque también guarda remitos (ID-1), y suma el tipo, el estado del ciclo de revisión, el archivo original y la tarea de lectura que lo produjo. COMPROBANTE_ITEMS guarda cada renglón leído hasta que se vincula a un ingrediente. TAREAS_OCR, que en la propuesta no tenía columnas, queda definida como la cola de la sección 2.3.

![Figura 7](figuras/07-diseno/figura-07.png)

*Figura 7. Diagrama de datos: compras, proveedores y lectura de comprobantes.*

### 4.4 Costeo, inventario y pedidos

INGREDIENTES y PLATOS suman la categoría con la que se filtran en pantalla, con una lista cerrada de valores, igual para todos los negocios. PLATOS guarda además si está activo y la ruta de su foto, que se almacena en un bucket privado como los comprobantes. PEDIDOS_PROVEEDOR incorpora la fecha de entrega, la forma de pago y las observaciones que viajan en el mensaje. También suman PLATOS el precio_carta y PLATO_ITEMS la unidad del renglón, para convertir entre gramos y kilogramos (IN-7). HISTORIAL_COSTOS_PLATO guarda una fila por recálculo y alimenta el reporte de evolución (RD-2). VENTAS registra lo vendido en el día, que genera las salidas de stock.

![Figura 8](figuras/07-diseno/figura-08.png)

*Figura 8. Diagrama de datos: costeo, inventario y pedidos.*

### 4.5 Cambios respecto de la propuesta técnica

La tabla siguiente justifica cada cambio con el requisito que lo pide.

| Cambio | Motivo | Requisito |
|---|---|---|
| FACTURAS pasa a COMPROBANTES | La tabla guarda facturas y remitos; se agregan tipo, estado, origen, archivo, tarea de lectura, pedido y quién lo confirmó. | ID-1 a ID-5, PP-5 |
| COMPROBANTE_ITEMS (nueva) | Los renglones leídos deben revisarse y vincularse uno por uno a un ingrediente antes de confirmar. | ID-3 |
| TAREAS_OCR (columnas) | La propuesta solo nombraba la tabla; se definen archivo, estado, intentos, texto y resultado para que funcione como cola. | ID-2, PC-6, RNF-02 |
| INVITACIONES (nueva) | Las invitaciones vencen a los 7 días y no siempre corresponden a un usuario ya registrado. | SG-6 |
| INTENTOS_INGRESO (nueva) | El bloqueo por intentos fallidos no puede hacerse con Supabase Auth en el plan Pro; el ingreso con correo pasa por el backend, que cuenta los intentos (ver Arquitectura). | SG-3.1 |
| VENTAS (nueva) | Las salidas de stock por venta necesitan un registro de qué se vendió y cuándo. | IN-5, RNF-12 |
| HISTORIAL_COSTOS_PLATO (nueva) | Sin una foto de cada recálculo no puede mostrarse la evolución del costo y del margen de los platos. | RD-2 |
| INGREDIENTES.categoria, PLATOS.categoria | Las pantallas de Insumos y Menú filtran por categoría, y Facturas resume el gasto del mes por categoría. | IN-1, PC-1 |
| PLATOS.activo, ruta_foto | Un plato puede salir de la carta sin perder su receta ni su historial, y se reconoce por su foto. | PC-1 |
| PLATOS.precio_carta | Margen real y alerta de margen en riesgo se calculan contra el precio de carta. | PC-1, PC-3, PC-5, AN-1 |
| NEGOCIOS.plan, umbral_aumento_pct, resumen_diario | Habilitar funciones por plan y configurar las alertas del negocio. | SG-8, AN-4 |
| NEGOCIOS.alerta_precio, alerta_margen, alerta_stock | El Dueño activa o desactiva cada tipo de aviso. | AN-4 |
| USUARIOS.foto_url, consentimiento_at, recibe_resumen | Datos de Google, prueba del consentimiento y baja individual del resumen por correo. | SG-1, RNF-06, AN-3 |
| PROVEEDORES.cuit, activo | El proveedor se identifica por CUIT y se desactiva en lugar de borrarse. | PP-1 |
| PROVEEDORES.rubro, observaciones | Qué vende cada proveedor y datos útiles para comprarle, como los días de reparto. | PP-1 |
| HISTORIAL_PRECIOS.origen, usuario_id, anulado | Distinguir ajustes manuales y poder volver al costo anterior al anular. | IN-2, ID-5 |
| PLATO_ITEMS.unidad | La receta puede expresarse en otra unidad que el ingrediente (g y kg, ml y L). | IN-7 |
| MOVIMIENTOS_STOCK.venta_id, motivo, usuario_id y dos tipos nuevos | Rastrear cada movimiento hasta su origen; recuentos físicos y reversión por anulación. | IN-6, ID-5, RNF-12 |
| PEDIDOS_PROVEEDOR.fecha_envio, fecha_recepcion, creado_por | Registrar cuándo y cómo avanzó el pedido. | PP-4, PP-5 |
| PEDIDOS_PROVEEDOR.fecha_entrega, forma_pago, observaciones | Son datos del pedido que viajan en el mensaje al proveedor. | PP-3, PP-4 |
| Nombres corregidos | PLATO_ITEMS.receta_id pasa a plato_id, provedor_id a proveedor_id y active a activo; entidad_tipo usa INGREDIENTE, PLATO y COMPROBANTE. | Coherencia con Dominio |

### 4.6 Diccionario de datos

El diccionario resume el contenido de cada tabla y sus restricciones principales, ordenadas por área: identidad y acceso, notificaciones, procesamiento OCR, compras y proveedores, costeo e inventario y reabastecimiento. Las columnas y sus tipos están en las figuras 6 a 8.

| Tabla | Contenido | Claves y restricciones |
|---|---|---|
| NEGOCIOS | Cada local gastronómico (inquilino). Guarda el plan contratado, el umbral de aumento de precio, qué avisos están activos y si envía el resumen diario. | plan: BASICO, AVANZADO; umbral entre 0 y 100 (5 por defecto); alerta_precio, alerta_margen y alerta_stock verdaderas por defecto. SG-2, SG-8, AN-4. |
| USUARIOS | Personas que usan Scandalo. El id es el mismo que asigna Supabase Auth; la contraseña nunca se guarda aquí. | email único. consentimiento_at: aceptación de los Términos y la Política de Privacidad. SG-1, SG-7, AN-3. |
| USUARIO_NEGOCIOS | Membresía de un usuario en un negocio, con su rol. | Único (usuario_id, negocio_id); rol: DUENO, ENCARGADO, COCINERO; al menos un Dueño por negocio. SG-5, SG-6. |
| INVITACIONES | Invitaciones del Dueño a nuevos usuarios por correo (plan avanzado). | estado: PENDIENTE, ACEPTADA, VENCIDA, CANCELADA; vence a los 7 días; hasta 5 usuarios por local. SG-6. |
| INTENTOS_INGRESO | Intentos fallidos de ingreso con correo y contraseña, por correo (tabla técnica, sin clase de dominio). | email único; al quinto intento fallido seguido, bloqueado_hasta = ahora + 15 minutos; un ingreso correcto reinicia el contador. SG-3.1. |
| ALERTAS | Avisos generados por el sistema, con enlace a la entidad que los originó. | tipo: AUMENTO_PRECIO, MARGEN_EN_RIESGO, STOCK_BAJO, OCR_PENDIENTE; severidad: INFO, WARNING, CRITICAL; entidad_tipo: INGREDIENTE, PLATO, COMPROBANTE; usuario_id nulo = para todos los roles habilitados. AN-1 a AN-5. |
| TAREAS_OCR | Cola de lectura: una fila por archivo subido, que consume el servicio OCR. | tipo: COMPROBANTE, MENU; estado: PENDIENTE, EN_PROCESO, TERMINADA, ERROR; hasta 3 intentos; índice por (estado, created_at). ID-2, PC-6. |
| PROVEEDORES | Proveedores de cada negocio. | Un proveedor con comprobantes no se borra: se desactiva; rubro (texto libre) y observaciones opcionales. PP-1, PP-4. |
| PROVEEDORES_INGREDIENTES | Qué ingredientes vende cada proveedor (relación muchos a muchos). | Único (proveedor_id, ingrediente_id); se completa sola al confirmar comprobantes. PP-2. |
| COMPROBANTES | Facturas y remitos (antes FACTURAS), cargados con foto o a mano. | tipo: FACTURA, REMITO; estado: EN_PROCESO, POR_REVISAR, CONFIRMADO, CON_ERROR, ANULADO; origen: OCR, MANUAL; único (negocio, proveedor, tipo, número) entre los confirmados. ID-1 a ID-5, PP-5. |
| COMPROBANTE_ITEMS | Renglones leídos de cada comprobante, vinculados a un ingrediente al revisarlo. | ingrediente_id nulo hasta la revisión; dudoso marca los campos a controlar. Se borran con su comprobante. ID-3. |
| HISTORIAL_PRECIOS | Cada precio que tuvo un ingrediente, con su origen. | origen: FACTURA, AJUSTE_MANUAL; anulado = true cuando se anula el comprobante (el costo vuelve al anterior). IN-2, IN-3, ID-5, RNF-12. |
| INGREDIENTES | Insumos del negocio con su costo vigente y su stock. | Único (negocio_id, nombre); unidad: KG, G, L, ML, UNIDAD; categoria: CARNES, PESCADOS, LACTEOS, VERDURAS, HUEVOS, ACEITES, DESPENSA, BEBIDAS, OTROS (por defecto); no se borra si está en una receta. IN-1, IN-4. |
| PLATOS | Platos de la carta con el resultado del escandallo. | Único (negocio_id, nombre); rendimiento > 0; margen entre 0 y 95; precio_carta y ruta_foto opcionales; activo verdadero por defecto; categoria: ENTRADAS, PRINCIPALES, GUARNICIONES, POSTRES, BEBIDAS, OTROS (por defecto). PC-1, PC-3, PC-5. |
| PLATO_ITEMS | Renglones de la receta (escandallo) de cada plato. | cantidad_bruta > 0; merma entre 0 y 99; unidad convertible a la del ingrediente. Se borran con su plato. PC-2, IN-7. |
| HISTORIAL_COSTOS_PLATO | Foto del costo y del margen de un plato cada vez que se recalcula. | Solo se agregan filas. Alimenta la evolución de costos y márgenes. RD-2. |
| VENTAS | Unidades vendidas de cada plato en el día (plan avanzado). | cantidad > 0; cada venta genera las salidas de stock de su receta. IN-5. |
| MOVIMIENTOS_STOCK | Entradas, salidas y ajustes de stock, con el stock que dejó cada uno. | tipo: ENTRADA_COMPRA, SALIDA_VENTA, AJUSTE_MERMA, AJUSTE_RECUENTO, REVERSION_COMPRA; un origen (comprobante, venta o motivo). IN-4, IN-6, RNF-12. |
| PEDIDOS_PROVEEDOR | Pedidos de reposición a proveedores (plan avanzado). | estado: BORRADOR, ENVIADO, COMPLETADO; canal: WHATSAPP, EMAIL, nulo mientras es borrador; forma_pago: EFECTIVO, TRANSFERENCIA, CUENTA_CORRIENTE, OTRA; fecha_entrega, forma_pago y observaciones opcionales. PP-3 a PP-5. |
| PEDIDO_ITEMS | Renglones de cada pedido, con lo pedido y lo recibido. | cantidad_solicitada > 0; cantidad_recibida nula hasta la recepción. Se borran con su pedido. PP-3, PP-5. |

### 4.7 Integridad y rendimiento

- **Claves foráneas:** Las claves foráneas impiden borrar lo que está en uso: no se elimina un ingrediente que está en una receta ni un proveedor con comprobantes (IN-1, PP-1). Solo los renglones se borran en cascada con su cabecera.
- **Comprobantes repetidos:** Un índice único parcial sobre (negocio_id, proveedor_id, tipo, numero_comprobante), limitado a los comprobantes confirmados, rechaza la confirmación de un comprobante repetido (ID-3.1), aunque se haya subido dos veces.
- **Restricciones CHECK:** Los rangos de los requisitos se controlan también en la base: margen objetivo entre 0 y 95, merma entre 0 y 99, cantidad bruta y rendimiento mayores que cero, intentos de lectura hasta 3.
- **Índices:** Cada tabla principal tiene un índice que empieza por negocio_id, porque todas las consultas filtran por negocio; TAREAS_OCR tiene uno por (estado, created_at) para tomar la tarea pendiente más antigua. Con eso se apunta a los tiempos de RNF-01 y RNF-02.
- **Trazabilidad:** Los costos y el stock vigentes se guardan en INGREDIENTES y PLATOS para leerlos rápido, pero siempre pueden reconstruirse desde HISTORIAL_PRECIOS y MOVIMIENTOS_STOCK, que solo agregan filas (RNF-12).
- **Row Level Security:** Supabase permite leer y escribir por su API pública cualquier tabla que no tenga Row Level Security (RLS) (Supabase, s.f.). Por eso las 20 tablas tienen RLS activado y ninguna política: desde el navegador no se accede a ninguna. El Backend Core se conecta con un rol propio de PostgreSQL que saltea RLS, y el aislamiento por negocio sigue a su cargo (sección 2.4).

## 5. Conclusión

El diseño deja definido cómo se construye Scandalo. La arquitectura en capas, con una capa de servicio, repositorios y DTO, ordena el Backend Core; los patrones Estrategia y Adaptador dejan reemplazables el motor de lectura y el proveedor de IA, que son los riesgos R1 y R4; la cola en tabla procesa los comprobantes sin sumar servicios al presupuesto de Costos, y el modelo multicliente por columna aísla los datos de cada negocio en una sola base, como pide la seguridad acordada en Responsabilidad legal.

El diagrama de clases y el diagrama de datos son coherentes entre sí y con Dominio y requerimientos: cada requisito funcional tiene dónde guardarse. Para eso se completó el diagrama de entidad-relación de la propuesta técnica con 5 tablas nuevas, las columnas de la cola de lectura y el precio de carta, entre otros cambios justificados uno por uno. La etapa siguiente, Arquitectura, toma estas clases y tablas para armar los diagramas de componentes y de despliegue y el plan de pruebas, que incluye las pruebas automatizadas del cálculo de costos.

## Referencias

Chen, P. P. (1976). The entity-relationship model: Toward a unified view of data. ACM Transactions on Database Systems, 1(1), 9-36.

Fowler, M. (2002). Patterns of enterprise application architecture Addison-Wesley.

Gamma, E., Helm, R., Johnson, R. y Vlissides, J. (1994). Design patterns: Elements of reusable object-oriented software Addison-Wesley.

Google. (s.f.). Dependency injection in Angular. Angular. Recuperado el 14 de diciembre de 2026 de https://angular.dev/guide/di

Microsoft. (2026, 27 de agosto). Multitenant SaaS patterns: Azure SQL Database. Microsoft Learn. Recuperado el 14 de diciembre de 2026 de https://learn.microsoft.com/en-us/azure/azure-sql/database/saas-tenancy-app-design-patterns

Object Management Group. (2017). OMG Unified Modeling Language (OMG UML), versión 2.5.1. Recuperado el 9 de diciembre de 2026 de https://www.omg.org/spec/UML/2.5.1

Spring Projects. (s.f.). Additional capabilities of the ApplicationContext. Spring Framework Reference Documentation. Recuperado el 14 de diciembre de 2026 de https://docs.spring.io/spring-framework/reference/core/beans/context-introduction.html

Supabase. (s.f.). Row Level Security. Supabase Docs. Recuperado el 14 de diciembre de 2026 de https://supabase.com/docs/guides/database/postgres/row-level-security

The PostgreSQL Global Development Group. (s.f.). SELECT. PostgreSQL 19 Documentation. Recuperado el 14 de diciembre de 2026 de https://www.postgresql.org/docs/current/sql-select.html
