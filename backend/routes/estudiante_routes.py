"""routes/estudiante_routes.py — RF6: Gestión de estudiantes"""
from flask import Blueprint, request, jsonify
from extensions import mongo
from bson import ObjectId

estudiante_bp = Blueprint('estudiantes', __name__)

@estudiante_bp.route('', methods=['GET'])
def listar():
    estudiantes = list(mongo.db.estudiantes.find())
    for e in estudiantes:
        e['_id'] = str(e['_id'])
    return jsonify(estudiantes), 200

@estudiante_bp.route('', methods=['POST'])
def crear():
    data = request.get_json()
    if not data.get('nombre') or not data.get('documento'):
        return jsonify({'mensaje': 'Nombre y documento son obligatorios'}), 400
    result = mongo.db.estudiantes.insert_one(data)
    data['_id'] = str(result.inserted_id)
    return jsonify({'mensaje': 'Estudiante creado', 'estudiante': data}), 201

@estudiante_bp.route('/<id>', methods=['PUT'])
def actualizar(id):
    data = request.get_json()
    mongo.db.estudiantes.update_one({'_id': ObjectId(id)}, {'$set': data})
    return jsonify({'mensaje': 'Estudiante actualizado'}), 200

@estudiante_bp.route('/<id>', methods=['DELETE'])
def eliminar(id):
    mongo.db.estudiantes.delete_one({'_id': ObjectId(id)})
    return jsonify({'mensaje': 'Estudiante eliminado'}), 200
