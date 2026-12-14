"""Documento integrador del Proyecto Final: une las 15 etapas en un solo .docx/.pdf.

Estructura: portada, índice (con número de página), Parte 1 (caps. 1 a 11), Parte 2 (caps. 12 a 15).
Cada capítulo es la etapa tal cual se genera sola, con estos cambios automáticos:
- un encabezado propio "Scandalo - <capítulo>" (una sección de Word por capítulo, numeración de páginas continua);
- en lugar de la banda SCANDALO, una banda con el número y el nombre del capítulo;
- secciones renumeradas con el capítulo ("1. Introducción" pasa a "13.1 Introducción", "2.4" pasa a "13.2.4");
- figuras numeradas por capítulo ("Figura 13.6") y las referencias del texto a figuras y secciones ajustadas
  (una "sección" precedida por el nombre de otra etapa, como "Diseño, sección 2.2", apunta a ese capítulo);
- las Referencias de todos los capítulos van juntas al final, en una sola lista alfabética sin repetidos (decisión
  del usuario, 2026-12-14); las letras APA s.f.-a, s.f.-b se asignan para todo el documento, así las citas del
  texto coinciden con esa lista. Los documentos de cada etapa siguen con sus Referencias al final.
Objetivos no va aparte: Conceptualizaciones básicas lo absorbe (cap. 1).

El índice se arma en dos pasadas: la primera genera el PDF con páginas en 0 y de ahí se leen las páginas de cada
título; la segunda escribe los números (el índice ocupa las mismas líneas en las dos).
"""

import importlib
import os
import re
import subprocess

from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING, WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt

import scandalo_docx as S
from referencias import Citador, letras_globales
from scandalo_docx import DocScandalo, _fuente_run, _sombrear

CARPETA = "Proyecto Final"
ARCHIVO = "Proyecto Final - Scandalo"
LOGO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "logo-scandalo.png")  # del prototipo, recortado

PARTES = [
    ("Parte 1", "Formulación del proyecto", [
        ("conceptualizaciones", "Conceptualizaciones básicas"),
        ("estudio_de_mercado", "Estudio de mercado"),
        ("tecnologia", "Tecnología"),
        ("localizacion", "Localización"),
        ("inversion", "Inversión"),
        ("costos", "Costos"),
        ("financiamiento", "Financiamiento"),
        ("rentabilidad", "Rentabilidad"),
        ("responsabilidad_legal", "Responsabilidad legal"),
        ("analisis_de_riesgos", "Análisis de riesgos"),
        ("impacto_ambiental", "Impacto ambiental"),
    ]),
    ("Parte 2", "Construcción del proyecto", [
        ("dominio_requerimientos", "Dominio y requerimientos"),
        ("diseno", "Diseño"),
        ("arquitectura", "Arquitectura"),
        ("manual_usuario", "Manual de usuario"),
    ]),
]

INTEGRANTES = ["Ancherama, Ignacio", "Della Vecchia, Priscila", "Gonzalez, Tomás", "Sanchez, Agustín",
               "Trotta, Milagros", "Vazquez, Julián"]
DOCENTES = ["Ing. José Luis Gobbe", "Ing. David Tua"]


def _capitulos():
    n = 0
    for _, _, caps in PARTES:
        for mod, titulo in caps:
            n += 1
            yield n, mod, titulo


NUM_CAP = {titulo: n for n, _, titulo in _capitulos()}
# nombres con que las etapas se citan entre sí en el texto ("Diseño, sección 2.2")
_ETAPAS_RE = "|".join(sorted((re.escape(t) for t in NUM_CAP), key=len, reverse=True))
RE_SECCION = re.compile(rf"(?:(?P<etapa>{_ETAPAS_RE}), )?(?P<pal>secci[oó]n(?:es)?) (?P<num>\d+(?:\.\d+)*)")
RE_FIGURA = re.compile(r"\bFigura (\d+)\b(?!\.\d)")
RE_TIT1 = re.compile(r"^(\d+)\.\s+(.*)$", re.S)
RE_TIT2 = re.compile(r"^(\d+(?:\.\d+)+)\.?\s+(.*)$", re.S)


