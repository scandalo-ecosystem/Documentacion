# Conceptualizaciones básicas

## 1. Introducción

Las conceptualizaciones básicas presentan el proyecto en su conjunto: qué problema atiende, qué se propone lograr, a quién está dirigido, si es posible llevarlo adelante con los recursos del equipo, cuánto cuesta, en qué plazo se construye y quiénes lo dirigen. Funcionan como la puerta de entrada a la formulación, porque reúnen en pocas páginas los resultados de las etapas que la desarrollan en detalle: Estudio de mercado, Tecnología, Localización, Costos, Inversión, Financiamiento, Rentabilidad, Responsabilidad legal, Análisis de riesgos e Impacto ambiental.

El objetivo general, los objetivos específicos y el marco lógico se reproducen sin cambios del documento Objetivos, que la cátedra aprobó en su primera revisión. Las demás secciones se construyen a partir de las cifras y decisiones de las etapas ya documentadas, de modo que todo el proyecto sea coherente.

## 2. Resumen ejecutivo

En la gastronomía argentina, el precio de los insumos cambia todos los meses. Un restaurante, una cafetería o una rotisería compran decenas de ingredientes a distintos proveedores, y cada aumento modifica el costo de todos los platos que los usan. Sin embargo, la mayoría de los negocios pequeños y medianos no sabe cuánto le cuesta realmente cada plato: el costo se calcula a mano, en planillas que se actualizan tarde, o directamente se estima. El resultado es que los precios de la carta se ajustan cuando el margen ya se perdió.

**Scandalo** es una aplicación web de gestión financiera que resuelve ese problema. El usuario fotografía o sube en PDF las facturas de sus proveedores; la aplicación lee los comprobantes con reconocimiento óptico de caracteres (OCR) e inteligencia artificial, actualiza el precio de cada insumo y recalcula al instante el costo de todos los platos que lo usan, a partir de sus escandallos (la receta con los ingredientes y cantidades de cada plato). Con ese costo, el negocio puede simular márgenes, fijar el precio de venta y seguir la evolución histórica de sus insumos.

A diferencia de los sistemas integrales del mercado, que son caros y están pensados para cadenas, o de las plataformas extranjeras de costeo, que no se adaptan a los pesos ni a la inflación local, Scandalo se enfoca solo en el costo y el margen de cada plato, con un precio accesible para un negocio independiente.

El proyecto lo llevan adelante seis estudiantes de Ingeniería en Sistemas de Información de la UTN Facultad Regional Delta. Se construye en cinco meses, con una **inversión total de USD 43.109,23**, de la cual USD 33.497,37 son el trabajo y el equipamiento que aporta el propio equipo y USD 9.611,86 es dinero que los socios ponen en cuotas, sin deuda. Se comercializa por suscripción mensual por local en el AMBA. En el escenario realista, con **200 locales al quinto año**, el proyecto tiene un VAN de USD 16.654,91 y una TIR del 17,9%, por encima del 10% exigido.

## 3. Definición del problema

Ineficiencia en la gestión de los costos y márgenes unitarios por plato.

## 4. Objetivo general

Desarrollar e implementar una aplicación de gestión financiera para negocios gastronómicos que permita automatizar el cálculo de costos y márgenes de rentabilidad mediante la digitalización de comprobantes de compra y el escandallo de platos.

## 5. Objetivos específicos

- Definir la arquitectura de software.
- Implementar un módulo de procesamiento de imágenes y archivos PDF que permite extraer automáticamente los costos de insumos desde facturas de proveedores.
- Desarrollar una interfaz de carga manual para el ingreso de costos en casos donde no se disponga de comprobantes digitales o legibles.
- Programar un módulo que permita la creación y edición de escandallos, es decir, asociar ingredientes y cantidades específicas para determinar la composición técnica de cada receta, por ejemplo a partir de la imagen de un menú.
- Desarrollar un motor de cálculo que determine el costo base de cada plato en tiempo real, basándose en la última actualización de precios de los ingredientes.
- Desarrollar un módulo de fijación de precios que permita al usuario simular y establecer márgenes de ganancia deseados sobre el costo base de cada plato.
- Implementar un sistema de registro histórico de precios que permita realizar comparaciones visuales y reportes sobre la evolución de los costos de los insumos en el tiempo.

## 6. Diagnóstico de situación

La inflación obliga a los negocios gastronómicos a revisar sus costos con mucha frecuencia. Según el Índice de Precios al Consumidor, en abril de 2026 el nivel general subió 2,6% mensual y 32,4% interanual, y la división Restaurantes y hoteles también aumentó 2,6% en el mes (INDEC, 2026). En ese contexto, un costo calculado hace dos o tres meses ya no sirve para fijar el precio de un plato.

