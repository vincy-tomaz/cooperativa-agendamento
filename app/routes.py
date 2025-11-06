import os # Importação essencial
from app import app, db
from app.models import Reuniao, StatusReuniao
from flask import request, jsonify, send_from_directory
from datetime import datetime, timedelta

# --- ROTAS DA API ---

@app.route('/api/reunioes', methods=['POST'])
def criar_reuniao():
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
        if (data_fim - data_inicio) > timedelta(days=5):
            return jsonify({'erro': 'A reunião não pode ter duração maior que 5 dias.'}), 400

        # 4. Validação de Conflito de Horário (RN-3)
        conflito = Reuniao.query.filter(
            Reuniao.status == StatusReuniao.AGENDADA,
            Reuniao.data_inicio < data_fim,
            Reuniao.data_fim > data_inicio
        ).first() 
        if conflito:
            return jsonify({
                'erro': 'Conflito de horário.',
                'mensagem': f'A sala já está reservada para "{conflito.tema}" neste período.'
            }), 409 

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

        return jsonify({
            'mensagem': 'Reunião agendada com sucesso!',
            'id': nova_reuniao.id
        }), 201 
    except Exception as e:
        db.session.rollback() 
        return jsonify({'erro': 'Erro interno no servidor.', 'detalhes': str(e)}), 500

@app.route('/api/reunioes/futuras', methods=['GET'])
def listar_reunioes_futuras():
    try:
        agora = datetime.now()
        reunioes = Reuniao.query.filter(
            Reuniao.status == StatusReuniao.AGENDADA, 
            Reuniao.data_fim > agora                   
        ).order_by(
            Reuniao.data_inicio.asc()                  
        ).all() 
        reunioes_em_dict = [reuniao.to_dict() for reuniao in reunioes]
        return jsonify(reunioes_em_dict), 200 
    except Exception as e:
        return jsonify({'erro': 'Erro interno no servidor.', 'detalhes': str(e)}), 500

@app.route('/api/reunioes/<int:id>/cancelar', methods=['PATCH'])
def cancelar_reuniao(id):
    try:
        reuniao = Reuniao.query.get(id)
        if not reuniao:
            return jsonify({'erro': 'Reunião não encontrada.'}), 404
        if reuniao.status == StatusReuniao.CANCELADA:
            return jsonify({'mensagem': 'Esta reunião já estava cancelada.'}), 200
        dados = request.get_json()
        justificativa = dados.get('justificativa')
        if not justificativa or len(justificativa) < 20:
            return jsonify({'erro': 'A justificativa é obrigatória e deve ter no mínimo 20 caracteres.'}), 400
        reuniao.status = StatusReuniao.CANCELADA
        reuniao.justificativa_cancelamento = justificativa
        db.session.commit()
        return jsonify({
            'mensagem': 'Reunião cancelada com sucesso!',
            'reuniao': reuniao.to_dict() 
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'erro': 'Erro interno no servidor.', 'detalhes': str(e)}), 500

@app.route('/api/teste', methods=['GET'])
def rota_de_teste():
    return jsonify({'mensagem': 'API do Flask está no ar e conectada!'})


# --- ROTAS DO FRONT-END ---

@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def serve_react_app(path):
    # Verifica se o caminho solicitado é um arquivo estático (ex: /favicon.ico)
    if path != "" and os.path.exists(os.path.join(app.static_folder, path)):
        return send_from_directory(app.static_folder, path)
    else:
        # Se não for, manda o index.html principal
        return send_from_directory(app.static_folder, 'index.html')