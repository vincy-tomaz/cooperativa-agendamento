import os

class Config:
    """
    Configurações principais da aplicação.
    """

    # Chave secreta para sessões, cookies etc.
    SECRET_KEY = os.environ.get('SECRET_KEY', 'chave-super-secreta')

    # ================================
    # 🔥 CONEXÃO COM O MYSQL
    # ================================
    MYSQL_USER = "root"
    MYSQL_PASSWORD = "Stress9-Curliness-Lukewarm"
    MYSQL_HOST = "localhost"
    MYSQL_PORT = 3306
    MYSQL_DB = "cooperativa_agendamento"

    SQLALCHEMY_DATABASE_URI = (
        f"mysql+pymysql://{MYSQL_USER}:{MYSQL_PASSWORD}"
        f"@{MYSQL_HOST}:{MYSQL_PORT}/{MYSQL_DB}?charset=utf8mb4"
    )

    # Não consome RAM monitorando mudanças do SQLAlchemy
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Mantém acentos normais na API (não vira Unicode esquisito)
    JSON_AS_ASCII = False