Hoy los negocios resuelven el problema de tres maneras, todas con limitaciones:

- **Sistemas integrales:** los sistemas como MarketMan (MarketMan, s.f.) centralizan toda la operación, pero cuestan entre USD 199 y 249 por mes y su implementación es compleja para un negocio pequeño.
- **Plataformas de costeo extranjeras:** plataformas como Haddock (Haddock, s.f.) leen facturas y calculan escandallos, pero no trabajan con pesos argentinos ni con la facturación local.
- **Planillas de cálculo:** no tienen costo, pero todo se carga a mano, se actualizan tarde y son propensas a errores.

La encuesta del Estudio de mercado, todavía con resultados preliminares, confirma las necesidades: automatizar el costo de cada plato, dejar de cargar precios a mano desde las facturas, actualizar costos con una foto o un PDF y pasar de revisar precios cuando el aumento ya se notó a hacerlo de forma automática.

De ese diagnóstico surge Scandalo, con un alcance acotado a lo que el equipo puede construir en cinco meses: la lectura de facturas, la carga manual como alternativa, los escandallos, el motor de cálculo, la fijación de precios y el registro histórico. La principal limitación técnica es la lectura automática de comprobantes, que depende de la calidad de las fotos y del formato de cada proveedor (riesgo R1 del Análisis de riesgos); por eso la carga manual forma parte del alcance desde el inicio.

Quedan fuera del alcance, como líneas de trabajo futuras, otras necesidades que surgieron en el Estudio de mercado: el control de stock integrado, el envío de pedidos a proveedores con historial y la actualización automática del menú digital del local.

## 7. Población objetivo

Scandalo está dirigido a los negocios gastronómicos del AMBA que elaboran sus propios platos y necesitan controlar el costo de la materia prima: restaurantes y bares independientes, cafeterías y panaderías, rotiserías, viandas y catering, y emprendimientos pequeños o familiares. Las cadenas y franquicias son un segmento secundario. Quienes usan la aplicación son los dueños, encargados o responsables de compras de esos negocios, mayores de edad.

Para dimensionar la población se toma el padrón nacional de sociedades que declararon como actividad principal los servicios de expendio de comidas y bebidas con servicio de mesa o mostrador (código CIIU 561019). Según ese padrón, hay **5.823 sociedades con domicilio en la Ciudad de Buenos Aires** (Indicadores AR, s.f.-a) y **2.268 en la Provincia de Buenos Aires** (Indicadores AR, s.f.-b), en total 8.091.

| Jurisdicción | Sociedades gastronómicas (CIIU 561019) | Participación |
|---|---|---|
| Ciudad de Buenos Aires | 5.823 | 72,0% |
| Provincia de Buenos Aires | 2.268 | 28,0% |
| Total | 8.091 | 100,0% |

La cifra debe leerse como una referencia mínima, por tres motivos:

- **Solo sociedades:** el padrón no incluye a las personas humanas inscriptas como monotributistas o responsables inscriptos, que son la forma más común de los negocios pequeños y familiares, justamente el segmento con más atracción para Scandalo.
- **Un solo código de actividad:** quedan afuera los negocios registrados con otros códigos gastronómicos, y una sociedad puede tener varios locales, mientras que Scandalo cobra por local.
- **Alcance geográfico:** la cifra de la Provincia incluye todo su territorio y no solo los partidos del conurbano que forman parte del AMBA.

**Aun con esta referencia mínima, los 200 locales del escenario realista de Rentabilidad al quinto año representan el 2,5% de las sociedades gastronómicas del padrón. La meta es exigente en adopción, pero no depende de captar una porción grande del mercado.**

## 8. Factibilidad operativa

El proyecto se considera factible desde el punto de vista operativo por los siguientes motivos:

