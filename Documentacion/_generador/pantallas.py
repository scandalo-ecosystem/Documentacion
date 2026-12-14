"""Pantallas de Figma ("Scandalo - Prototipo") exportadas a PNG.

Viven en Documentacion/Pantallas de Figma/, numeradas en el orden del menú, para que el equipo las vea sin entrar
al generador. Dominio y requerimientos y Manual de usuario las insertan con ruta(clave).
Figma: https://www.figma.com/design/0lRXPVs7u5p6M9bbssqA9f/Scandalo---Prototipo
"""
import os

CARPETA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "Pantallas de Figma")

ARCHIVOS = {
    "ingresar-screen": "01 Ingresar",
    "dashboard-screen": "02 Dashboard",
    "facturas-screen": "03 Facturas",
    "cargar-comprobante-mobile": "04 Cargar comprobante (celular)",
    "revisar-comprobante-screen": "05 Revisar comprobante",
    "insumos-screen": "06 Insumos",
    "menu-screen": "07 Menú",
    "plato-escandallo-screen": "08 Escandallo de un plato",
    "pedido-screen": "09 Nuevo pedido",
    "alertas-screen": "10 Reportes y alertas",
}


def ruta(clave):
    return os.path.join(CARPETA, ARCHIVOS[clave] + ".png")
