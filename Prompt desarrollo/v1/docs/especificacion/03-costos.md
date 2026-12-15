# Costos

## 1. Introducción

El costo es, junto con el alcance y el tiempo, una de las tres restricciones que delimitan todo proyecto: cualquier cambio en las funcionalidades comprometidas o en el plazo de construcción se traduce en más o menos recursos a consumir. Por eso, en esta etapa se identifican, clasifican y cuantifican todos los desembolsos necesarios para construir **Scandalo** y para mantenerlo operativo una vez lanzado al mercado.

El resultado de este análisis es el insumo de las etapas siguientes: la Inversión toma los costos de la fase de construcción como inversión inicial, el Financiamiento determina de dónde saldrán esos fondos y la Rentabilidad compara los costos operativos con los ingresos esperados para evaluar la viabilidad económica del proyecto.

Todos los importes se expresan en dólares estadounidenses. Los precios publicados en pesos se convirtieron a un tipo de cambio de referencia de **$1.530 por dólar**, fijado por el equipo al 4 de diciembre de 2026 y contrastado con la cotización del Banco de la Nación Argentina (Banco de la Nación Argentina, s.f.), lo que permite que las cifras no pierdan vigencia frente a la inflación.

## 2. Definición de costo

Se entiende por costo a todo recurso económico que debe consumirse para obtener un bien o prestar un servicio. Según la posibilidad de asignarlo de forma clara a la aplicación, se distinguen costos directos e indirectos.

### 2.1 Costos directos

Son los gastos que pueden rastrearse y asignarse de forma clara y exclusiva al proyecto. El componente principal es la mano de obra del equipo técnico, complementado por el equipamiento y los servicios tecnológicos que la aplicación utiliza:

- **Equipamiento:** computadoras con las que el equipo diseña, programa y prueba la aplicación. Se valoriza, pero no se imputa al total porque cada integrante trabaja con su propio equipo.
- **Alojamiento de la aplicación:** servicios en la nube que ejecutan el frontend (Vercel), el backend y el procesamiento OCR (Render) y la base de datos, la autenticación y el almacenamiento de comprobantes (Supabase).
- **Tecnología OCR:** motor que extrae los datos de las facturas de proveedores. Solo genera costo si no es de código abierto.
- **Inteligencia artificial:** API que valida e interpreta el texto de facturas, remitos y menús, estructura listas de ingredientes y sugiere escandallos.
- **Dominio y certificados de seguridad:** dirección web de la aplicación y cifrado de las conexiones.
- **Mantenimiento adaptativo y de plataforma:** ajustes para mantener la compatibilidad con navegadores, librerías y servicios externos, a cargo del propio equipo.
- **Soporte técnico operativo y correctivo:** atención de incidentes y corrección de errores reportados por los usuarios, a cargo del propio equipo.
- **Mano de obra:** horas de Ingeniero en Sistemas, Arquitecto de Software, Desarrollador de Software, Diseñador UX/UI y Project Management. Las tareas las realizan los propios integrantes, por lo que se valoriza pero no se imputa al total.

### 2.2 Costos indirectos

Son gastos generales que no pueden asignarse a una tarea o línea de código en particular, pero que sostienen la actividad del emprendimiento. Para Scandalo aplican los siguientes:

- **Marketing y publicidad:** campañas en redes sociales para captar locales gastronómicos.
- **Registro de la marca “Scandalo”:** solicitud ante el INPI para proteger el nombre comercial.
- **Constitución de la sociedad:** conformación de la sociedad de hecho entre los integrantes del equipo, que no tiene costo (ver punto 5.6).
- **Herramientas de software administrativo y colaboración:** organización de tareas y diseño de interfaces.
- **Alquiler de oficina, energía e internet:** se identifican como gastos generales típicos, pero no se imputan al proyecto porque el equipo trabaja de forma remota desde sus hogares, tal como se definió en la etapa de Localización (ver punto 5.7).

## 3. Clasificación de los costos

A su vez, los costos directos e indirectos pueden clasificarse según el momento en que se producen, en costos de inversión inicial (CAPEX) y costos operativos recurrentes (OPEX), y según su comportamiento frente al nivel de actividad, en costos fijos y variables.