- **Equipo:** seis estudiantes avanzados de Ingeniería en Sistemas de Información, con formación en análisis, diseño, programación, bases de datos y gestión de proyectos, que cubren los perfiles definidos en Costos: ingeniero en sistemas, arquitecto de software, desarrolladores, diseño de interfaces y gestión del proyecto.
- **Prototipo funcionando:** el equipo ya construyó un prototipo que calcula el costo de los platos de una pizzería a partir de sus ingredientes, simula la lectura de facturas, actualiza los precios y muestra el historial de cada insumo y el impacto de cada factura en el costo de los platos. Valida el flujo principal de Scandalo antes de construirlo.
- **Tecnología disponible:** la etapa Tecnología eligió herramientas de código abierto y bien documentadas (Angular, Java con Spring Boot, Python con docTR y PostgreSQL) y servicios de nube administrados (Vercel, Render y Supabase), que el equipo puede aprender y operar sin infraestructura propia.
- **Recursos accesibles:** durante la construcción se usan planes gratuitos de la nube, el equipo trabaja con sus propias notebooks desde sus hogares, con reuniones en Campana, y el dinero necesario (USD 9.611,86) se cubre con aportes de USD 320,40 por mes por socio durante cinco meses.
- **Riesgos controlados:** el Análisis de riesgos identificó los principales problemas que pueden aparecer (lectura de comprobantes, seguridad de los datos, caída del servicio, dependencia de servicios externos y baja adopción) y definió medidas de control para cada uno.
- **Aval de la cátedra:** los objetivos y el marco lógico fueron aprobados por la cátedra en su primera revisión.

## 9. Marco lógico

El marco lógico vincula cada objetivo específico con el resultado que se espera obtener y con las tareas necesarias para lograrlo:

| Objetivo específico | Resultado esperado | Tareas |
|---|---|---|
| 1. Definir la arquitectura de software | 1.1. Arquitectura definida que soporte escalabilidad y separación de responsabilidades entre frontend, backend y base de datos.<br>1.2. Selección de tecnologías (lenguaje, framework, hosting) coherente con los requerimientos del producto (procesamiento de imágenes, cálculo en tiempo real). | 1.1.1. Investigar patrones de arquitectura (cliente-servidor, microservicios, monolito modular) adecuados para una app web con procesamiento de imágenes.<br>1.1.2. Definir la arquitectura general (frontend web, backend API, base de datos, servicio de OCR).<br>1.2.1. Comparar lenguajes/frameworks de backend según documentación, comunidad y compatibilidad con librerías de OCR.<br>1.2.2. Elegir el motor de base de datos (relacional vs. NoSQL) según las consultas esperadas (recetas, ingredientes, históricos de precios).<br>1.2.3. Definir dónde hostear la aplicación y la base de datos (nube vs. servidor propio).<br>1.2.4. Documentar el diagrama de arquitectura y el flujo de datos entre módulos. |
| 2. Implementar un módulo de procesamiento de imágenes y archivos PDF | 2.1. Extracción automática y precisa de los datos de costos de insumos desde facturas de proveedores (foto o PDF).<br>2.2. Reducción del tiempo de carga manual de precios. | 2.1.1. Investigar librerías o servicios de OCR que permiten leer facturas.<br>2.1.2. Definir la estructura de datos a extraer de cada factura (proveedor, ítem, cantidad, precio unitario).<br>2.1.3. Desarrollar la funcionalidad de carga de imagen/PDF desde la app.<br>2.1.4. Integrar el servicio de OCR con el backend para procesar el documento cargado.<br>2.1.5. Validar y corregir automáticamente errores comunes de lectura (montos mal reconocidos).<br>2.2.1. Asociar los datos extraídos con los ingredientes existentes en la base de datos del usuario. |
| 3. Desarrollar una interfaz de carga manual | 3.1. Posibilidad de ingresar o corregir manualmente el costo de un insumo cuando no haya factura digital o legible.<br>3.2. Consistencia entre los datos cargados manualmente y los cargados por OCR. | 3.1.1. Diseñar el formulario de carga manual de insumos (nombre, unidad, cantidad, precio, proveedor).<br>3.1.2. Desarrollar la funcionalidad de alta y edición manual de insumos en la base de datos.<br>3.1.3. Enlazar un botón de "carga manual" como alternativa dentro del flujo de carga de facturas.<br>3.2.1. Validar que los campos ingresados manualmente respeten el mismo formato que los datos extraídos por OCR. |
| 4. Programar un módulo de creación y edición de escandallos | 4.1. Asociación de ingredientes y cantidades específicas a cada receta para determinar su composición técnica.<br>4.2. Posibilidad de generar un escandallo a partir de la imagen de un menú. | 4.1.1. Desarrollar la funcionalidad de creación de una receta/plato con nombre, categoría y porciones.<br>4.1.2. Desarrollar la funcionalidad para asociar ingredientes (de la base de insumos) y sus cantidades a cada receta.<br>4.1.3. Desarrollar la funcionalidad de edición y eliminación de ingredientes dentro de un escandallo ya creado.<br>4.2.1. Investigar el uso de OCR/IA para reconocer nombres de platos a partir de la imagen de un menú.<br>4.2.2. Generar una plantilla de escandallo sugerida por cada plato reconocido, para que el usuario complete ingredientes y cantidades. |
| 5. Desarrollar un motor de cálculo del costo base en tiempo real | 5.1. Cálculo automático y actualizado del costo base de cada plato según el precio vigente de sus ingredientes.<br>5.2. Recalculo inmediato del costo de todas las recetas afectadas cuando cambia el precio de un insumo. | 5.1.1. Desarrollar la función que sume el costo de cada ingrediente de la receta según su cantidad y unidad de medida.<br>5.1.2. Incorporar el porcentaje de merma de cada ingrediente al cálculo del costo.<br>5.2.1. Detectar qué recetas utilizan un ingrediente determinado.<br>5.2.2. Disparar el recalculo automático del costo base de esas recetas al actualizarse el precio del insumo.<br>5.2.3. Mostrar el costo base actualizado en la pantalla de cada receta. |
| 6. Desarrollar un módulo de fijación de precios | 6.1. Posibilidad de simular distintos márgenes de ganancia sobre el costo base de un plato.<br>6.2. Obtención de un precio de venta sugerido según el margen definido por el usuario. | 6.1.1. Desarrollar la funcionalidad que permita ingresar un margen de ganancia deseado (%) para cada plato.<br>6.1.2. Calcular el precio de venta sugerido a partir del costo base y el margen ingresado.<br>6.2.1. Mostrar de forma simultánea el costo, el margen y el precio sugerido en la pantalla de la receta.<br>6.2.2. Permitir guardar el precio de venta definido por el usuario para cada plato. |
| 7. Implementar un sistema de registro histórico de precios | 7.1. Registro histórico de los precios de cada insumo a lo largo del tiempo.<br>7.2. Visualización de reportes y gráficos sobre la evolución de los costos. | 7.1.1. Guardar en la base de datos cada actualización de precio de un insumo junto con su fecha.<br>7.1.2. Desarrollar la funcionalidad que muestre la evolución histórica del precio de un insumo seleccionado.<br>7.2.1. Desarrollar gráficos comparativos de variación de costos por insumo o por receta.<br>7.2.2. Generar alertas o resúmenes cuando un insumo supere cierto porcentaje de aumento respecto a la compra anterior. |

