"""Estudio de mercado - Scandalo. Basado en el PDF original (Documentacion/_originales); citas en APA 7 desde la
primera revisión del Ing. Gobbe (2026-12-08)."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from referencias import Citador  # noqa: E402

ETAPA = "Estudio de Mercado"
CARPETA = "Parte 1/1.2 Estudio de mercado"
ARCHIVO = "Estudio de mercado - Scandalo"

URL_ENCUESTA = "https://form.jotform.com/261605736579064"


def construir(DocScandalo):
    d = DocScandalo(etapa="Estudio de Mercado")
    R = Citador()

    d.seccion("1. Introducción")
    d.parrafo("Según el material de la cátedra, el estudio de mercado analiza tres aspectos de un proyecto: el "
              "consumidor y la demanda, actuales y proyectadas; la competencia y sus ofertas; y la "
              "comercialización del producto. Sus objetivos son recopilar la información económica que repercute "
              "en el flujo de caja del proyecto (precios, cantidad de clientes, canales) y detectar su ventaja "
              "competitiva dentro del mercado.")
    d.parrafo("En Scandalo, este estudio es la base de las etapas siguientes: define a qué negocios se dirige la "
              "aplicación, contra qué soluciones compite, qué necesidades debe resolver y cómo se va a "
              "comercializar. A partir de estos resultados se estiman luego los costos, la inversión y la "
              "rentabilidad del proyecto.")
    d.parrafo("Scandalo es una aplicación web para la gestión financiera y el costeo de recetas en negocios "
              "gastronómicos (restaurantes, bares, cafeterías, rotiserías, food trucks y viandas). Su objetivo es "
              "resolver la ineficiencia en la gestión de costos, márgenes unitarios y actualización de precios "
              "por plato, un problema que en Argentina se agrava por el contexto inflacionario.")
    d.parrafo("La aplicación centraliza la carga de compras a proveedores (manual o digitalizada), permite armar "
              "escandallos por preparación y calcula automáticamente el costo base, el precio de venta sugerido "
              "y el margen de ganancia. El valor central no es solo registrar datos, sino convertirlos en "
              "decisiones: ajustar precios, detectar aumentos de insumos y sostener la rentabilidad.")

    d.seccion("2. Objetivo del estudio")
    d.parrafo("Determinar si existe una necesidad real y económicamente relevante para una solución de costeo "
              "gastronómico, analizando la oferta actual, caracterizando la demanda potencial y estableciendo "
              "una primera lectura sobre la oportunidad comercial del proyecto. El análisis sigue el marco del "
              f"material de cátedra sobre estudio de mercado: consumidor, oferta, demanda, "
              "competencia y comercialización.")
    for t in [
        "Identificar los segmentos que más sufren la desactualización de costos y márgenes.",
        "Analizar competidores y sustitutos (sistemas integrales, plataformas de food cost, planillas).",
        "Reconocer factores de adopción: facilidad de carga, automatización de facturas, reportes históricos.",
        "Proponer un esquema de validación mediante encuesta y entrevistas a comercios gastronómicos.",
    ]:
        d.vineta(t)

    d.seccion("3. Mercado y segmentos")
    d.parrafo("El mercado relevante son los negocios gastronómicos que necesitan controlar costos variables de "
              "materia prima y fijar precios de venta. A diferencia de un sistema de punto de venta, Scandalo se "
              "posiciona en la etapa de decisión económica del menú.")
    d.tabla(
        ["Segmento", "Necesidad principal", "Atracción"],
        [
            ["Restaurantes y bares independientes", "Actualizar costos y sostener margen sin cálculos manuales", "Alta"],
            ["Cafeterías y panaderías", "Controlar recetas con muchos insumos de bajo costo unitario", "Media/Alta"],
            ["Rotiserías, viandas y catering", "Estandarizar porciones y comparar históricos", "Alta"],
            ["Emprendimientos pequeños/familiares", "Pasar de estimaciones informales a cálculos simples", "Alta"],
            ["Cadenas o franquicias", "Unificar recetas y márgenes entre sucursales", "Media/Baja"],
        ],
        anchos=[170, 210, 90],
    )

    d.seccion("4. Panorama competitivo")
    d.parrafo("La oferta actual se divide en tres tipos de solución. Ninguna combina foco exclusivo en costeo con "
              "adaptación nativa al contexto argentino.")
    d.tabla(
        ["Tipo de solución", "Fortaleza clave", "Debilidad clave"],
        [
            [[("Sistemas integrales (ej. MarketMan) ", {}), (R.c("marketman"), {"b": False})],
             "Centralizan toda la operación; POS, stock y compras conectados",
             "Caros (USD 199-249/mes), implementación compleja, sobredimensionados para pymes"],
            [[("Plataformas de food cost (ej. Haddock) ", {}), (R.c("haddock"), {"b": False})],
             "Foco directo en costeo/escandallos, OCR de facturas",
             "Origen europeo: sin pesos argentinos ni facturación AFIP; poco adaptadas a la inflación local"],
            ["Planillas manuales",
             "Costo cero, flexibilidad total",
             "100% manual, sin automatización, propensas a errores"],
        ],
        anchos=[135, 165, 170],
    )
    d.parrafo("Diferencial propuesto: carga de facturas por foto/PDF, actualización automática de costos por "
              "receta, histórico de variaciones de insumos y un producto enfocado —no un ERP completo— pensado "
              "para el contexto local.")

    d.seccion("5. Demanda")
    d.parrafo("La demanda se apoya en tres factores: la sensibilidad de los negocios a los aumentos de insumos, la "
              "necesidad de sostener márgenes y la disponibilidad tecnológica de los usuarios. Según el IPC de "
              "INDEC de abril de 2026, el nivel general subió 2,6% mensual (32,4% interanual), con Restaurantes y "
              f"hoteles también en 2,6% mensual {R.c('indec_ipc')}, lo que exige revisar costos con frecuencia. La alta penetración "
              "de internet y celular reduce la barrera de acceso a una solución web; el problema no es la falta "
              "de dispositivos sino la falta de tiempo y herramientas específicas.")
    d.subseccion("5.1 Necesidades detectadas")
    d.parrafo("A partir de la encuesta realizada que se menciona luego a detalle en este documento, detectamos que "
              "existe demanda y estas son las necesidades más mencionadas por los dueños y encargados de "
              "negocios gastronómicos.")
    for t in [
        "Automatizar el desglose del costo de cada plato por ingrediente y su actualización cuando sube un "
        "insumo, sin recalcular receta por receta a mano.",
        "Reducir el tiempo de carga manual de precios desde las facturas de proveedores.",
        "Actualizar costos subiendo una foto o PDF de la factura.",
        "Pasar de una actualización reactiva (recién cuando el encargado nota un aumento fuerte) a una "
        "proactiva o automática.",
        "Actualización automática del precio de venta sugerido cuando cambia el costo.",
        "Historial de aumentos de proveedores para negociar mejor.",
        "Reportes o gráficos de rentabilidad del negocio.",
    ]:
        d.vineta(t)
    d.subseccion("5.2 Necesidades secundarias detectadas y a implementar a futuro")
    for t in [
        "Control de stock integrado.",
        "Emisión de pedidos a proveedores (WhatsApp/Gmail) con historial.",
        "Reflejo automático del precio actualizado en el menú digital.",
    ]:
        d.vineta(t)

    d.seccion("6. Comercialización")
    d.tabla(
        ["Elemento", "Propuesta"],
        [
            ["Canales", "Contacto directo, redes sociales, cámaras comerciales, demos breves"],
            ["Modelo de adopción", "Prueba gratuita limitada con recetas ejemplo o tutorial guiado"],
            ["Mensaje de valor", "Conocer el costo real de cada plato y proteger el margen"],
            ["Modelo de ingresos", "Suscripción mensual por local (plan básico y plan avanzado)"],
            ["Métrica de validación", "Negocios que cargan una receta e insumos y consultan margen"],
        ],
        anchos=[135, 335],
    )

    d.seccion("7. Balance oferta - demanda y conclusión preliminar")
    d.parrafo("La necesidad es alta y la oferta existente confirma que el problema de food cost es real, pero las "
              "soluciones disponibles son demasiado amplias, costosas o poco adaptadas al mercado argentino. El "
              "balance es favorable si Scandalo mantiene una propuesta simple y de baja fricción: cargar compras, "
              "actualizar ingredientes, calcular recetas y mostrar margen. El principal riesgo no es la "
              "inexistencia del problema sino la adopción: si la herramienta exige demasiado mantenimiento, el "
              "usuario vuelve a la planilla.")
    d.parrafo("Scandalo presenta una oportunidad de mercado razonable: aborda un problema cotidiano y medible, y "
              "existe espacio para una herramienta más focalizada que los sistemas integrales. El siguiente paso "
              "es validar la demanda con encuestas y entrevistas a comercios reales.")

    d.seccion("8. Resultados de la encuesta a público objetivo")
    d.parrafo("Se presentan los resultados de los primeros casos analizados dentro de un relevamiento en curso "
              "dirigido a pequeños emprendimientos. Corresponden a una parte inicial de la muestra total prevista "
              "(mínimo 30 respuestas); las tendencias descritas a continuación son preliminares y se irán "
              "consolidando a medida que se sumen más respuestas.")
    d.subseccion("8.1 Perfil y método de costeo actual")
    d.parrafo("Los casos relevados hasta el momento presentan cartas de tamaño mediano a grande (entre 10 y más de "
              "20 productos) y se reparten entre los rubros catering, viandas, pastelería y cafetería. El método "
              "de registro predominante sigue siendo manual: la mayoría usa planillas de Excel/Google Sheets y/o "
              "cuaderno, y algunos trabajan directamente a ojo o por intuición. En ningún caso mencionó usar un "
              "software de gestión o costeo específico.")
    d.parrafo("Entre las deficiencias señaladas sobre Excel se destaca que cargar precios desde las facturas a mano "
              "insume demasiado tiempo, y que cuando sube un insumo hay que buscar y actualizar manualmente cada "
              "receta que lo utiliza; esto confirma el problema central que Scandalo busca resolver. En todos los "
              "casos el criterio de costeo es el mismo: sumar el costo exacto de cada ingrediente según la receta "
              "(gramos/mililitros) y su merma, que es justamente la lógica de escandallo que la aplicación "
              "automatiza. La actualización de precios de insumos suele ser reactiva —recién cuando se nota un "
              "aumento fuerte de un proveedor— más que sistemática.")
    d.subseccion("8.2 Percepción del problema y valor de automatizar facturas")
    d.parrafo("Sobre una escala de 1 a 5, la dificultad percibida para conocer el margen de ganancia real de cada "
              "plato promedia 3,0 puntos, con una dispersión moderada entre negocios. En cambio, la utilidad "
              "percibida de poder actualizar costos subiendo una foto o PDF de la factura del proveedor promedia "
              "4,5 sobre 5, con la mayoría de los casos otorgando el puntaje máximo. Esta diferencia sugiere que, "
              "más allá de la dificultad actual declarada, automatizar la carga de facturas es percibido casi "
              "unánimemente como una mejora de alto valor.")
    d.subseccion("8.3 Funciones valoradas y disposición a pagar")
    d.parrafo("La función núcleo —desglose automático del costo de un plato y su actualización ante aumentos de "
              "insumos— fue señalada como imprescindible en todos los casos, lo que confirma que el foco del "
              "producto está bien orientado. Como funciones secundarias valoradas por una parte de los casos "
              "aparecen: actualización automática del precio de venta sugerido, historial de aumentos de "
              "proveedores, reportes de rentabilidad, control de stock, emisión de pedidos a proveedores y reflejo "
              "automático de precios en el menú digital; estas podrían tratarse como diferenciales o roadmap "
              "posterior al MVP.")
    d.parrafo("Todos los casos relevados mostraron interés en probar una versión gratuita de la aplicación y "
              "dejaron su contacto para acceso anticipado. La disposición a pagar una suscripción mensual también "
              "fue unánime, aunque en la mayoría de los casos condicionada a que el precio sea accesible para la "
              "escala del negocio, lo que refuerza la necesidad de un pricing escalonado.")
    d.subseccion("8.4 Próximos pasos")
    d.parrafo("Como próximo paso, queda pendiente sumar más respuestas al relevamiento hasta alcanzar la muestra "
              "mínima de 30 encuestas propuesta, además de realizar al menos una entrevista semiestructurada a "
              "algún posible cliente. Esto permitirá confirmar con mayor solidez las necesidades y tendencias "
              "detectadas hasta el momento, y actualizar esta sección a medida que se incorporen los nuevos "
              "datos.", nota_destacada=True)

    d.seccion("9. Conclusión final")
    d.parrafo("Los casos analizados hasta el momento son consistentes con la hipótesis de demanda planteada en el "
              "punto 5 (Demanda): el costeo manual sigue siendo la norma, la actualización de precios es mayormente "
              "reactiva, y existe un interés casi unánime en automatizar la carga de facturas y la propagación de "
              "aumentos de insumos a las recetas. La función núcleo del producto fue validada como "
              "imprescindible, y se observó disposición a probar la app y a pagar una suscripción, condicionada "
              "mayormente a un precio accesible.")
    d.parrafo("Al tratarse de una parte de la muestra total, esta lectura es preliminar. El paso siguiente es "
              "completar el relevamiento hasta alcanzar la muestra objetivo y las entrevistas propuestas, para "
              "confirmar estas tendencias y terminar de priorizar las funciones del MVP entre el desglose "
              "automático (núcleo, ya validado) y las funciones secundarias mencionadas parcialmente.")

    R.ref("cat_mercado")  # material de la cátedra: en Referencias, sin cita en el texto
    d.referencias(R.lista())

    p = d.seccion("Anexo. Encuesta")
    d._llamada_nota(p, [("Encuesta: ", {}), (URL_ENCUESTA, {"link": URL_ENCUESTA})],
                    {"b": True, "color": "FFFFFF", "size": 13})
    d._runs(p, [(" utilizada", {"b": True, "color": "FFFFFF", "size": 13})])
    d.parrafo("Preguntas incluidas en el formulario de encuesta aplicado a los negocios gastronómicos:")
    for t in [
        "¿Qué tipo de negocio gastronómico tenés o administras?",
        "Contános cómo es el nombre de tu emprendimiento.",
        "¿Cuántos platos o productos elaborados tenés en carta aproximadamente?",
        "¿Qué soporte o método usás HOY para registrar el costo de tus platos?",
        "Si la respuesta fue Excel, ¿cuáles son las mayores complicaciones o deficiencias que encontrás al usar "
        "esta herramienta para tus costos?",
        "¿Qué criterio o lógica usas para determinar el costo real de un plato (sin contar costos indirectos "
        "como alquiler, energía, mano de obra, etc.)?",
        "¿Con qué frecuencia actualizan los precios de tus insumos en tu sistema, planilla o cuaderno?",
        "¿Qué tan difícil te resulta conocer el margen de ganancia REAL de cada plato de tu carta hoy en día? "
        "(escala 1 a 5)",
        "Si pudieras actualizar los costos de tus ingredientes simplemente subiendo una foto o PDF de la factura "
        "del proveedor, ¿qué tanto te facilita el trabajo diario? (escala 1 a 5)",
        "Al elegir una herramienta para controlar tus costos, ¿qué funciones consideráis imprescindibles?",
        "¿Estarías dispuesto/a a probar una aplicación web (gratuita en su etapa de lanzamiento) que resuelva y "
        "automatice este problema?",
        "Si la herramienta realmente te ahorra cálculo manual y te ayuda a mantener los márgenes de ganancia, "
        "¿pagarías una suscripción mensual para usarla?",
        "Déjanos tu email o WhatsApp si querés tener acceso exclusivo y ser de los primeros en probarla cuando "
        "se lance.",
    ]:
        d.vineta(t)
    return d
