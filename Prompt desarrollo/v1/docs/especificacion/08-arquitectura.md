# Arquitectura

## 1. Introducción

La arquitectura de un sistema es el conjunto de estructuras necesarias para razonar sobre él: sus elementos, las relaciones entre ellos y las propiedades de ambos (Bass et al., 2012). Si Diseño definió las clases y las tablas, esta etapa define en qué piezas ejecutables se agrupan, dónde corre cada una y cómo se comprueba que el conjunto cumple los requisitos.

Se sigue la idea de describir la arquitectura con varias vistas complementarias (Kruchten, 1995). La vista lógica ya está en Diseño (clases y patrones) y los escenarios, en Dominio y requerimientos (casos de uso, secuencia y comunicación). Este documento agrega las que faltan: la vista de desarrollo, con los diagramas de componentes, y la vista física, con el diagrama de despliegue. Cierra con el plan de pruebas, que traduce los requisitos en casos verificables y define qué se automatiza y con qué herramienta.

## 2. Modelo arquitectónico

### 2.1 Modelo elegido

Scandalo usa una **arquitectura cliente-servidor en capas, con un servicio de procesamiento asíncrono y servicios gestionados en la nube**. El cliente es una aplicación web que corre en el navegador; el servidor es el Backend Core, que concentra las reglas de negocio detrás de una API REST; la lectura de comprobantes corre aparte, en un servicio que toma trabajo de una cola; y la base de datos, el almacenamiento de archivos y la autenticación son servicios administrados por Supabase. La tabla siguiente compara este modelo con las alternativas habituales.

| Modelo | Ventajas | Desventajas para Scandalo | Decisión |
|---|---|---|---|
| Sin servidor propio (el cliente habla directo con la base) | Menos código y menos servidores. | Las reglas del escandallo, los permisos por rol y la transacción de confirmar un comprobante quedarían en el navegador o en reglas de la base; es difícil garantizar BigDecimal y aislamiento. | Descartado |
| Microservicios (un servicio por módulo) | Escala y se despliega cada módulo por separado. | Siete servicios, siete despliegues y comunicación entre ellos para un equipo de 6 personas y 200 locales: costo y complejidad que no se justifican (Costos, RNF-10). | Descartado |
| Monolito en capas + servicio OCR separado | Una sola aplicación con módulos claros; el OCR, que consume memoria y tiempo, no afecta al resto. | Hay que respetar la separación de módulos dentro del monolito (RNF-09). | Elegido |

El modelo elegido es el que ya proponía Tecnología, y se apoya en los patrones de Diseño: capas dentro del Backend Core, cola en tabla hacia el servicio OCR, y adaptadores hacia la IA y la mensajería. Los módulos del backend son los mismos siete de Dominio y requerimientos, de modo que si en el futuro uno necesitara escalar por separado, ya tiene sus límites definidos.

### 2.2 Seguridad de la arquitectura

Tres decisiones de esta etapa completan las medidas de seguridad de Dominio (RNF-05) y el control del riesgo R2:

- **Bloqueo por intentos fallidos:** Dominio pide bloquear el ingreso 15 minutos después de 5 intentos fallidos (SG-3.1). Supabase Auth limita los intentos por dirección IP, no por cuenta: por defecto, 150 solicitudes de ingreso cada 5 minutos (Supabase, s.f.-b). El mecanismo para controlar los intentos de cada usuario, el hook de verificación de contraseña, solo está disponible en los planes Teams y Enterprise (Supabase, s.f.-a), y el presupuesto de Costos usa el plan Pro. Por eso **el ingreso con correo y contraseña pasa por el Backend Core**: verifica en la tabla INTENTOS_INGRESO que la cuenta no esté bloqueada, valida las credenciales contra Supabase Auth y actualiza el contador. La contraseña viaja cifrada y el backend nunca la guarda. El ingreso con Google sigue directo entre el navegador y Supabase Auth. Esta decisión cambió el diagrama de secuencia de CU-02 en Dominio y requerimientos y sumó una tabla al modelo de Diseño.
- **Base cerrada a la API pública:** Supabase expone las tablas por una API pública, y una tabla sin Row Level Security (RLS) puede leerse y escribirse con la clave que usa el navegador (Supabase, s.f.-c). Se activa RLS en todas las tablas sin ninguna política, de modo que nadie accede desde afuera; el Backend Core se conecta con un rol propio de PostgreSQL que saltea RLS y sigue siendo el responsable del aislamiento por negocio.
- **Correos de la cuenta:** El servicio de correo incluido en Supabase Auth admite 2 mensajes por hora y no está pensado para producción (Supabase, s.f.-d). Los correos de verificación de cuenta y de recuperación de contraseña salen por Brevo, configurado como servidor SMTP propio; es el mismo servicio gratuito que Tecnología eligió para los pedidos y el resumen diario.

