# Generador de documentos Scandalo

Código que produce los `.docx`, `.pdf` y el Excel anexo de Costos de `Documentacion/`. Los documentos **no se editan a mano**: se modifica el `.py` de la etapa y se regenera (si no, el cambio se pierde en la próxima generación).

## Contenido

| Archivo | Para qué sirve |
|---|---|
| `generar.py` | Punto de entrada. Genera el `.docx` de cada etapa y lo convierte a `.pdf` con LibreOffice; también regenera el Excel de Costos. |
| `scandalo_docx.py` | Estilo Scandalo (página A4 crema, banda de título, barras de sección, tablas, viñetas, notas al pie, lista de Referencias). Los valores de formato se cambian **solo acá**. |
| `referencias.py` | Fuentes en APA 7 (`REFS`) y la clase `Citador`: `R.c("clave")` → `(Autor, año)`, `R.n("clave")` → `(año)`, `R.lista()` → lista ordenada para `d.referencias(...)`. |
| `costos_datos.py` | Fuente única de datos y cálculos de Costos (precios, horas, escenarios, CAPEX, OPEX). La usan el documento y el Excel. |
| `rentabilidad_datos.py` | Datos y cálculos de Rentabilidad (precios, clientes, tasa, VAN, TIR, sensibilidad). |
| `costos_excel.py` | Arma `Parte 1/1.6 Costos/Anexo - Costos Scandalo.xlsx` con fórmulas (openpyxl). |
| `diagramas.py` | Diagramas UML (casos de uso, secuencia, comunicación, objetos) y bocetos de pantallas, dibujados con matplotlib en los colores de Scandalo. Se insertan con `d.figura(...)`. |
| `pantallas.py` | Ubica las pantallas de Figma en `Documentacion/Pantallas de Figma/` (`ruta("dashboard-screen")`). Si se reexporta una pantalla, se reemplaza el PNG ahí con el mismo nombre. |
| `integrador.py` | Documento único del Proyecto Final (`Documentacion/Proyecto Final/`). Une las 15 etapas con portada, índice con páginas (dos pasadas), separadores de Parte 1 y 2, y renumera secciones y figuras por capítulo (`13.2.4`, `Figura 13.6`). Se genera con `python generar.py integrado`. |
| `exportar_md.py` | Exporta a Markdown los `.docx` de las etapas que sirven para programar, con sus figuras, y el esquema de las 20 tablas (de `etapas/diseno.py`). Lo usa `python generar.py prompt`, que además copia las pantallas de Figma a `Prompt desarrollo/v1/docs/`. |
| `etapas/<etapa>.py` | Contenido de cada etapa: `ETAPA`, `CARPETA`, `ARCHIVO` y `construir(DocScandalo)`. |
| `instalar_fuentes.ps1` | Instala y registra Poppins para el usuario en Windows (ver paso 1). |
| `fuentes/` | Copia de la fuente **Poppins** (licencia SIL OFL, `OFL.txt`) para instalar en un equipo nuevo. |
| `requirements.txt` | Dependencias de Python. |

## Puesta en marcha en un equipo nuevo

Se necesita: **Python 3.10 o superior**, **LibreOffice** y la fuente **Poppins** instalada en el sistema.

### 0. Revisar los nombres con tilde

Si la carpeta llegó en un zip hecho en macOS y se descomprimió con el Explorador de Windows, los nombres con tilde pueden quedar rotos (`Localizaci├│n`, `An├ílisis`, `Tecnolog├¡a`). En ese caso el generador crea carpetas nuevas duplicadas. Renombrarlos a la forma correcta antes de generar (o descomprimir con 7-Zip, que respeta UTF-8).

### 1. Instalar la fuente Poppins