### 3.1 CAPEX

El CAPEX comprende todos los desembolsos únicos realizados durante la fase de construcción para crear el activo tecnológico antes del lanzamiento. Estimamos que la construcción del software llevará aproximadamente 5 meses. Incluye el equipamiento, la mano de obra del desarrollo, el alojamiento, la tecnología OCR y la API de IA utilizados durante las pruebas, el registro de la marca y la constitución de la sociedad.

**El equipamiento y la mano de obra se valorizan para dimensionar el esfuerzo que requiere el proyecto, pero no se imputan al total: los integrantes realizarán las tareas de desarrollo con sus propios equipos, por lo que no representan un desembolso.**

### 3.2 OPEX

El OPEX reúne los costos recurrentes necesarios para mantener la plataforma funcionando y comercializarla una vez que sale a producción: dominio y certificados, mantenimiento, soporte técnico, alojamiento, tecnología OCR, API de IA, marketing y herramientas de colaboración.

Los servicios de alojamiento, OCR e IA aparecen en ambas clasificaciones porque, una vez comercializada la aplicación, el consumo mensual de los usuarios reales pasa a ser un gasto operativo directo.

### 3.3 Costos fijos y variables

Los costos fijos no dependen de la cantidad de locales que usen la aplicación, mientras que los variables crecen a medida que aumenta el uso:

- **Fijos:** suscripciones de alojamiento (Vercel, Render y Supabase), dominio, marketing y herramientas de colaboración. El mantenimiento y el soporte técnico también son fijos, pero los realiza el propio equipo y no se imputan.
- **Variables:** API de IA (se paga por token procesado) y tecnología OCR (lecturas de facturas). Si el consumo supera los límites incluidos en los planes contratados, también el alojamiento pasa a tener un componente variable.

## 4. Método de análisis de costos

El método de costeo es el proceso para calcular, organizar y prever todos los recursos monetarios necesarios para completar un trabajo. Sirve para definir el presupuesto base y controlar los gastos desde el inicio hasta el final. A continuación se mencionan los métodos existentes para la estimación de costos de desarrollo de software y por qué se adopta o descarta cada uno:

- **Modelo COCOMO:** modelo algorítmico que estima el esfuerzo y el costo a partir del tamaño del software medido en líneas de código (LOC). No se utiliza porque requiere estimar las líneas de código de forma anticipada, métrica difícil de prever con precisión en etapas iniciales.
- **Puntos de Función:** mide el tamaño del software desde la perspectiva del usuario, evaluando la complejidad de entradas, salidas, consultas y archivos. Se descarta porque implica una medición abstracta de elementos de interfaz y base de datos que agrega complejidad al análisis.
- **Juicio de Expertos:** consulta a especialistas con experiencia en proyectos similares. Aplica sobre todo a desarrollos con tecnologías novedosas de las que se tiene poco conocimiento, que no es el caso de Scandalo.
- **Estimación Análoga:** compara el proyecto con iniciativas pasadas similares y ajusta sus costos históricos. No se utiliza porque el equipo no dispone de experiencia en proyectos equivalentes.
- **Técnica de Descomposición (Bottom-Up):** divide el software en módulos y tareas pequeñas, calcula el costo de cada una y suma las partes. Es el método adoptado: resulta intuitivo y se apoya directamente en las tareas del Marco lógico definido en la etapa de Objetivos.

## 5. Detalle de los costos

### 5.1 Equipamiento

Se valorizaron 6 equipos de trabajo, uno para cada integrante del equipo (Ancherama Ignacio, Trotta Milagros, Della Vecchia Priscila, Sanchez Agustín, Gonzalez Tomás y Vazquez Julián), con las siguientes especificaciones: Notebook Banghó GM-15Z13: Intel Core i7, 16 GB de RAM, 1 TB de almacenamiento, placa de video RTX 3050 de 6 GB, Windows 11 Home. Su precio de lista es de **$3.339.830**, según una publicación de Mercado Libre consultada por el equipo (Mercado Libre Argentina, s.f.), equivalente a USD 2.182,90 por unidad y USD 13.097,37 en total.