## 10. Cronograma de tareas

La construcción dura 5 meses. El cronograma agrupa las tareas estimadas en Costos por módulo (740 horas en total) y las ordena según sus dependencias: primero los requerimientos, la formulación y la arquitectura; después los módulos que alimentan al resto (lectura de facturas y carga manual); luego los escandallos y el motor de cálculo, que usan esos precios; y al final la fijación de precios y el registro histórico. La coordinación acompaña todo el proyecto. Cada celda indica las horas estimadas del módulo en ese mes:

| Módulo | Horas | Mes 1 | Mes 2 | Mes 3 | Mes 4 | Mes 5 |
|---|---|---|---|---|---|---|
| Requerimientos | 24 | 24 |  |  |  |  |
| Formulación (mercado, costos, rentabilidad, legal y riesgos) | 84 | 42 | 42 |  |  |  |
| Arquitectura | 68 | 34 | 34 |  |  |  |
| Procesamiento de facturas (OCR) | 128 |  | 64 | 64 |  |  |
| Carga manual de costos | 56 |  |  | 56 |  |  |
| Escandallos y lectura de menús | 118 |  |  | 59 | 59 |  |
| Motor de cálculo del costo | 74 |  |  |  | 74 |  |
| Fijación de precios | 48 |  |  |  | 24 | 24 |
| Registro histórico y reportes | 60 |  |  |  |  | 60 |
| Coordinación del proyecto | 80 | 16 | 16 | 16 | 16 | 16 |
| Total por mes | 740 | 116 | 156 | 195 | 173 | 100 |

La carga se concentra entre el segundo y el cuarto mes, cuando se desarrollan en paralelo los módulos principales. El quinto mes tiene menos horas asignadas a propósito: deja margen para la integración de los módulos, las pruebas de punta a punta y la puesta en producción en los planes pagos de la nube, que marca el inicio de la operación comercial.

## 11. Monto del proyecto

Según la etapa Inversión, el monto total del proyecto es de **USD 43.109,23**, compuesto por:

| Concepto | Importe (USD) | Detalle |
|---|---|---|
| Aporte no dinerario del equipo | 33.497,37 | Notebooks y horas de trabajo de los seis integrantes (inversión fija tangible e intangible) |
| A desembolsar | 9.611,86 | Inversión diferida USD 33,33, capital de trabajo de 12 meses USD 8.704,72 e imprevistos USD 873,81 |
| Total | 43.109,23 |  |

