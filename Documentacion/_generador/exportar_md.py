"""Exporta los .docx de las etapas a Markdown, para que una IA de desarrollo los lea (2026-12-14).

Uso:  python exportar_md.py <carpeta_destino>
      (generar.py lo llama con:  python generar.py prompt)

Lee los .docx ya generados en Documentacion/ (que siempre deben estar al día) y escribe un .md por etapa con sus
figuras en <destino>/figuras/<etapa>/. Reconoce el estilo Scandalo por el formato de cada párrafo:
- subtítulo de la banda (Bold 13, #E49514)   -> "# Etapa"
- barra de sección (texto blanco)            -> "## …"
- subsección (Bold 11,5, #B87900)            -> "### …"
- viñeta ("•\t" al comienzo)                 -> "- …" (el rótulo en negrita)
- tablas                                     -> tablas Markdown (celdas con varias líneas unidas por <br>)
- imágenes                                   -> archivo PNG y enlace; el epígrafe "Figura N." queda en cursiva
Las notas al pie de Word se agregan al final como "Notas".
"""

import os
import re
import shutil
import sys

from docx import Document
from docx.oxml.ns import qn
from docx.table import Table
from docx.text.paragraph import Paragraph

AQUI = os.path.dirname(os.path.abspath(__file__))
DOCUMENTACION = os.path.dirname(AQUI)

# (archivo .md, carpeta del .docx relativa a Documentacion, nombre del .docx sin extensión)
EXPORTAR = [
    ("01-conceptualizaciones.md", "Parte 1/1.1 Conceptualizaciones básicas", "Conceptualizaciones básicas - Scandalo"),
    ("02-tecnologia.md", "Parte 1/1.3 Tecnología", "Tecnología - Scandalo"),
    ("03-costos.md", "Parte 1/1.6 Costos", "Costos - Scandalo"),
    ("04-responsabilidad-legal.md", "Parte 1/1.9 Responsabilidad legal", "Responsabilidad legal - Scandalo"),
    ("05-analisis-de-riesgos.md", "Parte 1/1.10 Análisis de riesgos", "Análisis de riesgos - Scandalo"),
    ("06-dominio-y-requerimientos.md", "Parte 2/2.1 Dominio y requerimientos", "Dominio y requerimientos - Scandalo"),
    ("07-diseno.md", "Parte 2/2.2 Diseño", "Diseño - Scandalo"),
    ("08-arquitectura.md", "Parte 2/2.3 Arquitectura", "Arquitectura - Scandalo"),
    ("09-manual-de-usuario.md", "Parte 2/2.4 Manual de usuario", "Manual de usuario - Scandalo"),
    ("10-supuestos-tecnicos.md", "Revisión del equipo", "Supuestos técnicos - Scandalo"),
]


def _color(run):
    try:
        c = run.font.color.rgb
        return str(c) if c is not None else None
    except (AttributeError, ValueError):
        return None


def _texto_md(par, negrita_todo=False):
    """Texto del párrafo con **negrita** por run (sin marcar si todo el párrafo ya es un título)."""
    partes = []
    for r in par.runs:
        t = r.text
        if not t or t == "•\t":
            continue
        if r.bold and not negrita_todo and t.strip():
            ini, fin = len(t) - len(t.lstrip()), len(t.rstrip())
            t = f"{t[:ini]}**{t[ini:fin]}**{t[fin:]}"
        partes.append(t)
    # hipervínculos (no aparecen en par.runs)
    for h in par._p.findall(qn("w:hyperlink")):
        partes.append("".join(x.text or "" for x in h.iter(qn("w:t"))))
    texto = "".join(partes).replace("****", "")
    return texto


def _imagenes(par):
    return [b.get(qn("r:embed")) for b in par._p.iter("{http://schemas.openxmlformats.org/drawingml/2006/main}blip")]


def _celda(celda):
    lineas = [_texto_md(p).strip() for p in celda.paragraphs]
    # celda toda en negrita (encabezado, primera columna): sin marcas
    lineas = [l[2:-2] if l.startswith("**") and l.endswith("**") and l.count("**") == 2 else l for l in lineas]
    return "<br>".join(l for l in lineas if l).replace("|", "\\|")