**Este importe no se imputa al total del CAPEX, ya que cada integrante realizará las tareas de desarrollo con su propio equipo.**

### 5.2 Mano de obra

Se aplicó la técnica de descomposición: cada tarea del Marco lógico se asignó al perfil profesional correspondiente y se estimaron sus horas. El resultado es de **740 horas** de trabajo, con un costo de **USD 20.400,00**. Los valores por hora son una estimación del equipo.

**Este costo se valoriza para dimensionar el esfuerzo del proyecto, pero no se imputa al total del CAPEX, ya que las tareas de desarrollo las realizarán los propios integrantes del equipo.**

| Actividad | Descripción | Módulo | Profesional | Horas | Total (USD) |
|---|---|---|---|---|---|
| Análisis | Relevamiento y especificación de casos de uso y requerimientos | Requerimientos | Ingeniero en Sistemas | 24 | 840 |
| Análisis | Estudio de mercado y análisis de competencia gastronómica | Gestión y Negocio | Ingeniero en Sistemas | 20 | 700 |
| Análisis | Evaluación de factibilidad técnica, operativa y económica | Gestión y Negocio | Ingeniero en Sistemas | 18 | 630 |
| Análisis | Análisis de rentabilidad (VAN, TIR, Payback) y modelo de costos | Gestión y Negocio | Ingeniero en Sistemas | 20 | 700 |
| Análisis | Análisis de encuadre legal, propiedad intelectual y normativas de datos | Gestión y Negocio | Ingeniero en Sistemas | 12 | 420 |
| Análisis | Identificación, matriz de riesgos y plan de mitigación del proyecto | Gestión y Negocio | Ingeniero en Sistemas | 14 | 490 |
| Análisis | Investigar patrones de arquitectura para procesar imágenes | Arquitectura | Arquitecto de Software | 12 | 420 |
| Análisis | Definir la arquitectura general (frontend, backend, BD, OCR) | Arquitectura | Arquitecto de Software | 16 | 560 |
| Análisis | Comparar lenguajes/frameworks de backend para OCR | Arquitectura | Arquitecto de Software | 10 | 350 |
| Análisis | Elegir el motor de base de datos (relacional vs. NoSQL) | Arquitectura | Arquitecto de Software | 8 | 280 |
| Análisis | Definir dónde hostear la aplicación y la BD | Arquitectura | Arquitecto de Software | 6 | 210 |
| Diseño | Documentar el diagrama de arquitectura y flujo de datos | Arquitectura | Arquitecto de Software | 16 | 560 |
| Análisis | Investigar librerías o servicios de OCR para facturas | Procesamiento de Facturas | Desarrollador de Software | 16 | 400 |
| Análisis | Definir la estructura de datos a extraer de la factura | Procesamiento de Facturas | Arquitecto de Software | 8 | 280 |
| Desarrollo | Desarrollar la carga de imagen/PDF desde la app | Procesamiento de Facturas | Desarrollador de Software | 20 | 500 |
| Desarrollo | Integrar el servicio de OCR con el backend | Procesamiento de Facturas | Desarrollador de Software | 32 | 800 |
| Testing | Validar y corregir errores comunes de lectura OCR | Procesamiento de Facturas | Desarrollador de Software | 24 | 600 |
| Desarrollo | Asociar datos extraídos con la BD de ingredientes | Procesamiento de Facturas | Desarrollador de Software | 28 | 700 |
| Diseño | Diseñar el formulario de carga manual de insumos | Carga Manual | Diseñador UX/UI | 16 | 320 |
| Desarrollo | Desarrollar alta y edición manual de insumos en BD | Carga Manual | Desarrollador de Software | 20 | 500 |
| Diseño | Enlazar botón de "carga manual" en el flujo de facturas | Carga Manual | Diseñador UX/UI | 8 | 160 |
| Testing | Validar consistencia de formatos de carga manual | Carga Manual | Desarrollador de Software | 12 | 300 |
| Desarrollo | Desarrollar creación de receta con nombre y porciones | Escandallos y Menú | Desarrollador de Software | 24 | 600 |
| Desarrollo | Asociar ingredientes y cantidades a cada receta | Escandallos y Menú | Desarrollador de Software | 28 | 700 |
| Desarrollo | Desarrollar edición y eliminación en escandallos | Escandallos y Menú | Desarrollador de Software | 16 | 400 |
| Análisis | Investigar OCR/IA para reconocer nombres en menús | Escandallos y Menú | Desarrollador de Software | 20 | 500 |
| Desarrollo | Generar plantilla de escandallo desde plato de menú | Escandallos y Menú | Desarrollador de Software | 30 | 750 |
| Desarrollo | Desarrollar cálculo sumatorio de costo por ingrediente | Motor de Cálculo | Desarrollador de Software | 16 | 400 |
| Desarrollo | Incorporar porcentaje de merma al cálculo del costo | Motor de Cálculo | Desarrollador de Software | 12 | 300 |
| Desarrollo | Detectar qué recetas utilizan un ingrediente actualizado | Motor de Cálculo | Desarrollador de Software | 14 | 350 |
| Desarrollo | Disparar recálculo automático al cambiar precio de insumo | Motor de Cálculo | Desarrollador de Software | 20 | 500 |
| Diseño | Diseñar pantalla con costo base actualizado en la receta | Motor de Cálculo | Diseñador UX/UI | 12 | 240 |
| Desarrollo | Desarrollar ingreso de margen de ganancia deseado (%) | Fijación de Precios | Desarrollador de Software | 10 | 250 |
| Desarrollo | Calcular precio de venta sugerido según costo y margen | Fijación de Precios | Desarrollador de Software | 10 | 250 |
| Diseño | Diseñar vista simultánea de costo, margen y PVP | Fijación de Precios | Diseñador UX/UI | 16 | 320 |
| Desarrollo | Permitir guardar precio de venta definido por el usuario | Fijación de Precios | Desarrollador de Software | 12 | 300 |
| Diseño | Diseñar tableros y gráficas de evolución de precios | Registro Histórico | Diseñador UX/UI | 16 | 320 |
| Desarrollo | Desarrollar almacenamiento histórico de variaciones | Registro Histórico | Desarrollador de Software | 20 | 500 |
| Desarrollo | Desarrollar reportes y comparativas de insumos | Registro Histórico | Desarrollador de Software | 24 | 600 |
| Gestión | Gestión de proyecto, coordinación y entregables | Transversal / Gestión | Project Management | 80 | 2.400 |
| TOTAL |  |  |  | 740 | 20.400 |

