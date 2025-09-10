from flask import Blueprint, jsonify, render_template, request
from flask_cors import CORS
from services.usuario_service import *
from services.usuario_service import criar_usuario

usuario_routes = Blueprint('usuario_routes', __name__)

@usuario_routes.route('/usuario')
def home_usuario():
    return render_template('usuario.html')

@usuario_routes.route('/usuario/usuarios', methods=["GET"])
def listar_todos_usuario():
    usuarios = listar_usuarios()
    return jsonify(usuarios)

@usuario_routes.route('/usuario/usuario', methods=["POST"])
def salvar_usuario():
    dados = request.get_json()
    nome = dados.get("nome")
    email = dados.get("email")
    criar_usuario(nome, email)
    return jsonify({"mensagem": "Usuário criado com sucesso!"})