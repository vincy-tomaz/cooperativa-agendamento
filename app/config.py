import os

# Pega o caminho absoluto da pasta onde este arquivo (config.py) está
basedir = os.path.abspath(os.path.dirname(__file__))

class Config:
    """
    Configurações principais da aplicação.
    """
    
    # Chave secreta para segurança (usada para cookies, sessões, etc.)
    # Em produção, isso deve ser uma string longa e aleatória.
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'voc_nao_vai_adivinhar'
    
    # Configuração do Banco de Dados
    # Diz ao SQLAlchemy onde está nosso arquivo de banco de dados.
    # Ele será criado na raiz do projeto com o nome 'agendamentos.db'
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
        'sqlite:///' + os.path.join(os.path.abspath(os.path.dirname(basedir)), 'agendamentos.db')
        
    # Desativa uma funcionalidade do SQLAlchemy que não usaremos e que consome recursos
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Diz ao Flask para não converter acentos (ex: "está" em vez de "est\u00e1")
    JSON_AS_ASCII = False