Agrupando las horas por perfil profesional:

| Perfil profesional | Horas | Valor hora (USD) | Total (USD) |
|---|---|---|---|
| Arquitecto de Software | 76 | 35 | 2.660 |
| Desarrollador de Software | 408 | 25 | 10.200 |
| Diseñador UX/UI | 68 | 20 | 1.360 |
| Project Management | 80 | 30 | 2.400 |
| Ingeniero en Sistemas | 108 | 35 | 3.780 |
| TOTAL | 740 |  | 20.400 |

### 5.3 Infraestructura en la nube

Los servicios se definieron a partir del diagrama de despliegue de la aplicación. El frontend web se aloja en Vercel (Vercel, s.f.); el backend principal y el servicio de procesamiento OCR, en dos instancias de Render (Render, s.f.); y la base de datos, el almacenamiento de comprobantes (bucket) y la autenticación de usuarios, en Supabase (Supabase, s.f.). El plan Pro de Supabase incluye 100.000 usuarios activos mensuales, 8 GB de base de datos, 100 GB de almacenamiento, 250 GB de transferencia y copias de seguridad diarias.

Durante los 5 meses de desarrollo se utilizarán los planes gratuitos de los tres servicios, y los planes pagos de la tabla siguiente se contratarán al salir a producción. Así, la infraestructura no suma al CAPEX y sí forma parte del OPEX. Los planes gratuitos de Vercel y Render están limitados a uso personal o no comercial, condición que se cumple mientras la aplicación no tenga clientes; en producción, los planes pagos aportan copias de seguridad diarias y mayor disponibilidad frente al riesgo de interrupciones del servicio (R3).

