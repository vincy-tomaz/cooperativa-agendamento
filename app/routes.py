from app import app, db
from app.models import Reuniao, StatusReuniao
from flask import request, jsonify
from datetime import datetime, timedelta

@app.route('/api/reunioes', methods=['POST'])
def criar_reuniao():
    """
    Endpoint para CRIAR uma nova reunião.
    Pega os dados do front-end (em JSON) e salva no banco.
    """
    try:
        dados = request.get_json()

        # 1. Validação de campos obrigatórios (RN-1)
        campos_necessarios = ['tema', 'responsavel', 'data_inicio', 'data_fim']
        for campo in campos_necessarios:
            if campo not in dados or not dados[campo]:
                return jsonify({'erro': f'O campo "{campo}" é obrigatório.'}), 400

        # 2. Converte as datas (que vêm como texto) para objetos Python
        data_inicio = datetime.fromisoformat(dados['data_inicio'])
        data_fim = datetime.fromisoformat(dados['data_fim'])

        # 3. Validação de regras de negócio
        if data_fim <= data_inicio:
            return jsonify({'erro': 'A data de término deve ser posterior à data de início.'}), 400

        if data_inicio < datetime.now():
            return jsonify({'erro': 'Não é possível agendar reuniões no passado.'}), 400

        # Validação de Limite de 5 dias (RN-2)
        if (data_fim - data_inicio) > timedelta(days=5):
            return jsonify({'erro': 'A reunião não pode ter duração maior que 5 dias.'}), 400

        # 4. Validação de Conflito de Horário (RN-3)
        # Lógica: A sala está ocupada se existir uma reunião (Agendada) que:
        # (Início da Velha < Fim da Nova) E (Fim da Velha > Início da Nova)
        conflito = Reuniao.query.filter(
            Reuniao.status == StatusReuniao.AGENDADA,
            Reuniao.data_inicio < data_fim,
            Reuniao.data_fim > data_inicio
        ).first() # .first() pega o primeiro que achar

        if conflito:
            return jsonify({
                'erro': 'Conflito de horário.',
                'mensagem': f'A sala já está reservada para "{conflito.tema}" neste período.'
            }), 409 # 409 é o código HTTP para "Conflito"

        # 5. Se passou em tudo, cria a nova reunião
        nova_reuniao = Reuniao(
            tema=dados['tema'],
            responsavel=dados['responsavel'],
            data_inicio=data_inicio,
            data_fim=data_fim,
            status=StatusReuniao.AGENDADA
        )
        
        db.session.add(nova_reuniao)
        db.session.commit()

        # Retorna uma resposta de sucesso
        return jsonify({
            'mensagem': 'Reunião agendada com sucesso!',
            'id': nova_reuniao.id
        }), 201 # 201 é o código HTTP para "Criado com Sucesso"

    except Exception as e:
        db.session.rollback() # Desfaz qualquer mudança no banco se der erro
        return jsonify({'erro': 'Erro interno no servidor.', 'detalhes': str(e)}), 500

@app.route('/api/teste', methods=['GET'])
def rota_de_teste():
    """
    Uma rota simples para verificar se a API está no ar.
    """
    return jsonify({'mensagem': 'API do Flask está no ar e conectada!'})