class Capitulo(DocScandalo):
    """Una etapa escrita dentro del documento integrador (comparte el Document y las notas al pie)."""

    def __init__(self, base, num, titulo, etapa=None, **_):
        self.etapa = etapa or titulo
        self.doc = base.doc
        self._notas = base._notas
        self.num, self.titulo = num, titulo
        self.base = base
        base.titulos.append((2, f"{num}. {titulo}"))
        sec = self.doc.add_section(WD_SECTION.NEW_PAGE)
        sec.different_first_page_header_footer = False
        sec.header.is_linked_to_previous = False
        hp = sec.header.paragraphs[0]
        for r in list(hp.runs):
            r._element.getparent().remove(r._element)
        hp.alignment = WD_ALIGN_PARAGRAPH.LEFT
        _fuente_run(hp.add_run(f"Scandalo - {titulo}"), size=7.5)
        sec.footer.is_linked_to_previous = True
        base.banda(f"{num}. {titulo}", size=18, primero=True)
        self._primero = True

    # títulos renumerados con el capítulo
    def seccion(self, texto, salto_pagina=False):
        m = RE_TIT1.match(texto)
        if m:
            texto = f"{self.num}.{m.group(1)} {m.group(2)}"
            self.base.titulos.append((3, texto))
        return super().seccion(texto, salto_pagina)

    def subseccion(self, texto):
        m = RE_TIT2.match(texto)
        if m:
            texto = f"{self.num}.{m.group(1)} {m.group(2)}"
        return super().subseccion(texto)

    def figura(self, ruta_png, epigrafe, ancho_pt=S.ANCHO_UTIL_PT):
        self._n_figura = getattr(self, "_n_figura", 0) + 1
        p = self.doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(6)
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.keep_with_next = True
        p.add_run().add_picture(ruta_png, width=Pt(ancho_pt))
        c = self.doc.add_paragraph()
        c.alignment = WD_ALIGN_PARAGRAPH.CENTER
        c.paragraph_format.space_after = Pt(10)
        DocScandalo._runs(self, c, [(f"Figura {self.num}.{self._n_figura}. ", {"b": True, "size": 9, "color": S.C_PIE}),
                                    (epigrafe, {"i": True, "size": 9, "color": S.C_PIE})])
        return self._n_figura

    def _reescribir(self, t):
        def sec(m):
            cap = NUM_CAP[m.group("etapa")] if m.group("etapa") else self.num
            pre = f"{m.group('etapa')}, " if m.group("etapa") else ""
            return f"{pre}{m.group('pal')} {cap}.{m.group('num')}"
        t = RE_SECCION.sub(sec, t)
        return RE_FIGURA.sub(lambda m: f"Figura {self.num}.{m.group(1)}", t)

    def _runs(self, p, runs):
        super()._runs(p, [(self._reescribir(t) if isinstance(t, str) and not o.get("link") else t, o)
                          for t, o in runs])

    def referencias(self, entradas, titulo="Referencias"):
        pass  # van todas juntas al final del documento (Integrador.referencias_finales)

    def guardar(self, ruta):  # lo guarda el integrador
        pass


