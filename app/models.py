from . import db
from datetime import datetime
import enum

# Define os status possíveis para uma reunião
class StatusReuniao(enum.Enum):
    AGENDADA = "Agendada"
    CANCELADA = "Cancelada"


class Reuniao(db.Model):
    __tablename__ = 'reunioes'

    id = db.Column(db.Integer, primary_key=True)
    tema = db.Column(db.String(120), nullable=False)
    responsavel = db.Column(db.String(100), nullable=False)
    data_inicio = db.Column(db.DateTime, nullable=False)
    data_fim = db.Column(db.DateTime, nullable=False)
    status = db.Column(db.Enum(StatusReuniao), nullable=False, default=StatusReuniao.AGENDADA)
    justificativa_cancelamento = db.Column(db.String(500))

    def to_dict(self):
        return {
            "id": self.id,
            "tema": self.tema,
            "responsavel": self.responsavel,
            "data_inicio": self.data_inicio.isoformat() if isinstance(self.data_inicio, datetime) else None,
            "data_fim": self.data_fim.isoformat() if isinstance(self.data_fim, datetime) else None,
            "status": self.status.value if self.status else None,
            "justificativa_cancelamento": self.justificativa_cancelamento
        }

    def __repr__(self):
        return f"<Reuniao {self.id}: {self.tema} - {self.status}>"
