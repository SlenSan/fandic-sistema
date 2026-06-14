"""
routes/auth_routes.py
Autenticación — Solo administradores pueden iniciar sesión y registrar usuarios.
Roles: administrador
"""

from flask import Blueprint, request, jsonify
from extensions import mongo
from werkzeug.security import generate_password_hash, check_password_hash
from bson import ObjectId

auth_bp = Blueprint('auth', __name__)


def usuario_to_dict(u):
    return {
        '_id':    str(u['_id']),
        'nombre': u['nombre'],
        'correo': u['correo'],
        'rol':    u['rol']
    }


@auth_bp.route('/registrar', methods=['POST'])
def registrar():
    """Solo el administrador puede crear cuentas."""
    data = request.get_json()
    nombre     = data.get('nombre', '').strip()
    correo     = data.get('correo', '').strip().lower()
    contrasena = data.get('contrasena', '')
    rol        = data.get('rol', 'administrador')

    if not nombre or not correo or not contrasena:
        return jsonify({'mensaje': 'Todos los campos son obligatorios'}), 400

    if mongo.db.usuarios.find_one({'correo': correo}):
        return jsonify({'mensaje': 'El correo ya está registrado'}), 409

    nuevo = {
        'nombre':     nombre,
        'correo':     correo,
        'contrasena': generate_password_hash(contrasena),
        'rol':        rol
    }
    result = mongo.db.usuarios.insert_one(nuevo)
    nuevo['_id'] = result.inserted_id
    return jsonify({'mensaje': 'Cuenta creada', 'usuario': usuario_to_dict(nuevo)}), 201


@auth_bp.route('/login', methods=['POST'])
def login():
    """Inicia sesión. Solo usuarios con rol administrador pueden acceder."""
    data = request.get_json()
    correo     = data.get('correo', '').strip().lower()
    contrasena = data.get('contrasena', '')

    usuario = mongo.db.usuarios.find_one({'correo': correo})
    if not usuario or not check_password_hash(usuario['contrasena'], contrasena):
        return jsonify({'mensaje': 'Correo o contraseña incorrectos'}), 401

    if usuario.get('rol') != 'administrador':
        return jsonify({'mensaje': 'Acceso solo para administradores'}), 403

    return jsonify({'mensaje': 'Sesión iniciada', 'usuario': usuario_to_dict(usuario)}), 200


@auth_bp.route('/usuarios', methods=['GET'])
def listar_usuarios():
    usuarios = list(mongo.db.usuarios.find({}, {'contrasena': 0}))
    for u in usuarios:
        u['_id'] = str(u['_id'])
    return jsonify(usuarios), 200


@auth_bp.route('/usuarios/<user_id>', methods=['DELETE'])
def eliminar_usuario(user_id):
    try:
        result = mongo.db.usuarios.delete_one({'_id': ObjectId(user_id)})
        if result.deleted_count == 0:
            return jsonify({'mensaje': 'Usuario no encontrado'}), 404
        return jsonify({'mensaje': 'Usuario eliminado'}), 200
    except Exception:
        return jsonify({'mensaje': 'Error al eliminar'}), 400
