from flask import Blueprint, render_template
from database.cliente import CLIENTES

cliente_route = Blueprint('cliente', __name__)


"""
Rota para listar os clientes

    - /clientes/ (GET) - Listar os clientes
    - /clientes/ (POST) - Criar um novo cliente
    - /clientes/new (GET) - renderizar o formulario para criar um servidor
    - /clientes/<id> (GET) - obter dados de um cliente
    - /clientes/<id>/edit (GET) - renderizar o formulario para editar um cliente
    - /clientes/<id>/update (POST) - atualizar os dados de um cliente
    - /clientes/<id>/delete (POST) - deletar um cliente
"""

@cliente_route.route('/')
def lista_cliente():
    """Listar os clientes"""
    return render_template('lista_cliente.html', clientes=CLIENTES)

@cliente_route.route('/', methods=['POST'])
def form_cliente():
    """Criar um novo cliente"""
    return render_template('form_novo_cliente.html')

@cliente_route.route('/new')
def detalhe_cliente():
    """renderizar o formulario para criar um servidor"""
    return render_template('detalhe_cliente.html')


@cliente_route.route('/<int:cliente_id>/edit')
def form_edit_cliente(cliente_id):
    """renderizar o formulario para editar um cliente"""
    return render_template('form_edit_cliente.html')


@cliente_route.route('/<int:cliente_id>/update', methods=['POST'])
def atualizar_dados(cliente_id):
    """atualizar os dados de um cliente"""
    pass

@cliente_route.route('/<int:cliente_id>/delete', methods=['DELETE'])
def deletar_cliente(cliente_id):
    """deletar um cliente"""
    pass

    