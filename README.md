# Scandalo — Proyecto Final

Documentación del Proyecto Final de **Ingeniería en Sistemas de Información**. UTN, Facultad Regional Delta, ciclo 2026. Docentes: Ing. José Luis Gobbe e Ing. David Tua.

**Scandalo** es una aplicación web de gestión financiera y costeo de recetas (escandallos) para negocios gastronómicos del AMBA. Lee con OCR e IA las facturas y los remitos de compra, actualiza el precio de cada insumo y recalcula el costo y el margen de cada plato. Así el local sabe cuánto le cuesta realmente lo que vende, aun con inflación.

**Integrantes:** Ancherama Ignacio, Della Vecchia Priscila, Gonzalez Tomás, Sanchez Agustín, Trotta Milagros y Vazquez Julián.

---

## Por dónde empezar

| Si querés… | Abrí |
|---|---|
| Leer el proyecto completo | [`Documentacion/Proyecto Final/Proyecto Final - Scandalo.pdf`](Documentacion/Proyecto%20Final/Proyecto%20Final%20-%20Scandalo.pdf): portada, índice y los 15 capítulos en un solo documento (179 páginas), con todas las Referencias al final. |
| Leer una etapa suelta | La carpeta de la etapa en `Documentacion/Parte 1/` o `Documentacion/Parte 2/`, que tiene el `.pdf` y el `.docx`. |
| Ver las pantallas de la aplicación | [`Documentacion/Pantallas de Figma/`](Documentacion/Pantallas%20de%20Figma): las 15 pantallas en PNG. El archivo editable está en [Figma](https://www.figma.com/design/0lRXPVs7u5p6M9bbssqA9f/Scandalo---Prototipo). |
| Ver qué falta | [`Documentacion/Pendientes.md`](Documentacion/Pendientes.md) |
| Saber por qué se decidió algo | El archivo `Decisiones - <Etapa>.md` de la carpeta de esa etapa. |
| Ver las devoluciones de la cátedra | [`Documentacion/Revisiones/`](Documentacion/Revisiones) |
| Revisar los supuestos técnicos (para el equipo) | [`Documentacion/Revisión del equipo/Supuestos técnicos - Scandalo.pdf`](Documentacion/Revisi%C3%B3n%20del%20equipo/Supuestos%20t%C3%A9cnicos%20-%20Scandalo.pdf): cada supuesto técnico con su justificación y una columna para responder OK, Cambiar o Duda. |
| Preparar a la IA que va a programar el sistema | [`Prompt desarrollo/v1/LEEME.md`](Prompt%20desarrollo/v1/LEEME.md): CLAUDE.md, metodología de trabajo, configuración de los servicios y la especificación en Markdown. |
| Modificar o regenerar un documento | [`Documentacion/_generador/README.md`](Documentacion/_generador/README.md) |

## Estructura del repositorio

```
├── README.md                     # Este archivo
├── CLAUDE.md                     # Reglas de trabajo, formato y estado del proyecto (contexto completo)
├── Scandalo Propuesta Técnica…   # Propuesta técnica original del equipo (stack y diagramas)
├── Clases/                       # Notas de clase
├── Prototipo/prototipo/          # Demo en FastAPI + SQLite + Docker (costeo de una pizzería)
├── Diapositivas/ · Proyectos Pasados/ · Estudio de Mercado/ · Analisis de Riesgos/   # Material de consulta (ver abajo)
└── Documentacion/
    ├── Proyecto Final/           # Documento integrador (.docx + .pdf + Decisiones)
    ├── Parte 1/                  # Formulación del proyecto (capítulos 1 a 11)
    ├── Parte 2/                  # Construcción del proyecto (capítulos 12 a 15)
    ├── Pantallas de Figma/       # Las 15 pantallas del prototipo en PNG, en el orden del Manual
    ├── Pendientes.md             # Todo lo abierto: decisiones del equipo, propuestas, revisiones externas
    ├── Revisiones/               # Devoluciones de la cátedra y correcciones aplicadas
    ├── Revisión del equipo/      # Supuestos técnicos para que el equipo los evalúe (interno)
    ├── _generador/               # Código Python que genera todos los .docx/.pdf, el Excel y el integrador
    └── _originales/              # PDF originales de las primeras etapas (antes de estandarizar el formato)
```

Cada carpeta de etapa tiene `<Etapa> - Scandalo.docx`, el mismo documento en `.pdf` y `Decisiones - <Etapa>.md`, salvo en Estudio de mercado, Localización, Análisis de riesgos y Objetivos, que son anteriores a ese registro.

## Qué tiene cada documento

### Parte 1 — Formulación del proyecto

| Cap. | Documento | Contenido |
|---|---|---|
| 1.1 | **Conceptualizaciones básicas** | Resumen ejecutivo, problema y objetivos (general y 7 específicos), diagnóstico, población objetivo (8.091 sociedades gastronómicas en CABA y PBA), factibilidad operativa, marco lógico, cronograma de 5 meses (740 h), monto del proyecto, dirección y marco institucional. Adentro está `Objetivos/`, el documento aprobado por la cátedra que este capítulo absorbe. |
| 1.2 | **Estudio de mercado** | Segmentos, competencia (sistemas integrales, plataformas de food cost y planillas manuales), demanda con inflación (IPC INDEC), comercialización y resultados de la encuesta. |
| 1.3 | **Tecnología** | Tecnologías disponibles y elegidas: Angular (Vercel), Java + Spring Boot (Render), OCR con Python + docTR + pdfminer.six, Supabase (PostgreSQL, archivos y autenticación) y DeepSeek. Define los 7 módulos. |
| 1.4 | **Localización** | Factores locacionales. Macrolocalización en el AMBA; microlocalización en home office con reuniones en Campana; expansión a Parque Patricios. |
| 1.5 | **Inversión** | Inversión total de USD 43.109,23: USD 33.497,37 de aporte no dinerario de los socios y USD 9.611,86 a desembolsar (diferida, capital de trabajo de 12 meses e imprevistos). |
| 1.6 | **Costos** | CAPEX de USD 33,33 y OPEX de USD 725,39 por mes, con detalle de horas, nube, IA, dominio y marca. Incluye el **Excel anexo** con fórmulas. |
| 1.7 | **Financiamiento** | 100% aporte propio de los 6 socios, en 5 cuotas de USD 320,40 cada uno, sin deuda. Evolución de la caja. |
| 1.8 | **Rentabilidad** | Precios de USD 20 / 40, escenarios pesimista, realista y optimista, Payback, VAN y TIR. Caso realista: VAN +USD 16.654,91 y TIR 17,9%. |
| 1.9 | **Responsabilidad legal** | Leyes aplicables (datos personales, delitos informáticos, propiedad intelectual, marcas, consumidor), licenciamiento SaaS y modelo de Términos y Condiciones y Política de Privacidad. |
| 1.10 | **Análisis de riesgos** | Riesgos R1 a R5 (OCR, seguridad, caídas, APIs externas, adopción), matriz de probabilidad e impacto, medidas de control y planes de contingencia. |
| 1.11 | **Impacto ambiental** | Aspectos ambientales evaluados por severidad × frecuencia, controles, residuos electrónicos, salud ocupacional y contingencias. |

### Parte 2 — Construcción del proyecto

| Cap. | Documento | Contenido |
|---|---|---|
| 2.1 | **Dominio y requerimientos** | Alcance, roles (Dueño, Encargado, Cocinero) y planes. Incluye además: <ul><li>42 requisitos funcionales y 12 no funcionales (IEEE 29148);</li><li>31 casos de uso;</li><li>diagramas de secuencia, de comunicación y de objetos;</li><li>las pantallas de Figma.</li></ul> |
| 2.2 | **Diseño** | 12 patrones de diseño, diagrama de clases del dominio y modelo de datos con 20 tablas PostgreSQL y su diccionario. |
| 2.3 | **Arquitectura** | Monolito en capas con un servicio OCR separado, diagramas de componentes y de despliegue, entornos, y plan de pruebas (CP-01 a CP-12) con herramientas por capa. |
| 2.4 | **Manual de usuario** | Uso de la aplicación paso a paso, en el orden del menú, con las pantallas, más los mensajes y la solución de problemas. |

## Cómo regenerar los documentos

Los `.docx` y `.pdf` **no se editan a mano**: se generan con código desde `Documentacion/_generador/`. El contenido de cada etapa está en `etapas/<etapa>.py` y el formato común en `scandalo_docx.py`.

1. Preparar el equipo una sola vez: Python, LibreOffice y la fuente Poppins. Los pasos están en [`_generador/README.md`](Documentacion/_generador/README.md).
2. Desde `Documentacion/_generador`, con el Python del entorno virtual:

   ```
   python generar.py                 # todas las etapas, el Excel de Costos y el integrador
   python generar.py costos          # una sola etapa
   python generar.py excel           # solo el Excel anexo de Costos
   python generar.py integrado       # solo el documento integrador (~1 minuto)
   ```

3. Cada vez que cambie una etapa, hay que regenerar también el integrador y revisar el PDF.

## Formato

Todos los documentos usan el mismo estilo:

- página A4 con fondo crema y fuente Poppins;
- banda **SCANDALO** al comienzo;
- secciones con barras naranjas;
- tablas con encabezado dorado y filas alternadas;
- citas en APA 7, con Referencias al final de cada etapa.

La especificación completa está en `CLAUDE.md`, §4.

## Material de consulta

Además de la documentación, el repositorio guarda el material que el equipo usa como referencia. No forma parte de los entregables:

- `Diapositivas/`: diapositivas de la cátedra de cada etapa (marco teórico).
- `Proyectos Pasados/`: proyectos aprobados de otros grupos, que se usan como guía de estructura.
- `Estudio de Mercado/` y `Analisis de Riesgos/`: material viejo de las primeras etapas, ya reemplazado por los documentos de `Documentacion/`.
- `Clases/`: notas de clase.
