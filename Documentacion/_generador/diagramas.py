"""Dibujo de diagramas UML y bocetos de pantallas con el estilo Scandalo (matplotlib).

El lienzo trabaja en milímetros a escala real: el ancho útil de la página A4 es de 173 mm (491 pt), así que un
texto de 7 pt en el diagrama se ve de 7 pt en el documento. Cada función guarda un PNG que después se inserta
con DocScandalo.figura().

Funciones principales:
    casos_de_uso(ruta, sistema, actores, casos, asociaciones, relaciones)
    secuencia(ruta, participantes, mensajes)
    comunicacion(ruta, participantes, mensajes, posiciones)
    objetos(ruta, objetos, enlaces, alto)
    pantallas(ruta, pantallas)          # bocetos (mock-ups) de una o dos pantallas lado a lado
    Lienzo                               # para diagramas libres (mapa de navegación)
"""

import os
import textwrap
from math import sqrt

import matplotlib

matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt  # noqa: E402
from matplotlib.patches import Ellipse, FancyBboxPatch, Rectangle, Circle  # noqa: E402

_DIR_FUENTES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fuentes")
for _f in ("Poppins-Regular.ttf", "Poppins-Bold.ttf", "Poppins-Italic.ttf", "Poppins-SemiBold.ttf"):
    _ruta = os.path.join(_DIR_FUENTES, _f)
    if os.path.exists(_ruta):
        font_manager.fontManager.addfont(_ruta)
plt.rcParams["font.family"] = ["Poppins", "DejaVu Sans"]  # DejaVu: respaldo para flechas y símbolos

# Paleta Scandalo (CLAUDE.md §4)
FONDO = "#F7F4EE"
TEXTO = "#252321"
NARANJA = "#E49514"
DORADO = "#D99000"
BANDA = "#EECA8C"
OLIVA = "#3D4400"
VERDE = "#EEF0E5"
BORDE = "#77736D"
GRIS = "#56504A"
BLANCO = "#FFFFFF"

ANCHO_MM = 173
MM = 1 / 25.4


def _envolver(texto, ancho_mm, size):
    """Corta el texto en líneas que entran en ancho_mm (Poppins: ~0,19 × tamaño mm por carácter)."""
    por_linea = max(4, int(ancho_mm / (0.19 * size)))
    lineas = []
    for parrafo in str(texto).split("\n"):
        lineas += textwrap.wrap(parrafo, por_linea, break_long_words=False, break_on_hyphens=False) or [""]
    return "\n".join(lineas)


class Lienzo:
    def __init__(self, alto_mm, ancho_mm=ANCHO_MM):
        self.ancho, self.alto = ancho_mm, alto_mm
        self.fig = plt.figure(figsize=(ancho_mm * MM, alto_mm * MM))
        self.fig.patch.set_facecolor(FONDO)
        self.ax = self.fig.add_axes([0, 0, 1, 1])
        self.ax.set_xlim(0, ancho_mm)
        self.ax.set_ylim(0, alto_mm)
        self.ax.axis("off")

    # coordenadas: (0, 0) abajo a la izquierda; y crece hacia arriba
    def texto(self, x, y, t, size=7, color=TEXTO, b=False, i=False, ha="center", va="center", ancho=None, z=5,
              fondo=False):
        """fondo=True tapa con el color de la página las líneas que pasan por detrás del texto."""
        if ancho:
            t = _envolver(t, ancho, size)
        self.ax.text(x, y, t, fontsize=size, color=color, ha=ha, va=va, zorder=z, linespacing=1.15,
                     fontweight="bold" if b else "normal", fontstyle="italic" if i else "normal",
                     bbox=dict(boxstyle="square,pad=0.12", fc=FONDO, ec="none") if fondo else None)

    def caja(self, x, y, w, h, t="", relleno=BLANCO, borde=BORDE, size=7, color=TEXTO, b=False, radio=1.2,
             lw=0.8, ha="center", z=2, estilo="-"):
        """Rectángulo con esquina (x, y) abajo a la izquierda."""
        if radio:
            p = FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={radio}", fc=relleno, ec=borde,
                               lw=lw, zorder=z, ls=estilo)
        else:
            p = Rectangle((x, y), w, h, fc=relleno, ec=borde, lw=lw, zorder=z, ls=estilo)
        self.ax.add_patch(p)
        if t:
            tx = x + w / 2 if ha == "center" else x + 2
            self.texto(tx, y + h / 2, t, size=size, color=color, b=b, ha=ha, ancho=w - 3, z=z + 1)

    def elipse(self, cx, cy, w, h, t, relleno=BLANCO, borde=DORADO, size=6.5):
        self.ax.add_patch(Ellipse((cx, cy), w, h, fc=relleno, ec=borde, lw=0.9, zorder=3))
        self.texto(cx, cy, t, size=size, ancho=w * 0.78, z=4)

    def actor(self, x, y, nombre, size=6.5, color=OLIVA):
        """Muñeco UML centrado en x; y es la altura de la cabeza."""
        ax = self.ax
        ax.add_patch(Circle((x, y), 1.8, fc=FONDO, ec=color, lw=1, zorder=3))
        ax.plot([x, x], [y - 1.8, y - 7], color=color, lw=1, zorder=3)
        ax.plot([x - 3.2, x + 3.2], [y - 3.6, y - 3.6], color=color, lw=1, zorder=3)
        ax.plot([x, x - 2.8], [y - 7, y - 11], color=color, lw=1, zorder=3)
        ax.plot([x, x + 2.8], [y - 7, y - 11], color=color, lw=1, zorder=3)
        self.texto(x, y - 13.6, nombre, size=size, b=True, color=color, ancho=24, va="top")

    def linea(self, p1, p2, color=BORDE, lw=0.8, estilo="-", flecha=None, z=1, abierta=False, hueca=False):
        """flecha: None, 'fin' (punta en p2) o 'ambas'. hueca=True: triángulo vacío (generalización UML)."""
        if hueca:
            self.ax.annotate("", xy=p2, xytext=p1, zorder=z,
                             arrowprops=dict(arrowstyle="-|>,head_length=1.0,head_width=0.5", color=color, lw=lw,
                                             shrinkA=0, shrinkB=0, fc=FONDO))
        elif flecha:
            st = ("->" if abierta else "-|>") if flecha == "fin" else "<|-|>"
            self.ax.annotate("", xy=p2, xytext=p1, zorder=z,
                             arrowprops=dict(arrowstyle=st + ",head_length=0.5,head_width=0.25", color=color, lw=lw,
                                             ls=estilo, shrinkA=0, shrinkB=0, fc=color))
        else:
            self.ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color=color, lw=lw, ls=estilo, zorder=z)

    def guardar(self, ruta, dpi=220):
        self.fig.savefig(ruta, dpi=dpi, facecolor=FONDO)
        plt.close(self.fig)
        return ruta