Las claves de Supabase, DeepSeek y Brevo se guardan como variables de entorno de cada servicio y nunca en el código ni en el navegador, que solo recibe la clave pública de Supabase para el ingreso con Google.

## 3. Diagramas de componentes

Un diagrama de componentes muestra las partes reemplazables del sistema y sus dependencias (Object Management Group, 2017). Se presentan en dos niveles: primero el sistema completo y después el interior del Backend Core, de la aplicación web y del servicio OCR. Las flechas punteadas indican que un componente usa a otro.

### 3.1 Vista general

La Figura 1 muestra los componentes del sistema y los servicios externos. La aplicación web solo habla con el Backend Core, salvo para el ingreso con Google, que resuelve Supabase Auth, y para abrir el enlace de WhatsApp. El servicio OCR no recibe llamadas: toma las tareas de la base, lee los archivos del almacenamiento y le envía a DeepSeek solo el texto extraído.

![Figura 1](figuras/08-arquitectura/figura-01.png)

*Figura 1. Diagrama de componentes: vista general.*

### 3.2 Backend Core

Cada módulo del backend tiene su controlador, su servicio y su repositorio (Diseño, sección 2.2). La Figura 2 muestra cómo dependen entre sí. Ingesta de documentos actualiza costos y stock en Ingredientes y registra proveedores y recepciones en Proveedores y pedidos; Platos y costeo y Alertas no se llaman directamente, sino que reaccionan a eventos (patrón Observador); Reportes solo lee. Seguridad y cuentas atraviesa a todos: su filtro valida el token, fija el negocio activo y controla el rol y el plan antes de cada solicitud.

![Figura 2](figuras/08-arquitectura/figura-02.png)

*Figura 2. Diagrama de componentes del Backend Core.*

La API REST se organiza por módulo. La tabla siguiente resume los recursos principales; todas las solicitudes, salvo el ingreso, llevan el token de sesión y el negocio activo, que el backend valida contra la membresía del usuario.

| Módulo | Recurso | Qué hace | Caso de uso |
|---|---|---|---|
| SG | POST /auth/ingresar | Ingreso con correo y contraseña; controla los intentos fallidos. | CU-02 |
| SG | GET /me/negocios | Negocios del usuario y su rol en cada uno. | CU-02 |
| SG | POST /negocios/{id}/invitaciones | Invita a un usuario con un rol (plan avanzado). | CU-05 |
| ID | POST /comprobantes | Sube uno o más archivos y crea las tareas de lectura (202 Aceptado). | CU-08 |
| ID | GET /comprobantes/{id} | Datos extraídos, archivo original y sugerencias de vinculación. | CU-10 |
| ID | POST /comprobantes/{id}/confirmar | Confirma en una transacción (409 si está repetido). | CU-10 |
| ID | POST /comprobantes/{id}/anular | Revierte stock y costo. | CU-12 |
| PP | POST /pedidos/sugerido | Arma el borrador con los ingredientes bajo el mínimo. | CU-14 |
| PP | POST /pedidos/{id}/enviar | Envía por correo o devuelve el enlace wa.me. | CU-15 |
| IN | GET /ingredientes?buscar= | Ingredientes con su costo vigente. | CU-17, CU-21 |
| IN | POST /ventas, POST /ajustes | Ventas del día y ajustes o mermas (plan avanzado). | CU-19, CU-20 |
| PC | POST /platos, PUT /platos/{id} | Alta y edición del escandallo; devuelve costo y precio sugerido. | CU-21 |
| PC | POST /cartas/importar | Crea la tarea de lectura de un menú. | CU-24 |
| AN | GET /alertas, PATCH /alertas/{id} | Bandeja de alertas; marcar como leída o resuelta. | CU-27 |
| RD | GET /dashboard, GET /reportes/{tipo} | Indicadores y reportes; ?formato=xlsx para Excel. | CU-29 a CU-31 |

