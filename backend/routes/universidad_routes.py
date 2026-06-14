"""routes/universidad_routes.py — RF7: Gestión de universidades"""
from flask import Blueprint, request, jsonify
from extensions import mongo
from bson import ObjectId

universidad_bp = Blueprint('universidades', __name__)

@universidad_bp.route('', methods=['GET'])
def listar():
    universidades = list(mongo.db.universidades.find())
    for u in universidades:
        u['_id'] = str(u['_id'])
    return jsonify(universidades), 200

@universidad_bp.route('', methods=['POST'])
def crear():
    data = request.get_json()
    if not data.get('nombre'):
        return jsonify({'mensaje': 'El nombre es obligatorio'}), 400
    result = mongo.db.universidades.insert_one(data)
    data['_id'] = str(result.inserted_id)
    return jsonify({'mensaje': 'Universidad creada', 'universidad': data}), 201
