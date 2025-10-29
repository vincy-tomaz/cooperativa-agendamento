from flask import Flask
from .config import Config
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS

# Criação das instâncias principais
# Estas variáveis 'db' e 'cors' serão usadas em outros arquivos
db = SQLAlchemy()
cors = CORS()

def create_app(config_class=Config):
    """
    Factory Function para criar a instância da aplicação Flask.
    Isso é um padrão profissional que facilita testes e escalabilidade.
    """
    # Cria a aplicação Flask
    app = Flask(__name__)
    
    # Carrega as configurações do arquivo config.py
    app.config.from_object(config_class)

    # Inicia os plugins (nossas ferramentas)
    db.init_app(app)
    
    # Configura o CORS para permitir que nosso front-end (de qualquer origem '*')
    # acesse nossa API. Em produção, poderíamos restringir isso.
    cors.init_app(app, resources={r"/api/*": {"origins": "*"}})

    # Registra as rotas (o "GPS") na aplicação
    # Precisamos importar 'routes' DEPOIS que 'app' foi criado
    with app.app_context():
        from . import routes
        
        # Cria as tabelas no banco de dados, se elas ainda não existirem
        db.create_all()

    return app