### 3.3 Aplicación web y servicio OCR

En la aplicación web, cada pantalla del menú lateral diseñado en Figma es un componente de Angular que usa un servicio de API por módulo; el interceptor adjunta el token a cada solicitud y las guardas ocultan lo que el rol o el plan no habilitan. En el servicio OCR, el consumidor toma una tarea, el procesador elige el extractor y llama a los agentes de IA, y el escritor guarda el resultado y genera el aviso de comprobante por revisar.

![Figura 3](figuras/08-arquitectura/figura-03.png)

*Figura 3. Componentes de la aplicación web y del servicio OCR.*

## 4. Diagrama de despliegue

El diagrama de despliegue muestra los nodos físicos o virtuales y qué se ejecuta en cada uno (Object Management Group, 2017). En Scandalo todos los nodos son servicios en la nube, como se decidió en Localización y Tecnología, salvo el dispositivo del usuario.

![Figura 4](figuras/08-arquitectura/figura-04.png)

*Figura 4. Diagrama de despliegue en producción.*

La aplicación Angular se compila a archivos estáticos que Vercel sirve desde su red de distribución; una vez descargada, corre en el navegador del celular o la computadora. El Backend Core se publica en Render como imagen Docker, porque Render ejecuta Java solo a través de Docker (Render, s.f.-c). El servicio OCR corre en Render como servicio en segundo plano, que no recibe tráfico de Internet y solo consume la cola. La base, el almacenamiento y la autenticación están en Supabase, en la región de São Paulo, como se definió en Responsabilidad legal.

### 4.1 Entornos

Costos estableció planes gratuitos durante el desarrollo y planes pagos en producción. Eso define tres entornos:

| Entorno | Plataforma | Características | Uso |
|---|---|---|---|
| Local | Computadora de cada integrante | Angular, Spring Boot y el servicio OCR en la misma máquina, contra un proyecto de Supabase de desarrollo. | Programar y correr las pruebas unitarias. |
| Desarrollo y pruebas | Planes gratuitos de Vercel, Render y Supabase | Los servicios gratuitos de Render se suspenden tras 15 minutos sin tráfico; el backend despierta al servicio OCR con una solicitud al crear una tarea. | Pruebas de integración, de API y de punta a punta; demostraciones a la cátedra. |
| Producción | Vercel Pro, Render Pro y Supabase Pro (São Paulo) | Aplicación web en el dominio scandalo.com.ar (NIC Argentina, apuntado a Vercel). Backend Core 0,5 CPU / 512 MB; servicio OCR 1 CPU / 2 GB como servicio en segundo plano; backups diarios con 7 días de retención. | Atender a los locales desde el lanzamiento (Costos y Rentabilidad). |

Los servicios gratuitos de Render se suspenden después de 15 minutos sin tráfico y tardan cerca de un minuto en volver (Render, s.f.-a); por eso los tiempos de RNF-01 y RNF-02 se miden solo en producción o en un entorno con planes pagos.

### 4.2 Publicación de versiones

Cada servicio se publica desde su repositorio en la organización del equipo en GitHub (scandalo-ecosystem). Render reemplaza la versión en ejecución sin cortar el servicio y permite configurar chequeos de salud (Render, s.f.-b): el Backend Core expone un recurso de estado que Render consulta antes de dirigirle tráfico a la versión nueva. Los cambios de la base se aplican con scripts de migración versionados junto al código, antes de publicar el backend que los usa. Una versión solo se publica si pasaron las pruebas de la sección 5, que GitHub Actions corre en cada cambio (sección 5.3).

## 5. Plan de pruebas

### 5.1 Estrategia

El plan de pruebas busca dar evidencia de que Scandalo cumple los requisitos de Dominio antes de llegar a los locales. Combina pruebas por nivel, de la más chica a la más completa, y prioriza lo que más daño haría si fallara: el cálculo de costos y márgenes, que es la promesa del producto; la lectura de comprobantes, que es el riesgo R1; y el aislamiento entre negocios, que es el riesgo R2.