Como referencia, si se contrataran los planes pagos desde el inicio del desarrollo, la infraestructura sumaría USD 510,00 y el CAPEX ascendería a USD 543,33.

| Componente | Servicio y plan | Costo mensual (USD) |
|---|---|---|
| Frontend (interfaz web) | Vercel Pro (1 miembro) | 20,00 |
| Espacio de trabajo del servidor | Render Pro (workspace) | 25,00 |
| Backend Core | Render, instancia 0,5 CPU / 512 MB | 7,00 |
| Procesamiento OCR | Render, instancia 1 CPU / 2 GB | 25,00 |
| Base de datos, autenticación y almacenamiento (bucket) | Supabase Pro | 25,00 |
| TOTAL MENSUAL |  | 102,00 |

A esto se suma el dominio scandalo.com.ar, con un arancel anual de $8.500, según los aranceles 2026 de NIC Argentina (NIC Argentina, s.f.) (USD 0,46 por mes). El certificado de seguridad (SSL) está incluido sin costo en Vercel.

Para enviar los pedidos a los proveedores, la mensajería tampoco genera costo. Por WhatsApp se usa la función de clic para chatear: un enlace wa.me que abre el chat con el proveedor y el pedido ya redactado, sin necesidad de contratar una API (WhatsApp, s.f.). Por correo electrónico se usa el plan gratuito de un proveedor de email transaccional; se toma como referencia el de Brevo, que permite enviar hasta 300 correos por día (Brevo, s.f.), suficiente para el volumen de pedidos previsto.

### 5.4 Tecnología OCR

Para el escaneo de facturas se eligió **docTR** (Mindee, s.f.), un motor de código abierto basado en aprendizaje profundo (licencia Apache 2.0), complementado con **pdfminer.six** (pdfminer.six contributors, s.f.) (licencia MIT) para extraer el texto de los PDF nativos. Ninguno tiene costos de licenciamiento por volumen y ambos se ejecutan en la instancia de procesamiento OCR de Render, por lo que su costo ya está incluido en la infraestructura (ver la etapa de Tecnología).

Durante la construcción, el consumo responde a pruebas de integración, validación de formatos de facturas y casos de borde: 100 lecturas por mes × 5 meses = 500 lecturas. En producción, el consumo depende de los locales activos y de las facturas que procesa cada uno (estimadas en 60 por mes):

| Escenario de adopción | Clientes activos | Facturas mensuales por cliente | Lecturas OCR mensuales |
|---|---|---|---|
| Lanzamiento / Inicial | 10 | 60 | 600 |
| Crecimiento Moderado | 50 | 60 | 3.000 |
| Consolidación | 100 | 60 | 6.000 |

### 5.5 API de inteligencia artificial

Se eligió la API de **DeepSeek** (modelo deepseek-flash), que ofrece una gran capacidad de análisis a muy bajo costo: USD 0,30 por millón de tokens de entrada y USD 1,20 por millón de tokens de salida (DeepSeek, s.f.). Se toma la tarifa en horario pico; fuera de ese horario el precio se reduce a la mitad. Permite validar e interpretar el texto de facturas, remitos y menús, estructurar listas de ingredientes y sugerir escandallos sin disparar el presupuesto.

Cada llamada promedio consume 1.500 tokens de entrada (texto de la factura, el remito o el menú más las instrucciones del sistema) y 500 tokens de salida (estructura JSON con los datos identificados), es decir 2.000 tokens. Con 50 pruebas diarias (desarrolladores, tests automatizados y validaciones de QA) durante 20 días laborables, se obtienen 1.000 pruebas mensuales y 5.000 en los 5 meses de desarrollo:

| Tipo de token | Tokens estimados | Precio por millón (USD) | Costo total (USD) |
|---|---|---|---|
| Entrada (input) | 7.500.000 | 0,30 | 2,25 |
| Salida (output) | 2.500.000 | 1,20 | 3,00 |
| TOTAL EN DESARROLLO | 10.000.000 |  | 5,25 |

