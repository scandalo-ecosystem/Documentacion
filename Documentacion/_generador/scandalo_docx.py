"""Generador de documentos con el estilo Scandalo (ver CLAUDE.md §4).

Uso:
    from scandalo_docx import DocScandalo
    d = DocScandalo(etapa="Objetivos")          # crea A4, fondo, encabezado, pie y banda de título
    d.seccion("1. Definición del problema")     # barra naranja de ancho completo
    d.parrafo("Texto ...")                     # o d.parrafo([("Texto ", {}), ("negrita", {"b": True})])
    d.vineta("Texto", rotulo="R1. Título:")    # viñeta • dorada, rótulo opcional en negrita oliva
    d.subseccion("4.1 Subtítulo")
    d.tabla(["Col 1", "Col 2"], [["a", "b"]], anchos=[1, 2])
    d.guardar("ruta/Etapa - Scandalo.docx")

Cada "run" acepta las claves: b (negrita), i (cursiva), color (hex), link (URL),
nota (texto de nota al pie: se inserta la llamada en superíndice).
"""

from copy import deepcopy

from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING, WD_BREAK
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.opc.packuri import PackURI
from docx.opc.part import Part
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, Cm, RGBColor
from xml.sax.saxutils import escape

# ---------------------------------------------------------------- paleta / medidas
FUENTE = "Poppins"
C_TEXTO = "252321"        # texto general
C_TITULO = "2B2C26"       # "SCANDALO"
C_BANDA = "EECA8C"        # banda de título y notas destacadas
C_NARANJA = "E49514"      # barras de sección y subtítulo de etapa
C_TABLA_ENC = "D99000"    # encabezado de tabla
C_FILA_A = "EEF0E5"       # filas alternas de tabla
C_FONDO = "F7F4EE"        # fondo de página y filas alternas
C_BORDE = "77736D"        # bordes de tabla
C_SUBTIT = "B87900"       # subtítulos nivel 2 y enlaces
C_VINETA = "D99000"       # viñeta •
C_ROTULO = "3D4400"       # rótulos en negrita dentro de viñetas / frases destacadas
C_PIE = "56504A"          # pie "Página N"

ANCHO_UTIL_PT = 491       # ancho de texto en A4 con márgenes de 52 pt

CT_FOOTNOTES = "application/vnd.openxmlformats-officedocument.wordprocessingml.footnotes+xml"
W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
R_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"


def _rgb(h):
    return RGBColor.from_string(h)


def _sombrear(elem_pr, color):
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), color)
    # Respetar el orden del esquema OOXML (Word es estricto): insertar antes de los sucesores
    sucesores = ("tabs", "suppressAutoHyphens", "kinsoku", "wordWrap", "overflowPunct",
                 "topLinePunct", "autoSpaceDE", "autoSpaceDN", "bidi", "adjustRightInd",
                 "snapToGrid", "spacing", "ind", "contextualSpacing", "mirrorIndents",
                 "suppressOverlap", "jc", "textDirection", "textAlignment", "textboxTightWrap",
                 "outlineLvl", "divId", "cnfStyle", "rPr", "sectPr", "pPrChange",
                 "noWrap", "tcMar", "tcFitText", "vAlign", "hideMark")
    for hijo in elem_pr:
        if hijo.tag.split("}")[-1] in sucesores:
            hijo.addprevious(shd)
            return
    elem_pr.append(shd)


def _fuente_run(run, size=10, color=C_TEXTO, b=False, i=False, fuente=FUENTE):
    run.font.name = fuente
    rpr = run._element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.insert(0, rfonts)
    for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rfonts.set(qn(a), fuente)
    run.font.size = Pt(size)
    run.font.color.rgb = _rgb(color)
    run.font.bold = b
    run.font.italic = i


ORDEN_TBLPR = ("tblStyle", "tblpPr", "tblOverlap", "bidiVisual", "tblStyleRowBandSize",
               "tblStyleColBandSize", "tblW", "jc", "tblCellSpacing", "tblInd", "tblBorders",
               "shd", "tblLayout", "tblCellMar", "tblLook", "tblCaption", "tblDescription")