| Nivel | Qué se prueba | Herramienta | Cuándo |
|---|---|---|---|
| Unitarias | Clases y funciones aisladas: cálculo del escandallo, conversión de unidades, umbrales de alerta, bloqueo por intentos. | JUnit y Mockito (backend); pytest (OCR); Vitest (web) | En cada cambio |
| Integración | Repositorios contra una base PostgreSQL de prueba, restricciones, transacciones y la cola. | JUnit (backend); pytest (OCR) | En cada cambio del acceso a datos |
| API | Respuestas, códigos de estado, permisos por rol y aislamiento por negocio. | Postman | Antes de cada versión |
| Interfaz (punta a punta) | Flujos completos en el navegador, en computadora y celular. | Playwright | Antes de cada versión |
| Precisión y tiempos | Lectura de comprobantes reales y tiempos de respuesta. | pytest y JUnit | Al cambiar el OCR o la IA, y antes del lanzamiento |
| Aceptación | Casos funcionales de la sección 5.2 con usuarios de locales. | Manual, con planilla de resultados | Antes del lanzamiento |

Los datos de prueba son los mismos de las pantallas de Figma y del diagrama de objetos: la milanesa napolitana, la factura MM-002154 de Mayorista Central y el pedido a Lácteos del Sur. Para medir la precisión y los tiempos de la lectura (RNF-02 y RNF-03) se arma además, durante la construcción, un lote de al menos 50 comprobantes reales de al menos 5 proveedores distintos, pedidos a locales que respondieron la encuesta del Estudio de mercado. El lote mezcla facturas A y B y remitos, en foto de celular y en PDF, y los datos personales van tachados.

### 5.2 Casos de prueba funcionales

Cada prueba indica el requisito que verifica, sus dependencias, el tipo y la técnica. Las pruebas de caja negra comprueban el comportamiento sin mirar el código; la partición de equivalencia agrupa entradas que deberían comportarse igual, y el análisis de valores límite prueba justo en los bordes de cada rango, donde aparecen la mayoría de los errores.

**Prueba CP-01. Ingreso con correo y contraseña**

| Requisito | Dependencias | Tipo | Técnica |
|---|---|---|---|
| SG-3, SG-5 | CU-01 (cuenta creada) | Caja negra | Partición de equivalencia y valor límite (cantidad de intentos) |

**Objetivo:** Ingresar con correo y contraseña y bloquear la cuenta tras 5 intentos fallidos seguidos.

| Identificador | Entradas al sistema | Salida esperada |
|---|---|---|
| CP-01.1 | Correo y clave correctos; cuenta verificada con un negocio. | Se abre el dashboard del negocio. |
| CP-01.2 | Clave incorrecta (primer intento). | Mensaje “Correo o contraseña incorrectos.”; el contador queda en 1. |
| CP-01.3 | Cuatro intentos fallidos y después la clave correcta. | Ingresa; el contador vuelve a 0. |
| CP-01.4 | Quinto intento fallido seguido. | La cuenta queda bloqueada 15 minutos; aun con la clave correcta se rechaza el ingreso y se informa cuándo reintentar. |
| CP-01.5 | Clave correcta 15 minutos después del bloqueo. | Ingresa. |
| CP-01.6 | Cuenta sin verificar. | Mensaje con la opción de reenviar el correo de verificación. |
| CP-01.7 | Usuario con dos negocios. | Se muestra la lista para elegir el negocio. |

**Prueba CP-02. Ingreso con Google**

| Requisito | Dependencias | Tipo | Técnica |
|---|---|---|---|
| SG-1.2, SG-1.4 | — | Caja negra | Partición de equivalencia |

**Objetivo:** Registrarse e ingresar con una cuenta de Google.

| Identificador | Entradas al sistema | Salida esperada |
|---|---|---|
| CP-02.1 | Cuenta de Google nueva; acepta los permisos. | Se crea la cuenta con nombre, correo y foto; se piden la aceptación de los Términos y el alta del negocio. |
| CP-02.2 | El usuario no concede los permisos. | Mensaje “No pudimos ingresar con Google. Intentá nuevamente.” |
| CP-02.3 | Falla la conexión durante el ingreso. | El mismo mensaje; no se crea ninguna cuenta. |

**Prueba CP-03. Carga de comprobantes**

| Requisito | Dependencias | Tipo | Técnica |
|---|---|---|---|
| ID-1 | CP-01 | Caja negra | Valor límite |