class Integrador(DocScandalo):
    def __init__(self):
        self.titulos = []          # (nivel, texto): 1 parte, 2 capítulo, 3 sección
        super().__init__(etapa="Proyecto Final", titulo_banda="SCANDALO", subtitulo="Proyecto Final")
        s = self.doc.sections[0]
        s.different_first_page_header_footer = True   # la portada sin encabezado ni pie

    def banda(self, texto, size=24, primero=False, alto=47):
        t = self.doc.add_table(rows=1, cols=1)
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        self._ancho_tabla(t, [S.ANCHO_UTIL_PT])
        self._sin_bordes(t)
        self._margenes_celda(t, 0, 0)
        row = t.rows[0]
        h = OxmlElement("w:trHeight")
        h.set(qn("w:val"), str(alto * 20))
        h.set(qn("w:hRule"), "exact")
        row._tr.get_or_add_trPr().append(h)
        c = row.cells[0]
        _sombrear(c._tc.get_or_add_tcPr(), S.C_BANDA)
        c.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
        p = c.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
        _fuente_run(p.add_run(texto), size=size, color=S.C_TITULO, b=True)
        sp = self.doc.add_paragraph()
        sp.paragraph_format.space_after = Pt(6)

    def _centrado(self, texto, size=10, color=S.C_TEXTO, b=False, antes=0, despues=4):
        p = self.doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(antes)
        p.paragraph_format.space_after = Pt(despues)
        _fuente_run(p.add_run(texto), size=size, color=color, b=b)

    def portada(self):
        logo = self.doc.add_paragraph()
        logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
        logo.paragraph_format.space_before = Pt(18)
        logo.paragraph_format.space_after = Pt(0)
        logo.add_run().add_picture(LOGO, width=Pt(150))
        self._centrado("Aplicación web de gestión financiera y costeo de recetas (escandallos) para negocios "
                       "gastronómicos", size=12, antes=16, despues=36)
        self._centrado("Universidad Tecnológica Nacional", size=12, b=True)
        self._centrado("Facultad Regional Delta", size=12)
        self._centrado("Ingeniería en Sistemas de Información", size=11, despues=24)
        self._centrado("Proyecto Final · Ciclo 2026", size=12, b=True, color=S.C_NARANJA, despues=28)
        self._centrado("Docentes", size=11, b=True, color=S.C_SUBTIT)
        for x in DOCENTES:
            self._centrado(x, size=10.5, despues=2)
        self._centrado("Integrantes", size=11, b=True, color=S.C_SUBTIT, antes=24)
        for x in INTEGRANTES:
            self._centrado(x, size=10.5, despues=2)
        self._centrado("Campana, diciembre de 2026", size=10, color=S.C_PIE, antes=36)

    def indice(self, paginas=None):
        self.seccion("Índice", salto_pagina=True)
        for i, (nivel, texto) in enumerate(self.titulos):
            p = self.doc.add_paragraph()
            pf = p.paragraph_format
            pf.tab_stops.add_tab_stop(Pt(S.ANCHO_UTIL_PT), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)
            pf.left_indent = Pt({1: 0, 2: 0, 3: 18}[nivel])
            pf.space_before = Pt({1: 10, 2: 5, 3: 0}[nivel])
            pf.space_after = Pt(1)
            pf.line_spacing_rule = WD_LINE_SPACING.EXACTLY
            pf.line_spacing = Pt(14)
            pag = str(paginas[i]) if paginas else "0"
            if nivel == 1:
                self._runs(p, [(texto, {"b": True, "color": S.C_NARANJA, "size": 10.5}), ("\t" + pag, {"b": True})])
            elif nivel == 2:
                self._runs(p, [(texto, {"b": True, "size": 10}), ("\t" + pag, {"b": True})])
            else:
                self._runs(p, [(texto, {"size": 9}), ("\t" + pag, {"size": 9})])

    def referencias_finales(self, claves):
        """Lista única de Referencias al final del documento, con su propio encabezado y entrada en el índice."""
        self.titulos.append((2, "Referencias"))
        sec = self.doc.add_section(WD_SECTION.NEW_PAGE)
        sec.different_first_page_header_footer = False
        sec.header.is_linked_to_previous = False
        hp = sec.header.paragraphs[0]
        for r in list(hp.runs):
            r._element.getparent().remove(r._element)
        _fuente_run(hp.add_run("Scandalo - Referencias"), size=7.5)
        self.banda("Referencias", size=18, primero=True)
        R = Citador()
        for k in claves:
            R.ref(k)
        for runs in R.lista():
            p = self.doc.add_paragraph()
            pf = p.paragraph_format
            pf.left_indent = Pt(36)
            pf.first_line_indent = Pt(-36)
            pf.space_after = Pt(6)
            self._runs(p, runs)

    def separador_parte(self, parte, nombre, caps):
        self.titulos.append((1, f"{parte}. {nombre}"))
        sec = self.doc.add_section(WD_SECTION.NEW_PAGE)
        sec.different_first_page_header_footer = False
        sec.header.is_linked_to_previous = False
        hp = sec.header.paragraphs[0]
        for r in list(hp.runs):
            r._element.getparent().remove(r._element)
        _fuente_run(hp.add_run(f"Scandalo - {parte}"), size=7.5)
        for _ in range(8):
            self.doc.add_paragraph()
        self.banda(parte.upper(), size=24)
        self._centrado(nombre, size=16, b=True, color=S.C_NARANJA, antes=4, despues=24)
        for n, titulo in caps:
            self._centrado(f"Capítulo {n} · {titulo}", size=11, despues=3)


