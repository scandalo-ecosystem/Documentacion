"""Genera el .docx y el .pdf de cada etapa dentro de Documentacion/<Etapa>/.

Uso (con un Python que tenga las dependencias de requirements.txt):
    python generar.py                 # todas las etapas + el Excel anexo de Costos
    python generar.py objetivos       # solo una etapa
    python generar.py costos excel    # varias; "excel" regenera el anexo de Costos
    python generar.py integrado       # documento único del Proyecto Final (integrador.py)

El PDF se obtiene convirtiendo el .docx con LibreOffice, así ambos quedan iguales.
Requiere la fuente Poppins instalada en el sistema (copia en _generador/fuentes/).
LibreOffice se busca solo; si no lo encuentra, indicar la ruta en la variable de
entorno SOFFICE (ej. SOFFICE="C:\\Program Files\\LibreOffice\\program\\soffice.exe").
Puesta en marcha en un equipo nuevo: ver README.md de esta carpeta.
"""

import glob
import importlib
import os
import shutil
import subprocess
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
DOCUMENTACION = os.path.dirname(AQUI)
sys.path.insert(0, AQUI)

from scandalo_docx import DocScandalo  # noqa: E402

ETAPAS = ["conceptualizaciones", "objetivos", "estudio_de_mercado", "localizacion", "analisis_de_riesgos", "costos", "inversion", "financiamiento", "rentabilidad",
          "responsabilidad_legal", "impacto_ambiental", "tecnologia",
          "dominio_requerimientos", "diseno", "arquitectura", "manual_usuario",
          "supuestos_tecnicos"]  # el último es interno (Revisión del equipo), no entra en el integrador
# Paquete para la IA de desarrollo (Prompt desarrollo/<versión>): especificación en Markdown + pantallas de Figma
PROMPT_VERSION = "v1"
PROMPT_DOCS = os.path.join(os.path.dirname(DOCUMENTACION), "Prompt desarrollo", PROMPT_VERSION, "docs")
EXCEL_COSTOS = os.path.join(DOCUMENTACION, "Parte 1", "1.6 Costos", "Anexo - Costos Scandalo.xlsx")


def buscar_soffice():
    """Devuelve la ruta del ejecutable de LibreOffice (macOS, Windows o Linux)."""
    if os.environ.get("SOFFICE"):
        return os.environ["SOFFICE"]
    for nombre in ("soffice", "libreoffice"):
        ruta = shutil.which(nombre)
        if ruta:
            return ruta
    candidatos = [
        "/opt/homebrew/bin/soffice",
        "/usr/local/bin/soffice",
        "/Applications/LibreOffice.app/Contents/MacOS/soffice",
        r"C:\Program Files\LibreOffice\program\soffice.exe",
        r"C:\Program Files (x86)\LibreOffice\program\soffice.exe",
        "/usr/bin/soffice",
        "/usr/bin/libreoffice",
    ]
    candidatos += glob.glob("/opt/libreoffice*/program/soffice")
    for ruta in candidatos:
        if os.path.exists(ruta):
            return ruta
    sys.exit("No se encontró LibreOffice. Instalarlo (https://www.libreoffice.org) o indicar la ruta "
             "en la variable de entorno SOFFICE. Ver README.md.")


def verificar_fuentes(pdf):
    """Avisa si el PDF no tiene embebida la fuente Poppins (señal de que no está instalada)."""
    try:
        import pymupdf
    except ImportError:
        return
    with pymupdf.open(pdf) as d:
        fuentes = {f[3] for p in d for f in p.get_fonts()}
    if not any("Poppins" in f for f in fuentes):
        print(f"  ATENCIÓN: {os.path.basename(pdf)} salió sin la fuente Poppins ({', '.join(sorted(fuentes))}). "
              "Instalar las fuentes de _generador/fuentes/ y volver a generar.")


def generar(nombre, soffice):
    mod = importlib.import_module(f"etapas.{nombre}")
    carpeta = os.path.join(DOCUMENTACION, mod.CARPETA)
    os.makedirs(carpeta, exist_ok=True)
    docx = os.path.join(carpeta, mod.ARCHIVO + ".docx")
    mod.construir(DocScandalo).guardar(docx)
    subprocess.run([soffice, "--headless", "--convert-to", "pdf", "--outdir", carpeta, docx],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print("OK", docx, "+ .pdf")
    verificar_fuentes(os.path.join(carpeta, mod.ARCHIVO + ".pdf"))


def generar_excel():
    import costos_excel
    costos_excel.construir(EXCEL_COSTOS)
    print("OK", EXCEL_COSTOS)


def generar_prompt():
    """Exporta la especificación a Markdown y copia las pantallas de Figma al paquete de la IA de desarrollo.
    Usa los .docx ya generados: regenerar antes las etapas que hayan cambiado."""
    import exportar_md
    exportar_md.exportar_todo(os.path.join(PROMPT_DOCS, "especificacion"))
    destino = os.path.join(PROMPT_DOCS, "pantallas")
    shutil.rmtree(destino, ignore_errors=True)
    shutil.copytree(os.path.join(DOCUMENTACION, "Pantallas de Figma"), destino)
    print("OK", PROMPT_DOCS)


if __name__ == "__main__":
    pedidos = sys.argv[1:] or ETAPAS + ["excel", "integrado", "prompt"]
    soffice = buscar_soffice() if any(p not in ("excel", "prompt") for p in pedidos) else None
    for n in pedidos:
        if n == "excel":
            generar_excel()
        elif n == "prompt":
            generar_prompt()
        elif n == "integrado":
            import integrador
            verificar_fuentes(integrador.generar(DOCUMENTACION, soffice))
        else:
            generar(n, soffice)
