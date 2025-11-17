import os
from flask import Flask, send_from_directory
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_cors import CORS
from config import Config   # ✔️ IMPORT CORRETO

# Caminho base do projeto
basedir = os.path.abspath(os.path.dirname(__file__))

# Caminho da pasta de build do Vite (vai ficar em app/static após npm run build)
static_folder = os.path.join(basedir, "static")

# Cria instâncias globais
db = SQLAlchemy()
migrate = Migrate()
cors = CORS()

def create_app():
    app = Flask(
        __name__,
        static_folder=static_folder,   # onde o Vite faz o build
        static_url_path="/"
    )

    # Configurações
    app.config.from_object(Config)
    app.json.ensure_ascii = False

    # Inicializar extensões
    db.init_app(app)
    migrate.init_app(app, db)
    cors.init_app(app, resources={r"/api/*": {"origins": "*"}})

    # Registrar blueprint
    from app.routes import bp
    app.register_blueprint(bp)

    return app