**Objetivo:** Aceptar solo archivos JPG, PNG o PDF de hasta 10 MB y hasta 10 por carga.

| Identificador | Entradas al sistema | Salida esperada |
|---|---|---|
| CP-03.1 | Una foto JPG de 10 MB. | El comprobante queda “En proceso”. |
| CP-03.2 | Un PDF de 10,1 MB. | Mensaje “El archivo debe ser JPG, PNG o PDF de hasta 10 MB.” |
| CP-03.3 | Un archivo .docx. | El mismo mensaje; no se crea ninguna tarea. |
| CP-03.4 | Diez archivos válidos. | Se crean diez tareas de lectura. |
| CP-03.5 | Once archivos válidos. | Se rechaza la carga y se indica el máximo de 10 archivos. |

**Prueba CP-04. Procesamiento automático**

| Requisito | Dependencias | Tipo | Técnica |
|---|---|---|---|
| ID-2, RNF-02 | CP-03 | Caja negra | Ruta básica y prueba de condición |

**Objetivo:** Leer el comprobante con el motor que corresponde y dejarlo listo para revisar.

| Identificador | Entradas al sistema | Salida esperada |
|---|---|---|
| CP-04.1 | Factura en PDF con texto. | Se extrae con pdfminer.six; queda “Por revisar” en menos de 60 segundos. |
| CP-04.2 | Foto de una factura tomada con el celular. | Se reconoce con docTR; queda “Por revisar”. |
| CP-04.3 | Foto de una carta de restaurante subida como comprobante. | Queda marcada “No parece una factura ni un remito”. |
| CP-04.4 | Servicio de IA no disponible. | Tres intentos; después, aviso de error y opción de carga manual. |

**Prueba CP-05. Revisión y confirmación**

| Requisito | Dependencias | Tipo | Técnica |
|---|---|---|---|
| ID-3, IN-2, PP-2 | CP-04 | Caja negra | Partición de equivalencia |

**Objetivo:** Confirmar un comprobante y actualizar costos, historial y stock en una sola operación.

| Identificador | Entradas al sistema | Salida esperada |
|---|---|---|
| CP-05.1 | Factura MM-002154 de Mayorista Central ($32.150): harina, aceite, arroz y sal, cada ítem vinculado. | Comprobante confirmado; costo de los cuatro ingredientes actualizado, historial de precios y entrada de stock registrados; platos recalculados. |
| CP-05.2 | Otra factura MM-002154 del mismo proveedor. | Mensaje “Este comprobante ya fue cargado el dd/mm/aaaa”; no se permite confirmar. |
| CP-05.3 | Total del comprobante distinto de la suma de los ítems. | Aviso de diferencia; se permite confirmar. |
| CP-05.4 | Un ítem sin vincular a ningún ingrediente. | Queda marcado “Sin vincular: revisar”; no se permite confirmar hasta vincularlo, crear el ingrediente o dejarlo afuera. |

**Prueba CP-06. Anulación de un comprobante**

| Requisito | Dependencias | Tipo | Técnica |
|---|---|---|---|
| ID-5, RNF-12 | CP-05 | Caja negra | Ruta básica |

**Objetivo:** Anular un comprobante confirmado sin perder la trazabilidad.

| Identificador | Entradas al sistema | Salida esperada |
|---|---|---|
| CP-06.1 | Anular la factura confirmada en CP-05.1. | Estado “Anulado”; el stock se revierte con un movimiento de reversión y cada ingrediente vuelve a su costo anterior. |

**Prueba CP-07. Validación del escandallo**

| Requisito | Dependencias | Tipo | Técnica |
|---|---|---|---|
| PC-1, PC-2 | CP-01 | Caja negra | Valor límite |

**Objetivo:** Rechazar valores fuera de rango al crear un plato.

| Identificador | Entradas al sistema | Salida esperada |
|---|---|---|
| CP-07.1 | Margen objetivo 0% y 95%. | Se aceptan. |
| CP-07.2 | Margen objetivo −1% y 95,01%. | El campo se marca como inválido y no se guarda. |
| CP-07.3 | Merma 0% y 99%. | Se aceptan. |
| CP-07.4 | Merma 100%. | El campo se marca como inválido. |
| CP-07.5 | Cantidad bruta 0 y 0,001. | Se rechaza 0; se acepta 0,001. |
| CP-07.6 | Rendimiento 0 porciones. | El campo se marca como inválido. |

