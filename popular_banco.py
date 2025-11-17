from app import app, db
from app.models import Reuniao, StatusReuniao
from datetime import datetime, timedelta

with app.app_context():
    # Limpa o banco
    db.drop_all()
    db.create_all()

    # Cria reuniões de exemplo
    agora = datetime.now()

    reunioes = [
        Reuniao(
            tema="Reunião de Alinhamento",
            responsavel="João Silva",
            data_inicio=agora + timedelta(days=1),
            data_fim=agora + timedelta(days=1, hours=1),
            status=StatusReuniao.AGENDADA
        ),
        Reuniao(
            tema="Planejamento Semanal",
            responsavel="Maria Oliveira",
            data_inicio=agora + timedelta(days=2, hours=2),
            data_fim=agora + timedelta(days=2, hours=3),
            status=StatusReuniao.AGENDADA
        ),
    ]

    db.session.add_all(reunioes)
    db.session.commit()

    print("✅ Banco populado com reuniões de exemplo!")
