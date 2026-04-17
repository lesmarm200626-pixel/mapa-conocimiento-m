"""
app.py - Punto de entrada de la aplicacion Flask.

Crea la aplicacion, registra los Blueprints (uno por tabla)
e inicia el servidor de desarrollo en el puerto 5100.
"""

# Flask: clase principal del framework web para crear la aplicacion
from flask import Flask

# SECRET_KEY: clave secreta definida en config.py, necesaria para mensajes flash
from config import SECRET_KEY


# ══════════════════════════════════════════════
# CREAR LA APLICACION FLASK
# ══════════════════════════════════════════════

# Flask(__name__) crea la instancia de la aplicacion.
# __name__ le indica a Flask en que modulo esta corriendo (necesario para encontrar templates y static).
app = Flask(__name__)

# La clave secreta es necesaria para los mensajes flash (alertas).
# Flask la usa internamente para firmar las cookies de sesion.
app.secret_key = SECRET_KEY


# ══════════════════════════════════════════════
# REGISTRAR BLUEPRINTS
# Cada Blueprint agrupa las rutas de una tabla.
# Es el equivalente a tener una pagina separada por tabla.
# ══════════════════════════════════════════════

# Importar el Blueprint de cada modulo de rutas.
# 'bp' es la variable que cada archivo exporta con su Blueprint.
# Se renombra con 'as' para evitar conflictos de nombres entre modulos.
# ══════════════════════════════════════════════
# IMPORTAR BLUEPRINTS
# ══════════════════════════════════════════════

from routes.home import bp as home_bp
from routes.empresa import bp as empresa_bp
from routes.persona import bp as persona_bp
from routes.producto import bp as producto_bp
from routes.rol import bp as rol_bp
from routes.ruta import bp as ruta_bp
from routes.usuario import bp as usuario_bp

# NUEVAS TABLAS
from routes.aliado import bp as aliado_bp
from routes.area_aplicacion import bp as area_aplicacion_bp
from routes.area_conocimiento import bp as area_conocimiento_bp
from routes.termino_clave import bp as termino_clave_bp
from routes.objetivo_desarrollo_sostenible import bp as ods_bp
from routes.linea_investigacion import bp as linea_bp
from routes.tipo_producto import bp as tipo_producto_bp
from routes.proyecto import bp as proyecto_bp


# ══════════════════════════════════════════════
# REGISTRAR BLUEPRINTS
# ══════════════════════════════════════════════

app.register_blueprint(home_bp)
app.register_blueprint(empresa_bp)
app.register_blueprint(persona_bp)
app.register_blueprint(producto_bp)
app.register_blueprint(rol_bp)
app.register_blueprint(ruta_bp)
app.register_blueprint(usuario_bp)

# NUEVAS TABLAS
app.register_blueprint(aliado_bp)
app.register_blueprint(area_aplicacion_bp)
app.register_blueprint(area_conocimiento_bp)
app.register_blueprint(termino_clave_bp)
app.register_blueprint(ods_bp)
app.register_blueprint(linea_bp)
app.register_blueprint(tipo_producto_bp)
app.register_blueprint(proyecto_bp)
# INICIAR EL SERVIDOR
# ══════════════════════════════════════════════

# __name__ == '__main__' se cumple solo cuando ejecutamos "python app.py" directamente.
# No se ejecuta si otro archivo importa este modulo.
if __name__ == '__main__':
    # app.run() inicia el servidor de desarrollo de Flask.
    # debug=True: recarga automaticamente al guardar cambios y muestra errores detallados.
    # port=5100: puerto del frontend, diferente al de la API (5034) para evitar conflicto.
    app.run(debug=True, port=5100)