Aunque los tokens de salida cuestan cuatro veces más que los de entrada, el costo se mantiene muy bajo. En producción, cada factura o remito procesado genera una llamada a la IA (validación e identificación de sus datos), a la que se suma un 10% adicional para la interpretación de menús y las recomendaciones. Con la misma proporción entre entrada y salida, el consumo en cada escenario de adopción es el siguiente:

| Escenario de adopción | Facturas mensuales | Tokens mensuales (millones) | Costo mensual (USD) |
|---|---|---|---|
| Lanzamiento / Inicial | 600 | 1,3 | 0,69 |
| Crecimiento Moderado | 3.000 | 6,6 | 3,47 |
| Consolidación | 6.000 | 13,2 | 6,93 |

Para el OPEX se toma, por prudencia, el escenario de consolidación: 13,2 millones de tokens por mes, que representan USD 6,93 mensuales.

### 5.6 Comercialización y constitución

- **Registro de la marca (INPI):** la solicitud de registro en una clase (clase 42, servicios de software) cuesta 100 UMAPI. Con la UMAPI a $429,68, según los aranceles vigentes (INPI, s.f.), el arancel es de $42.968 (USD 28,08).
- **Constitución de la sociedad de hecho:** los seis integrantes conformarán una sociedad de hecho, hoy regulada como sociedad de la Sección IV de la Ley General de Sociedades N.° 19.550 (1972), artículos 21 a 26. No requiere inscripción registral ni pago de tasas; basta con la inscripción impositiva ante ARCA, que es gratuita, por lo que su costo es de $0. Como contrapartida, los socios responden frente a terceros de forma mancomunada y por partes iguales (art. 24).
- **Marketing y publicidad:** presupuesto mensual de USD 600,00 en Meta Ads (Instagram y Facebook), definido por el equipo para la captación de locales gastronómicos.
- **Herramientas de colaboración:** Trello en su versión gratuita para la organización de tareas y Figma Professional (Figma, s.f.) para el diseño de interfaces (USD 16,00 por mes, un usuario).

### 5.7 Gastos generales excluidos

En el análisis inicial se consideraron los siguientes gastos generales. **No se imputan a los costos del proyecto** porque el equipo trabajará de forma remota desde sus hogares, con reuniones presenciales esporádicas en Campana, tal como se fundamentó en la etapa de Localización:

| Gasto general | Detalle | Costo mensual estimado (USD) |
|---|---|---|
| Alquiler de oficina | Puesto de coworking / espacio físico | 400,00 |
| Energía | Consumo mensual de oficina y equipos | 80,00 |
| Internet | Conexión comercial de fibra óptica | 35,00 |
| TOTAL EXCLUIDO |  | 515,00 |

Esta decisión representa un ahorro de USD 515,00 por mes (USD 6.180,00 por año). Si en el futuro se concreta la expansión al Distrito Tecnológico de Parque Patricios, estos gastos deberán incorporarse al OPEX.

### 5.8 Resumen de CAPEX

Costo total de la fase de construcción (5 meses). Los conceptos que aporta el equipo se muestran valorizados, pero se descuentan del total:

| Concepto | Cantidad | Costo unitario (USD) | Costo total (USD) | ¿Se imputa? |
|---|---|---|---|---|
| Notebooks | 6 unidades | 2.182,90 | 13.097,37 | No (aporte del equipo) |
| Mano de obra para el desarrollo | 740 horas | - | 20.400,00 | No (aporte del equipo) |
| Infraestructura en la nube (Vercel, Render, Supabase), planes gratuitos | 5 meses | 0,00 | 0,00 | Sí |
| Tecnología OCR (docTR y pdfminer.six) | 500 lecturas de prueba | 0,00 | 0,00 | Sí |
| API de IA (DeepSeek) | 10 millones de tokens | - | 5,25 | Sí |
| Registro de la marca (INPI) | 1 clase | 28,08 | 28,08 | Sí |
| Constitución de la sociedad de hecho | 1 trámite | 0,00 | 0,00 | Sí |
| Total valorizado |  |  | 33.530,71 |  |
| Menos: aportes del equipo |  |  | -33.497,37 |  |
| TOTAL CAPEX |  |  | 33,33 |  |
| Referencia: TOTAL con planes pagos en desarrollo* |  |  | 543,33 |  |

