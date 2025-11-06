from flask import Flask
from .config import Config
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
import os

# Define o caminho base do projeto (a pasta 'app')
basedir = os.path.abspath(os.path.dirname(__file__))

# Define o caminho da nossa pasta 'public'
public_folder = os.path.join(basedir, '..', 'public')

# --- ETAPA 1: Criar as instâncias principais ---
# Criamos o app e o banco de dados aqui, mas AINDA NÃO importamos as rotas.
# Isso garante que 'app' e 'db' existam ANTES que 'routes' ou 'models' tentem importá-los.

app = Flask(__name__, 
            static_folder=public_folder
            )
app.config.from_object(Config)
app.json.ensure_ascii = False 

db = SQLAlchemy(app)
cors = CORS(app, resources={r"/api/*": {"origins": "*"}})


# --- ETAPA 2: Importar Rotas e Modelos (Quebrando o Círculo) ---
# Agora que 'app' e 'db' existem, nós importamos os arquivos
# que dependem deles. Isso quebra a importação circular.
from app import routes, models 

# --- ETAPA 3: Criar o Banco de Dados ---
# Agora que 'models' foi importado (e o Python leu nossa classe 'Reuniao'),
# podemos dar o comando para criar a tabela.
with app.app_context():
    db.create_all()