- **macOS:** copiar los `.ttf` de `fuentes/` a `~/Library/Fonts` (o doble clic en cada uno → Instalar).
- **Windows:** seleccionar los `.ttf` de `fuentes/`, clic derecho → *Instalar para todos los usuarios*. Si se instala solo para el usuario actual, LibreOffice no la ve hasta cerrar sesión y volver a entrar.
- **Windows, sin permisos de administrador (recomendado):** desde `_generador`, ejecutar `powershell -NoProfile -ExecutionPolicy Bypass -File .\instalar_fuentes.ps1`. Copia los `.ttf` a la carpeta de fuentes del usuario, los registra en el registro de Windows y avisa al sistema, así LibreOffice los ve sin cerrar sesión. Si `generar.py` avisa que el PDF salió sin Poppins aunque la fuente "esté instalada", correr este script: pasó el 2026-12-14, cuando los archivos estaban en la carpeta pero no registrados.
- **Linux:** copiarlos a `~/.local/share/fonts` y ejecutar `fc-cache -f`.

Sin Poppins, LibreOffice la reemplaza por otra fuente y el PDF sale distinto. `generar.py` avisa si pasa.

### 2. Instalar LibreOffice

Desde https://www.libreoffice.org (en macOS también `brew install --cask libreoffice`). `generar.py` lo busca solo en las rutas habituales; si no lo encuentra, definir la variable de entorno `SOFFICE` con la ruta al ejecutable `soffice`.

### 3. Crear el entorno virtual de Python

Fuera de la carpeta del proyecto, para no meterlo en el zip (ejemplo en macOS/Linux):

```bash
python3 -m venv ~/venv-scandalo
```

```bash
~/venv-scandalo/bin/pip install -r requirements.txt
```

En Windows: `py -m venv %USERPROFILE%\venv-scandalo` y luego `%USERPROFILE%\venv-scandalo\Scripts\pip install -r requirements.txt`.

### 4. Generar

Desde esta carpeta (`Documentacion/_generador`):

```bash
~/venv-scandalo/bin/python generar.py
```

Sin argumentos regenera las 16 etapas (incluida Objetivos), el Excel, el documento integrador y la especificación en Markdown del paquete de desarrollo (`prompt`); este último tarda alrededor de un minuto porque convierte dos veces. Para una sola etapa: `python generar.py costos`; para el Excel: `python generar.py excel`. Los nombres de etapa son los de `ETAPAS` en `generar.py`.

Después de generar, borrar las carpetas `__pycache__` que deja Python (no forman parte del proyecto).

### 5. Verificar

Abrir el PDF generado y compararlo con otro de `Documentacion/` (por ejemplo `Parte 1/1.1 Conceptualizaciones básicas/Objetivos/Objetivos - Scandalo.pdf`): fondo crema, banda `SCANDALO`, barras naranjas, tablas con encabezado dorado y filas alternadas, todo en Poppins. Cantidad de páginas esperada al 2026-12-14: Conceptualizaciones básicas 9, Dominio y requerimientos 45, Diseño 16, Arquitectura 16, Manual de usuario 18, Proyecto Final (integrador) 179, Objetivos 3, Estudio de mercado 6, Localización 4, Análisis de riesgos 4, Costos 13, Inversión 6, Financiamiento 5, Rentabilidad 8, Responsabilidad legal 8, Impacto ambiental 6, Tecnología 11, Supuestos técnicos 8 (puede variar en ±1 si cambia la versión de LibreOffice).

## Agregar una etapa nueva

1. Copiar una etapa existente como modelo (`etapas/tecnologia.py` es la más completa) y crear `etapas/<etapa>.py`.
2. Al principio de `construir`: `d = DocScandalo(etapa=ETAPA)` y `R = Citador()`; al final, `d.referencias(R.lista())` antes de los anexos y `return d`. Bloques disponibles: `seccion`, `subseccion`, `parrafo` (`destacado`, `nota_destacada`), `vineta` (`rotulo`), `tabla` (`encabezados, filas, anchos, col1_negrita, negrita_cols, junta`) y notas al pie `{"nota": ...}` (solo para aclaraciones, no para fuentes). Un contenido puede ser texto o una lista de runs `(texto, {"b": True})`.
3. Agregar las fuentes nuevas a `referencias.py` (APA 7: autor, fecha, título, fecha de acceso y URL).
4. Sumar el nombre del módulo a `ETAPAS` en `generar.py` y ejecutar `python generar.py <etapa>`.