def construir(paginas=None):
    """Arma el documento. paginas: lista con la página de cada entrada del índice (None en la primera pasada).
    Antes hay que fijar Citador.LETRAS_GLOBALES (ver generar)."""
    Citador.REGISTRO = set()
    base = Integrador()
    base.portada()
    # índice: se escribe después de conocer los títulos, en un documento auxiliar que se copia acá
    marca = base.doc.add_paragraph()
    n = 0
    for parte, nombre, caps in PARTES:
        lista = [(n + i + 1, t) for i, (_, t) in enumerate(caps)]
        base.separador_parte(parte, nombre, lista)
        for mod, titulo in caps:
            n += 1
            m = importlib.import_module(f"etapas.{mod}")
            m.construir(lambda etapa=None, _n=n, _t=titulo, **kw: Capitulo(base, _n, _t, etapa, **kw))
    base.referencias_finales(Citador.REGISTRO)
    # el índice va después de la portada: se genera al final y se mueve
    cuerpo = base.doc.element.body
    antes = len(cuerpo)
    base.indice(paginas)
    nuevos = list(cuerpo)[antes - 1:]
    sectpr_final = cuerpo[-1] if cuerpo[-1].tag == qn("w:sectPr") else None
    for el in nuevos:
        if el is sectpr_final:
            continue
        marca._p.addprevious(el)
    marca._p.getparent().remove(marca._p)
    return base


def paginas_del_indice(pdf, titulos):
    """Busca, en orden, la página de cada título (después del índice)."""
    import pymupdf
    with pymupdf.open(pdf) as d:
        textos = [" ".join(p.get_text().split()) for p in d]
    # el índice termina antes del separador de la Parte 1: la primera página que tiene "PARTE 1" en mayúsculas
    inicio = next(i for i, t in enumerate(textos) if "PARTE 1" in t)
    res, k = [], inicio
    for nivel, texto in titulos:
        buscado = " ".join(texto.split())
        if nivel == 1:
            buscado = texto.split(".")[0].upper()
        while k < len(textos) and buscado not in textos[k]:
            k += 1
        if k >= len(textos):
            raise RuntimeError(f"No se encontró en el PDF: {texto}")
        res.append(k + 1)
    return res


def generar(documentacion, soffice):
    carpeta = os.path.join(documentacion, CARPETA)
    os.makedirs(carpeta, exist_ok=True)
    docx = os.path.join(carpeta, ARCHIVO + ".docx")
    pdf = os.path.join(carpeta, ARCHIVO + ".pdf")

    def convertir():
        subprocess.run([soffice, "--headless", "--convert-to", "pdf", "--outdir", carpeta, docx],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    # pasada 0: qué fuentes se citan en todo el documento, para asignar las letras APA comunes
    Citador.LETRAS_GLOBALES = {}
    try:
        construir()
        Citador.LETRAS_GLOBALES = letras_globales(Citador.REGISTRO)
        d = construir()
        d.guardar(docx)
        convertir()
        paginas = paginas_del_indice(pdf, d.titulos)
        d = construir(paginas)
        d.guardar(docx)
        convertir()
    finally:
        Citador.LETRAS_GLOBALES = Citador.REGISTRO = None
    if paginas_del_indice(pdf, d.titulos) != paginas:
        print("  ATENCIÓN: el índice cambió de páginas entre pasadas; revisar.")
    print("OK", docx, "+ .pdf")
    return pdf
