from flask import Flask
from .config import Config
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS

# Cria a aplicação e carrega a config
app = Flask(__name__)
app.config.from_object(Config)

# Linha extra para garantir que a acentuação funcione
app.json.ensure_ascii = False 

# Inicia os plugins (ferramentas)
db = SQLAlchemy(app)
cors = CORS(app, resources={r"/api/*": {"origins": "*"}})

# Importa os nossos "modelos" e "rotas" (GPS)
# É importante que eles sejam importados DEPOIS que 'app' e 'db' foram criados.
from app import routes, models

# Cria as tabelas no banco de dados, se não existirem
with app.app_context():
    db.create_all()