def _poner_en_tblpr(tblPr, elem):
    """Inserta elem en tblPr respetando el orden del esquema y reemplazando uno existente."""
    nombre = elem.tag.split("}")[-1]
    previo = tblPr.find(qn(f"w:{nombre}"))
    if previo is not None:
        previo.addprevious(elem)
        tblPr.remove(previo)
        return
    idx = ORDEN_TBLPR.index(nombre)
    for hijo in tblPr:
        n = hijo.tag.split("}")[-1]
        if n in ORDEN_TBLPR and ORDEN_TBLPR.index(n) > idx:
            hijo.addprevious(elem)
            return
    tblPr.append(elem)


class DocScandalo:
    def __init__(self, etapa, titulo_banda="SCANDALO", subtitulo=None, encabezado=None):
        self.etapa = etapa
        self.doc = Document()
        self._notas = []          # lista de (id, runs)
        self._configurar_pagina(encabezado or f"Scandalo - {etapa}")
        self._estilos_base()
        self._banda_titulo(titulo_banda, subtitulo or etapa)

    # ------------------------------------------------------------ configuración
    def _configurar_pagina(self, texto_encabezado):
        s = self.doc.sections[0]
        s.orientation = WD_ORIENT.PORTRAIT
        s.page_width, s.page_height = Cm(21.0), Cm(29.7)
        s.left_margin = s.right_margin = Pt(52)
        s.top_margin = Pt(66)
        s.bottom_margin = Pt(54)
        s.header_distance = Pt(30)
        s.footer_distance = Pt(18)

        # Fondo de página crema
        bg = OxmlElement("w:background")
        bg.set(qn("w:color"), C_FONDO)
        self.doc.element.insert(0, bg)
        settings = self.doc.settings.element
        disp = OxmlElement("w:displayBackgroundShape")
        zoom = settings.find(qn("w:zoom"))
        if zoom is not None:
            zoom.addnext(disp)          # orden del esquema: después de w:zoom
        else:
            settings.insert(0, disp)

        # Encabezado: "Scandalo - <Etapa>", Poppins 7,5 pt, izquierda
        hp = s.header.paragraphs[0]
        hp.alignment = WD_ALIGN_PARAGRAPH.LEFT
        _fuente_run(hp.add_run(texto_encabezado), size=7.5)

        # Pie: "Página N", Times New Roman 8 pt #56504A, izquierda
        fp = s.footer.paragraphs[0]
        fp.alignment = WD_ALIGN_PARAGRAPH.LEFT
        _fuente_run(fp.add_run("Página "), size=8, color=C_PIE, fuente="Times New Roman")
        # Campo PAGE complejo (begin / instrText / separate / resultado / end), cada run con formato
        for parte in ("begin", "instr", "separate", "resultado", "end"):
            run = fp.add_run()
            _fuente_run(run, size=8, color=C_PIE, fuente="Times New Roman")
            if parte == "instr":
                it = OxmlElement("w:instrText")
                it.set(qn("xml:space"), "preserve")
                it.text = " PAGE "
                run._element.append(it)
            elif parte == "resultado":
                run.text = "1"
            else:
                fc = OxmlElement("w:fldChar")
                fc.set(qn("w:fldCharType"), parte)
                run._element.append(fc)

    def _estilos_base(self):
        st = self.doc.styles["Normal"]
        st.font.name = FUENTE
        st.element.get_or_add_rPr()
        rf = st.element.rPr.find(qn("w:rFonts"))
        for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
            rf.set(qn(a), FUENTE)
        st.font.size = Pt(10)
        st.font.color.rgb = _rgb(C_TEXTO)
        pf = st.paragraph_format
        pf.space_before = Pt(0)
        pf.space_after = Pt(6)
        pf.line_spacing_rule = WD_LINE_SPACING.AT_LEAST
        pf.line_spacing = Pt(16)
        # idioma español
        lang = OxmlElement("w:lang")
        lang.set(qn("w:val"), "es-AR")
        st.element.rPr.append(lang)

        # Estilos de nota al pie (LibreOffice/Word los usan para numerar la nota)
        from docx.enum.style import WD_STYLE_TYPE
        ref = self.doc.styles.add_style("footnote reference", WD_STYLE_TYPE.CHARACTER)
        ref.element.set(qn("w:styleId"), "FootnoteReference")
        ref.font.superscript = True
        txt = self.doc.styles.add_style("footnote text", WD_STYLE_TYPE.PARAGRAPH)
        txt.element.set(qn("w:styleId"), "FootnoteText")
        txt.base_style = st
        txt.font.size = Pt(8)
        txt.paragraph_format.space_after = Pt(0)
        txt.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE

    def _banda_titulo(self, titulo, subtitulo):
        t = self.doc.add_table(rows=1, cols=1)
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        self._ancho_tabla(t, [ANCHO_UTIL_PT])
        self._sin_bordes(t)
        self._margenes_celda(t, 0, 0)
        row = t.rows[0]
        trpr = row._tr.get_or_add_trPr()
        h = OxmlElement("w:trHeight")
        h.set(qn("w:val"), str(47 * 20))
        h.set(qn("w:hRule"), "exact")
        trpr.append(h)
        c = row.cells[0]
        _sombrear(c._tc.get_or_add_tcPr(), C_BANDA)
        c.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
        p = c.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
        _fuente_run(p.add_run(titulo), size=24, color=C_TITULO, b=True)

        p = self.doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after = Pt(10)
        _fuente_run(p.add_run(subtitulo), size=13, color=C_NARANJA, b=True)
        self._primero = True

    # ------------------------------------------------------------ bloques
    def seccion(self, texto, salto_pagina=False):
        """Título nivel 1: barra #E49514 de ancho completo con texto blanco Bold 13."""
        p = self.doc.add_paragraph()
        pf = p.paragraph_format
        pf.space_before = Pt(0 if (self._primero or salto_pagina) else 16)
        pf.space_after = Pt(8)
        pf.line_spacing_rule = WD_LINE_SPACING.EXACTLY
        pf.line_spacing = Pt(21)
        pf.keep_with_next = True
        if salto_pagina:
            pf.page_break_before = True
        _sombrear(p._p.get_or_add_pPr(), C_NARANJA)
        self._runs(p, [("  " + texto, {"b": True, "color": "FFFFFF", "size": 13})])
        self._primero = False
        return p

    def subseccion(self, texto):
        """Título nivel 2: Poppins Bold 11,5 #B87900."""
        p = self.doc.add_paragraph()
        p.paragraph_format.space_before = Pt(10)
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.keep_with_next = True
        self._runs(p, [(texto, {"b": True, "color": C_SUBTIT, "size": 11.5})])
        return p

    def parrafo(self, contenido, destacado=False, nota_destacada=False):
        """Párrafo de cuerpo. contenido: str o lista de (texto, opciones).
        destacado=True: frase en Poppins Bold #3D4400.
        nota_destacada=True: recuadro sombreado #EECA8C en cursiva."""
        p = self.doc.add_paragraph()
        runs = [(contenido, {})] if isinstance(contenido, str) else contenido
        if destacado:
            runs = [(t, {"b": True, "color": C_ROTULO, **o}) for t, o in runs]
        if nota_destacada:
            _sombrear(p._p.get_or_add_pPr(), C_BANDA)
            runs = [(t, {"i": True, **o}) for t, o in runs]
        self._runs(p, runs)
        return p

    def vineta(self, contenido, rotulo=None):
        """Viñeta • Bold #D99000; rótulo opcional en Poppins Bold #3D4400."""
        p = self.doc.add_paragraph()
        pf = p.paragraph_format
        pf.left_indent = Pt(16)
        pf.first_line_indent = Pt(-8)
        pf.space_after = Pt(3)
        pf.tab_stops.add_tab_stop(Pt(16))
        runs = [("•\t", {"b": True, "color": C_VINETA})]
        if rotulo:
            runs.append((rotulo + " ", {"b": True, "color": C_ROTULO}))
        runs += [(contenido, {})] if isinstance(contenido, str) else contenido
        self._runs(p, runs)
        return p

    def referencias(self, entradas, titulo="Referencias"):
        """Lista de referencias APA 7: barra sin número y entradas con sangría francesa de 36 pt (1,27 cm).
        entradas: listas de (texto, opciones), ya ordenadas (ver referencias.Citador.lista)."""
        if not entradas:
            return
        self.seccion(titulo)
        for runs in entradas:
            p = self.doc.add_paragraph()
            pf = p.paragraph_format
            pf.left_indent = Pt(36)
            pf.first_line_indent = Pt(-36)
            pf.space_after = Pt(6)
            self._runs(p, runs)

    def tabla(self, encabezados, filas, anchos, col1_negrita=True, negrita_cols=(), junta=False):
        """Tabla estilo Scandalo. anchos: proporciones relativas de columnas.
        junta=True: mantiene la tabla en una misma página (tablas cortas).
        Celdas: str (saltos de línea con \\n) o lista de (texto, opciones)."""
        n = len(encabezados)
        if junta and self.doc.paragraphs:
            # el párrafo que presenta la tabla pasa de página junto con ella
            self.doc.paragraphs[-1].paragraph_format.keep_with_next = True
        t = self.doc.add_table(rows=1 + len(filas), cols=n)
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        tot = sum(anchos)
        pts = [ANCHO_UTIL_PT * a / tot for a in anchos]
        self._ancho_tabla(t, pts)
        self._bordes(t, C_BORDE, 8)
        self._margenes_celda(t, 70, 100)
        # encabezado
        hdr = t.rows[0]
        trpr = hdr._tr.get_or_add_trPr()
        cant = OxmlElement("w:cantSplit")
        trpr.append(cant)
        th = OxmlElement("w:tblHeader")
        th.set(qn("w:val"), "true")
        trpr.append(th)
        for c, txt in zip(hdr.cells, encabezados):
            _sombrear(c._tc.get_or_add_tcPr(), C_TABLA_ENC)
            c.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            p = c.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            self._fmt_celda(p)
            self._runs(p, [(txt, {"b": True, "color": "FFFFFF", "size": 10})])
        for i, fila in enumerate(filas):
            color = C_FILA_A if i % 2 == 0 else C_FONDO
            for j, (c, val) in enumerate(zip(t.rows[i + 1].cells, fila)):
                _sombrear(c._tc.get_or_add_tcPr(), color)
                c.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.TOP
                negrita = (j == 0 and col1_negrita) or j in negrita_cols
                lineas = val.split("\n") if isinstance(val, str) else [val]
                for k, linea in enumerate(lineas):
                    p = c.paragraphs[0] if k == 0 else c.add_paragraph()
                    self._fmt_celda(p)
                    runs = [(linea, {})] if isinstance(linea, str) else linea
                    runs = [(tx, {"size": 9, "b": negrita, **o}) for tx, o in runs]
                    self._runs(p, runs)
        if junta:
            for row in t.rows[:-1]:
                for c in row.cells:
                    for p in c.paragraphs:
                        p.paragraph_format.keep_with_next = True
        # espacio después de la tabla
        sp = self.doc.add_paragraph()
        sp.paragraph_format.space_after = Pt(4)
        sp.paragraph_format.line_spacing_rule = WD_LINE_SPACING.EXACTLY
        sp.paragraph_format.line_spacing = Pt(8)
        return t

    def figura(self, ruta_png, epigrafe, ancho_pt=ANCHO_UTIL_PT):
        """Imagen centrada con epígrafe numerado debajo ("Figura N. ..."), Poppins 9 #56504A.
        La imagen y su epígrafe quedan en la misma página."""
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
        self._runs(c, [(f"Figura {self._n_figura}. ", {"b": True, "size": 9, "color": C_PIE}),
                       (epigrafe, {"i": True, "size": 9, "color": C_PIE})])
        return self._n_figura

    def salto_pagina(self):
        self.doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

    # ------------------------------------------------------------ utilidades
    def _fmt_celda(self, p):
        pf = p.paragraph_format
        pf.space_after = Pt(0)
        pf.space_before = Pt(0)
        pf.line_spacing_rule = WD_LINE_SPACING.AT_LEAST
        pf.line_spacing = Pt(13.5)

    def _runs(self, p, runs):
        for texto, o in runs:
            if o.get("nota"):
                if texto:
                    self._runs(p, [(texto, {k: v for k, v in o.items() if k != "nota"})])
                self._llamada_nota(p, o["nota"], o)
                continue
            if o.get("link"):
                self._hipervinculo(p, texto, o["link"], o)
                continue
            r = p.add_run(texto)
            _fuente_run(r, size=o.get("size", 10), color=o.get("color", C_TEXTO),
                        b=o.get("b", False), i=o.get("i", False))

    def _hipervinculo(self, p, texto, url, o):
        rid = p.part.relate_to(url, RT.HYPERLINK, is_external=True)
        h = OxmlElement("w:hyperlink")
        h.set(qn("r:id"), rid)
        r = OxmlElement("w:r")
        h.append(r)
        p._p.append(h)
        from docx.text.run import Run
        run = Run(r, p)
        run.text = texto
        _fuente_run(run, size=o.get("size", 10), color=o.get("color", C_SUBTIT),
                    b=o.get("b", False), i=o.get("i", False))

    def _llamada_nota(self, p, contenido_nota, o):
        nid = len(self._notas) + 1
        self._notas.append((nid, contenido_nota))
        r = p.add_run()
        _fuente_run(r, size=o.get("size", 10), color=o.get("color", C_TEXTO), b=o.get("b", False))
        rpr = r._element.get_or_add_rPr()
        rs = OxmlElement("w:rStyle")
        rs.set(qn("w:val"), "FootnoteReference")
        rpr.insert(0, rs)
        va = OxmlElement("w:vertAlign")
        va.set(qn("w:val"), "superscript")
        rpr.append(va)
        ref = OxmlElement("w:footnoteReference")
        ref.set(qn("w:id"), str(nid))
        r._element.append(ref)

    def _ancho_tabla(self, t, anchos_pt):
        tblPr = t._tbl.tblPr
        w = OxmlElement("w:tblW")
        w.set(qn("w:w"), str(int(sum(anchos_pt) * 20)))
        w.set(qn("w:type"), "dxa")
        _poner_en_tblpr(tblPr, w)
        lay = OxmlElement("w:tblLayout")
        lay.set(qn("w:type"), "fixed")
        _poner_en_tblpr(tblPr, lay)
        grid = t._tbl.tblGrid
        for gc, a in zip(grid.findall(qn("w:gridCol")), anchos_pt):
            gc.set(qn("w:w"), str(int(a * 20)))
        for row in t.rows:
            for c, a in zip(row.cells, anchos_pt):
                c.width = Pt(a)

    def _bordes(self, t, color, size):
        tblPr = t._tbl.tblPr
        b = OxmlElement("w:tblBorders")
        for lado in ("top", "left", "bottom", "right", "insideH", "insideV"):
            e = OxmlElement(f"w:{lado}")
            e.set(qn("w:val"), "single")
            e.set(qn("w:sz"), str(size))
            e.set(qn("w:space"), "0")
            e.set(qn("w:color"), color)
            b.append(e)
        _poner_en_tblpr(tblPr, b)

    def _sin_bordes(self, t):
        tblPr = t._tbl.tblPr
        b = OxmlElement("w:tblBorders")
        for lado in ("top", "left", "bottom", "right", "insideH", "insideV"):
            e = OxmlElement(f"w:{lado}")
            e.set(qn("w:val"), "nil")
            b.append(e)
        _poner_en_tblpr(tblPr, b)

    def _margenes_celda(self, t, vert, horiz):
        tblPr = t._tbl.tblPr
        m = OxmlElement("w:tblCellMar")
        for lado, v in (("top", vert), ("left", horiz), ("bottom", vert), ("right", horiz)):
            e = OxmlElement(f"w:{lado}")
            e.set(qn("w:w"), str(v))
            e.set(qn("w:type"), "dxa")
            m.append(e)
        _poner_en_tblpr(tblPr, m)

    # ------------------------------------------------------------ notas al pie
    def _parte_notas(self):
        if not self._notas:
            return
        rpr_base = ('<w:rPr><w:rFonts w:ascii="Poppins" w:hAnsi="Poppins" w:cs="Poppins"/>'
                    '<w:color w:val="%s"/><w:sz w:val="16"/></w:rPr>')
        part = Part(PackURI("/word/footnotes.xml"), CT_FOOTNOTES, b"", self.doc.part.package)
        xml = [f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
               f'<w:footnotes xmlns:w="{W_NS}" xmlns:r="{R_NS}">'
               '<w:footnote w:type="separator" w:id="-1"><w:p><w:pPr><w:spacing w:after="0" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:separator/></w:r></w:p></w:footnote>'
               '<w:footnote w:type="continuationSeparator" w:id="0"><w:p><w:pPr><w:spacing w:after="0" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:continuationSeparator/></w:r></w:p></w:footnote>']
        for nid, contenido in self._notas:
            runs = [(contenido, {})] if isinstance(contenido, str) else contenido
            body = []
            for texto, o in runs:
                t = f'<w:t xml:space="preserve">{escape(texto)}</w:t>'
                if o.get("link"):
                    rid = part.relate_to(o["link"], RT.HYPERLINK, is_external=True)
                    body.append(f'<w:hyperlink r:id="{rid}"><w:r>{rpr_base % C_SUBTIT}{t}</w:r></w:hyperlink>')
                else:
                    body.append(f'<w:r>{rpr_base % C_TEXTO}{t}</w:r>')
            xml.append(
                f'<w:footnote w:id="{nid}"><w:p><w:pPr><w:pStyle w:val="FootnoteText"/><w:spacing w:after="0" w:line="240" w:lineRule="auto"/></w:pPr>'
                f'<w:r><w:rPr><w:rStyle w:val="FootnoteReference"/><w:rFonts w:ascii="Poppins" w:hAnsi="Poppins"/><w:color w:val="{C_TEXTO}"/><w:sz w:val="16"/>'
                f'<w:vertAlign w:val="superscript"/></w:rPr><w:footnoteRef/></w:r>'
                f'<w:r>{rpr_base % C_TEXTO}<w:t xml:space="preserve"> </w:t></w:r>{"".join(body)}</w:p></w:footnote>')
        xml.append("</w:footnotes>")
        part._blob = "".join(xml).encode("utf-8")
        self.doc.part.relate_to(part, RT.FOOTNOTES)
        settings = self.doc.settings.element
        fpr = OxmlElement("w:footnotePr")
        for i in ("-1", "0"):
            f = OxmlElement("w:footnote")
            f.set(qn("w:id"), i)
            fpr.append(f)
        compat = settings.find(qn("w:compat"))
        if compat is not None:
            compat.addprevious(fpr)     # orden del esquema: antes de w:compat
        else:
            settings.append(fpr)

    def _propiedades(self):
        """Propiedades del archivo: sin los valores por defecto de python-docx."""
        import datetime
        ahora = datetime.datetime.now()
        cp = self.doc.core_properties
        cp.author = cp.last_modified_by = ("Ancherama, Della Vecchia, Gonzalez, Sanchez, "
                                           "Trotta, Vazquez")
        cp.title = f"Scandalo - {self.etapa}"
        cp.subject = "Proyecto Final - Ingeniería en Sistemas de Información - UTN FRD"
        cp.comments = cp.keywords = cp.category = ""
        cp.created = cp.modified = ahora
        cp.revision = 1

    def guardar(self, ruta):
        self._parte_notas()
        self._propiedades()
        self.doc.save(ruta)