* Parte del total valorizado (USD 33.530,71) y descuenta los aportes del equipo (USD 33.497,37): las 6 notebooks (USD 13.097,37) y la mano de obra del desarrollo (USD 20.400,00). Se descuentan porque no son un desembolso: los integrantes ponen sus propios equipos y su trabajo. Así se llega al TOTAL CAPEX de USD 33,33. A ese total se le quita la nube con planes gratuitos (USD 0,00) y se le suman los planes pagos durante los 5 meses de construcción (USD 102,00 por mes × 5 = USD 510,00): USD 33,33 − USD 0,00 + USD 510,00 = USD 543,33. Es solo una referencia y no se suma al total.

### 5.9 Resumen de OPEX

Costos operativos mensuales una vez que la aplicación sale a producción. El mantenimiento y el soporte técnico los realiza el propio equipo, por lo que se valorizan pero no se imputan:

| Concepto | Detalle | Cantidad por mes | Costo mensual (USD) | Tipo | ¿Se imputa? |
|---|---|---|---|---|---|
| Dominio y certificado de seguridad | Dominio scandalo.com.ar (prorrateo mensual); SSL incluido en Vercel | 1 dominio | 0,46 | Fijo | Sí |
| Alojamiento: Vercel Pro | Frontend web | 1 miembro | 20,00 | Fijo | Sí |
| Alojamiento: Render Pro | Espacio de trabajo del servidor | 1 suscripción | 25,00 | Fijo | Sí |
| Alojamiento: Render Backend Core | Instancia 0,5 CPU / 512 MB | 1 instancia | 7,00 | Fijo | Sí |
| Alojamiento: Render Procesamiento OCR | Instancia 1 CPU / 2 GB | 1 instancia | 25,00 | Fijo | Sí |
| Alojamiento: Supabase Pro | Base de datos PostgreSQL, autenticación y almacenamiento | 1 suscripción | 25,00 | Fijo | Sí |
| Tecnología OCR: docTR y pdfminer.six | Lectura de facturas (open source) | 6.000 lecturas | 0,00 | Variable | Sí |
| API de IA: DeepSeek (deepseek-flash) | Interpretación de facturas, remitos y menús | 13,2 millones de tokens | 6,93 | Variable | Sí |
| Mensajería con proveedores | Enlace wa.me de WhatsApp y email transaccional (plan gratuito) | Pedidos del mes | 0,00 | Variable | Sí |
| Mantenimiento adaptativo y de plataforma | Compatibilidad con navegadores, librerías y servicios externos | 5 hs | 125,00 | Fijo | No |
| Soporte técnico operativo y correctivo | Bolsa de horas para corrección de errores e incidentes | 16 hs | 400,00 | Fijo | No |
| Marketing y publicidad | Meta Ads (Instagram, Facebook) | Presupuesto mensual | 600,00 | Fijo | Sí |
| Herramientas administrativas y de colaboración | Trello (gratuito) y Figma Professional (1 usuario) | 1 usuario | 16,00 | Fijo | Sí |
| Total valorizado |  |  | 1.250,39 |  |  |
| Menos: aportes del equipo |  |  | -525,00 |  |  |
| TOTAL MENSUAL |  |  | 725,39 |  |  |
| TOTAL ANUAL* |  |  | 8.704,72 |  |  |
| * Parte del total valorizado (USD 1.250,39 por mes) y descuenta los aportes del equipo (USD 525,00 por mes): mantenimiento adaptativo y de plataforma (5 hs × USD 25,00 por hora = USD 125,00) y soporte técnico operativo y correctivo (16 hs × USD 25,00 por hora = USD 400,00). Se descuentan porque no son un desembolso: esas tareas las hacen los propios integrantes. Así se llega al TOTAL MENSUAL de USD 725,39, que multiplicado por 12 meses da el TOTAL ANUAL: USD 725,39 × 12 = USD 8.704,72. |  |  |  |  |  |

## 6. Conclusión