**Prueba CP-08. Cálculo del costo y del precio**

| Requisito | Dependencias | Tipo | Técnica |
|---|---|---|---|
| PC-3, IN-7, RNF-11 | CP-07 | Caja negra (automatizada en JUnit) | Casos con resultado conocido |

**Objetivo:** Calcular el escandallo con decimales exactos.

| Identificador | Entradas al sistema | Salida esperada |
|---|---|---|
| CP-08.1 | Milanesa napolitana: nueve ingredientes, rendimiento 1. | Costo del plato $3.820,00. |
| CP-08.2 | Margen objetivo 65%. | Precio sugerido $3.820 ÷ 0,35 = $10.914,29. |
| CP-08.3 | Precio de carta $12.500. | Margen real 69,44%. |
| CP-08.4 | Precio de carta $13.500. | Margen real 71,70%. |
| CP-08.5 | 200 g de carne en la receta; el ingrediente está en kg a $8.400. | Costo del ítem $1.680,00 (conversión de g a kg). |
| CP-08.6 | 0,250 kg de papas con 20% de merma. | Cantidad neta 0,200 kg (informativa); el costo se calcula sobre la cantidad bruta. |

**Prueba CP-09. Recálculo y alertas**

| Requisito | Dependencias | Tipo | Técnica |
|---|---|---|---|
| PC-4, AN-1 | CP-05, CP-08 | Caja negra | Valor límite |

**Objetivo:** Generar la alerta correcta cuando cambia un costo o un margen.

| Identificador | Entradas al sistema | Salida esperada |
|---|---|---|
| CP-09.1 | El costo de un ingrediente sube 4,99% (umbral 5%). | No se genera alerta. |
| CP-09.2 | Sube 5,00%. | Alerta de aumento de precio, advertencia. |
| CP-09.3 | Sube 15,00%. | Alerta de aumento de precio, crítica. |
| CP-09.4 | Margen real 64,9% con objetivo 65%. | Alerta de margen en riesgo, advertencia. |
| CP-09.5 | Margen real 55,0% (10 puntos por debajo). | Advertencia. |
| CP-09.6 | Margen real 54,9%. | Alerta crítica. |

**Prueba CP-10. Armado y envío de un pedido**

| Requisito | Dependencias | Tipo | Técnica |
|---|---|---|---|
| PP-3, PP-4 | CP-05 (plan avanzado) | Caja negra | Ruta básica y partición de equivalencia |

**Objetivo:** Sugerir la cantidad a pedir y enviar el pedido.

| Identificador | Entradas al sistema | Salida esperada |
|---|---|---|
| CP-10.1 | Mozzarella con stock actual 4 kg, mínimo 10 kg y deseado 16 kg; último precio $6.330. | Se sugieren 12 kg a $6.330, subtotal $75.960; el pedido queda en Borrador. |
| CP-10.2 | Enviar por WhatsApp. | Se abre el enlace wa.me con el mensaje armado; el pedido pasa a Enviado con la fecha y el canal. |
| CP-10.3 | Proveedor sin teléfono. | Se pide completar el teléfono antes de enviar. |
| CP-10.4 | Falla el envío por correo. | Mensaje “No pudimos enviar el correo. Probá de nuevo o usá WhatsApp.”; el pedido sigue en Borrador. |

**Prueba CP-11. Permisos por rol y por plan**

| Requisito | Dependencias | Tipo | Técnica |
|---|---|---|---|
| PC-7, AN-5, SG-8 | CP-01 | Caja negra | Partición de equivalencia |

**Objetivo:** Mostrar a cada rol y a cada plan solo lo que le corresponde.

| Identificador | Entradas al sistema | Salida esperada |
|---|---|---|
| CP-11.1 | El Cocinero abre la receta de un plato. | Ve ingredientes y cantidades, sin costos ni precios. |
| CP-11.2 | El Cocinero pide el plato directamente a la API. | La respuesta no incluye costos ni precios. |
| CP-11.3 | Un negocio en plan básico entra a Proveedores para armar un pedido. | La función aparece bloqueada con la indicación del plan avanzado; la API responde 403. |
| CP-11.4 | Se genera una alerta de margen. | La ven el Dueño; no la ven el Encargado ni el Cocinero. |

