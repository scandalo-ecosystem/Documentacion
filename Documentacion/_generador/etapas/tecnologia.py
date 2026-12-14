"""Tecnología - Scandalo. Basado en la propuesta técnica del equipo
("Scandalo Propuesta Técnica- proyecto final (1).pdf": diagramas de arquitectura, despliegue,
componentes, entidad-relación y secuencia)."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from costos_datos import calcular, usd  # noqa: E402
from referencias import Citador  # noqa: E402

ETAPA = "Tecnología"
CARPETA = "Parte 1/1.3 Tecnología"
ARCHIVO = "Tecnología - Scandalo"



def _md(texto):
    """Convierte **negrita** de un texto plano en la lista de runs que usa DocScandalo."""
    partes = texto.split("**")
    return [(t, {"b": True} if i % 2 else {}) for i, t in enumerate(partes) if t]


def construir(DocScandalo):
    r = calcular()
    d = DocScandalo(etapa=ETAPA)
    R = Citador()
    B = {"b": True}
    _parrafo = d.parrafo
    d.parrafo = lambda c, **kw: _parrafo(_md(c) if isinstance(c, str) and "**" in c else c, **kw)

    # ------------------------------------------------------------------ 1
    d.seccion("1. Introducción")
    d.parrafo("En esta etapa se analizan las tecnologías disponibles para construir **Scandalo**, se describen "
              "las ventajas y desventajas de cada alternativa y, finalmente, se justifica la elección de las "
              "herramientas que conforman la solución. La decisión tecnológica no es neutra: condiciona el costo "
              "de la infraestructura calculado en la etapa de Costos, la exposición a los riesgos identificados "
              "(en especial R1, fallas del OCR; R2, seguridad de los datos; R3, caídas del servicio; y R4, "
              "dependencia de APIs externas) y las obligaciones legales sobre el tratamiento de datos que se "
              "desarrollaron en Responsabilidad legal.")
    d.parrafo(f"El punto de partida es la propuesta técnica elaborada por el equipo {R.c('propuesta')}, que "
              "define la arquitectura, "
              "el despliegue, los componentes funcionales y el modelo de datos de la aplicación. A diferencia del "
              "prototipo de demostración (desarrollado con FastAPI, SQLite y Pico.css para validar rápidamente el "
              "costeo de una pizzería), la solución definitiva se diseña para operar como un servicio en la nube "
              "con varios negocios y usuarios simultáneos.")
    d.parrafo("Para ordenar el análisis, las tecnologías se agrupan en seis rubros:")
    for t in ["Frontend: framework de la interfaz web (2.1).",
              "Backend: lenguaje y framework del núcleo de la aplicación (2.2).",
              "Base de datos y almacenamiento de comprobantes (2.3).",
              "Reconocimiento óptico de caracteres, OCR (2.4).",
              "API de inteligencia artificial (2.5).",
              "Infraestructura y despliegue (2.6)."]:
        d.vineta(t)

    # ------------------------------------------------------------------ 2
    d.seccion("2. Tecnologías disponibles")
    d.parrafo("Para cada rubro se presentan las alternativas que el equipo evaluó, con una breve descripción y un "
              "cuadro de ventajas y desventajas. Se priorizaron herramientas de código abierto o con planes "
              "accesibles, documentación amplia y comunidad activa, en línea con el presupuesto acotado del "
              "proyecto y con el hecho de que el desarrollo lo realizan los propios integrantes del equipo con "
              "sus equipos personales.")

    # 2.1 Frontend
    d.subseccion("2.1 Frontend")
    d.parrafo("El frontend es la aplicación web con la que interactúan los dueños, encargados y cocineros de los "
              "negocios gastronómicos. Debe funcionar en computadoras y en celulares (la carga de facturas se hace "
              "habitualmente con la cámara del teléfono), por lo que se descartó desarrollar aplicaciones "
              "nativas separadas para Android e iOS y se optó por una aplicación web adaptable (responsive). "
              "Las tres alternativas con mayor adopción para construirla son Angular, React y Vue.js.")
    d.vineta("framework completo desarrollado y mantenido por Google, basado en TypeScript y en componentes. "
             "Incluye de fábrica el enrutador, el manejo de formularios con validaciones, el cliente HTTP y la "
             "inyección de dependencias, por lo que la estructura del proyecto queda definida desde el inicio. "
             "Se distribuye bajo licencia MIT.", rotulo="Angular:")
    d.vineta("biblioteca de interfaces de usuario creada por Meta, también bajo licencia MIT. Se enfoca solo en "
             "la capa de vista; el enrutamiento, los formularios y el estado se resuelven con bibliotecas de "
             "terceros que el equipo debe elegir e integrar.", rotulo="React:")
    d.vineta("framework progresivo de código abierto (MIT), de curva de aprendizaje suave, que puede adoptarse "
             "de forma incremental. Su ecosistema es más chico que el de los anteriores.", rotulo="Vue.js:")
    d.tabla(["Alternativa", "Ventajas", "Desventajas"], [
        ["Angular",
         "Estructura y convenciones definidas; TypeScript por defecto (tipado fuerte, menos errores en "
         "cálculos y formularios); herramientas integradas para formularios complejos e interceptores HTTP "
         "(útiles para adjuntar el token JWT); respaldo de Google.",
         "Curva de aprendizaje más pronunciada; más código inicial para pantallas simples; paquetes "
         "resultantes algo más pesados."],
        ["React",
         "Comunidad y oferta de bibliotecas muy amplias; gran flexibilidad; mucha demanda laboral.",
         "Al ser solo una biblioteca de vista, cada equipo arma su propia arquitectura; más decisiones y "
         "riesgo de inconsistencias entre integrantes."],
        ["Vue.js",
         "Sintaxis sencilla; rápida puesta en marcha; buena documentación.",
         "Menor ecosistema empresarial y menos bibliotecas de componentes para paneles de gestión."],
    ], anchos=[70, 221, 200], junta=True)

    # 2.2 Backend
    d.subseccion("2.2 Backend")
    d.parrafo("El backend concentra la lógica de negocio: el motor de cálculo del escandallo (costo de cada plato "
              "a partir de sus ingredientes, rendimientos y mermas), la gestión de proveedores, pedidos, stock y "
              "alertas, y la exposición de una API REST segura para el frontend. Al manejar información "
              "financiera, se valoran el tipado fuerte, la precisión en cálculos decimales y el soporte de "
              "transacciones.")
    d.vineta("Java es un lenguaje compilado y de tipado estático; Spring Boot es el framework más difundido del "
             "ecosistema para construir APIs REST, con módulos maduros de acceso a datos (Spring Data JPA, "
             "conexión JDBC), seguridad (Spring Security, validación de tokens JWT) y tareas programadas. Spring "
             "Boot se publica bajo licencia Apache 2.0.", rotulo="Java con Spring Boot:")
    d.vineta("permite usar TypeScript también en el servidor, compartiendo lenguaje con el frontend. NestJS "
             "propone una estructura modular inspirada en Angular.", rotulo="Node.js con NestJS:")
    d.vineta("framework de Python, liviano y muy rápido de programar; es el que se utilizó en el prototipo de "
             "demostración.", rotulo="Python con FastAPI:")
    d.tabla(["Alternativa", "Ventajas", "Desventajas"], [
        ["Java con Spring Boot",
         "Tipado estático y BigDecimal para cálculos monetarios exactos; manejo de transacciones y seguridad "
         "probado en sistemas financieros; amplia documentación; conocimiento previo del equipo por la carrera.",
         "Mayor consumo de memoria al arrancar; más código de configuración que alternativas livianas."],
        ["Node.js con NestJS",
         "Un solo lenguaje en todo el sistema; buen rendimiento en operaciones de entrada y salida.",
         "El tipado de TypeScript no evita errores en tiempo de ejecución; aritmética decimal menos directa "
         "(requiere bibliotecas adicionales)."],
        ["Python con FastAPI",
         "Desarrollo muy rápido; mismo lenguaje que las herramientas de OCR; ya probado en el prototipo.",
         "Tipado dinámico; ecosistema menos estandarizado para aplicaciones de gestión grandes con "
         "transacciones y seguridad."],
    ], anchos=[90, 221, 180], junta=True)

    # 2.3 Base de datos
    d.subseccion("2.3 Base de datos y almacenamiento")
    d.parrafo("La aplicación necesita guardar dos tipos de información: datos estructurados (negocios, usuarios, "
              "proveedores, ingredientes, platos, facturas, pedidos, movimientos de stock, historial de precios y "
              "alertas) y archivos (las imágenes y PDF de los comprobantes cargados). Para los primeros se "
              "evaluaron bases relacionales (SQL) y no relacionales (NoSQL); para los segundos, un almacenamiento "
              "de objetos.")
    d.tabla(["Alternativa", "Tipo", "Ventajas", "Desventajas"], [
        ["PostgreSQL", "Relacional (SQL)",
         "Cumple ACID; tipos numéricos exactos; integridad referencial; código abierto (PostgreSQL License); "
         "ofrecido como servicio administrado por Supabase.",
         "Requiere diseñar el esquema con anticipación; los cambios de estructura exigen migraciones."],
        ["MySQL", "Relacional (SQL)",
         "Muy difundida y con mucha documentación.",
         "Licencia dual (GPL o comercial) bajo control de Oracle; menos funciones avanzadas que PostgreSQL."],
        ["MongoDB", "Documental (NoSQL)",
         "Esquema flexible; escala horizontalmente con facilidad.",
         "Sin integridad referencial nativa entre colecciones; las relaciones entre platos, ingredientes y "
         "facturas quedan a cargo del código."],
        ["Firebase (Firestore)", "Documental (NoSQL)",
         "Sincronización en tiempo real; autenticación integrada.",
         "Consultas y agregaciones limitadas para reportes; dependencia fuerte de un único proveedor; costo "
         "por lectura difícil de prever."],
    ], anchos=[78, 66, 182, 165], junta=True)

    # 2.4 OCR
    d.subseccion("2.4 Reconocimiento óptico de caracteres (OCR)")
    d.parrafo("La digitalización de facturas y remitos de proveedores es el diferencial de **Scandalo** y, a la "
              "vez, su principal riesgo técnico (R1). Las facturas que reciben los locales gastronómicos llegan "
              "en formatos muy variados: PDF generados por sistemas de facturación electrónica, PDF escaneados, "
              "fotos tomadas con el celular, tickets impresos y remitos manuscritos. Se evaluaron motores de "
              "código abierto que se ejecutan en un servidor propio y servicios pagos en la nube.")
    d.tabla(["Alternativa", "Ventajas", "Desventajas"], [
        [[("docTR ", {}), (R.c("doctr"), {"b": False})],
         "Basado en aprendizaje profundo, con detección y reconocimiento de texto en dos etapas; buena "
         "precisión en fotos y documentos con tablas; código abierto (Apache 2.0); se ejecuta en servidor "
         "propio, sin costo por lectura y sin enviar comprobantes a terceros.",
         "Requiere más memoria y CPU que los motores tradicionales; demanda un servicio dedicado."],
        [[("Tesseract ", {}), (R.c("tesseract"), {"b": False})],
         "Motor maduro y liviano; código abierto (Apache 2.0); soporta muchos idiomas.",
         "Menor precisión en fotos con perspectiva, poca luz o tablas; necesita mucho preprocesamiento de "
         "la imagen."],
        ["Servicios en la nube (Google Cloud Vision, AWS Textract)",
         "Alta precisión y extracción de tablas lista para usar.",
         "Costo por página procesado que crece con cada cliente (R4); los comprobantes salen a un tercero, lo "
         "que suma obligaciones de transferencia de datos."],
    ], anchos=[100, 221, 170], junta=True)
    d.parrafo([("Para los PDF que ya traen el texto incorporado (los generados por un sistema de facturación) no "
                "hace falta OCR: el texto se extrae directamente con ", {}),
               ("pdfminer.six", B),
               (", biblioteca de Python de código abierto (licencia MIT)", {}),
               (" " + R.c("pdfminer"), {}),
               (", que es más rápida y exacta que reconocer la imagen.", {})])

    # 2.5 IA
    d.subseccion("2.5 API de inteligencia artificial")
    d.parrafo("El texto que devuelve el OCR es una sucesión de líneas sin estructura. Para convertirlo en datos "
              "útiles (proveedor, ingredientes, cantidades, unidades y precios) y para interpretar los menús de "
              "los locales se necesita un modelo de lenguaje accesible por API. Las opciones evaluadas fueron "
              "DeepSeek, OpenAI (modelos GPT) y Google (modelos Gemini). Las tres ofrecen APIs con cobro por "
              "token y salidas en formato JSON; la diferencia principal para un proyecto de bajo presupuesto es "
              "el precio por millón de tokens y las condiciones de uso de los datos.")
    d.tabla(["Alternativa", "Ventajas", "Desventajas"], [
        ["DeepSeek",
         "Precio por token muy bajo (ver Costos); API compatible con el formato de OpenAI, lo que facilita "
         "cambiar de proveedor; buen desempeño en extracción estructurada.",
         "Datos procesados y almacenados en China y términos regidos por la ley china (ver Responsabilidad "
         "legal); disponibilidad sujeta a la demanda del servicio."],
        ["OpenAI (GPT)",
         "Modelos de referencia del mercado; herramientas maduras.",
         "Precio por token mayor, que impacta directamente en el OPEX variable."],
        ["Google (Gemini)",
         "Integración con el resto de los servicios de Google; plan gratuito con límites.",
         "Precio y límites de uso variables según el modelo; dependencia de otro ecosistema."],
    ], anchos=[80, 221, 190], junta=True)

    # 2.6 Infraestructura
    d.subseccion("2.6 Infraestructura y despliegue")
    d.parrafo("Por último, se evaluó dónde ejecutar la aplicación. La alternativa tradicional es contratar "
              "servidores virtuales en un proveedor de nube general (AWS, Google Cloud o Azure) y administrar "
              "sistema operativo, red, base de datos y certificados. La alternativa elegida por el equipo es "
              "combinar plataformas administradas (PaaS), cada una especializada en una capa: Vercel para el "
              "frontend, Render para los servicios de backend y Supabase para la base de datos, la autenticación "
              "y el almacenamiento.")
    d.tabla(["Alternativa", "Ventajas", "Desventajas"], [
        ["Plataformas administradas (Vercel, Render, Supabase)",
         "Despliegue automático desde el repositorio; certificados HTTPS, copias de seguridad y escalado "
         "incluidos; planes gratuitos o de bajo costo fijo; no requiere un administrador de servidores.",
         "Menor control sobre la configuración; dependencia de tres proveedores; costos que suben por "
         "escalones al crecer."],
        ["Nube general (AWS, Google Cloud, Azure)",
         "Control total y todos los servicios en un mismo proveedor; mayor capacidad de escala.",
         "Exige conocimientos de administración de infraestructura; facturación por uso más difícil de "
         "prever; más tiempo de configuración."],
    ], anchos=[110, 211, 170], junta=True)

    # ------------------------------------------------------------------ 3
    d.seccion("3. Tecnología seleccionada")
    d.parrafo("A partir del análisis anterior, el equipo seleccionó una arquitectura en capas con un frontend "
              "web, un núcleo de negocio en el servidor, un servicio independiente de procesamiento de "
              "documentos y servicios externos de autenticación e inteligencia artificial. El siguiente cuadro "
              "resume la tecnología elegida para cada capa y dónde se despliega, tal como figura en los "
              "diagramas de arquitectura y de despliegue de la propuesta técnica.")
    d.tabla(["Capa", "Tecnología", "Despliegue", "Función"], [
        ["Frontend (interfaz)", "Angular (TypeScript)", "Vercel",
         "Pantallas de carga de comprobantes, recetas, costos, stock, pedidos, alertas y reportes."],
        ["Backend Core", "Java con Spring Boot", "Render",
         "API REST (HTTPS y JWT), motor de cálculo del escandallo y lógica de negocio."],
        ["Procesamiento OCR", "Python con docTR y pdfminer.six", "Render",
         "Lectura de imágenes y PDF de facturas y remitos."],
        ["Base de datos", "PostgreSQL", "Supabase",
         "Datos estructurados de todos los negocios; conexión del backend por JDBC."],
        ["Almacenamiento", "Bucket compatible con S3", "Supabase",
         "Archivos originales de los comprobantes."],
        ["Autenticación", "Supabase Auth (JWT)", "Supabase",
         "Registro, inicio de sesión y emisión de tokens de sesión."],
        ["API de IA", "DeepSeek", "Servicio externo",
         "Validación e interpretación del texto de facturas y remitos, y de los menús."],
        ["Mensajería", "Enlace wa.me de WhatsApp y email transaccional (Brevo, plan gratuito)", "Servicio externo",
         "Envío de pedidos a proveedores por WhatsApp o correo electrónico."],
    ], anchos=[100, 102, 78, 211], junta=True)

    d.subseccion("3.1 Funcionamiento general")
    d.parrafo("El usuario accede desde una computadora o un celular a la interfaz web servida por Vercel. Al "
              "iniciar sesión, Supabase Auth valida sus credenciales y entrega un token JWT que identifica la "
              "sesión; el frontend adjunta ese token en cada solicitud a la API REST del Backend Core, que "
              "verifica la firma del token antes de responder. Toda la comunicación viaja cifrada por HTTPS.")
    d.parrafo("El Backend Core es el único componente que lee y escribe en la base de datos PostgreSQL (por "
              "JDBC). Cuando el usuario sube un comprobante, el backend guarda el archivo en el bucket y "
              "registra una tarea pendiente en la tabla de tareas de OCR. El servicio de Procesamiento OCR toma "
              "las tareas de esa tabla, que funciona como una cola de trabajo: de este modo, la lectura de una "
              "factura, que puede demorar varios segundos, no bloquea la interfaz, y si el servicio OCR se "
              "detiene, las tareas quedan en espera en lugar de perderse.")

    d.subseccion("3.2 Flujo de ingesta de documentos")
    d.parrafo("El diagrama de secuencia de la propuesta técnica define cómo se procesa cada comprobante:")
    for rot, txt in [
        ("Detección del formato:", "el sistema identifica si el archivo es una imagen o un PDF."),
        ("Imagen:", "se procesa con docTR para obtener el texto."),
        ("PDF:", "se detecta si es nativo (con texto incorporado) o un escaneo o foto. Si es nativo, el texto se "
                 "extrae directamente con pdfminer.six; si es un escaneo, se envía a docTR."),
        ("Validación:", "un agente de IA analiza el texto y verifica que se trate efectivamente de una factura o "
                        "un remito."),
        ("Identificación:", "un segundo agente reconoce en el texto el proveedor, los ingredientes, las "
                            "cantidades, las unidades y, si es una factura, los precios, y prepara la consulta "
                            "para la base de datos. Un agente monitor supervisa ambos pasos."),
        ("Actualización:", "los datos se guardan en la base (factura, historial de precios y movimientos de "
                           "stock) previa revisión del usuario, como establece la medida de control de R1."),
    ]:
        d.vineta(txt, rotulo=rot)
    d.parrafo("La revisión humana antes de confirmar los datos, ya prevista en el Análisis de riesgos y en los "
              "Términos y Condiciones, cumple un doble propósito: corrige los errores de lectura del OCR y evita "
              "que un dato mal interpretado por la IA altere el costo de los platos.", destacado=True)

    d.subseccion("3.3 Componentes funcionales y modelo de datos")
    d.parrafo("El diagrama de componentes organiza el sistema en siete módulos internos, que se apoyan en tres "
              "componentes externos (la base de datos, el servicio de OCR e IA y la mensajería):")
    for rot, txt in [
        ("Ingesta de documentos:", "recepción de comprobantes y comunicación con el servicio de OCR e IA."),
        ("Proveedores y Pedidos:", "alta de proveedores, ingredientes que provee cada uno y armado de pedidos."),
        ("Ingredientes (stock, precios):", "costo unitario vigente, stock actual, mínimo y deseado."),
        ("Platos y costeo:", "recetas con cantidades brutas y porcentaje de merma; cálculo del costo, el margen "
                             "y el precio de venta sugerido."),
        ("Alertas y Notificaciones:", "avisos por aumento de precio, margen en riesgo, stock bajo u OCR pendiente."),
        ("Reportes y Dashboard:", "evolución de costos y márgenes para la toma de decisiones."),
        ("Aplicación web:", "la interfaz Angular que consume la API de los módulos anteriores."),
    ]:
        d.vineta(txt, rotulo=rot)
    d.parrafo("El modelo entidad-relación agrupa las tablas en seis áreas: identidad y acceso (usuarios, "
              "negocios y la relación entre ambos con su rol), costeo (ingredientes, platos y sus ítems), compras "
              "y proveedores (proveedores, facturas, historial de precios y la relación proveedor-ingrediente), "
              "inventario y reabastecimiento (pedidos, ítems de pedido y movimientos de stock), notificaciones "
              "(alertas) y procesamiento OCR (tareas). Todas las tablas de negocio llevan el identificador del "
              "negocio al que pertenecen, lo que permite que varios clientes compartan la misma base con sus "
              "datos separados lógicamente (arquitectura multicliente o multitenant), y un usuario puede operar "
              "más de un negocio.")

    d.subseccion("3.4 Conclusión sobre el frontend")
    d.parrafo("Se selecciona **Angular**. Al tratarse de una aplicación de gestión con muchos formularios "
              "(recetas, ingredientes, facturas, pedidos) y validaciones, las herramientas integradas del "
              "framework reducen las decisiones de diseño y mantienen un estilo homogéneo entre los seis "
              "integrantes que programan en paralelo. El uso de TypeScript detecta en tiempo de compilación "
              "errores que, en una aplicación de costos, se traducirían en cifras incorrectas. La interfaz se "
              "construye adaptable a celulares, lo que permite fotografiar las facturas sin desarrollar una "
              "aplicación nativa; si en el futuro se publicara en las tiendas, el mismo código puede empaquetarse "
              f"con herramientas híbridas como Ionic.")
    d.parrafo([("Angular es de código abierto (licencia MIT)", {}), (" " + R.c("angular"), {}),
               (" y se despliega en Vercel como un sitio estático distribuido por su red de contenidos, con "
                "certificado HTTPS incluido.", {})])

    d.subseccion("3.5 Conclusión sobre el backend")
    d.parrafo([("Se selecciona ", {}), ("Java con Spring Boot", B),
               (" para el Backend Core. El cálculo de costos y márgenes requiere exactitud decimal (Java ofrece "
                "BigDecimal), y la carga de una factura actualiza en una misma operación el historial de precios, "
                "el stock y el costo de los platos afectados, algo que el manejo de transacciones de Spring "
                "resuelve de forma confiable. Spring Security valida la firma de los tokens emitidos por Supabase "
                "y asegura que cada usuario acceda solo a los negocios que tiene asignados. Spring Boot se "
                "distribuye bajo licencia Apache 2.0", {}),
               (" " + R.c("spring"), {}), (".", {})])
    d.parrafo("El procesamiento de documentos, en cambio, se implementa como un servicio separado en **Python**, "
              "porque las bibliotecas de OCR y de extracción de PDF del ecosistema Python (docTR y pdfminer.six) "
              "no tienen equivalentes de la misma calidad en Java. Separar ambos servicios tiene además una "
              "ventaja operativa: el OCR es la tarea que más memoria consume, y aislarlo evita que una lectura "
              "pesada afecte la respuesta del resto de la aplicación. Por eso en Costos se previeron dos "
              "instancias en Render: una de 0,5 CPU y 512 MB para el Backend Core y otra de 1 CPU y 2 GB para el "
              "Procesamiento OCR.")

    d.subseccion("3.6 Conclusión sobre la base de datos")
    d.parrafo(f"Conviene una base de datos SQL cuando rige el "
              "principio ACID (atomicidad, consistencia, aislamiento y durabilidad), recomendado para "
              "aplicaciones comerciales y financieras, y cuando la estructura de datos es estable; una NoSQL, "
              "cuando los datos tienen poca estructura o cambian con mucha frecuencia. **Scandalo** pertenece "
              "claramente al primer grupo: sus datos son financieros, fuertemente relacionados (un plato se "
              "compone de ingredientes, que tienen proveedores, facturas e historial de precios) y su modelo "
              "quedó definido en el diagrama entidad-relación.")
    d.parrafo([("Por eso se selecciona ", {}), ("PostgreSQL", B),
               (", de código abierto (PostgreSQL License)", {}), (" " + R.c("postgresql"), {}),
               (", administrado por ", {}), ("Supabase", B),
               (". Supabase reúne en una sola plataforma la base de datos, la autenticación de usuarios con Supabase "
                "Auth, que emite tokens JWT firmados", {}), (" " + R.c("supa_jwt"), {}),
               (", y el almacenamiento de archivos en buckets compatibles con el protocolo S3", {}),
               (" " + R.c("supa_s3"), {}),
               (", donde se guardan las imágenes y PDF originales de los comprobantes.", {})])
    d.parrafo([("En el plan Pro, Supabase realiza copias de seguridad automáticas diarias de la base de datos y "
                "conserva las de los últimos 7 días", {}), (" " + R.c("supa_backups"), {}),
               (". Esta frecuencia es la que se adopta como medida de control de R3 en el Análisis de riesgos. La "
                "base se aloja en la región de São Paulo (Brasil), la más cercana a los usuarios, lo que reduce la "
                "demora de las consultas; como se señaló en Responsabilidad legal, igual es una transferencia "
                "internacional que la Política de Privacidad informa y el usuario consiente.", {})])

    d.subseccion("3.7 Conclusión sobre el OCR y la IA")
    d.parrafo("Se selecciona **docTR** como motor de OCR y **pdfminer.six** para los PDF nativos. Frente a "
              "Tesseract, docTR ofrece mejor precisión en fotos tomadas con el celular y en documentos con "
              "tablas, que son justamente los casos más frecuentes en las facturas de proveedores gastronómicos; "
              "frente a los servicios pagos en la nube, no tiene costo por lectura y no envía los comprobantes a "
              "un tercero para leerlos. Ambas herramientas son de código abierto, por lo que el costo de la "
              "tecnología OCR calculado en Costos es nulo y solo se paga la instancia de Render que lo ejecuta. "
              "Al estar el servicio separado del backend, puede reemplazarse el motor sin reescribir el resto del "
              "sistema, tal como exige la medida de control de R1.")
    d.parrafo([("Para interpretar el texto y los menús se selecciona la API de ", {}), ("DeepSeek", B),
               (", por su bajo costo por token", {}), (" " + R.c("deepseek_precios"), {}),
               (f" (en Costos se estimaron {usd(r['ia_prod_mes'])} mensuales en producción) y porque su API "
                "sigue el formato de OpenAI, lo que permite migrar a otro proveedor cambiando la configuración si "
                "las condiciones cambian (R4). Como DeepSeek recibe el texto de las facturas y remitos (datos del "
                "proveedor, ingredientes, cantidades y precios) y los menús, ese envío constituye una "
                "transferencia internacional de datos que se informa en la Política de Privacidad y requiere el "
                "consentimiento del cliente. Las imágenes originales de los comprobantes no se envían: a la IA "
                "solo llega el texto ya extraído.", {})])

    d.subseccion("3.8 Seguridad")
    d.parrafo("Las decisiones tecnológicas se alinean con las medidas de control de R2 (seguridad de los datos):")
    for rot, txt in [
        ("Cifrado en tránsito:", "toda comunicación entre el navegador, Vercel, Render, Supabase y DeepSeek se "
                                 "realiza por HTTPS."),
        ("Autenticación delegada:", "las contraseñas las gestiona Supabase Auth; el backend nunca las almacena y "
                                    "solo valida la firma del token JWT."),
        ("Separación por negocio:", "cada consulta del backend se filtra por el negocio del usuario autenticado "
                                    "y por su rol en ese negocio."),
        ("Copias de seguridad:", "diarias y automáticas, con 7 días de retención, en el plan Pro de Supabase."),
        ("Credenciales de servicios:", "las claves de la API de DeepSeek y de la base de datos se guardan como "
                                       "variables de entorno de Render, fuera del código fuente."),
    ]:
        d.vineta(txt, rotulo=rot)

    d.subseccion("3.9 Mensajería")
    d.parrafo("El diagrama de componentes prevé un servicio externo de mensajería para enviar los pedidos a los "
              "proveedores por WhatsApp o por correo electrónico (el canal se registra en cada pedido). Las "
              "alternativas son un enlace de WhatsApp que abre el chat con el pedido ya redactado (sin costo), la "
              "API oficial de WhatsApp Business (con cobro por conversación) y un proveedor de correo "
              "transaccional.")
    d.parrafo([
        ("Se eligió la combinación sin costo. Para WhatsApp se usa la función de clic para chatear: el backend "
         "arma un enlace wa.me con el número del proveedor y el texto del pedido, y al abrirlo el usuario envía "
         "el mensaje desde su propia cuenta", {}), (" " + R.c("whatsapp"), {}),
        (". Para el correo se usa el plan gratuito de un proveedor de email transaccional; se toma como "
         "referencia Brevo, que permite hasta 300 correos por día", {}), (" " + R.c("brevo"), {}),
        (", un volumen suficiente para los pedidos previstos. La API oficial de WhatsApp Business se descartó "
         "porque cobra por conversación y exige un proceso de verificación del negocio que no se justifica en "
         "esta etapa. Así, la mensajería no suma costo al OPEX calculado en Costos, y el proveedor de correo se "
         "incorporó a la Política de Privacidad de Responsabilidad legal, porque recibe la dirección del "
         "proveedor y el detalle del pedido.", {}),
    ])

    # ------------------------------------------------------------------ 4
    d.seccion("4. Conclusión")
    d.parrafo("La tecnología seleccionada para **Scandalo** combina un frontend en Angular desplegado en Vercel, un "
              "núcleo de negocio en Java con Spring Boot y un servicio de procesamiento de documentos en Python "
              "con docTR y pdfminer.six, ambos en Render, y una base PostgreSQL con autenticación y almacenamiento "
              "de comprobantes en Supabase, complementados por la API de DeepSeek para interpretar facturas, "
              "remitos y menús.")
    d.parrafo("La elección es coherente con las etapas anteriores. Responde al problema central definido en "
              "Objetivos, porque automatiza la carga de comprobantes y el cálculo de costos y márgenes por "
              "plato. Se apoya en herramientas de código abierto y plataformas administradas, lo que mantiene el "
              "costo de infraestructura en los valores calculados en Costos y permite trabajar de forma remota, "
              "como se definió en Localización. Incorpora las medidas de control del Análisis de riesgos: "
              "revisión humana y servicio OCR reemplazable (R1), cifrado, autenticación delegada y separación "
              "por negocio (R2), copias de seguridad diarias (R3) y una API de IA intercambiable (R4). Por "
              "último, identifica qué datos salen del país y hacia qué proveedores, información que alimenta la "
              "Política de Privacidad de Responsabilidad legal.")
    d.parrafo("La base de datos se aloja en la región de São Paulo. Durante el desarrollo se usan los planes gratuitos "
              "de Vercel, Render y Supabase, y los pagos se contratan al salir a producción. El "
              "detalle de los requisitos, los diagramas de diseño y el plan de pruebas se desarrollarán en la "
              "segunda parte del proyecto (Dominio y requerimientos, Diseño y Arquitectura).")
    d.referencias(R.lista())
    return d