La construcción de Scandalo requiere una inversión de **USD 33,33** durante 5 meses, que corresponde al registro de la marca y a la API de IA: la infraestructura en la nube se cubre con planes gratuitos durante el desarrollo y la tecnología OCR y la constitución de la sociedad de hecho no tienen costo. A esto se suma el aporte del propio equipo, valorizado en **USD 33.497,37** (mano de obra y equipamiento), que no implica un desembolso porque los integrantes desarrollarán la aplicación con sus propios equipos.

Una vez en producción, el OPEX asciende a **USD 725,39 por mes (USD 8.704,72 por año)**. El 99,0% son costos fijos, con el marketing como principal componente (82,7%), por lo que el costo de atender a un local adicional es mínimo: la estructura escala con muy bajo costo marginal mientras el consumo se mantenga dentro de los límites de los planes contratados. Si el equipo decidiera contratar los planes pagos de la nube desde el inicio del desarrollo, el CAPEX ascendería a USD 543,33.

Estas cifras alimentan directamente las etapas siguientes: el CAPEX constituye la base de la Inversión, define el monto a cubrir en el Financiamiento y, junto con el OPEX, es el punto de partida del flujo de fondos con el que se calcularán el VAN, la TIR y el período de recuperación en la etapa de Rentabilidad. El detalle completo y editable de los cálculos se incluye en el anexo “Anexo - Costos Scandalo.xlsx”.

## Referencias

Banco de la Nación Argentina. (s.f.). Cotización de divisas. Recuperado el 4 de diciembre de 2026 de https://www.bna.com.ar/Personas

Brevo. (s.f.). Pricing plans. Recuperado el 8 de diciembre de 2026 de https://www.brevo.com/pricing/

Consejo Profesional de Ciencias Informáticas de la Provincia de Buenos Aires. (2026). Tabla de referencia de honorarios: actualización diciembre 2026. Recuperado el 9 de diciembre de 2026 de https://plataforma.cpciba.org.ar/autogestion/honorarios

DeepSeek. (s.f.). Models & pricing. DeepSeek API Docs. Recuperado el 4 de diciembre de 2026 de https://api-docs.deepseek.com/quick_start/pricing

Figma. (s.f.). Plans & pricing. Recuperado el 4 de diciembre de 2026 de https://www.figma.com/pricing

Instituto Nacional de la Propiedad Industrial [INPI]. (s.f.). Aranceles. Recuperado el 4 de diciembre de 2026 de https://portaltramites.inpi.gob.ar/InfoPortal/Aranceles

Ley 19.550. (1972, 3 de abril). Ley General de Sociedades. Boletín Oficial de la República Argentina, 25 de abril de 1972. Recuperado el 8 de diciembre de 2026 de https://www.argentina.gob.ar/normativa/nacional/ley-19550-25553

Mercado Libre Argentina. (s.f.). Notebooks [Publicación de venta consultada por el equipo]. Recuperado el 4 de diciembre de 2026 de https://www.mercadolibre.com.ar

Mindee. (s.f.). docTR: Document Text Recognition [Software]. GitHub. Recuperado el 8 de diciembre de 2026 de https://github.com/mindee/doctr

NIC Argentina. (s.f.). Aranceles de registro de dominios. Recuperado el 4 de diciembre de 2026 de https://nic.ar

pdfminer.six contributors. (s.f.). pdfminer.six [Software]. GitHub. Recuperado el 8 de diciembre de 2026 de https://github.com/pdfminer/pdfminer.six

Render. (s.f.). Pricing. Recuperado el 4 de diciembre de 2026 de https://render.com/pricing

Supabase. (s.f.). Pricing & fees. Recuperado el 4 de diciembre de 2026 de https://supabase.com/pricing

Vercel. (s.f.). Vercel pricing: Hobby, Pro, and Enterprise plans. Recuperado el 4 de diciembre de 2026 de https://vercel.com/pricing

WhatsApp. (s.f.). Cómo usar la función de clic para chatear. Servicio de ayuda de WhatsApp. Recuperado el 8 de diciembre de 2026 de https://faq.whatsapp.com/5913398998672934
