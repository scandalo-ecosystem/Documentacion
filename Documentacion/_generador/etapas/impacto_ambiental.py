"""Impacto ambiental - Scandalo. Basado en las diapositivas de cátedra
(Presentaciones y Diapositivas/Impacto ambiental.pdf: caracterización y evaluación severidad x frecuencia)."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from referencias import Citador  # noqa: E402

ETAPA = "Impacto Ambiental"
CARPETA = "Parte 1/1.11 Impacto ambiental"
ARCHIVO = "Impacto ambiental - Scandalo"


UMBRAL = 30  # severidad x frecuencia a partir del cual un aspecto es significativo (cátedra)

# Escalas de la cátedra
FRECUENCIA = {  # (magnitud, tiempo) -> valor
    1: {"Más de 1 vez al día": 5, "1 vez al día": 4, "1 vez a la semana": 3, "1 vez al mes": 2, "1 vez al año": 1},
    3: {"Más de 1 vez al día": 15, "1 vez al día": 12, "1 vez a la semana": 9, "1 vez al mes": 6, "1 vez al año": 3},
    5: {"Más de 1 vez al día": 25, "1 vez al día": 20, "1 vez a la semana": 15, "1 vez al mes": 10, "1 vez al año": 5},
}

# (aspecto, severidad, magnitud, tiempo)
EVALUACION = [
    ("Consumo de energía eléctrica de red (equipos de trabajo)", 2, 1, "1 vez al día"),
    ("Consumo de combustibles fósiles (traslados a reuniones)", 3, 1, "1 vez a la semana"),
    ("Emisiones de vehículos (traslados a reuniones)", 1, 1, "1 vez a la semana"),
    ("Consumo de material de oficina no reciclado", 2, 1, "1 vez al mes"),
    ("Generación de RAEE, incluidas baterías (residuos peligrosos)", 3, 1, "1 vez al año"),
    ("Generación de residuos asimilables a urbanos (embalajes, papel)", 1, 1, "1 vez a la semana"),
]


def construir(DocScandalo):
    d = DocScandalo(etapa="Impacto Ambiental")
    R = Citador()
    B = {"b": True}

    # ------------------------------------------------------------------ 1
    d.seccion("1. Introducción")
    d.parrafo("Toda actividad tecnológica produce, en mayor o menor medida, una alteración del medio ambiente. "
              "La rapidez de los avances tecnológicos y la demanda que generan han causado tres problemas "
              "graves: la contaminación, el agotamiento de los recursos energéticos y de las materias primas, y "
              "las desigualdades sociales entre regiones. Por eso, todo proyecto debe considerar los efectos que "
              "puede causar en su entorno.")
    d.parrafo([
        ("En esta etapa se realiza una Evaluación de Impacto Ambiental (EIA): el proceso que permite "
         "identificar, predecir, evaluar y mitigar los impactos que una actividad puede causar al ambiente en el "
         "corto, mediano y largo plazo. Es un procedimiento de carácter preventivo previsto en la ", {}),
        ("Ley 25.675 General del Ambiente", {"b": True}),
        (" " + R.n("ley25675") + ".", {}),
    ])
    d.parrafo([
        ("Scandalo", B),
        (" es una aplicación web: no fabrica bienes ni utiliza procesos industriales. Además, según lo definido "
         "en la etapa de Localización, el equipo trabaja de forma remota desde sus hogares, con reuniones "
         "presenciales en Campana, y la infraestructura se aloja en servicios en la nube. Su impacto ambiental "
         "es, por lo tanto, bajo, pero no inexistente, y se analiza con el método de caracterización y "
         "evaluación propuesto por la cátedra.", {}),
    ])

    # ------------------------------------------------------------------ 2
    d.seccion("2. Aspectos ambientales")
    d.parrafo([("Para el análisis se toman las definiciones del material de cátedra" +
                ", alineadas con la norma ISO 14001:2015 de sistemas de gestión ambiental " + R.c("iso14001") +
                ". Esa edición fue reemplazada en abril de 2026 por la ISO 14001:2026 " + R.c("iso14001_2026") +
                "; las definiciones que siguen corresponden a la edición en la que se basa el material de cátedra:",
                {})])
    for rot, txt in [
        ("Medio ambiente:", "entorno en el que opera una organización o se lleva a cabo un proyecto, que incluye "
                            "el aire, el agua, el suelo, los recursos naturales, la flora, la fauna, los seres "
                            "humanos y sus interrelaciones."),
        ("Aspecto ambiental:", "elemento de las actividades, productos o servicios de una organización que puede "
                               "interactuar con el medio ambiente. Es significativo cuando tiene o puede tener un "
                               "impacto ambiental significativo."),
        ("Impacto ambiental:", "cualquier cambio en el medio ambiente, adverso o beneficioso, que resulta total o "
                               "parcialmente de los aspectos ambientales de un proyecto."),
    ]:
        d.vineta(txt, rotulo=rot)

    d.subseccion("2.1 Caracterización de los aspectos ambientales")
    d.parrafo("Siguiendo la tabla de caracterización de la cátedra, se relevaron los consumos, las generaciones "
              "y las situaciones de emergencia vinculadas al proyecto. La severidad depende del tipo de recurso o "
              "residuo, y la frecuencia, de su magnitud y de cada cuánto se produce:")
    d.tabla(
        ["Categoría", "Aspecto", "Situación en Scandalo", "Severidad según", "Frecuencia según"],
        [
            ["Consumos", "Agua", "No aplica: el proyecto no utiliza agua en ningún proceso.", "-", "-"],
            ["Consumos", "Combustibles fósiles", "Traslados en vehículo a las reuniones presenciales en Campana.",
             "Tipo de combustible", "Litros por traslado y cantidad de traslados"],
            ["Consumos", "Energía eléctrica",
             "Notebooks y periféricos del equipo en sus hogares, abastecidos por la red de distribución.",
             "Generación externa (red)", "kWh consumidos por jornada"],
            ["Consumos", "Energía eléctrica indirecta",
             "Centros de datos de Vercel, Render, Supabase y DeepSeek, fuera del control directo del equipo.",
             "Generación externa", "Uso de los servicios en la nube"],
            ["Consumos", "Material de oficina", "Mínimo: el trabajo y la documentación son digitales.",
             "Tipo de material", "Kg consumidos por mes"],
            ["Generaciones", "Efluentes líquidos", "No aplica.", "-", "-"],
            ["Generaciones", "Emisiones gaseosas", "Gases de escape de los vehículos en los traslados.",
             "Emisiones de vehículos", "Cantidad de traslados"],
            ["Generaciones", "Residuos",
             "Residuos de aparatos eléctricos y electrónicos (RAEE) al final de la vida útil de equipos, "
             "periféricos y baterías; embalajes y papel.",
             "Tipo de residuo y tratamiento", "Kg generados y cada cuánto"],
            ["Emergencias", "Situaciones de emergencia",
             "Sobrecalentamiento o incendio de una batería y cortocircuitos en el puesto de trabajo.",
             "Según consumos y generaciones", "Situaciones ocurridas (ninguna a la fecha)"],
        ],
        anchos=[84, 84, 165, 79, 79], junta=True,
    )

    d.subseccion("2.2 Evaluación de los aspectos ambientales")
    d.parrafo([
        ("Cada aspecto se evalúa multiplicando su severidad (1 a 3) por su frecuencia (1 a 25), que surge de "
         "combinar la magnitud con el tiempo según las tablas de la cátedra. Se consideran ", {}),
        (f"significativos los aspectos cuyo resultado es igual o mayor a {UMBRAL}", B),
        (". Para los valores no medidos se adoptaron supuestos conservadores:", {}),
    ])
    for rot, txt in [
        ("Energía eléctrica:", "aun suponiendo 150 W por equipo durante 8 horas, los seis equipos consumen "
                               "alrededor de 7,2 kWh por jornada, dentro del rango más bajo de magnitud "
                               "(1 a 1.000 kWh)."),
        ("Traslados:", "se supone, como máximo, una reunión presencial por semana."),
        ("RAEE:", "el recambio de equipos y baterías es anual o menos frecuente y no supera los 50 kg."),
    ]:
        d.vineta(txt, rotulo=rot)
    filas = []
    for asp, sev, mag, tiempo in EVALUACION:
        f = FRECUENCIA[mag][tiempo]
        filas.append([asp, str(sev), str(mag), tiempo, str(f), str(sev * f), "Sí" if sev * f >= UMBRAL else "No"])
    d.parrafo("En la tabla, S es la severidad, M la magnitud y F la frecuencia que resulta de combinar la "
              "magnitud con el tiempo:").paragraph_format.keep_with_next = True
    d.tabla(["Aspecto ambiental", "S", "M", "Tiempo", "F", "S × F", "¿Signif.?"],
            filas, anchos=[178, 34, 34, 88, 34, 50, 73], junta=True)
    maximo = max(int(f[5]) for f in filas)
    d.parrafo([
        (f"Ningún aspecto alcanza el umbral de {UMBRAL}: el valor más alto es {maximo}, que corresponde a los "
         "traslados en vehículo. El consumo eléctrico indirecto de los centros de datos no se evalúa "
         "numéricamente porque depende de la infraestructura de terceros, pero se incluye en los controles del "
         "punto 3. ", {}),
        ("El proyecto no presenta aspectos ambientales significativos.", {"b": True, "color": "3D4400"}),
    ])

    d.subseccion("2.3 Impactos positivos")
    d.parrafo("El impacto también puede ser beneficioso. Scandalo genera los siguientes efectos positivos:")
    for rot, txt in [
        ("Menor uso de papel:", "la digitalización de comprobantes reemplaza las planillas impresas y el "
                                "archivo físico de facturas en los locales."),
        ("Menor desperdicio de alimentos:", "el escandallo incorpora el porcentaje de merma de cada ingrediente, "
                                            "lo que ayuda a los locales a medir y controlar las pérdidas de "
                                            "insumos."),
        ("Menos traslados:", "el trabajo remoto evita los viajes diarios a una oficina y sus emisiones."),
    ]:
        d.vineta(txt, rotulo=rot)

    # ------------------------------------------------------------------ 3
    d.seccion("3. Controles operacionales")
    d.parrafo("Según el criterio de la cátedra, los controles operacionales son obligatorios para los aspectos "
              "significativos. Aunque ninguno lo es, el equipo adopta controles preventivos para mantener el "
              "impacto en su nivel actual, eligiendo en cada caso entre eliminar el aspecto, sustituirlo por uno "
              "de menor significancia, establecer controles de ingeniería o fijar pautas de operación:")
    d.tabla(
        ["Aspecto", "Control operacional", "Tipo", "Medición", "Objetivo"],
        [
            ["Energía eléctrica (equipos)",
             "Activar el modo de ahorro de energía, apagar equipos y desconectar cargadores al terminar la jornada.",
             "Pautas de operación", "Revisión semestral de la configuración de los equipos",
             "No consumir más energía que la necesaria"],
            ["Energía eléctrica indirecta (nube)",
             "Detener las instancias de prueba que no se usan y dimensionar los planes según el consumo real.",
             "Control de ingeniería", "Panel de consumo de cada proveedor y alertas de facturación (R4)",
             "Evitar recursos ociosos en los centros de datos"],
            ["Combustibles y emisiones",
             "Priorizar reuniones virtuales y compartir vehículo en las presenciales.",
             "Sustitución", "Cantidad de traslados por mes", "Reducir los traslados"],
            ["Material de oficina",
             "Trabajar con documentación digital e imprimir solo lo indispensable, en papel reciclado.",
             "Eliminación", "Resmas utilizadas por año", "Mantener un consumo de papel mínimo"],
            ["RAEE y baterías",
             "Extender la vida útil de los equipos y entregar los desechados a gestores habilitados.",
             "Pautas de operación", "Constancia de entrega al gestor", "Ningún RAEE en la basura común"],
            ["Residuos asimilables a urbanos",
             "Separar en origen papel, cartón y plástico para su reciclaje.",
             "Pautas de operación", "Separación en cada puesto de trabajo", "Reciclar los embalajes"],
        ],
        anchos=[78, 150, 70, 96, 97], junta=True,
    )
    d.parrafo([
        ("La gestión de los RAEE se ajusta a la ", {}),
        ("Ley 14.321 de la Provincia de Buenos Aires", {"b": True}),
        (" " + R.n("ley14321") + ", que regula la gestión sustentable de estos residuos en el territorio provincial, donde residen los "
         "integrantes del equipo. Las baterías no deben desecharse junto con los residuos domiciliarios.", {}),
    ])

    # ------------------------------------------------------------------ 4
    d.seccion("4. Salud ocupacional")
    d.parrafo("El trabajo de desarrollo implica permanecer muchas horas sentado y frente a pantallas, lo que "
              "puede provocar problemas posturales y fatiga visual. Como el equipo trabaja en sus hogares, cada "
              "integrante es responsable de su puesto de trabajo, siguiendo estas pautas:")
    for rot, txt in [
        ("Postura:", "silla con respaldo, pantalla a la altura de los ojos y apoyo para los pies; en notebooks, "
                     "uso de soporte o teclado externo."),
        ("Descanso visual:", "pausas periódicas para alejar la vista de la pantalla y uso del modo de luz "
                             "nocturna en horario vespertino."),
        ("Pausas activas:", "levantarse y moverse entre bloques de trabajo."),
        ("Iluminación:", "luz natural o lámparas LED que eviten reflejos sobre la pantalla."),
    ]:
        d.vineta(txt, rotulo=rot)

    # ------------------------------------------------------------------ 5
    d.seccion("5. Plan de contingencia")
    d.parrafo("Para las situaciones de emergencia identificadas en la caracterización se define el siguiente "
              "protocolo:")
    for rot, txt in [
        ("Sobrecalentamiento o batería hinchada:", "apagar y desconectar el equipo, dejar de usarlo, ubicarlo "
                                                   "lejos de materiales inflamables y entregar la batería a un "
                                                   "gestor de RAEE."),
        ("Incendio o cortocircuito:", "cortar la energía, no usar agua sobre equipos eléctricos, utilizar un "
                                      "matafuego apto para fuegos eléctricos y llamar a los bomberos si el fuego "
                                      "no se controla."),
        ("Continuidad del trabajo:", "avisar al equipo y retomar las tareas desde otro equipo, recuperando el "
                                     "trabajo desde el repositorio y las copias de seguridad, de forma coherente "
                                     "con el plan de contingencia del riesgo R3."),
    ]:
        d.vineta(txt, rotulo=rot)

    # ------------------------------------------------------------------ 6
    d.seccion("6. Conclusión")
    d.parrafo("Al ser una aplicación web desarrollada de forma remota y alojada en la nube, Scandalo no presenta "
              "aspectos ambientales significativos según el método de la cátedra: el mayor valor obtenido está "
              "muy por debajo del umbral de 30. Aun así, se definieron controles preventivos sobre el consumo "
              "eléctrico, los traslados y, sobre todo, la disposición de los residuos electrónicos.")
    d.parrafo("Esta etapa se relaciona con las anteriores: el trabajo remoto definido en Localización es la "
              "principal razón del bajo impacto, la exclusión de alquiler, energía e internet de la etapa de "
              "Costos es coherente con ese esquema, y el plan de contingencia se apoya en el riesgo R3. Además, "
              "el producto genera impactos positivos, al reducir el uso de papel y ayudar a los locales a "
              "controlar el desperdicio de alimentos.")
    R.ref("cat_ambiental")  # material de la cátedra: en Referencias, sin cita en el texto
    d.referencias(R.lista())
    return d
