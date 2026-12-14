"""Objetivos - Scandalo. Contenido idéntico al PDF original (Documentacion/_originales)."""

ETAPA = "Objetivos"
CARPETA = "Parte 1/1.1 Conceptualizaciones básicas/Objetivos"
ARCHIVO = "Objetivos - Scandalo"

# Contenido aprobado por la cátedra (Revisión 1): lo reutiliza Conceptualizaciones básicas, sin cambios.
PROBLEMA = "Ineficiencia en la gestión de los costos y márgenes unitarios por plato."

OBJETIVO_GENERAL = ("Desarrollar e implementar una aplicación de gestión financiera para negocios gastronómicos "
                    "que permita automatizar el cálculo de costos y márgenes de rentabilidad mediante la "
                    "digitalización de comprobantes de compra y el escandallo de platos.")

OBJETIVOS_ESPECIFICOS = [
    "Definir la arquitectura de software.",
    "Implementar un módulo de procesamiento de imágenes y archivos PDF que permite extraer "
    "automáticamente los costos de insumos desde facturas de proveedores.",
    "Desarrollar una interfaz de carga manual para el ingreso de costos en casos donde no se "
    "disponga de comprobantes digitales o legibles.",
    "Programar un módulo que permita la creación y edición de escandallos, es decir, asociar "
    "ingredientes y cantidades específicas para determinar la composición técnica de cada "
    "receta, por ejemplo a partir de la imagen de un menú.",
    "Desarrollar un motor de cálculo que determine el costo base de cada plato en tiempo real, "
    "basándose en la última actualización de precios de los ingredientes.",
    "Desarrollar un módulo de fijación de precios que permita al usuario simular y establecer "
    "márgenes de ganancia deseados sobre el costo base de cada plato.",
    "Implementar un sistema de registro histórico de precios que permita realizar comparaciones "
    "visuales y reportes sobre la evolución de los costos de los insumos en el tiempo.",
]