**Prueba CP-12. Aislamiento entre negocios**

| Requisito | Dependencias | Tipo | Técnica |
|---|---|---|---|
| RNF-05 | CP-01 | Caja negra (seguridad) | Prueba de condición |

**Objetivo:** Impedir que un negocio vea datos de otro.

| Identificador | Entradas al sistema | Salida esperada |
|---|---|---|
| CP-12.1 | Un usuario del negocio A pide un comprobante del negocio B por su identificador. | Respuesta 404, sin revelar que existe. |
| CP-12.2 | Un usuario indica como negocio activo uno al que no pertenece. | Respuesta 403. |
| CP-12.3 | Consulta directa a una tabla con la clave pública de Supabase. | Sin acceso (RLS sin políticas). |

### 5.3 Automatización de pruebas

Las pruebas que se repiten en cada cambio se automatizan, una herramienta por capa, para que correrlas no dependa de la memoria de nadie:

- **Backend:** JUnit (The JUnit Team, s.f.) y Mockito (Mockito, s.f.) para el Backend Core. Las pruebas unitarias del cálculo del escandallo son las primeras que se escriben, porque cualquier error en ellas llega directo al precio de la carta.
- **Servicio OCR:** pytest (pytest-dev, s.f.) para el servicio OCR, con la IA simulada en las pruebas de cada cambio y real solo en las corridas de precisión, para no gastar tokens de más.
- **Aplicación web:** Vitest, el entorno de pruebas que Angular instala por defecto en los proyectos nuevos (Google, s.f.).
- **API:** Colecciones de Postman con pruebas escritas sobre cada respuesta (Postman, s.f.), con un token por rol.
- **Punta a punta:** Playwright (Microsoft, s.f.), que controla Chromium, Firefox y WebKit (el motor de Safari) con una misma prueba; cubre así los navegadores de RNF-08.
| Capa | Herramienta | Qué se automatiza | Requisitos |
|---|---|---|---|
| Backend: unitarias | JUnit y Mockito | Plato e ItemReceta (CP-08), umbrales de alerta (CP-09), conversión de unidades, bloqueo por intentos (CP-01) y servicios con repositorios simulados. | PC-3, AN-1, SG-3.1 |
| Backend: integración | JUnit con PostgreSQL de prueba | Restricciones CHECK y únicas (CP-05.2), transacciones de confirmar y anular (CP-06), dos consumidores de la cola sin tomar la misma tarea, y el recálculo de 200 platos en menos de 5 segundos. | ID-3, ID-5, RNF-01 |
| API | Postman | Colección con un token por rol: códigos 202, 200, 403, 404 y 409; permisos (CP-11) y aislamiento (CP-12). | RNF-05, PC-7 |
| Servicio OCR | pytest | Elección del extractor, reintentos, y un lote de comprobantes reales anonimizados para medir la precisión (90% de los campos) y el tiempo (90% en menos de 60 s). | ID-2, RNF-02, RNF-03 |
| Aplicación web | Vitest | Componentes, guardas de ruta e interceptor JWT. | SG-8, RNF-07 |
| Punta a punta | Playwright | CP-01, CP-03, CP-05, CP-07 y CP-10 en Chromium, Firefox y WebKit, con pantalla de computadora y de 360 píxeles. | RNF-07, RNF-08 |

Además, cada lenguaje se revisa con su analizador estático de código y cada cambio pasa por la revisión de otro integrante antes de integrarse.

Las pruebas unitarias, de integración y de API se ejecutan solas en cada cambio con GitHub Actions (integración continua), en los repositorios privados de la organización scandalo-ecosystem: si alguna falla, el cambio no se integra ni se publica. El plan gratuito de GitHub para organizaciones incluye USD 12 por mes de cómputo para repositorios privados, unos 2.000 minutos en un ejecutor Linux estándar a USD 0,006 el minuto (GitHub, s.f.). Alcanza para el equipo, así que Costos no cambia. Las pruebas de punta a punta y las de precisión, más lentas, se corren antes de cada versión.

### 5.4 Criterios de aceptación

