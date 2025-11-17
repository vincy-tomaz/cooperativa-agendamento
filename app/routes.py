import os
from flask import Blueprint, request, jsonify, send_from_directory
from datetime import datetime
from sqlalchemy import or_

from app import db
from app.models import Reuniao, StatusReuniao

bp = Blueprint("api", __name__)

# ------------------ API ------------------ #

@bp.route('/api/reunioes', methods=['POST'])
def criar_reuniao():
    try:
        dados = request.get_json()

        campos_necessarios = ['tema', 'responsavel', 'data_inicio', 'data_fim']
        for campo in campos_necessarios:
            if campo not in dados or not dados[campo]:
                return jsonify({'erro': f'O campo "{campo}" é obrigatório.'}), 400

        data_inicio = datetime.fromisoformat(dados['data_inicio'])
        data_fim = datetime.fromisoformat(dados['data_fim'])

        if data_fim <= data_inicio:
            return jsonify({'erro': 'A data de término deve ser posterior à de início.'}), 400

        if data_inicio < datetime.now():
            return jsonify({'erro': 'Não é possível agendar reuniões no passado.'}), 400

        if (data_fim - data_inicio).days > 5:
            return jsonify({'erro': 'A reunião não pode durar mais de 5 dias.'}), 400

        conflito = Reuniao.query.filter(
            Reuniao.status == StatusReuniao.AGENDADA,
            Reuniao.data_inicio < data_fim,
            Reuniao.data_fim > data_inicio
        ).first()

        if conflito:
            return jsonify({
                'erro': 'Conflito de horário.',
                'mensagem': f'Sala ocupada para "{conflito.tema}".'
            }), 409

        nova = Reuniao(
            tema=dados['tema'],
            responsavel=dados['responsavel'],
            data_inicio=data_inicio,
            data_fim=data_fim,
            status=StatusReuniao.AGENDADA
        )

        db.session.add(nova)
        db.session.commit()

        return jsonify({'mensagem': 'Reunião criada!', 'id': nova.id}), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({'erro': 'Erro interno.', 'detalhes': str(e)}), 500


@bp.route('/api/reunioes/futuras', methods=['GET'])
def reunioes_futuras():
    try:
        agora = datetime.now()
        dados = Reuniao.query.filter(
            Reuniao.status == StatusReuniao.AGENDADA,
            Reuniao.data_inicio > agora
        ).order_by(Reuniao.data_inicio.asc()).all()

        return jsonify([r.to_dict() for r in dados])

    except Exception as e:
        return jsonify({'erro': 'Erro interno.', 'detalhes': str(e)}), 500


@bp.route('/api/reunioes/realizadas', methods=['GET'])
def reunioes_realizadas():
    try:
        agora = datetime.now()

        dados = Reuniao.query.filter(
            or_(
                (Reuniao.status == StatusReuniao.AGENDADA) & (Reuniao.data_fim < agora),
                Reuniao.status == StatusReuniao.CANCELADA
            )
        ).order_by(Reuniao.data_fim.desc()).all()

        return jsonify([r.to_dict() for r in dados])

    except Exception as e:
        return jsonify({'erro': 'Erro interno.', 'detalhes': str(e)}), 500


@bp.route('/api/reunioes/<int:id>/cancelar', methods=['PATCH'])
def cancelar_reuniao(id):
    try:
        reuniao = Reuniao.query.get_or_404(id)
        dados = request.get_json()
        justificativa = dados.get('justificativa')

        if not justificativa or len(justificativa) < 20:
            return jsonify({'erro': 'Justificativa deve ter no mínimo 20 caracteres.'}), 400

        reuniao.status = StatusReuniao.CANCELADA
        reuniao.justificativa_cancelamento = justificativa
        db.session.commit()

        return jsonify({'mensagem': 'Cancelada!', 'reuniao': reuniao.to_dict()}), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({'erro': 'Erro interno.', 'detalhes': str(e)}), 500


@bp.route('/api/teste', methods=['GET'])
def teste():
    return jsonify({'mensagem': 'API ok!'})


# ------------------ FRONT-END (VITE) ------------------ #

@bp.route('/', defaults={'path': ''})
@bp.route('/<path:path>')
def serve_frontend(path):
    static_folder = os.path.join(os.path.dirname(__file__), "static")

    if path != "" and os.path.exists(os.path.join(static_folder, path)):
        return send_from_directory(static_folder, path)

    return send_from_directory(static_folder, "index.html")