def exportar(ruta_docx, ruta_md, carpeta_fig, rel_fig):
    doc = Document(ruta_docx)
    os.makedirs(carpeta_fig, exist_ok=True)
    salida, n_img = [], 0
    for hijo in doc.element.body.iterchildren():
        if hijo.tag == qn("w:tbl"):
            t = Table(hijo, doc)
            filas = [[_celda(c) for c in fila.cells] for fila in t.rows]
            if not filas:
                continue
            if len(filas[0]) == 1:  # banda o recuadro de una sola celda
                salida += [f"> {x}" for x in filas[0] if x and x != "SCANDALO"] + [""]
                continue
            salida.append("| " + " | ".join(filas[0]) + " |")
            salida.append("|" + "---|" * len(filas[0]))
            for f in filas[1:]:
                # filas combinadas (todas las celdas iguales): una sola celda con el texto
                if len(set(f)) == 1:
                    f = [f[0]] + [""] * (len(f) - 1)
                salida.append("| " + " | ".join(f) + " |")
            salida.append("")
            continue
        if hijo.tag != qn("w:p"):
            continue
        p = Paragraph(hijo, doc)
        rids = _imagenes(p)
        for rid in rids:
            parte = doc.part.related_parts[rid]
            n_img += 1
            ext = os.path.splitext(parte.partname)[1] or ".png"
            nombre = f"figura-{n_img:02d}{ext}"
            with open(os.path.join(carpeta_fig, nombre), "wb") as f:
                f.write(parte.blob)
            salida += [f"![Figura {n_img}]({rel_fig}/{nombre})", ""]
        texto = p.text
        if not texto.strip():
            continue
        if salida and salida[-1].startswith("- ") and not texto.startswith("•\t"):
            salida.append("")
        runs = [r for r in p.runs if r.text.strip() and r.text != "•\t"]
        r0 = runs[0] if runs else None
        size = r0.font.size.pt if r0 is not None and r0.font.size else None
        col = _color(r0) if r0 is not None else None
        if col == "FFFFFF":
            salida += [f"## {texto.strip()}", ""]
        elif size == 24:
            continue  # banda "SCANDALO"
        elif col == "E49514" and size == 13:
            salida += [f"# {texto.strip()}", ""]
        elif col == "B87900" and size == 11.5:
            salida += [f"### {texto.strip()}", ""]
        elif texto.startswith("•\t"):
            salida.append("- " + _texto_md(p).strip())
        elif re.match(r"^Figura \d+\. ", texto):
            salida += [f"*{texto.strip()}*", ""]
        else:
            salida += [_texto_md(p).strip(), ""]
    # notas al pie
    notas = []
    try:
        for rel in doc.part.rels.values():
            if rel.reltype.endswith("/footnotes"):
                from lxml import etree
                raiz = etree.fromstring(rel.target_part.blob)
                for nota in raiz.findall(qn("w:footnote")):
                    nid = int(nota.get(qn("w:id")))
                    if nid > 0:
                        txt = "".join(x.text or "" for x in nota.iter(qn("w:t"))).strip()
                        if txt:
                            notas.append(f"{nid}. {txt}")
    except Exception:  # noqa: BLE001 (las notas son un agregado; si fallan no se pierde el documento)
        pass
    if notas:
        salida += ["## Notas", ""] + notas + [""]
    texto = "\n".join(salida)
    texto = re.sub(r"\n{3,}", "\n\n", texto).strip() + "\n"
    with open(ruta_md, "w", encoding="utf-8", newline="\n") as f:
        f.write(texto)
    if n_img == 0:
        shutil.rmtree(carpeta_fig, ignore_errors=True)
    return n_img


def esquema(ruta_md):
    """Columnas de las 20 tablas y enumeraciones, tomadas de etapas/diseno.py (en el .docx solo están en figuras)."""
    sys.path.insert(0, AQUI)
    from etapas import diseno
    L = ["# Esquema de datos (columnas de las 20 tablas)", "",
         "Exportado de `etapas/diseno.py`, la misma fuente que dibuja el diagrama de datos de Diseño (sección 4). "
         "«Nueva» marca lo que Diseño o Arquitectura agregaron a la propuesta técnica del equipo. Las claves foráneas "
         "apuntan a la tabla que indica el nombre de la columna (por ejemplo, `proveedor_id` → PROVEEDORES); "
         "`invitado_por`, `confirmado_por` y `creado_por` → USUARIOS. La obligatoriedad de cada columna sale de los requisitos y del diccionario "
         "de datos (Diseño 4.6); si no está clara, se consulta.", ""]
    for area in diseno.AREAS:
        L += [f"## {area}", ""]
        for nombre, (ar, nueva, cols, contenido, restr) in diseno.TABLAS.items():
            if ar != area:
                continue
            L += [f"### {nombre}" + (" (nueva)" if nueva else ""), "", contenido, "",
                  "| Clave | Columna | Tipo | Nueva |", "|---|---|---|---|"]
            L += [f"| {k or ''} | `{c}` | `{t}` | {'sí' if nv else ''} |" for k, c, t, nv in cols]
            L += ["", f"**Restricciones:** {restr}", ""]
    L += ["## Enumeraciones (varchar con CHECK)", "", "| Enumeración | Valores |", "|---|---|"]
    L += [f"| {n} | {', '.join(v)} |" for n, v in diseno.ENUMS]
    with open(ruta_md, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(L) + "\n")
    print("OK", os.path.basename(ruta_md), f"({len(diseno.TABLAS)} tablas)")


def exportar_todo(destino):
    os.makedirs(destino, exist_ok=True)
    fig_raiz = os.path.join(destino, "figuras")
    shutil.rmtree(fig_raiz, ignore_errors=True)
    for md, carpeta, archivo in EXPORTAR:
        docx = os.path.join(DOCUMENTACION, carpeta, archivo + ".docx")
        base = md[:-3]
        n = exportar(docx, os.path.join(destino, md), os.path.join(fig_raiz, base), f"figuras/{base}")
        print("OK", md, f"({n} figuras)")
    esquema(os.path.join(destino, "07b-esquema-de-datos.md"))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    exportar_todo(sys.argv[1])
