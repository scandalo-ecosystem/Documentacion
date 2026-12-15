"""Supuestos técnicos - Scandalo (documento interno para que el equipo los evalúe, 2026-12-14).

No es una etapa del proyecto ni entra en el documento integrador. Reúne, en lenguaje simple, las decisiones y los
supuestos técnicos tomados en Tecnología, Costos, Dominio y requerimientos, Diseño y Arquitectura, para que los
integrantes con más experiencia técnica los revisen. Cada fila tiene una columna vacía para la respuesta.
Fuente de los datos: los "Decisiones - <Etapa>.md" y costos_datos.py (las cifras se toman de ahí).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import costos_datos as D  # noqa: E402
from costos_datos import num, usd  # noqa: E402

ETAPA = "Supuestos técnicos"
CARPETA = "Revisión del equipo"
ARCHIVO = "Supuestos técnicos - Scandalo"

ENC = ["N.º", "Supuesto", "Por qué se eligió", "Si no se cumple o se cambia", "Respuesta"]
ANCHOS = [7, 31, 26, 22, 14]


def _md(texto):
    """Negrita con **…** dentro de un texto."""
    if "**" not in texto:
        return texto
    return [(t, {"b": True} if i % 2 else {}) for i, t in enumerate(texto.split("**")) if t]


def construir(DocScandalo):
    r = D.calcular()
    d = DocScandalo(etapa=ETAPA)
    _parrafo, _vineta = d.parrafo, d.vineta
    d.parrafo = lambda c, **kw: _parrafo(_md(c) if isinstance(c, str) else c, **kw)
    d.vineta = lambda c, **kw: _vineta(_md(c) if isinstance(c, str) else c, **kw)

    def bloque(titulo, intro, filas, prefijo):
        d.seccion(titulo)
        d.parrafo(intro)
        d.tabla(ENC, [[f"{prefijo}-{i:02d}", _md(s), p, c, ""] for i, (s, p, c) in enumerate(filas, 1)], ANCHOS)

    # 1 -------------------------------------------------------------
    d.seccion("1. Para qué es este documento")
    d.parrafo("Para documentar **Scandalo** tomamos muchas decisiones técnicas: qué lenguajes usar, dónde alojar "
              "la aplicación, cuánto tarda en leer una factura, cómo se guardan los datos. Algunas salieron de la "
              "propuesta técnica del equipo y otras se propusieron al escribir cada etapa. Este documento las reúne "
              "en un solo lugar para que las revisen quienes tienen más experiencia técnica.")
    d.parrafo("La cátedra puede preguntar por cualquiera de estas decisiones y, además, son las que va a seguir la "
              "IA que programe el sistema (carpeta «Prompt desarrollo»). Conviene que todo el equipo esté de "
              "acuerdo y pueda defenderlas antes de empezar a programar.")
    d.subseccion("1.1 Cómo responder")
    d.parrafo("Cada supuesto tiene un número (por ejemplo, T-03) y una columna «Respuesta» vacía. Completarla con "
              "una de estas opciones:")
    d.vineta("el supuesto es razonable y se deja como está.", rotulo="OK:")
    d.vineta("hay que cambiarlo; anotar el valor o la alternativa que proponen.", rotulo="Cambiar:")
    d.vineta("no están seguros; anotar la duda para hablarla en la reunión.", rotulo="Duda:")
    d.parrafo("También pueden responder por mensaje con el número y la opción, por ejemplo «T-05: Cambiar, 1 GB». "
              "Un cambio puede mover cifras de otras etapas (Costos, Inversión, Rentabilidad): la última columna de "
              "cada tabla indica qué se vería afectado.")
    d.subseccion("1.2 Por dónde empezar")
    d.parrafo("Si hay poco tiempo, conviene revisar primero la sección 9, que reúne las preguntas donde un error "
              "sería más visible o cambiaría más cifras.", destacado=True)

    # 2 -------------------------------------------------------------
    bloque("2. Tecnologías elegidas",
           "Las tecnologías salen de la propuesta técnica del equipo; el prototipo (FastAPI y SQLite) fue solo una "
           "demostración y no se usa como base.",
           [("Aplicación web en **Angular** (TypeScript), adaptable a computadora y celular. Sin aplicación nativa.",
             "Framework completo para formularios y validaciones; el celular usa la cámara desde el navegador.",
             "Con React o Vue cambian Tecnología, Arquitectura y las pruebas (Vitest). Sin impacto en costos."),
            ("Backend en **Java con Spring Boot**, API REST con HTTPS y tokens JWT.",
             "BigDecimal para montos, transacciones y Spring Security.",
             "Con Node.js o Python cambian Tecnología, Diseño y Arquitectura."),
            ("Acceso a la base con **JDBC** (consultas SQL escritas a mano), no con JPA/Hibernate.",
             "Control total del SQL; la cola usa SKIP LOCKED.",
             "Con JPA cambia el patrón Repositorio de Diseño; más código generado, menos SQL."),
            ("**Servicio OCR aparte, en Python**, que toma tareas de una cola guardada en la base.",
             "Las bibliotecas de OCR son de Python; aísla el consumo de memoria del backend.",
             "Si el OCR va dentro del backend, desaparece una instancia de Render (USD 25 por mes)."),
            ("Base de datos **PostgreSQL en Supabase**, con almacenamiento de archivos compatible con S3 y "
             "Supabase Auth para el ingreso.",
             "Datos financieros y relacionales; un solo proveedor resuelve base, archivos e ingreso.",
             "Con otro proveedor cambian Costos (USD 25 por mes), Arquitectura y Responsabilidad legal."),
            ("**Un solo sistema para todos los negocios**: cada tabla tiene la columna negocio_id y el backend "
             "filtra por ella.",
             "Un solo proyecto de Supabase alcanza para 200 locales.",
             "Una base por negocio multiplica costos y complica las actualizaciones."),
            ("Mensajería con proveedores por **enlace wa.me de WhatsApp** (el usuario envía desde su cuenta) y "
             "**correo transaccional gratuito** (Brevo, 300 correos por día).",
             "Costo cero; alcanza para el volumen de pedidos.",
             "La API de WhatsApp Business cobra por conversación y pide verificar el negocio."),
            ], "T")

    # 3 -------------------------------------------------------------
    bloque("3. Lectura de comprobantes (OCR e IA)",
           "Es la función central del producto y el riesgo R1 del Análisis de riesgos.",
           [("OCR con **docTR** para fotos y PDF escaneados, y **pdfminer.six** para PDF con texto. Ambos de código "
             "abierto y sin costo por lectura.",
             "Mejor precisión que Tesseract en fotos y tablas; los comprobantes no salen a un tercero para el OCR.",
             "Un OCR pago (Google Vision, AWS Textract) suma un costo por lectura en Costos."),
            ("docTR corre **en CPU**, sin placa de video, en una instancia de **1 CPU y 2 GB** de Render.",
             "Es la instancia presupuestada en Costos.",
             "Si no alcanza, hay que pasar a una instancia mayor: sube el OPEX."),
            ("La IA es **DeepSeek** (modelo deepseek-flash). Valida que el archivo sea una factura o un remito, "
             "identifica proveedor, insumos, cantidades y precios, e interpreta menús.",
             "Costo por token muy bajo; API compatible con OpenAI, lo que permite cambiar de proveedor (R4).",
             "Con OpenAI o Gemini sube el costo de IA y cambia Responsabilidad legal."),
            ("A la IA solo se le manda el **texto** ya leído, nunca la imagen del comprobante.",
             "Minimiza los datos que viajan a China.",
             "Mandar la imagen mejoraría la lectura, pero cambia Responsabilidad legal."),
            (f"Cada comprobante consume unos **2.000 tokens** de IA (1.500 de entrada y 500 de salida), más un 10% "
             f"por los menús.",
             "Estimación del equipo para una factura típica.",
             f"Hoy la IA cuesta {usd(r['ia_prod_mes'])} por mes con 100 locales; aun duplicando los tokens, el "
             "impacto es mínimo."),
            ("Cada local carga **60 comprobantes por mes** (unos 3 por día hábil).",
             "Estimación del equipo.",
             "Más comprobantes suben el uso de IA y de la instancia OCR."),
            ("Una tarea fallida se **reintenta hasta 3 veces**; después queda como error y el usuario la carga a mano.",
             "Evita repetir sin fin una lectura que no funciona.",
             "Solo cambia Diseño (TAREAS_OCR)."),
            ], "O")

    # 4 -------------------------------------------------------------
    bloque("4. Infraestructura y costos técnicos",
           f"Los precios son los de Costos, en dólares, al tipo de cambio de ${num(D.TC, 0)}. En producción, la "
           f"infraestructura cuesta {usd(r['infra_mes'])} por mes.",
           [("Frontend en **Vercel Pro** (USD 20 por mes).",
             "Despliegue simple de Angular; certificado SSL incluido.",
             "Cambia Costos."),
            ("Backend en **Render**, instancia de **0,5 CPU y 512 MB** (USD 7 por mes), como imagen Docker.",
             "Es la instancia más chica que admite un servicio Java; Render no tiene Java nativo.",
             "Spring Boot puede necesitar más memoria: la instancia siguiente sube el OPEX."),
            ("Servicio OCR en Render como **servicio en segundo plano** de 1 CPU y 2 GB (USD 25 por mes), más el "
             "plan Pro de Render (USD 25 por mes).",
             "No recibe tráfico de Internet; solo procesa la cola.",
             "Cambia Costos y Arquitectura."),
            ("**Supabase Pro** (USD 25 por mes): 8 GB de base, 100 GB de archivos, copias de seguridad diarias con "
             "7 días de retención.",
             "Alcanza para 200 locales; las copias controlan el riesgo R3.",
             "Copias cada pocas horas (PITR) son un adicional pago."),
            ("**Planes gratuitos** de Vercel, Render y Supabase durante los 5 meses de desarrollo; pagos solo en "
             "producción.",
             "Sin clientes no hace falta pagar.",
             "Con planes pagos desde el inicio, el CAPEX pasa de USD 33,33 a USD 543,33."),
            ("Los servicios gratuitos de Render **se suspenden a los 15 minutos** sin uso; el backend despierta al "
             "servicio OCR al crear una tarea.",
             "Es la limitación del plan gratuito.",
             "Los tiempos de lectura solo se miden con planes pagos."),
            ("Los costos fijos de infraestructura **no cambian en los 5 años**, aun con 200 locales.",
             "Simplificación de Rentabilidad.",
             "Con más de 100 locales quizás haga falta una instancia OCR mayor: bajaría el VAN."),
            ("La base de datos y los archivos están en la región de **São Paulo** de Supabase.",
             "Es la región más cercana a la Argentina: menos demora en cada consulta.",
             "Otra región (por ejemplo, Estados Unidos) suma demora y cambia la transferencia internacional de "
             "datos en Responsabilidad legal."),
            ("Durante el desarrollo, el backend y el servicio OCR **entran en las instancias gratuitas de Render**, "
             "de **512 MB y 0,1 CPU**.",
             "Es lo que permite el CAPEX de USD 33,33 (planes gratuitos en desarrollo).",
             "docTR y Spring Boot pueden no entrar en 512 MB: habría que correr el OCR en la computadora de un "
             "integrante durante el desarrollo o pagar una instancia, lo que sube el CAPEX."),
            ("El backend y el servicio OCR corren en Render **en Estados Unidos** (Render no tiene región en "
             "Sudamérica), y la base está en São Paulo. La documentación no fija la región de Render.",
             "Se propone la región del este de Estados Unidos, la más cercana a São Paulo.",
             "Cada consulta a la base suma la demora del viaje entre los dos continentes: puede poner en riesgo "
             "las pantallas en menos de 2 segundos (R-01) si una pantalla hace muchas consultas."),
            ], "I")

    # 5 -------------------------------------------------------------
    bloque("5. Seguridad y cuentas",
           "Corresponden al módulo Seguridad y cuentas (SG) y al riesgo R2.",
           [("Ingreso con **correo y contraseña o con Google**, a través de Supabase Auth.",
             "Menos fricción para el usuario; Supabase lo trae resuelto.",
             "Solo correo simplifica, pero empeora la experiencia."),
            ("El ingreso con correo pasa por el backend (POST /auth/ingresar), que cuenta los intentos en la "
             "tabla INTENTOS_INGRESO y **bloquea 15 minutos al quinto fallido**.",
             "Supabase solo limita por dirección IP; el control por cuenta de Supabase existe en planes más caros.",
             "Bloquear solo por IP es más simple, pero no cumple el requisito SG-3.1."),
            ("**Row Level Security activado sin políticas** en todas las tablas; el backend usa un rol propio que lo "
             "saltea.",
             "Así nadie puede leer la base con la clave pública de Supabase; el aislamiento entre negocios lo hace "
             "el backend.",
             "Con políticas por negocio hay una segunda barrera, pero más trabajo y más pruebas."),
            ("Los correos de verificación y recuperación salen por **Brevo**, no por el correo de Supabase.",
             "El correo incluido en Supabase admite 2 mensajes por hora y no es para producción.",
             "Sin un servidor de correo propio, el registro no funciona con usuarios reales."),
            ("Roles **Dueño, Encargado y Cocinero**; hasta **5 usuarios** por negocio en el plan avanzado.",
             "Refleja cómo se reparte el trabajo en un local.",
             "Cambia Dominio, Diseño y el Manual."),
            ("Los planes se distinguen **por funciones**: el backend habilita pedidos, stock, reportes históricos, "
             "Excel y usuarios adicionales solo en el plan avanzado.",
             "Precio simple de explicar (USD 20 y USD 40).",
             "Planes por cantidad de comprobantes obligan a medir el uso y cambian Rentabilidad."),
            ("El **cobro de la suscripción queda fuera de la aplicación**: no hay pasarela de pago integrada.",
             "Simplifica el alcance; queda como requisito futuro.",
             "Integrar un cobro (por ejemplo, Mercado Pago) suma desarrollo, comisiones en Costos y requisitos de "
             "Responsabilidad legal."),
            ], "S")

    # 6 -------------------------------------------------------------
    bloque("6. Datos y diseño",
           "El modelo de datos tiene 20 tablas: las 15 de la propuesta técnica, 4 que se agregaron en Diseño y "
           "INTENTOS_INGRESO de Arquitectura.",
           [("La tabla FACTURAS pasa a llamarse **COMPROBANTES**, con tipo FACTURA o REMITO.",
             "Los dos tienen la misma estructura.",
             "Dos tablas separadas duplican código y consultas."),
            ("Se agregan INVITACIONES, COMPROBANTE_ITEMS, VENTAS e HISTORIAL_COSTOS_PLATO, y la columna "
             "precio_carta en PLATOS.",
             "Cada requisito funcional necesita dónde guardarse.",
             "Sin precio_carta no hay margen real ni alerta de margen."),
            ("Montos en numeric(14,2), cantidades en numeric(12,3), identificadores uuid y valores cerrados "
             "como texto con CHECK (no tipos enum).",
             "Sin errores de redondeo; agregar un valor no obliga a migrar el tipo.",
             "Solo cambia Diseño."),
            ("La cola de lectura usa SELECT … FOR UPDATE SKIP LOCKED sobre TAREAS_OCR, sin un servicio de colas "
             "externo.",
             "Costo cero; PostgreSQL lo documenta para colas.",
             "Un servicio de colas (por ejemplo, Redis) suma un costo mensual."),
            ("Patrones: capas en el backend, DTO, Repositorio, **Estrategia** (elegir el lector de OCR), "
             "**Adaptador** (IA y mensajería) y **Observador** (recalcular platos y alertas al cambiar un costo).",
             "Permiten cambiar de proveedor sin tocar el resto.",
             "Solo cambia Diseño."),
            ("Un comprobante no se borra: se **anula**, y el costo de los insumos vuelve al anterior.",
             "Trazabilidad de los cambios de precios.",
             "Borrar pierde el historial."),
            ("Fórmulas: precio sugerido = costo por porción ÷ (1 − margen objetivo); margen real = (precio de carta "
             "− costo) ÷ precio de carta.",
             "El margen sobre el precio de venta es el que usa la gastronomía.",
             "Con margen sobre el costo (markup) cambian Dominio, pantallas y Manual."),
            ("Un **usuario puede pertenecer a varios negocios**, con un rol en cada uno (tabla USUARIO_NEGOCIOS).",
             "Un dueño con dos locales usa una sola cuenta.",
             "Un negocio por cuenta simplifica, pero obliga a crear cuentas duplicadas."),
            ("Un comprobante repetido se detecta con un índice único (negocio, proveedor, tipo y número) **solo "
             "entre los confirmados**.",
             "Permite subir dos veces el mismo archivo por error sin bloquear la carga; el aviso llega al confirmar.",
             "Solo cambia Diseño."),
            ("API REST con **15 recursos principales**, uno por grupo de casos de uso.",
             "Coincide con los módulos de Dominio y simplifica las pruebas con Postman.",
             "Con GraphQL cambian Arquitectura y las pruebas."),
            ], "D")

    # 7 -------------------------------------------------------------
    bloque("7. Requisitos medibles",
           "Son los valores de los requisitos no funcionales y de los límites de Dominio. Se miden con el plan de "
           "pruebas de Arquitectura.",
           [("Las pantallas responden en **menos de 2 segundos** en el 95% de los casos.",
             "Valor habitual para aplicaciones web.",
             "Cambia Dominio y Arquitectura."),
            ("Recalcular **200 platos en menos de 5 segundos** cuando cambia un precio.",
             "Un local mediano tiene menos de 200 platos.",
             "Cambia Dominio y Arquitectura."),
            ("El **90% de los comprobantes** queda listo para revisar en **menos de 60 segundos**.",
             "El usuario espera mientras carga otros papeles.",
             "Depende de la instancia OCR (O-02)."),
            ("El OCR lee bien el **90% de los campos**.",
             "Lo que falta lo corrige el usuario en la revisión.",
             "Un valor menor obliga a revisar más a mano."),
            ("**99% de disponibilidad** (unas 7 horas sin servicio por mes como máximo).",
             "Lo que permiten los servicios gestionados.",
             "Un valor mayor necesita redundancia y sube los costos."),
            ("Comprobantes en JPG, PNG o PDF de **hasta 10 MB**, con **hasta 10 archivos** por carga.",
             "Una foto de celular pesa menos de 10 MB.",
             "Solo cambia Dominio."),
            ("Alertas de aumento de precio desde el **5%** (Alta desde el 15%) y de margen a más de 10 puntos bajo "
             "el objetivo.",
             "Con una inflación de 2 a 3% mensual, 5% ya es un aumento fuera de lo normal.",
             "Cambia Dominio, las pantallas de Figma y el Manual."),
            ("Los reportes se exportan a **Excel** (plan avanzado).",
             "Es la herramienta que hoy usan los locales.",
             "PDF o CSV cambian Dominio y el Manual."),
            ], "R")

    # 8 -------------------------------------------------------------
    bloque("8. Pruebas y despliegue",
           "Corresponden al plan de pruebas y al diagrama de despliegue de Arquitectura.",
           [("Una herramienta por capa: **JUnit y Mockito** (backend), **pytest** (OCR), **Vitest** (web), "
             "**Postman** (API) y **Playwright** (punta a punta).",
             "Herramientas estándar de cada lenguaje; Vitest es el que trae hoy Angular.",
             "Solo cambia Arquitectura."),
            ("**Al menos 80%** del código del modelo de dominio y de los servicios cubierto por pruebas.",
             "Valor habitual.",
             "Solo cambia Arquitectura."),
            ("Integración continua con **GitHub Actions** en la organización scandalo-ecosystem, dentro del plan "
             "gratuito (USD 12 por mes de cómputo, unos 2.000 minutos).",
             "El equipo ya usa GitHub.",
             "Si no alcanza, se paga el excedente o se corren menos pruebas en cada cambio."),
            ("Un **lote de 50 comprobantes reales** de al menos 5 proveedores para medir precisión y tiempos.",
             "Cantidad que se puede juntar durante la construcción.",
             "Con menos comprobantes la medición es poco confiable."),
            ("Tres entornos: local, desarrollo (planes gratuitos) y producción (planes pagos).",
             "Igual que Costos.",
             "Solo cambia Arquitectura."),
            ], "P")

    # 9 -------------------------------------------------------------
    d.seccion("9. Preguntas para revisar primero")
    d.parrafo("Estas son las dudas donde un supuesto equivocado sería más fácil de detectar por la cátedra o "
              "cambiaría más cifras. Conviene responderlas aunque no se revise el resto.")
    for rot, txt in [
        ("Memoria del backend (I-02):", "¿alcanza una instancia de 512 MB para Spring Boot en Docker con el "
                                        "tráfico de 200 locales, o hay que presupuestar la siguiente?"),
        ("docTR en CPU (O-02, R-03 e I-09):", "¿puede leer una foto de factura en menos de 60 segundos con 1 CPU y 2 "
                                        "GB, con el modelo cargado en memoria? ¿Y entra en la instancia gratuita de desarrollo (I-09)?"),
        ("Tokens por comprobante (O-05):", "¿2.000 tokens por factura es razonable para el texto de una factura "
                                           "con 10 a 20 renglones y la respuesta en JSON?"),
        ("JDBC o JPA (T-03):", "¿el equipo prefiere escribir el SQL a mano o usar JPA/Hibernate? Influye en "
                               "cuánto código hay que escribir."),
        ("Angular (T-01):", "¿el equipo maneja Angular, o sería más realista React?"),
        ("Ingreso por el backend (S-02):", "¿se justifica pasar el ingreso con correo por el backend para "
                                           "bloquear por cuenta, o alcanza con el límite por IP de Supabase?"),
        ("Regiones (I-08 e I-10):", "¿conviene dejar la base en São Paulo, cerca de los usuarios, o en Estados "
                                    "Unidos, cerca del backend? ¿O hay que agrupar consultas para que la "
                                    "distancia no se note?"),
        ("DeepSeek (O-03 y O-04):", "¿es aceptable mandar a China el texto de las facturas, con la razón social "
                                    "y el CUIT de los proveedores, o conviene otro proveedor de IA?"),
    ]:
        d.vineta(txt, rotulo=rot)

    # 10 ------------------------------------------------------------
    d.seccion("10. Conclusión")
    d.parrafo("Casi todos los supuestos de este documento ya están escritos en las etapas y fueron confirmados al "
              "documentarlas; I-09 e I-10 surgieron al preparar el desarrollo y todavía no figuran en ninguna etapa. "
              "Varios son estimaciones que nadie del equipo midió. Con las respuestas, se "
              "corrigen las etapas afectadas, se regeneran los documentos y el documento integrador, y se registra "
              "cada cambio en los archivos de decisiones. Si todos quedan en «OK», el proyecto puede presentarse "
              "con la seguridad de que el equipo respalda cada decisión técnica.")
    return d
