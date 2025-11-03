from app import app, db
from app.models import Reuniao, StatusReuniao # <--- CORRIGIDO AQUI!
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

@app.route('/api/reunioes/futuras', methods=['GET'])
def listar_reunioes_futuras():
    """
    Endpoint para LISTAR todas as reuniões AGENDADAS que ainda não aconteceram.
    """
    try:
        agora = datetime.now()
        
        # 1. Busca no banco de dados
        reunioes = Reuniao.query.filter(
            Reuniao.status == StatusReuniao.AGENDADA, # Filtra só as agendadas
            Reuniao.data_fim > agora                   # Filtra só as que ainda não acabaram
        ).order_by(
            Reuniao.data_inicio.asc()                  # Ordena pela mais próxima
        ).all() # .all() pega todas que encontrar
        
        # 2. "Traduz" a lista de objetos para uma lista de dicionários
        # Usando a função .to_dict() que criamos no models.py
        reunioes_em_dict = [reuniao.to_dict() for reuniao in reunioes]
        
        # 3. Retorna a lista em JSON
        return jsonify(reunioes_em_dict), 200 # 200 é o código HTTP para "OK"

    except Exception as e:
        return jsonify({'erro': 'Erro interno no servidor.', 'detalhes': str(e)}), 500

# --- NOSSA NOVA ROTA DE CANCELAMENTO ---
@app.route('/api/reunioes/<int:id>/cancelar', methods=['PATCH'])
def cancelar_reuniao(id):
    """
    Endpoint para CANCELAR uma reunião existente.
    Recebe uma 'justificativa'.
    """
    try:
        # 1. Busca a reunião pelo ID que veio na URL
        reuniao = Reuniao.query.get(id)
        
        # Se não encontrar, retorna erro 404
        if not reuniao:
            return jsonify({'erro': 'Reunião não encontrada.'}), 404
            
        # Se a reunião já estava cancelada, só avisa
        if reuniao.status == StatusReuniao.CANCELADA:
            return jsonify({'mensagem': 'Esta reunião já estava cancelada.'}), 200

        # 2. Pega a justificativa que veio no corpo do JSON
        dados = request.get_json()
        justificativa = dados.get('justificativa')
        
        # 3. Validação da Justificativa (RN-3)
        if not justificativa or len(justificativa) < 20:
            return jsonify({'erro': 'A justificativa é obrigatória e deve ter no mínimo 20 caracteres.'}), 400
            
        # 4. Atualiza os campos no objeto da reunião
        reuniao.status = StatusReuniao.CANCELADA
        reuniao.justificativa_cancelamento = justificativa
        
        # 5. Salva (commita) a mudança no banco
        db.session.commit()
        
        return jsonify({
            'mensagem': 'Reunião cancelada com sucesso!',
            'reuniao': reuniao.to_dict() # Retorna a reunião atualizada
        }), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({'erro': 'Erro interno no servidor.', 'detalhes': str(e)}), 500

@app.route('/api/teste', methods=['GET'])
def rota_de_teste():
    """
    Uma rota simples para verificar se a API está no ar.
    """
    return jsonify({'mensagem': 'API do Flask está no ar e conectada!'})