El monto a desembolsar se financia por completo con aportes de los seis socios en partes iguales: USD 320,40 por mes por socio durante los 5 meses de construcción, sin deuda. Al lanzamiento, la caja es de USD 9.578,67, suficiente para 13,2 meses de operación (USD 725,39 por mes) aunque no hubiera ingresos.

## 12. Dirección del proyecto

El proyecto tiene una dirección compartida: no hay un líder único, sino que los seis integrantes toman las decisiones en conjunto. Esta forma de trabajo es coherente con la sociedad de hecho elegida en Costos, en la que los socios participan y responden en partes iguales, y con el financiamiento por aportes iguales.

- **Decisiones:** las decisiones que afectan al alcance, al cronograma o al presupuesto se toman en las reuniones de equipo, presenciales en Campana o virtuales, y quedan registradas.
- **Responsabilidades:** cada módulo del cronograma tiene uno o más integrantes responsables, que responden por su avance; las tareas se organizan y siguen en un tablero compartido de Trello.
- **Coordinación:** las tareas de coordinación del proyecto (seguimiento del cronograma, entregables y comunicación con la cátedra) se reparten entre los integrantes.
- **Supervisión académica:** las entregas son revisadas por los profesores de la cátedra Proyecto Final, Ing. José Luis Gobbe e Ing. David Tua.

## 13. Marco institucional

El proyecto es desarrollado por los alumnos Ancherama Ignacio, Della Vecchia Priscila, Gonzalez Tomás, Sanchez Agustín, Trotta Milagros y Vazquez Julián, en el marco de la cátedra Proyecto Final (ciclo 2026) de la carrera de Ingeniería en Sistemas de Información de la Universidad Tecnológica Nacional, Facultad Regional Delta, con sede en Campana.

Se entrega una copia de este documento a la cátedra y a la Facultad. La propiedad intelectual del proyecto y del software pertenece a sus autores, como se fundamentó en la etapa Responsabilidad legal, y su explotación comercial queda a cargo de la sociedad de hecho que forman los seis integrantes.

## 14. Conclusión

Scandalo atiende un problema concreto y vigente: con inflación mensual, los negocios gastronómicos **necesitan conocer el costo real de cada plato para no perder margen**, y las soluciones actuales son caras, extranjeras o manuales. El proyecto propone una aplicación enfocada solo en ese problema, con un precio accesible y la lectura automática de facturas como diferencial.

Las etapas de la formulación muestran que el proyecto es factible: el equipo cuenta con los conocimientos, un prototipo y una tecnología accesible; el dinero necesario es moderado (USD 9.611,86) y se cubre sin deuda; y en el escenario realista el proyecto es rentable aun pagando el trabajo del equipo. El cronograma de 5 meses y la dirección compartida ordenan cómo se construye.

El factor crítico es la adopción: hay que convencer a los negocios de dejar las planillas o la intuición. Por eso la validación con la encuesta, la prueba gratuita del lanzamiento y el seguimiento del riesgo R5 son los próximos pasos clave, junto con la Parte 2 del proyecto, que desarrolla los requerimientos, el diseño, la arquitectura y el manual de usuario.

## Referencias

Haddock. (s.f.). El software definitivo para la gestión de restaurantes. Recuperado el 8 de diciembre de 2026 de https://www.haddock.app

Indicadores AR. (s.f.-a). Empresas de servicios de expendio de comidas y bebidas en establecimientos con servicio de mesa y/o en mostrador n.c.p. en Ciudad Autónoma de Buenos Aires: padrón. Recuperado el 8 de diciembre de 2026 de https://indicadores.ar/empresas/sector/561019/caba

Indicadores AR. (s.f.-b). Empresas de servicios de expendio de comidas y bebidas en establecimientos con servicio de mesa y/o en mostrador n.c.p. en Buenos Aires: padrón. Recuperado el 8 de diciembre de 2026 de https://indicadores.ar/empresas/sector/servicios-de-expendio-de-comidas-y-bebidas-en-establecimientos-con-servicio-de-mesa-y-o-en-mostrador-n-c-p/buenos-aires

Instituto Nacional de Estadística y Censos [INDEC]. (2026, 14 de mayo). Índice de precios al consumidor (IPC). Abril de 2026 (Informes técnicos, Vol. 10, n.° 117). Recuperado el 8 de diciembre de 2026 de https://www.indec.gob.ar/uploads/informesdeprensa/ipc_05_2680b692d2f5.pdf

MarketMan. (s.f.). Pricing. Recuperado el 8 de diciembre de 2026 de https://www.marketman.com/pricing
