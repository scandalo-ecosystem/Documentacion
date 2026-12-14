"""Responsabilidad legal - Scandalo. Basado en las diapositivas de cátedra
(Presentaciones y Diapositivas/Responsabilidad legal.pdf: Ley 25.326 y Ley 26.388)."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from referencias import Citador  # noqa: E402

ETAPA = "Responsabilidad Legal"
CARPETA = "Parte 1/1.9 Responsabilidad legal"
ARCHIVO = "Responsabilidad legal - Scandalo"



def construir(DocScandalo):
    d = DocScandalo(etapa="Responsabilidad Legal")
    R = Citador(letras={"aaip_responsable": "a", "aaip_base": "b", "aaip": "c"})
    B = {"b": True}

    # ------------------------------------------------------------------ 1
    d.seccion("1. Introducción")
    d.parrafo("A partir del uso generalizado de los sistemas informáticos y de las redes masivas surgieron "
              "controversias jurídicas que no admiten soluciones clásicas: cómo caracterizar los hechos que "
              "ocurren en Internet, dónde se producen (qué ley se aplica y qué tribunal es competente) y cuándo. "
              "Por eso, todo proyecto de software debe considerar tanto las normas específicas dictadas para el "
              "entorno digital como la interpretación de las normas generales aplicadas a estas nuevas "
              "situaciones, como plantea el material de la cátedra.")
    d.parrafo([
        ("En el caso de ", {}), ("Scandalo", B),
        (", la responsabilidad legal es especialmente relevante porque la aplicación almacena información que "
         "los locales gastronómicos consideran crítica: los comprobantes de compra a sus proveedores, sus "
         "recetas, sus costos y sus márgenes de ganancia. Una filtración no solo afectaría a los clientes, sino "
         "que comprometería la confianza en el producto, tal como se advirtió en el riesgo R2 (vulnerabilidades "
         "de seguridad de datos) del Análisis de riesgos.", {}),
    ])
    d.parrafo("En esta etapa se identifica el marco jurídico aplicable, se definen los tipos de licenciamiento y "
              "los contratos de servicio que intervienen, y se propone un modelo resumido de Términos y "
              "Condiciones y de Política de Privacidad. El titular del servicio será la sociedad de hecho "
              "integrada por los seis miembros del equipo, definida en la etapa de Costos.")

    # ------------------------------------------------------------------ 2
    d.seccion("2. Marco jurídico y leyes aplicables")

    d.subseccion("2.1 Protección de datos personales (Ley 25.326)")
    d.parrafo([
        ("La ", {}),
        ("Ley 25.326 de Protección de los Datos Personales", {"b": True}), (" " + R.n("ley25326"), {}),
        (" (hábeas data), sancionada el 4 de octubre de 2000 y reglamentada por el ", {}),
        ("Decreto 1558/2001 " + R.n("dec1558"), {}),
        (", protege a las personas físicas o jurídicas cuando sus datos se usan sin su consentimiento. Su "
         "autoridad de aplicación es la Agencia de Acceso a la Información Pública (AAIP). La ley sigue vigente: "
         "existen proyectos de reforma en el Congreso, pero ninguno fue aprobado", {}),
        (" " + R.c("iapp"), {}),
        (". A continuación se detallan los datos que maneja Scandalo y cómo los alcanza la ley:", {}),
    ])
    d.tabla(
        ["Dato", "Titular", "Finalidad en Scandalo", "¿Dato personal?"],
        [
            ["Cuenta de usuario (nombre, correo electrónico, contraseña; con Google, nombre, correo y foto de perfil)",
             "Dueño, encargado o cocinero del local",
             "Acceso y autenticación (Supabase Auth, con correo o con cuenta de Google)", "Sí"],
            ["Datos del proveedor que figuran en las facturas (razón social, CUIT, domicilio)", "Proveedor del local",
             "Identificar el origen de cada precio de insumo (el texto se envía a la IA para interpretarlo)", "Sí (la ley alcanza también a personas jurídicas)"],
            ["Insumos, precios, recetas, costos y márgenes", "Local gastronómico",
             "Escandallo, costo base y precio sugerido", "No; es información comercial confidencial"],
            ["Menús del local", "Local gastronómico", "Sugerir escandallos mediante IA", "No"],
        ],
        anchos=[150, 95, 140, 106], junta=True,
    )
    d.parrafo("Scandalo no registra datos sensibles (origen racial o étnico, opiniones políticas, convicciones "
              "religiosas, afiliación sindical, salud o vida sexual), por lo que no le alcanzan las "
              "restricciones especiales que la ley impone sobre ellos. Las obligaciones que sí se aplican son:")
    for rot, txt in [
        ("Consentimiento e información (arts. 5 y 6):",
         "el usuario debe aceptar de forma expresa la Política de Privacidad al registrarse, conociendo la "
         "finalidad de los datos, quién los recibe y cómo ejercer sus derechos. Los datos de proveedores se "
         "tratan en el marco de una relación contractual, supuesto en el que la ley no exige un consentimiento "
         "adicional."),
        ("Seguridad y confidencialidad (arts. 9 y 10):",
         "deben adoptarse medidas técnicas y organizativas que eviten la adulteración, pérdida o consulta no "
         "autorizada de los datos. Las medidas ya previstas para R2 (cifrado de credenciales, aislamiento de los "
         "datos por cliente y auditorías de código) cumplen esta función."),
        ("Derechos del titular (arts. 14 y 16):",
         "el acceso a los datos debe responderse dentro de los diez días corridos y la rectificación, "
         "actualización o supresión dentro de los cinco días hábiles. La aplicación incluirá en su perfil la "
         "opción de descargar, corregir y eliminar la cuenta."),
        ("Prestación de servicios informatizados (art. 25):",
         "respecto de los datos de proveedores, Scandalo actúa por cuenta de cada local. Por eso no puede "
         "usarlos con otro fin ni cederlos, y debe destruirlos cuando el cliente da de baja el servicio."),
        ("Registro de bases de datos (art. 21):",
         "la inscripción es obligatoria para las bases privadas destinadas a dar informes, que no es el caso de "
         "Scandalo. Aun así, se propone inscribir la base en el Registro Nacional de Bases de Datos de la AAIP "
         "como buena práctica. El trámite se realiza a distancia, en la plataforma Trámites a Distancia con "
         "clave fiscal, en dos pasos: primero se inscribe al responsable, adjuntando el contrato de la sociedad, y "
         "después la base. Los dos son gratuitos y la inscripción no vence; solo hay que actualizarla si cambian "
         "los datos declarados"),
    ]:
        if rot.startswith("Registro"):
            d.vineta([(txt, {}), (" " + R.c("aaip_responsable", "aaip_base", "aaip"), {}), (".", {})], rotulo=rot)
        else:
            d.vineta(txt, rotulo=rot)

    d.parrafo([
        ("Un punto que requiere atención especial es la ", {}),
        ("transferencia internacional", B),
        (" (art. 12). La ley prohíbe transferir datos personales a países que no ofrezcan un nivel de protección "
         "adecuado, aunque el decreto reglamentario admite la transferencia cuando el titular la consiente "
         "expresamente. Los servicios elegidos en la etapa de Costos alojan la información fuera del país: "
         "Supabase permite elegir la región de la base de datos (entre ellas, São Paulo)", {}),
        (" " + R.c("supa_regiones"), {}),
        (", y se eligió esa región por ser la más cercana a los usuarios. Aun así, la información queda alojada "
         "en Brasil, por lo que la Política de Privacidad incluirá el consentimiento "
         "expreso para la transferencia. En cuanto a la API de DeepSeek, su política indica que procesa y "
         "almacena la información en la República Popular China", {}),
        (" " + R.c("deepseek_priv"), {}),
        (". Según el flujo definido en la etapa de Tecnología, a la IA se le envía el texto extraído de las "
         "facturas y remitos (que incluye razón social, CUIT y domicilio del proveedor) y los menús. Como medida "
         "de diseño, nunca se le envían las imágenes originales de los comprobantes ni los datos de las cuentas "
         "de usuario. El tratamiento de los datos del proveedor no requiere su consentimiento, porque se limitan "
         "a nombre, identificación tributaria y domicilio (art. 5, inc. 2, c), pero su envío a China es una "
         "transferencia internacional: la Política de Privacidad la informa y el cliente la consiente "
         "expresamente al aceptarla. Por tratarse de datos de terceros, este punto queda sujeto a la revisión "
         "de un abogado.", {}),
    ])
    d.parrafo("El incumplimiento de la ley puede derivar en apercibimiento, suspensión, multa, clausura o "
              "cancelación de la base de datos (art. 31), además de la responsabilidad civil por los daños "
              "causados.")

    d.subseccion("2.2 Delitos informáticos (Ley 26.388)")
    d.parrafo([
        ("La ", {}),
        ("Ley 26.388", {"b": True}), (" " + R.n("ley26388"), {}),
        (", sancionada el 4 de junio de 2008, incorporó los delitos informáticos al Código Penal. Para Scandalo "
         "cumple un doble papel: protege a la plataforma frente a ataques y, a la vez, fija límites a la conducta "
         "del propio equipo. Las figuras más relevantes son:", {}),
    ])
    for rot, txt in [
        ("Contra la libertad:",
         "el acceso ilegítimo a un sistema o dato informático de acceso restringido y a bancos de datos "
         "personales. Encuadra un eventual ingreso no autorizado a las cuentas de los locales y obliga al equipo "
         "a acceder a los datos de los clientes solo cuando lo requiera el soporte técnico."),
        ("Contra la propiedad:",
         "el daño informático (alterar, destruir o inutilizar datos o sistemas, o introducir programas "
         "destinados a causar daños) y la defraudación mediante manipulación informática. Encuadra ataques que "
         "borren o alteren las recetas y los precios de los clientes."),
        ("Contra la seguridad pública:",
         "entorpecer las comunicaciones electrónicas, como un ataque de denegación de servicio que provoque la "
         "caída de la aplicación (riesgo R3)."),
    ]:
        d.vineta(txt, rotulo=rot)
    d.parrafo("Las figuras contra la integridad sexual y contra la Administración Pública no guardan relación "
              "con la actividad de Scandalo, ya que no es una plataforma de comunicación entre personas ni "
              "custodia documentos públicos.")

    d.subseccion("2.3 Propiedad intelectual y marca")
    d.parrafo([
        ("La ", {}),
        ("Ley 11.723 de Propiedad Intelectual", {"b": True}), (" " + R.n("ley11723"), {}),
        (" protege expresamente los programas de computación, tanto en código fuente como en código objeto, y "
         "las compilaciones de datos (art. 1). El código de Scandalo es una obra de sus autores, que conservan "
         "la titularidad y solo conceden a los clientes una licencia de uso. Por su parte, la ", {}),
        ("Ley 22.362 de Marcas y Designaciones", {"b": True}), (" " + R.n("ley22362"), {}),
        (" otorga el uso exclusivo del nombre una vez registrado ante el INPI. Como se definió en la etapa de "
         "Costos, se registrará la marca “Scandalo” en la clase 42 (servicios de software).", {}),
    ])

    d.subseccion("2.4 Defensa del consumidor y contratación electrónica")
    d.parrafo([
        ("La ", {}),
        ("Ley 24.240 de Defensa del Consumidor", {"b": True}), (" " + R.n("ley24240"), {}),
        (" considera consumidor a la persona física o jurídica que adquiere un servicio como destinatario final "
         "(art. 1). Un local que usa Scandalo para gestionar su negocio podría no encuadrar en esa definición, "
         "pero, dado que muchos clientes serán pequeños emprendimientos, se adoptarán igualmente sus "
         "resguardos:", {}),
    ])
    for rot, txt in [
        ("Contrato por adhesión:",
         [("los Términos y Condiciones son cláusulas predispuestas, que deben ser comprensibles, autosuficientes "
           "y de redacción clara (arts. 984 a 989 del ", {}),
          ("Código Civil y Comercial", {}),
          ("; " + R.c("ccyc")[1:-1] + ").", {})]),
        ("Contratación por medios electrónicos:",
         "el soporte electrónico satisface el requisito de forma escrita y el proveedor debe informar cómo "
         "funciona la contratación digital (arts. 1106 y 1107)."),
        ("Revocación y baja:",
         "el cliente podrá revocar la contratación dentro de los diez días (art. 1110) y dar de baja la "
         "suscripción por el mismo medio por el que la contrató (art. 10 ter de la Ley 24.240)."),
    ]:
        d.vineta(txt, rotulo=rot)

    # ------------------------------------------------------------------ 3
    d.seccion("3. Tipos de licenciamiento y contratos de servicios")

    d.subseccion("3.1 Licencia de Scandalo")
    d.parrafo("Scandalo será software propietario de código cerrado, ofrecido como servicio (SaaS). Los "
              "clientes no adquieren el programa, sino una licencia de uso no exclusiva, intransferible y "
              "limitada al período de suscripción, coherente con el modelo de ingresos del Estudio de mercado: "
              "una suscripción mensual por local, con plan básico y plan avanzado, precedida por una prueba "
              "gratuita.")

    d.subseccion("3.2 Componentes y servicios de terceros")
    d.parrafo("La aplicación se apoya en componentes de código abierto y en servicios en la nube, cada uno con su "
              "propia licencia o contrato. Las licencias permisivas (Apache 2.0 y MIT) admiten el uso comercial "
              "dentro de un software propietario, siempre que se conserven los avisos de autoría:")
    d.tabla(
        ["Componente", "Uso en Scandalo", "Licencia o contrato", "Obligación principal"],
        [
            ["docTR y pdfminer.six", "Lectura de facturas y remitos (OCR)", "Apache 2.0 y MIT",
             "Conservar el aviso de licencia y de autoría"],
            ["Angular y Spring Boot", "Frontend y backend", "MIT y Apache 2.0",
             "Conservar el aviso de licencia y de autoría"],
            ["PostgreSQL (vía Supabase)", "Base de datos", "PostgreSQL License", "Conservar el aviso de copyright"],
            ["Vercel, Render y Supabase", "Alojamiento, autenticación y almacenamiento",
             "Términos de servicio de cada proveedor", "Uso aceptable, límites del plan y pago de la suscripción"],
            ["DeepSeek", "IA para interpretar facturas, remitos y menús", "Términos de la plataforma abierta de DeepSeek",
             "Rigen las leyes de la República Popular China; enviar solo el texto necesario"],
            ["Google (inicio de sesión)", "Ingreso con cuenta de Google mediante Supabase Auth",
             "Términos y políticas de Google para el acceso con OAuth", "Pedir solo nombre, correo y foto de perfil"],
            ["Brevo y WhatsApp (enlace wa.me)", "Envío de pedidos a proveedores", "Términos de servicio de cada proveedor",
             "Respetar los límites del plan gratuito; el mensaje de WhatsApp lo envía el usuario desde su cuenta"],
        ],
        anchos=[100, 112, 120, 159], junta=True,
    )
    d.parrafo([
        ("Los términos de DeepSeek establecen que cualquier controversia se rige por las leyes de la República "
         "Popular China", {}),
        (" " + R.c("deepseek_tos"), {}),
        (". Este punto refuerza la decisión de enviarle solo el texto indispensable para interpretar cada documento y la estrategia de código modular "
         "prevista para el riesgo R4, que permite cambiar de proveedor de IA sin reescribir la aplicación.", {}),
    ])

    # ------------------------------------------------------------------ 4
    d.seccion("4. Modelo de contrato a aplicar")
    d.parrafo("Scandalo requiere un contrato con cada cliente porque presta un servicio pago y custodia información "
              "comercial. Se proponen dos documentos, que el usuario aceptará de forma expresa al registrarse. El "
              "texto definitivo deberá ser revisado por un abogado antes del lanzamiento.")

    d.subseccion("4.1 Términos y Condiciones del servicio (resumen)")
    for rot, txt in [
        ("Partes:", "la sociedad de hecho titular de Scandalo (el proveedor) y el local gastronómico que se "
                    "registra (el cliente)."),
        ("Objeto:", "licencia de uso de la aplicación web, disponible en scandalo.com.ar, para digitalizar comprobantes de compra, gestionar "
                    "escandallos y calcular costos y precios sugeridos."),
        ("Suscripción y pago:", "abono mensual por local según el plan elegido (básico o avanzado). Los precios "
                                "se informan antes de contratar y su modificación se notifica con anticipación."),
        ("Prueba gratuita:", "período inicial sin cargo con funcionalidades limitadas; al finalizar, el cliente "
                             "decide si contrata un plan."),
        ("Obligaciones del cliente:", "cargar información veraz, custodiar su contraseña y no usar la "
                                      "aplicación con fines ilícitos."),
        ("Validación de datos y límite de responsabilidad:",
         "los datos extraídos por OCR o sugeridos por la IA deben ser revisados y aprobados por el cliente antes "
         "de guardarse (medida de mitigación de R1). Los precios de venta sugeridos son orientativos y la "
         "decisión comercial corresponde al cliente."),
        ("Disponibilidad:", "el proveedor procurará la continuidad del servicio, con interrupciones programadas "
                            "informadas con anticipación."),
        ("Propiedad intelectual:", "el software y la marca pertenecen al proveedor; la información que carga el "
                                   "cliente le pertenece al cliente."),
        ("Baja y revocación:", "el cliente puede revocar la contratación dentro de los diez días y darse de "
                               "baja en cualquier momento desde la aplicación, con la opción de descargar su "
                               "información antes de que se elimine."),
        ("Ley aplicable y jurisdicción:", "leyes de la República Argentina y tribunales ordinarios del "
                                          "Departamento Judicial Zárate-Campana, sin perjuicio de los derechos "
                                          "que la normativa de consumo reconozca al cliente."),
    ]:
        d.vineta(txt, rotulo=rot)

    d.subseccion("4.2 Política de Privacidad (resumen)")
    for rot, txt in [
        ("Responsable:", "la sociedad de hecho titular de Scandalo, con datos de contacto para ejercer los "
                         "derechos."),
        ("Datos recolectados y finalidad:", "los indicados en el punto 2.1, utilizados únicamente para prestar "
                                            "el servicio."),
        ("Proveedores que intervienen:", "Vercel, Render y Supabase (alojamiento), Google (solo si el usuario "
                                         "elige ingresar con su cuenta: Scandalo recibe su nombre, correo y foto "
                                         "de perfil, nunca su contraseña), DeepSeek (texto de facturas, "
                                         "remitos y menús, sin las imágenes originales ni los datos de las cuentas) "
                                         "y el proveedor de email transaccional (dirección de correo del proveedor y "
                                         "detalle del pedido). Los pedidos por WhatsApp los envía el usuario desde su "
                                         "propia cuenta, sin que Scandalo comparta datos con ese servicio."),
        ("Transferencia internacional:", "consentimiento expreso del usuario para alojar los datos en "
                                         "servidores ubicados fuera de la Argentina (base de datos en São Paulo, Brasil)."),
        ("Seguridad:", "cifrado de credenciales, aislamiento de la información de cada cliente y copias de "
                       "seguridad."),
        ("Derechos del titular:", "acceso, rectificación, actualización y supresión en los plazos de la "
                                  "Ley 25.326, y posibilidad de reclamar ante la AAIP."),
        ("Conservación:", "los datos se eliminan cuando el cliente da de baja su cuenta, salvo obligación legal "
                          "de conservarlos."),
    ]:
        d.vineta(txt, rotulo=rot)

    # ------------------------------------------------------------------ 5
    d.seccion("5. Conclusión")
    d.parrafo("El análisis muestra que el principal compromiso legal de Scandalo es la protección de la "
              "información de sus clientes. La Ley 25.326 ordena el tratamiento de los datos personales de "
              "usuarios y proveedores, la Ley 26.388 protege a la plataforma frente a accesos indebidos y daños, "
              "la Ley 11.723 y la Ley 22.362 resguardan el software y la marca, y las normas de consumo y de "
              "contratación electrónica orientan la redacción de los Términos y Condiciones.")
    d.parrafo("Estas definiciones se relacionan con las demás etapas: refuerzan los controles del riesgo R2, "
              "limitan lo que se envía a la API de IA al texto indispensable de cada documento (R4), se apoyan en la "
              "sociedad de hecho y el registro de marca presupuestados en Costos y se coordinan con la etapa de "
              "Tecnología, que aloja la base de datos en la región de São Paulo. Al no ser especialistas en derecho, "
              "consideramos conveniente que un abogado revise los documentos contractuales antes de lanzar "
              "Scandalo al mercado.")
    R.ref("cat_legal")  # material de la cátedra: en Referencias, sin cita en el texto
    d.referencias(R.lista())
    return d
