"""
app.py — Backend FANDIC · Sistema de Gestión
Stack: Python + Flask + MongoDB (PyMongo)
"""

from flask import Flask, send_from_directory
from flask_cors import CORS
from config import Config
from extensions import mongo

from routes.auth_routes        import auth_bp
from routes.proyecto_routes    import proyecto_bp
from routes.evidencia_routes   import evidencia_bp
from routes.estudiante_routes  import estudiante_bp
from routes.universidad_routes import universidad_bp
from routes.informe_routes     import informe_bp


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    CORS(app, resources={r"/api/*": {"origins": "*"}})
    mongo.init_app(app)

    app.register_blueprint(auth_bp,        url_prefix='/api/auth')
    app.register_blueprint(proyecto_bp,    url_prefix='/api/proyectos')
    app.register_blueprint(evidencia_bp,   url_prefix='/api/evidencias')
    app.register_blueprint(estudiante_bp,  url_prefix='/api/estudiantes')
    app.register_blueprint(universidad_bp, url_prefix='/api/universidades')
    app.register_blueprint(informe_bp,     url_prefix='/api/informes')

    @app.route('/')
    def index():
        return {
            'mensaje': 'API FANDIC funcionando ✔',
            'version': '2.0'
        }

    # Permite acceder a los archivos almacenados en uploads
    @app.route('/uploads/<path:filename>')
    def uploaded_file(filename):
        return send_from_directory(
            app.config['UPLOAD_FOLDER'],
            filename
        )

    return app


if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, host='0.0.0.0', port=5000)