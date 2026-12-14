"""Pantallas de Figma ("Scandalo - Prototipo") exportadas a PNG.

Viven en Documentacion/Pantallas de Figma/, numeradas en el orden del Manual de usuario, para que el equipo las vea sin entrar
al generador. Dominio y requerimientos y Manual de usuario las insertan con ruta(clave).
Figma: https://www.figma.com/design/0lRXPVs7u5p6M9bbssqA9f/Scandalo---Prototipo
"""
import os

CARPETA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "Pantallas de Figma")

ARCHIVOS = {  # numeradas en el orden del Manual de usuario
    "registro-screen": "01 Registro",
    "alta-negocio-screen": "02 Alta del negocio",
    "ingresar-screen": "03 Ingresar",
    "dashboard-screen": "04 Dashboard",
    "cargar-comprobante-mobile": "05 Cargar comprobante (celular)",
    "facturas-screen": "06 Facturas",
    "revisar-comprobante-screen": "07 Revisar comprobante",
    "insumos-screen": "08 Insumos",
    "menu-screen": "09 Menú",
    "plato-escandallo-screen": "10 Escandallo de un plato",
    "proveedores-screen": "11 Proveedores",
    "pedido-screen": "12 Nuevo pedido",
    "alertas-screen": "13 Reportes y alertas",
    "perfil-screen": "14 Perfil",
    "usuarios-screen": "15 Usuarios del negocio",
}


def ruta(clave):
    return os.path.join(CARPETA, ARCHIVOS[clave] + ".png")