- **Casos funcionales:** Todos los casos de la sección 5.2 dan la salida esperada.
- **Automatización:** Todas las pruebas automatizadas pasan y el código del modelo de dominio y de los servicios tiene al menos un 80% de líneas cubiertas por pruebas.
- **Lectura:** Precisión de lectura de al menos 90% de los campos (RNF-03) y 90% de los comprobantes listos en menos de 60 segundos (RNF-02), medidos con el lote de comprobantes reales.
- **Defectos:** Ningún defecto abierto que impida usar una función o que muestre datos de otro negocio.

## 6. Conclusión

La arquitectura de Scandalo es un monolito en capas con un servicio de lectura separado y servicios gestionados en la nube: el modelo más simple que cumple los requisitos con el presupuesto de Costos y un equipo de seis personas. Los diagramas de componentes muestran que los siete módulos de Dominio se mantienen separados dentro del backend, comunicados por eventos donde conviene desacoplarlos, y el diagrama de despliegue ubica cada pieza en Vercel, Render y Supabase, con los mismos planes e instancias que se presupuestaron.

Esta etapa también resolvió dos pendientes de Diseño. El bloqueo por intentos fallidos pasa por el Backend Core, porque Supabase no lo ofrece en el plan Pro. Además, la base queda cerrada a la API pública con Row Level Security. El plan de pruebas cubre con 12 pruebas funcionales los flujos y los cálculos principales, y automatiza en cada capa las que se repiten. Con esto queda definida la construcción del sistema; la última etapa, Manual de usuario, explica cómo usarlo, pantalla por pantalla.

## Referencias

Bass, L., Clements, P. y Kazman, R. (2012). Software architecture in practice (3.ª ed.). Addison-Wesley.

GitHub. (s.f.). GitHub Actions billing. GitHub Docs. Recuperado el 14 de diciembre de 2026 de https://docs.github.com/en/billing/concepts/product-billing/github-actions

Google. (s.f.). Unit testing. Angular. Recuperado el 14 de diciembre de 2026 de https://angular.dev/guide/testing

Kruchten, P. B. (1995). The 4+1 view model of architecture. IEEE Software, 12(6), 42-50.

Microsoft. (s.f.). Playwright: Fast and reliable end-to-end testing for modern web apps. Recuperado el 14 de diciembre de 2026 de https://playwright.dev/

Mockito. (s.f.). Mockito framework site. Recuperado el 14 de diciembre de 2026 de https://site.mockito.org/

Object Management Group. (2017). OMG Unified Modeling Language (OMG UML), versión 2.5.1. Recuperado el 9 de diciembre de 2026 de https://www.omg.org/spec/UML/2.5.1

Postman. (s.f.). Write scripts to test API response data in Postman. Postman Docs. Recuperado el 14 de diciembre de 2026 de https://learning.postman.com/docs/tests-and-scripts/write-scripts/test-scripts/

pytest-dev. (s.f.). pytest: helps you write better programs. Recuperado el 14 de diciembre de 2026 de https://docs.pytest.org/en/stable/

Render. (s.f.-a). Deploy for free. Render Docs. Recuperado el 14 de diciembre de 2026 de https://render.com/docs/free

Render. (s.f.-b). Deploying on Render. Render Docs. Recuperado el 14 de diciembre de 2026 de https://render.com/docs/deploys

Render. (s.f.-c). Supported languages. Render Docs. Recuperado el 14 de diciembre de 2026 de https://render.com/docs/language-support

Supabase. (s.f.-a). Auth hooks. Supabase Docs. Recuperado el 14 de diciembre de 2026 de https://supabase.com/docs/guides/auth/auth-hooks

Supabase. (s.f.-b). Auth rate limits. Supabase Docs. Recuperado el 14 de diciembre de 2026 de https://supabase.com/docs/guides/auth/rate-limits

Supabase. (s.f.-c). Row Level Security. Supabase Docs. Recuperado el 14 de diciembre de 2026 de https://supabase.com/docs/guides/database/postgres/row-level-security

Supabase. (s.f.-d). Send emails with custom SMTP. Supabase Docs. Recuperado el 14 de diciembre de 2026 de https://supabase.com/docs/guides/auth/auth-smtp

The JUnit Team. (s.f.). JUnit. Recuperado el 14 de diciembre de 2026 de https://junit.org/
