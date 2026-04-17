# __init__.py - Marca la carpeta 'routes' como un paquete de Python.
# Sin este archivo, Python no reconoce la carpeta como un modulo importable.
# Permite hacer: from routes.empresa import bp
from .area_aplicacion import area_aplicacion_bp
from .area_conocimiento import area_conocimiento_bp
from .termino_clave import termino_clave_bp