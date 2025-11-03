from . import db
from datetime import datetime
from sqlalchemy import Enum
import enum

# Define os status possíveis para uma reunião
class StatusReuniao(enum.Enum):
    AGENDADA = "Agendada"
    CANCELADA = "Cancelada"

class Reuniao(db.Model):
    """
    Representa a tabela 'reuniao' no nosso banco de dados.
    """
    id = db.Column(db.Integer, primary_key=True)
    tema = db.Column(db.String(200), nullable=False)
    responsavel = db.Column(db.String(100), nullable=False)
    data_inicio = db.Column(db.DateTime, nullable=False)
    data_fim = db.Column(db.DateTime, nullable=False)
    
    # Novos campos baseados na RN-3 (Regra de Negócio 3)
    status = db.Column(Enum(StatusReuniao), default=StatusReuniao.AGENDADA, nullable=False)
    justificativa_cancelamento = db.Column(db.String(500), nullable=True) # Opcional
    
    criado_em = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        """
        Nossa nova função "tradutora".
        Converte este objeto Reuniao em um dicionário (compatível com JSON).
        """
        return {
            'id': self.id,
            'tema': self.tema,
            'responsavel': self.responsavel,
            # .isoformat() converte o objeto 'datetime' de volta para texto
            'data_inicio': self.data_inicio.isoformat(),
            'data_fim': self.data_fim.isoformat(),
            'status': self.status.value # .value pega o texto ("Agendada")
        }

    def __repr__(self):
        # Uma representação em texto para facilitar o debug
        return f'<Reuniao {self.id}: {self.tema} - {self.status}>'