ENCABEZADOS_MARCO = ["Objetivo específico", "Resultado esperado", "Tareas"]
ANCHOS_MARCO = [84, 155, 253]
MARCO_LOGICO = [
    ["1. Definir la arquitectura de software",
     "1.1. Arquitectura definida que soporte escalabilidad y separación de responsabilidades entre "
     "frontend, backend y base de datos.\n"
     "1.2. Selección de tecnologías (lenguaje, framework, hosting) coherente con los requerimientos "
     "del producto (procesamiento de imágenes, cálculo en tiempo real).",
     "1.1.1. Investigar patrones de arquitectura (cliente-servidor, microservicios, monolito modular) "
     "adecuados para una app web con procesamiento de imágenes.\n"
     "1.1.2. Definir la arquitectura general (frontend web, backend API, base de datos, servicio de OCR).\n"
     "1.2.1. Comparar lenguajes/frameworks de backend según documentación, comunidad y compatibilidad "
     "con librerías de OCR.\n"
     "1.2.2. Elegir el motor de base de datos (relacional vs. NoSQL) según las consultas esperadas "
     "(recetas, ingredientes, históricos de precios).\n"
     "1.2.3. Definir dónde hostear la aplicación y la base de datos (nube vs. servidor propio).\n"
     "1.2.4. Documentar el diagrama de arquitectura y el flujo de datos entre módulos."],
    ["2. Implementar un módulo de procesamiento de imágenes y archivos PDF",
     "2.1. Extracción automática y precisa de los datos de costos de insumos desde facturas de "
     "proveedores (foto o PDF).\n"
     "2.2. Reducción del tiempo de carga manual de precios.",
     "2.1.1. Investigar librerías o servicios de OCR que permiten leer facturas.\n"
     "2.1.2. Definir la estructura de datos a extraer de cada factura (proveedor, ítem, cantidad, "
     "precio unitario).\n"
     "2.1.3. Desarrollar la funcionalidad de carga de imagen/PDF desde la app.\n"
     "2.1.4. Integrar el servicio de OCR con el backend para procesar el documento cargado.\n"
     "2.1.5. Validar y corregir automáticamente errores comunes de lectura (montos mal reconocidos).\n"
     "2.2.1. Asociar los datos extraídos con los ingredientes existentes en la base de datos del usuario."],
    ["3. Desarrollar una interfaz de carga manual",
     "3.1. Posibilidad de ingresar o corregir manualmente el costo de un insumo cuando no haya "
     "factura digital o legible.\n"
     "3.2. Consistencia entre los datos cargados manualmente y los cargados por OCR.",
     "3.1.1. Diseñar el formulario de carga manual de insumos (nombre, unidad, cantidad, precio, "
     "proveedor).\n"
     "3.1.2. Desarrollar la funcionalidad de alta y edición manual de insumos en la base de datos.\n"
     "3.1.3. Enlazar un botón de \"carga manual\" como alternativa dentro del flujo de carga de facturas.\n"
     "3.2.1. Validar que los campos ingresados manualmente respeten el mismo formato que los datos "
     "extraídos por OCR."],
    ["4. Programar un módulo de creación y edición de escandallos",
     "4.1. Asociación de ingredientes y cantidades específicas a cada receta para determinar su "
     "composición técnica.\n"
     "4.2. Posibilidad de generar un escandallo a partir de la imagen de un menú.",
     "4.1.1. Desarrollar la funcionalidad de creación de una receta/plato con nombre, categoría y "
     "porciones.\n"
     "4.1.2. Desarrollar la funcionalidad para asociar ingredientes (de la base de insumos) y sus "
     "cantidades a cada receta.\n"
     "4.1.3. Desarrollar la funcionalidad de edición y eliminación de ingredientes dentro de un "
     "escandallo ya creado.\n"
     "4.2.1. Investigar el uso de OCR/IA para reconocer nombres de platos a partir de la imagen de un menú.\n"
     "4.2.2. Generar una plantilla de escandallo sugerida por cada plato reconocido, para que el "
     "usuario complete ingredientes y cantidades."],
    ["5. Desarrollar un motor de cálculo del costo base en tiempo real",
     "5.1. Cálculo automático y actualizado del costo base de cada plato según el precio vigente de "
     "sus ingredientes.\n"
     "5.2. Recalculo inmediato del costo de todas las recetas afectadas cuando cambia el precio de un "
     "insumo.",
     "5.1.1. Desarrollar la función que sume el costo de cada ingrediente de la receta según su "
     "cantidad y unidad de medida.\n"
     "5.1.2. Incorporar el porcentaje de merma de cada ingrediente al cálculo del costo.\n"
     "5.2.1. Detectar qué recetas utilizan un ingrediente determinado.\n"
     "5.2.2. Disparar el recalculo automático del costo base de esas recetas al actualizarse el "
     "precio del insumo.\n"
     "5.2.3. Mostrar el costo base actualizado en la pantalla de cada receta."],
    ["6. Desarrollar un módulo de fijación de precios",
     "6.1. Posibilidad de simular distintos márgenes de ganancia sobre el costo base de un plato.\n"
     "6.2. Obtención de un precio de venta sugerido según el margen definido por el usuario.",
     "6.1.1. Desarrollar la funcionalidad que permita ingresar un margen de ganancia deseado (%) para "
     "cada plato.\n"
     "6.1.2. Calcular el precio de venta sugerido a partir del costo base y el margen ingresado.\n"
     "6.2.1. Mostrar de forma simultánea el costo, el margen y el precio sugerido en la pantalla de "
     "la receta.\n"
     "6.2.2. Permitir guardar el precio de venta definido por el usuario para cada plato."],
    ["7. Implementar un sistema de registro histórico de precios",
     "7.1. Registro histórico de los precios de cada insumo a lo largo del tiempo.\n"
     "7.2. Visualización de reportes y gráficos sobre la evolución de los costos.",
     "7.1.1. Guardar en la base de datos cada actualización de precio de un insumo junto con su fecha.\n"
     "7.1.2. Desarrollar la funcionalidad que muestre la evolución histórica del precio de un insumo "
     "seleccionado.\n"
     "7.2.1. Desarrollar gráficos comparativos de variación de costos por insumo o por receta.\n"
     "7.2.2. Generar alertas o resúmenes cuando un insumo supere cierto porcentaje de aumento "
     "respecto a la compra anterior."],
]


def construir(DocScandalo):
    d = DocScandalo(etapa="Objetivos")

    d.seccion("1. Definición del problema")
    d.parrafo(PROBLEMA)

    d.seccion("2. Objetivo general")
    d.parrafo(OBJETIVO_GENERAL)

    d.seccion("3. Objetivos específicos")
    for t in OBJETIVOS_ESPECIFICOS:
        d.vineta(t)

    d.seccion("4. Marco lógico", salto_pagina=True)
    d.tabla(ENCABEZADOS_MARCO, MARCO_LOGICO, anchos=ANCHOS_MARCO)
    return d