def _borde_elipse(cx, cy, a, b, hacia):
    dx, dy = hacia[0] - cx, hacia[1] - cy
    s = 1 / sqrt((dx / a) ** 2 + (dy / b) ** 2) if (dx or dy) else 0
    return cx + dx * s, cy + dy * s


# ---------------------------------------------------------------- casos de uso
def casos_de_uso(ruta, sistema, actores, casos, asociaciones, relaciones=(), alto=None, ancho_caso=40, alto_caso=11):
    """actores: {clave: (nombre, 'izq'|'der', y)}; casos: {clave: (texto, x_centro, y_centro)};
    asociaciones: [(actor, caso)]; relaciones: [(caso_origen, caso_destino, '«include»'|'«extend»')]."""
    ys = [c[2] for c in casos.values()] + [a[2] for a in actores.values()]
    alto = alto or max(ys) + 16
    L = Lienzo(alto)
    xs = [c[1] for c in casos.values()]
    x0, x1 = min(xs) - ancho_caso / 2 - 5, max(xs) + ancho_caso / 2 + 5
    L.caja(x0, 3, x1 - x0, alto - 6, relleno=FONDO, borde=GRIS, radio=0, lw=0.9, z=0)
    L.texto((x0 + x1) / 2, alto - 7, sistema, size=7.5, b=True, color=NARANJA)
    pos_actor = {}
    for k, (nombre, lado, y) in actores.items():
        x = 12 if lado == "izq" else ANCHO_MM - 12
        L.actor(x, y, nombre)
        pos_actor[k] = (x + (4 if lado == "izq" else -4), y - 4)
    a, b = ancho_caso / 2, alto_caso / 2
    for k, (t, cx, cy) in casos.items():
        L.elipse(cx, cy, ancho_caso, alto_caso, t)
    for ak, ck in asociaciones:
        _, cx, cy = casos[ck]
        p = pos_actor[ak]
        # llega al extremo de la elipse que mira al actor: así la línea no atraviesa otros casos
        destino = (cx - a, cy) if p[0] < cx else (cx + a, cy)
        L.linea(p, destino, color=GRIS, lw=0.7)
    for o, d, etiqueta in relaciones:
        _, ox, oy = casos[o]
        _, dx, dy = casos[d]
        p1 = _borde_elipse(ox, oy, a, b, (dx, dy))
        p2 = _borde_elipse(dx, dy, a, b, (ox, oy))
        L.linea(p1, p2, color=DORADO, estilo="--", flecha="fin", abierta=True, lw=0.8)
        mx, my = (p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2
        if abs(p1[1] - p2[1]) < 1:  # relación horizontal: el estereotipo va justo arriba de la línea
            L.texto(mx, my + 1.0, etiqueta, size=5.5, i=True, color=GRIS, va="bottom", fondo=True, z=6)
        else:
            L.texto(mx, my, etiqueta, size=5.5, i=True, color=GRIS, fondo=True, z=6)
    return L.guardar(ruta)


# ---------------------------------------------------------------- secuencia
_LH = 2.3  # alto de una línea de texto de 5,6 pt, en mm


def secuencia(ruta, participantes, mensajes, paso=6.0):
    """participantes: [(clave, etiqueta, 'actor'|'objeto')];
    mensajes: [(origen, destino, texto)] (respuesta si el texto empieza con '← ');
    fragmentos: {'frag': 'alt [condición]'}, {'sino': '[else]'}, {'fin': True}.
    Cada fila crece según las líneas de su etiqueta, así los textos no se superponen."""
    n = len(participantes)
    margen = 17
    sep = (ANCHO_MM - 2 * margen) / (n - 1) if n > 1 else 0
    xs = {k: margen + i * sep for i, (k, _, _) in enumerate(participantes)}

    # 1) armado de filas con su alto
    filas, num = [], 0
    for m in mensajes:
        if isinstance(m, dict):
            filas.append((m, 6.0 if "frag" in m else 5.5 if "sino" in m else 5.0))
            continue
        o, d, t = m
        num += 1
        respuesta = t.startswith("← ")
        etiqueta = f"{num}. {t[2:] if respuesta else t}"
        if o == d:
            ancho = sep * 1.5
            lineas = _envolver(etiqueta, ancho, 5.6).count("\n") + 1
            alto_fila = max(paso, 3 + max(3.6, lineas * _LH))
        else:
            ancho = max(abs(xs[d] - xs[o]) - 3, 24)
            lineas = _envolver(etiqueta, ancho, 5.6).count("\n") + 1
            alto_fila = paso + (lineas - 1) * _LH
        filas.append(((o, d, etiqueta, respuesta, ancho), alto_fila))

    alto = 24 + sum(h for _, h in filas) + 6
    L = Lienzo(alto)
    techo = alto - 4
    for k, etiqueta, tipo in participantes:
        x = xs[k]
        if tipo == "actor":
            L.actor(x, techo - 2, "", size=6)
            L.texto(x, techo - 15, etiqueta, size=6, b=True, color=OLIVA, ancho=sep - 2)
        else:
            L.caja(x - min(sep, 30) / 2 + 0.6, techo - 15, min(sep, 30) - 1.2, 11, etiqueta, relleno=BANDA,
                   borde=DORADO, size=5.8, b=True, radio=0.8)
        L.linea((x, techo - 17.5), (x, 3), color=BORDE, estilo=(0, (3, 2)), lw=0.6, z=0)

    # 2) dibujo
    y = techo - 20
    pila = []
    for fila, h in filas:
        if isinstance(fila, dict):
            if "frag" in fila:
                pila.append((y - 0.5, fila["frag"]))
            elif "sino" in fila:
                L.linea((margen - 8, y - 1), (ANCHO_MM - margen + 8, y - 1), color=DORADO, estilo=(0, (4, 2)), lw=0.6)
                L.texto(margen - 6.5, y - 1.6, fila["sino"], size=5.5, i=True, color=DORADO, ha="left", va="top", fondo=True)
            else:
                y0, etiqueta = pila.pop()
                L.caja(margen - 9, y - 1, ANCHO_MM - 2 * margen + 18, y0 - y + 1, relleno="none", borde=DORADO,
                       radio=0, lw=0.7, z=1)
                L.caja(margen - 9, y0 - 4.2, 34, 4.2, etiqueta, relleno=BANDA, borde=DORADO, size=5.5, radio=0,
                       b=True, z=2)
            y -= h
            continue
        o, d, etiqueta, respuesta, ancho = fila
        if o == d:
            x = xs[o]
            ya, yb = y - 1.5, y - 1.5 - 3.6
            L.linea((x, ya), (x + 5, ya), color=TEXTO, lw=0.7)
            L.linea((x + 5, ya), (x + 5, yb), color=TEXTO, lw=0.7)
            L.linea((x + 5, yb), (x + 0.3, yb), color=TEXTO, lw=0.7, flecha="fin")
            if x > ANCHO_MM * 0.62:  # cerca del borde derecho: el texto va a la izquierda de la línea de vida
                L.texto(x - 1.5, y - 1, etiqueta, size=5.6, ha="right", va="top", ancho=ancho, fondo=True)
            else:
                L.texto(x + 6.5, y - 1, etiqueta, size=5.6, ha="left", va="top", ancho=ancho, fondo=True)
        else:
            x1, x2 = xs[o], xs[d]
            yf = y - h + 2.2
            L.linea((x1, yf), (x2, yf), color=GRIS if respuesta else TEXTO, lw=0.7,
                    estilo=(0, (3, 2)) if respuesta else "-", flecha="fin", abierta=respuesta)
            L.texto((x1 + x2) / 2, yf + 1.3, etiqueta, size=5.6, ancho=ancho, va="bottom",
                    color=GRIS if respuesta else TEXTO, i=respuesta, fondo=True)
        y -= h
    return L.guardar(ruta)


# ---------------------------------------------------------------- comunicación
def comunicacion(ruta, participantes, mensajes, posiciones, alto=95):
    """Mismo intercambio que el diagrama de secuencia, organizado por enlaces.
    posiciones: {clave: (x, y)} en mm. Se omiten las respuestas y los fragmentos."""
    L = Lienzo(alto)
    etiquetas = {k: (e, t) for k, e, t in participantes}
    enlaces = {}
    num = 0
    for m in mensajes:
        if isinstance(m, dict):
            continue
        o, d, t = m
        num += 1
        if t.startswith("← ") or o == d:
            if o == d:
                enlaces.setdefault((o, o), []).append(f"{num}: {t}")
            continue
        clave = tuple(sorted((o, d)))
        enlaces.setdefault(clave, []).append((num, o, d, t))
    for (a, b), msgs in enlaces.items():
        if a == b:
            x, y = posiciones[a]
            # autollamadas: a la izquierda de la caja, para no tapar los enlaces verticales
            L.texto(x - 1.5, y - 6.5, "\n".join(msgs), size=5.4, color=GRIS, ancho=44, va="top", ha="right", fondo=True)
            continue
        p1, p2 = posiciones[a], posiciones[b]
        L.linea(p1, p2, color=BORDE, lw=0.7, z=0)
        mx, my = (p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2
        dx, dy = p2[0] - p1[0], p2[1] - p1[1]
        horizontal = abs(dx) >= abs(dy)
        diagonal = 0.35 * abs(dx) < abs(dy) < 2.5 * abs(dx)
        lineas = []
        for nro, o, d, t in msgs:
            if horizontal:
                flecha = "→" if posiciones[d][0] > posiciones[o][0] else "←"
            else:
                flecha = "↓" if posiciones[d][1] < posiciones[o][1] else "↑"
            lineas.append(f"{flecha} {nro}: {t}")
        if diagonal:  # etiqueta angosta a la izquierda del punto medio
            ancho = 36
            pos, ha, va = (mx - 2, my), "right", "center"
        elif horizontal:  # etiqueta por encima de las cajas, centrada en el enlace
            ancho = max(26, min(58, abs(dx) + 6))
            pos, ha, va = (mx, my + 6), "center", "bottom"
        else:  # etiqueta a la derecha de la línea
            ancho = 50
            pos, ha, va = (mx + 1.8, my), "left", "center"
        texto = "\n".join(_envolver(l, ancho, 5.4) for l in lineas)
        L.ax.text(pos[0], pos[1], texto, fontsize=5.4, color=TEXTO, ha=ha, va=va, zorder=6, linespacing=1.15,
                  bbox=dict(boxstyle="round,pad=0.3", fc=FONDO, ec="none"))
    for k, (x, y) in posiciones.items():
        e, tipo = etiquetas[k]
        if tipo == "actor":
            L.actor(x, y + 5, "", size=6)
            L.texto(x, y - 8, e, size=6, b=True, color=OLIVA, ancho=30)
        else:
            L.caja(x - 15, y - 5, 30, 10, e, relleno=BANDA, borde=DORADO, size=5.8, b=True, radio=0.8, z=4)
    return L.guardar(ruta)


# ---------------------------------------------------------------- objetos
def objetos(ruta, objetos_, enlaces, alto):
    """objetos_: {clave: (titulo, [atributos], x, y_arriba, ancho)}; enlaces: [(a, b, etiqueta)]."""
    L = Lienzo(alto)
    cajas = {}
    for k, (titulo, attrs, x, ytop, w) in objetos_.items():
        h = 6 + 3.6 * len(attrs) + 1.5
        L.caja(x, ytop - h, w, h, relleno=BLANCO, borde=DORADO, radio=0.6, z=3)
        L.caja(x, ytop - 6, w, 6, relleno=BANDA, borde=DORADO, radio=0.6, z=3)
        L.texto(x + w / 2, ytop - 3, titulo, size=6, b=True, z=5)
        L.linea((x + w / 2 - len(titulo) * 0.55, ytop - 4.6), (x + w / 2 + len(titulo) * 0.55, ytop - 4.6),
                color=TEXTO, lw=0.4, z=5)
        for i, a in enumerate(attrs):
            L.texto(x + 2, ytop - 8.6 - i * 3.6, a, size=5.4, ha="left", z=5)
        cajas[k] = (x, ytop - h, w, h)
    for a, b, et in enlaces:
        ax_, ay, aw, ah = cajas[a]
        bx, by, bw, bh = cajas[b]
        p1 = (ax_ + aw / 2, ay + ah / 2)
        p2 = (bx + bw / 2, by + bh / 2)
        L.linea(p1, p2, color=GRIS, lw=0.7, z=1)
        separacion = max(abs(p1[0] - p2[0]) - (aw + bw) / 2, abs(p1[1] - p2[1]) - (ah + bh) / 2)
        if et and separacion > 9:  # si las cajas están pegadas, la etiqueta no entra
            L.ax.text((p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2, et, fontsize=5.2, style="italic", color=GRIS,
                      ha="center", va="center", zorder=2, bbox=dict(boxstyle="round,pad=0.2", fc=FONDO, ec="none"))
    return L.guardar(ruta)


# ---------------------------------------------------------------- bocetos de pantallas
_MENU = ["Inicio", "Comprobantes", "Ingredientes", "Platos", "Proveedores", "Pedidos", "Alertas", "Reportes"]


def _pantalla(L, x, y, w, h, titulo, elementos, activo=None, movil=False):
    """Dibuja una pantalla en el rectángulo (x, y, w, h). elementos: lista de filas; cada fila es una lista de
    componentes (tipo, ...) repartidos en el ancho. Tipos: ('h', texto), ('p', texto), ('campo', etiqueta, valor),
    ('boton', texto, primario), ('tarjeta', titulo, valor), ('tabla', encabezados, filas), ('grafico', titulo),
    ('zona', texto), ('alerta', nivel, texto)."""
    L.caja(x, y, w, h, relleno=BLANCO, borde=GRIS, radio=1.5 if movil else 1, lw=0.9, z=1)
    barra = 6
    L.caja(x, y + h - barra, w, barra, relleno=OLIVA, borde=OLIVA, radio=0, z=2)
    L.texto(x + 3, y + h - barra / 2, "SCANDALO", size=6, b=True, color=BLANCO, ha="left", z=3)
    if not movil:
        L.texto(x + w - 3, y + h - barra / 2, "Pizzería de ejemplo  ▾   ●", size=5, color=BLANCO, ha="right", z=3)
    cx, cw = x + 3, w - 6
    top = y + h - barra - 3
    if not movil and activo is not None:
        lat = 26
        L.caja(x, y, lat, h - barra, relleno=VERDE, borde=VERDE, radio=0, z=2)
        for i, item in enumerate(_MENU):
            yy = y + h - barra - 5 - i * 5.2
            if item == activo:
                L.caja(x + 1, yy - 2.2, lat - 2, 4.4, relleno=BANDA, borde=BANDA, radio=0.6, z=3)
            L.texto(x + 3, yy, item, size=5.2, ha="left", z=4, b=item == activo)
        cx, cw = x + lat + 3, w - lat - 6
    L.texto(cx, top - 1.5, titulo, size=7, b=True, color=NARANJA, ha="left", z=4)
    yy = top - 6
    for fila in elementos:
        n = len(fila)
        gap = 2.5
        ew = (cw - gap * (n - 1)) / n
        alto_fila = 0
        for j, comp in enumerate(fila):
            ex = cx + j * (ew + gap)
            alto_fila = max(alto_fila, _componente(L, ex, yy, ew, comp))
        yy -= alto_fila + 2.2


def _componente(L, x, ytop, w, comp):
    t = comp[0]
    if t == "h":
        L.texto(x, ytop - 2, comp[1], size=6, b=True, ha="left", z=4)
        return 3.5
    if t == "p":
        L.texto(x, ytop - 1, comp[1], size=5.2, color=GRIS, ha="left", va="top", ancho=w, z=4)
        return 3.2 * (1 + len(_envolver(comp[1], w, 5.2).split("\n")) - 1) + 0.6
    if t == "campo":
        L.texto(x, ytop - 1.5, comp[1], size=5, color=GRIS, ha="left", z=4)
        L.caja(x, ytop - 8, w, 5, comp[2] if len(comp) > 2 else "", relleno=FONDO, borde=BORDE, size=5.2, radio=0.6,
               ha="left", z=3)
        return 8
    if t == "boton":
        primario = comp[2] if len(comp) > 2 else True
        L.caja(x, ytop - 5.5, w, 5.5, comp[1], relleno=NARANJA if primario else BLANCO,
               borde=NARANJA, size=5.5, b=True, color=BLANCO if primario else NARANJA, radio=1.2, z=3)
        return 5.5
    if t == "tarjeta":
        L.caja(x, ytop - 13, w, 13, relleno=VERDE, borde=VERDE, radio=1, z=3)
        L.texto(x + 2, ytop - 3.2, comp[1], size=5, color=GRIS, ha="left", z=4, ancho=w - 3)
        L.texto(x + 2, ytop - 9, comp[2], size=8, b=True, color=OLIVA, ha="left", z=4)
        return 13
    if t == "tabla":
        enc, filas = comp[1], comp[2]
        n = len(enc)
        cw = w / n
        L.caja(x, ytop - 4.5, w, 4.5, relleno=DORADO, borde=DORADO, radio=0, z=3)
        for i, e in enumerate(enc):
            L.texto(x + i * cw + 1.2, ytop - 2.25, e, size=4.8, b=True, color=BLANCO, ha="left", z=4)
        for r, fila in enumerate(filas):
            yy = ytop - 4.5 - (r + 1) * 4.2
            L.caja(x, yy, w, 4.2, relleno=VERDE if r % 2 == 0 else BLANCO, borde=VERDE, radio=0, z=3, lw=0.3)
            for i, v in enumerate(fila):
                L.texto(x + i * cw + 1.2, yy + 2.1, v, size=4.8, ha="left", z=4, b=i == 0)
        return 4.5 + 4.2 * len(filas)
    if t == "grafico":
        h = 26
        L.caja(x, ytop - h, w, h, relleno=BLANCO, borde=BORDE, radio=1, z=3, lw=0.5)
        L.texto(x + 2, ytop - 3, comp[1], size=5.2, b=True, ha="left", z=4)
        xs = [x + 4 + i * (w - 8) / 6 for i in range(7)]
        ys = [ytop - h + 5 + v for v in (2, 4, 3.5, 7, 9, 8.5, 13)]
        L.ax.plot(xs, ys, color=NARANJA, lw=1.1, zorder=4)
        L.ax.plot(xs, [ytop - h + 5 + v for v in (1, 1.5, 2.5, 3, 4.5, 5, 6)], color=OLIVA, lw=1.1, zorder=4)
        L.linea((x + 3, ytop - h + 4), (x + w - 3, ytop - h + 4), color=BORDE, lw=0.4, z=4)
        return h
    if t == "zona":
        h = 22
        L.caja(x, ytop - h, w, h, comp[1], relleno=FONDO, borde=DORADO, size=5.5, color=GRIS, radio=1.5, z=3,
               estilo=(0, (3, 2)))
        return h
    if t == "alerta":
        colores = {"CRITICAL": "#C0392B", "WARNING": DORADO, "INFO": OLIVA}
        c = colores.get(comp[1], GRIS)
        L.caja(x, ytop - 7, w, 7, relleno=BLANCO, borde=c, radio=1, z=3, lw=0.7)
        L.caja(x, ytop - 7, 1.6, 7, relleno=c, borde=c, radio=0, z=4)
        L.texto(x + 3.5, ytop - 3.5, comp[2], size=5, ha="left", z=5, ancho=w - 6)
        return 7
    raise ValueError(t)


def pantallas(ruta, lista, alto=92):
    """lista: [(titulo, elementos, activo, movil)] con una o dos pantallas (una de escritorio y una de celular
    también entran juntas)."""
    L = Lienzo(alto)
    anchos = [44 if p[3] else (ANCHO_MM - 6 if len(lista) == 1 else 0) for p in lista]
    libres = [i for i, a in enumerate(anchos) if a == 0]
    resto = ANCHO_MM - 4 - sum(anchos) - 4 * (len(lista) - 1)
    for i in libres:
        anchos[i] = resto / len(libres)
    x = 2
    for (titulo, elementos, activo, movil), w in zip(lista, anchos):
        _pantalla(L, x, 2, w, alto - 4, titulo, elementos, activo, movil)
        x += w + 4
    return L.guardar(ruta)


# ---------------------------------------------------------------- clases y tablas (Diseño)
_LADO = {"r": (1, 0), "l": (-1, 0), "t": (0, 1), "b": (0, -1)}


def _punto(g, lado, frac):
    """Punto sobre el borde de la caja g = (x, y_abajo, w, h). frac: posición a lo largo del lado (0..1), medida
    desde arriba en los lados verticales y desde la izquierda en los horizontales."""
    x, y, w, h = g
    if lado == "r":
        return (x + w, y + h - h * frac)
    if lado == "l":
        return (x, y + h - h * frac)
    if lado == "t":
        return (x + w * frac, y + h)
    return (x + w * frac, y)


def _ruta(p1, la, p2, lb, medio=None, puntos=None):
    if puntos:
        return [p1, *puntos, p2]
    h1, h2 = la in "lr", lb in "lr"
    if h1 and h2:
        mx = medio if medio is not None else (
            (p1[0] + p2[0]) / 2 if la != lb else (max(p1[0], p2[0]) + 4 if la == "r" else min(p1[0], p2[0]) - 4))
        return [p1, (mx, p1[1]), (mx, p2[1]), p2]
    if not h1 and not h2:
        my = medio if medio is not None else (
            (p1[1] + p2[1]) / 2 if la != lb else (max(p1[1], p2[1]) + 4 if la == "t" else min(p1[1], p2[1]) - 4))
        return [p1, (p1[0], my), (p2[0], my), p2]
    if h1:
        return [p1, (p2[0], p1[1]), p2]
    return [p1, (p1[0], p2[1]), p2]


def _extremo(L, p, lado, tipo, color):
    """Dibuja el adorno del extremo de una relación en p (sobre el borde, del lado indicado).
    Pata de gallo: '1', '0..1', 'N', '0..N'. UML: 'comp', 'agr', 'gen', 'nav'."""
    if not tipo:
        return
    ux, uy = _LADO[lado]
    px, py = -uy, ux  # perpendicular
    x, y = p
    seg = lambda a, b: L.ax.plot([a[0], b[0]], [a[1], b[1]], color=color, lw=0.7, zorder=4)  # noqa: E731
    if tipo in ("N", "0..N"):
        base = (x + ux * 2.6, y + uy * 2.6)
        for s in (-1.3, 0, 1.3):
            seg(base, (x + px * s, y + py * s))
        if tipo == "0..N":
            L.ax.add_patch(Circle((x + ux * 3.6, y + uy * 3.6), 0.75, fc=FONDO, ec=color, lw=0.7, zorder=5))
        else:
            seg((x + ux * 3.3 + px * 1.2, y + uy * 3.3 + py * 1.2), (x + ux * 3.3 - px * 1.2, y + uy * 3.3 - py * 1.2))
    elif tipo in ("1", "0..1"):
        for d in ((1.2,) if tipo == "0..1" else (1.2, 2.1)):
            seg((x + ux * d + px * 1.2, y + uy * d + py * 1.2), (x + ux * d - px * 1.2, y + uy * d - py * 1.2))
        if tipo == "0..1":
            L.ax.add_patch(Circle((x + ux * 2.4, y + uy * 2.4), 0.75, fc=FONDO, ec=color, lw=0.7, zorder=5))
    elif tipo in ("comp", "agr"):
        pts = [(x, y), (x + ux * 1.8 + px * 1.0, y + uy * 1.8 + py * 1.0), (x + ux * 3.6, y + uy * 3.6),
               (x + ux * 1.8 - px * 1.0, y + uy * 1.8 - py * 1.0)]
        L.ax.add_patch(plt.Polygon(pts, closed=True, fc=color if tipo == "comp" else FONDO, ec=color, lw=0.7,
                                   zorder=5))
    elif tipo == "gen":
        pts = [(x, y), (x + ux * 2.6 + px * 1.5, y + uy * 2.6 + py * 1.5),
               (x + ux * 2.6 - px * 1.5, y + uy * 2.6 - py * 1.5)]
        L.ax.add_patch(plt.Polygon(pts, closed=True, fc=FONDO, ec=color, lw=0.7, zorder=5))
    elif tipo == "nav":
        for s in (-1, 1):
            seg((x, y), (x + ux * 2.0 + px * 1.1 * s, y + uy * 2.0 + py * 1.1 * s))


def _relaciones(L, geo, relaciones, color=GRIS):
    for r in relaciones:
        ga, gb = geo[r["a"]], geo[r["b"]]
        la, lb = r.get("la"), r.get("lb")
        if not la:  # lados automáticos: misma columna -> vertical; si no, horizontal
            solapan = ga[0] < gb[0] + gb[2] and gb[0] < ga[0] + ga[2]
            if solapan:
                la, lb = ("b", "t") if ga[1] > gb[1] else ("t", "b")
            else:
                la, lb = ("r", "l") if ga[0] < gb[0] else ("l", "r")
        p1, p2 = _punto(ga, la, r.get("fa", 0.5)), _punto(gb, lb, r.get("fb", 0.5))
        pts = _ruta(p1, la, p2, lb, r.get("medio"), r.get("puntos"))
        L.ax.plot([p[0] for p in pts], [p[1] for p in pts], color=color, lw=0.7, zorder=1,
                  ls="--" if r.get("estilo") == "--" else "-")
        _extremo(L, p1, la, r.get("fin_a"), color)
        _extremo(L, p2, lb, r.get("fin_b"), color)
        for p, lado, m, fin, izq in ((p1, la, r.get("ma"), r.get("fin_a"), True),
                                     (p2, lb, r.get("mb"), r.get("fin_b"), False)):
            if m:
                ux, uy = _LADO[lado]
                d = 4.6 if fin in ("comp", "agr") else 1.6
                if lado in "lr":
                    L.texto(p[0] + ux * d, p[1] + 1.7, m, size=4.6, color=color, ha="left" if ux > 0 else "right", z=6)
                else:
                    L.texto(p[0] + (-1.0 if izq else 1.0), p[1] + uy * (d + 1.2), m, size=4.6, color=color,
                            ha="right" if izq else "left", z=6)
        if r.get("etiqueta"):
            seglen = [(abs(a[0] - b[0]) + abs(a[1] - b[1]), a, b) for a, b in zip(pts, pts[1:])]
            _, a, b = max(seglen)
            L.texto((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, r["etiqueta"], size=4.6, i=True, color=color, fondo=True,
                    z=6)


def clases(ruta, cajas, relaciones, alto, paso=2.9, fs=4.7, notas=()):
    """Diagrama de clases UML. cajas: {clave: dict(x, y (borde superior), w, titulo, attrs, metodos,
    estereotipo=None, nuevo=False, resumida=False)}. Los atributos y métodos son textos; los que empiezan con '*'
    se dibujan en verde oliva (agregados respecto de la propuesta técnica). relaciones: dict(a, la, fa, b, lb, fb,
    fin_a, fin_b ('comp', 'agr', 'gen', 'nav'), ma, mb (multiplicidades), etiqueta, medio, puntos, estilo)."""
    L = Lienzo(alto)
    geo = {}
    for k, c in cajas.items():
        x, ytop, w = c["x"], c["y"], c["w"]
        est = c.get("estereotipo")
        cab = 7.2 if est else 5.2
        secciones = [] if c.get("resumida") else [c.get("attrs", []), c.get("metodos", [])]
        secciones = [s for s in secciones if s or not c.get("sin_vacios")]
        h = cab + sum(len(s) * paso + 1.6 for s in secciones)
        borde = OLIVA if c.get("nuevo") else DORADO
        L.caja(x, ytop - h, w, h, relleno=BLANCO, borde=borde, radio=0, lw=0.8, z=3)
        L.caja(x, ytop - cab, w, cab, relleno=BANDA if not c.get("nuevo") else VERDE, borde=borde, radio=0, lw=0.8, z=3)
        if est:
            L.texto(x + w / 2, ytop - 2.0, f"«{est}»", size=4.4, i=True, z=5)
        L.texto(x + w / 2, ytop - cab + 2.5, c["titulo"], size=5.6, b=True, z=5,
                color=OLIVA if c.get("nuevo") else TEXTO)
        y = ytop - cab
        for s in secciones:
            for i, t in enumerate(s):
                nuevo = t.startswith("*")
                L.texto(x + 1.4, y - 0.8 - paso / 2 - i * paso, t.lstrip("*"), size=fs, ha="left", z=5,
                        color=OLIVA if nuevo else TEXTO, b=nuevo)
            y -= len(s) * paso + 1.6
            if y > ytop - h + 0.1:
                L.ax.plot([x, x + w], [y, y], color=borde, lw=0.6, zorder=4)
        geo[k] = (x, ytop - h, w, h)
    _relaciones(L, geo, relaciones)
    for x, y, t in notas:  # títulos de grupo
        L.texto(x, y, t, size=5.4, b=True, color=OLIVA, ha="left", z=6)
    return L.guardar(ruta)


def tablas(ruta, tablas_, relaciones, alto, paso=2.9, fs=4.5):
    """Diagrama de datos (modelo físico). tablas_: {clave: dict(x, y (borde superior), w, nombre, cols, nueva=False)};
    cols: [(clave 'PK'/'FK'/'PK, FK'/'UQ'/'', nombre, tipo, nuevo)]. Las columnas y tablas nuevas respecto del DER de
    la propuesta técnica van en verde oliva. relaciones: igual que en clases(), con fin_a/fin_b en notación de pata
    de gallo ('1', '0..1', 'N', '0..N')."""
    L = Lienzo(alto)
    geo = {}
    for k, t in tablas_.items():
        x, ytop, w = t["x"], t["y"], t["w"]
        cab = 5.2
        cols = t["cols"]
        h = cab + (len(cols) * paso + 1.2 if cols else 0)
        nueva = t.get("nueva")
        borde = OLIVA if nueva else (BORDE if t.get("ref") else DORADO)
        L.caja(x, ytop - h, w, h, relleno=BLANCO, borde=borde, radio=0, lw=0.8, z=3,
               estilo="--" if t.get("ref") else "-")
        L.caja(x, ytop - cab, w, cab, relleno=VERDE if nueva else (FONDO if t.get("ref") else BANDA), borde=borde,
               radio=0, lw=0.8, z=3, estilo="--" if t.get("ref") else "-")
        L.texto(x + w / 2, ytop - cab / 2, t["nombre"], size=5.4, b=True, z=5, color=OLIVA if nueva else TEXTO)
        for i, (clave, nombre, tipo, nuevo) in enumerate(cols):
            yy = ytop - cab - 0.6 - paso / 2 - i * paso
            col = OLIVA if (nuevo or nueva) else TEXTO
            if clave:
                L.texto(x + 1.2, yy, clave, size=fs - 0.6, b=True, ha="left", z=5, color=DORADO if not nuevo else OLIVA)
            L.texto(x + 6.6, yy, nombre, size=fs, ha="left", z=5, color=col, b=bool(nuevo) and not nueva)
            L.texto(x + w - 1.2, yy, tipo, size=fs - 0.4, ha="right", z=5, color=GRIS if not (nuevo or nueva) else OLIVA)
        if cols:
            L.ax.plot([x + 5.9, x + 5.9], [ytop - h, ytop - cab], color=borde, lw=0.4, zorder=4)
        geo[k] = (x, ytop - h, w, h)
    _relaciones(L, geo, relaciones)
    return L.guardar(ruta)


def capas(ruta, alto=118):
    """Arquitectura en capas de Scandalo con los patrones que intervienen en cada una (sección de patrones)."""
    L = Lienzo(alto)
    def bloque(x, y, w, h, titulo, items, relleno=BLANCO, borde=DORADO):
        L.caja(x, y, w, h, relleno=relleno, borde=borde, radio=1.2, lw=0.9, z=2)
        L.texto(x + w / 2, y + h - 3.2, titulo, size=6.2, b=True, z=4)
        for i, t in enumerate(items):
            L.texto(x + w / 2, y + h - 8.2 - i * 4.0, t, size=5.2, z=4, color=GRIS)
    # columna izquierda: aplicación web y backend
    bloque(4, 94, 104, 20, "Aplicación web (Angular, Vercel)",
           ["Componentes (vista + lógica de presentación)", "Servicios inyectados · Interceptor JWT · Guardas por rol"],
           relleno=VERDE)
    L.caja(4, 6, 104, 82, relleno=FONDO, borde=DORADO, radio=1.5, lw=0.9, z=1, estilo="--")
    L.texto(8, 84.5, "Backend Core (Java + Spring Boot, Render)", size=6.2, b=True, ha="left", z=4)
    capas_ = [("Controladores REST", "DTO de entrada y salida · validación · filtro por negocio y rol"),
              ("Servicios de aplicación", "Capa de servicio · transacciones (@Transactional) · eventos"),
              ("Modelo de dominio", "Plato, Ingrediente, Comprobante… · reglas de cálculo"),
              ("Repositorios", "Un repositorio por agregado · SQL sobre PostgreSQL (JDBC)")]
    for i, (t, d) in enumerate(capas_):
        y = 66 - i * 18
        L.caja(10, y, 92, 13, relleno=BLANCO, borde=DORADO, radio=1, lw=0.8, z=2)
        L.texto(56, y + 8.6, t, size=6, b=True, z=4)
        L.texto(56, y + 4.0, d, size=5.1, color=GRIS, z=4)
        if i:
            L.linea((56, y + 18), (56, y + 13), color=GRIS, flecha="fin")
    L.linea((56, 94), (56, 79), color=GRIS, flecha="fin")
    L.texto(57.5, 91, "HTTPS + JWT", size=4.8, i=True, color=GRIS, ha="left", z=4)
    # columna derecha: datos, cola y servicios externos
    bloque(118, 82, 52, 32, "Supabase", ["PostgreSQL (negocio_id en cada tabla)", "Bucket de archivos",
                                          "Supabase Auth (JWT)", "Cola: tabla TAREAS_OCR"], relleno=VERDE)
    bloque(118, 42, 52, 26, "Servicio OCR (Python)", ["Consumidor de la cola", "Estrategia: pdfminer.six o docTR",
                                                       "Agentes de IA (adaptador)"])
    bloque(118, 6, 52, 22, "Servicios externos", ["DeepSeek · correo (Brevo)", "WhatsApp (enlace wa.me)"],
           relleno=BLANCO, borde=BORDE)
    gris = dict(color=GRIS, lw=0.8)
    L.ax.plot([102, 111, 111, 116.6], [18, 18, 88, 88], zorder=1, **gris)
    L.linea((116.6, 88), (118, 88), color=GRIS, flecha="fin")
    L.texto(111, 34, "SQL", size=4.8, i=True, color=GRIS, fondo=True, z=4)
    L.ax.plot([102, 114.5, 114.5, 116.6], [55, 55, 12, 12], zorder=1, ls="--", **gris)
    L.linea((116.6, 12), (118, 12), color=GRIS, flecha="fin")
    L.texto(114.5, 22, "correo", size=4.8, i=True, color=GRIS, fondo=True, z=4)
    L.linea((108, 106), (118, 106), color=GRIS, flecha="fin", estilo="--")
    L.texto(113, 108.5, "sesión", size=4.6, i=True, color=GRIS, z=4)
    L.linea((144, 68), (144, 82), color=GRIS, flecha="ambas")
    L.texto(145.5, 75, "toma tareas (SKIP LOCKED)", size=4.6, i=True, color=GRIS, ha="left", z=4)
    L.linea((144, 42), (144, 28), color=GRIS, flecha="fin")
    L.texto(145.5, 35, "solo texto", size=4.6, i=True, color=GRIS, ha="left", z=4)
    return L.guardar(ruta)


# ---------------------------------------------------------------- componentes y despliegue (Arquitectura)
def componente(L, x, y, w, h, nombre, detalle="", relleno=BLANCO, borde=DORADO, estereotipo="component", size=5.8):
    """Componente UML: caja con «component», el ícono de componente y el nombre. (x, y) abajo a la izquierda."""
    L.caja(x, y, w, h, relleno=relleno, borde=borde, radio=0.8, lw=0.8, z=3)
    ix, iy = x + w - 5.2, y + h - 4.6  # ícono: rectángulo con dos pestañas
    L.ax.add_patch(Rectangle((ix, iy), 3.6, 3.0, fc=BLANCO, ec=GRIS, lw=0.5, zorder=5))
    for dy in (0.5, 1.7):
        L.ax.add_patch(Rectangle((ix - 0.6, iy + dy), 1.2, 0.8, fc=BLANCO, ec=GRIS, lw=0.5, zorder=6))
    cy = y + h / 2 + (1.6 if detalle else 0)
    if estereotipo:
        L.texto(x + w / 2, cy + 2.6, f"«{estereotipo}»", size=4.3, i=True, color=GRIS, z=5)
    L.texto(x + w / 2, cy - 0.4, nombre, size=size, b=True, z=5, ancho=w - 7)
    if detalle:
        L.texto(x + w / 2, cy - 4.2, detalle, size=4.4, color=GRIS, z=5, ancho=w - 3, va="top")


def nodo(L, x, y, w, h, nombre, estereotipo="device", relleno=FONDO, borde=OLIVA, prof=2.6):
    """Nodo UML (caja tridimensional). El nombre va arriba; adentro se dibujan componentes o artefactos."""
    pts_sup = [(x, y + h), (x + prof, y + h + prof), (x + w + prof, y + h + prof), (x + w, y + h)]
    pts_der = [(x + w, y), (x + w + prof, y + prof), (x + w + prof, y + h + prof), (x + w, y + h)]
    for pts in (pts_sup, pts_der):
        L.ax.add_patch(plt.Polygon(pts, closed=True, fc=VERDE, ec=borde, lw=0.8, zorder=1))
    L.caja(x, y, w, h, relleno=relleno, borde=borde, radio=0, lw=0.8, z=1)
    L.texto(x + 2, y + h - 2.6, f"«{estereotipo}»", size=4.3, i=True, color=GRIS, ha="left", z=4)
    L.texto(x + 2, y + h - 5.8, nombre, size=5.8, b=True, color=OLIVA, ha="left", z=4)


def artefacto(L, x, y, w, h, nombre, detalle=""):
    """Artefacto desplegado (caja con la hoja doblada)."""
    L.caja(x, y, w, h, relleno=BLANCO, borde=DORADO, radio=0, lw=0.7, z=3)
    fx, fy = x + w - 3.2, y + h - 3.8
    L.ax.plot([fx, fx, fx + 2.2, fx + 2.2, fx + 1.4, fx], [fy, fy + 2.8, fy + 2.8, fy + 0.8, fy, fy], color=GRIS,
              lw=0.5, zorder=5)
    L.texto(x + 2, y + h - 2.6, "«artifact»", size=4.1, i=True, color=GRIS, ha="left", z=5)
    L.texto(x + 2, y + h - 5.6, nombre, size=5.2, b=True, ha="left", z=5)
    if detalle:
        L.texto(x + 2, y + h - 8.4, detalle, size=4.4, color=GRIS, ha="left", va="top", z=5, ancho=w - 3)


def uso(L, puntos, etiqueta="", pos=0.5, color=GRIS, estilo="--", flecha=True, desplazar=(0, 0)):
    """Dependencia (línea punteada con punta abierta) por una lista de puntos; etiqueta en el tramo más largo."""
    xs, ys = [p[0] for p in puntos], [p[1] for p in puntos]
    L.ax.plot(xs[:-1] + [xs[-1]], ys[:-1] + [ys[-1]], color=color, lw=0.7, ls=estilo, zorder=2)
    if flecha:  # solo la punta, con trazo continuo, para que no se vea punteada
        (x1, y1), (x2, y2) = puntos[-2], puntos[-1]
        n = max(abs(x2 - x1), abs(y2 - y1)) or 1
        L.linea((x2 - (x2 - x1) / n * 0.3, y2 - (y2 - y1) / n * 0.3), (x2, y2), color=color, lw=0.7, flecha="fin",
                abierta=True, z=2)
    if etiqueta:
        tramos = sorted(zip(puntos, puntos[1:]), key=lambda t: -(abs(t[0][0] - t[1][0]) + abs(t[0][1] - t[1][1])))
        a, b = tramos[0]
        L.texto(a[0] + (b[0] - a[0]) * pos + desplazar[0], a[1] + (b[1] - a[1]) * pos + desplazar[1], etiqueta,
                size=4.5, i=True, color=color, fondo=True, z=6)
