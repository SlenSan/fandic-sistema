"""
routes/proyecto_routes.py
RF2, RF3, RF4, RF5, RF10, RF11: Gestión de proyectos
"""

from flask import Blueprint, request, jsonify
from extensions import mongo
from bson import ObjectId

proyecto_bp = Blueprint('proyectos', __name__)

def proyecto_to_dict(p):
    p['_id'] = str(p['_id'])
    return p


@proyecto_bp.route('', methods=['GET'])
def listar():
    """RF5, RF10: Consulta y búsqueda. Accesible para todos."""
    q = request.args.get('q', '').strip()
    filtro = {}
    if q:
        filtro = {'$or': [
            {'nombre':             {'$regex': q, '$options': 'i'}},
            {'estudiante.nombre':  {'$regex': q, '$options': 'i'}},
            {'palabrasClave':      {'$regex': q, '$options': 'i'}},
            {'ciudad':             {'$regex': q, '$options': 'i'}}
        ]}
    proyectos = list(mongo.db.proyectos.find(filtro))
    return jsonify([proyecto_to_dict(p) for p in proyectos]), 200


@proyecto_bp.route('/<id>', methods=['GET'])
def detalle(id):
    """RF5, RF9: Ver proyecto. Accesible para todos."""
    try:
        p = mongo.db.proyectos.find_one({'_id': ObjectId(id)})
        if not p:
            return jsonify({'mensaje': 'Proyecto no encontrado'}), 404
        return jsonify(proyecto_to_dict(p)), 200
    except Exception:
        return jsonify({'mensaje': 'ID inválido'}), 400


@proyecto_bp.route('', methods=['POST'])
def crear():
    """RF2: Crear proyecto. Solo admin/estudiante (validado en frontend)."""
    data = request.get_json()
    campos_req = ['nombre', 'tipo', 'ciudad', 'fechaInicio', 'fechaFin', 'objetivo']
    for c in campos_req:
        if not data.get(c):
            return jsonify({'mensaje': f'El campo "{c}" es obligatorio'}), 400

    proyecto = {
        'nombre':           data['nombre'].strip(),
        'tipo':             data.get('tipo', ''),
        'numeroContrato':   data.get('numeroContrato', ''),
        'fechaInicio':      data.get('fechaInicio'),
        'fechaFin':         data.get('fechaFin'),
        'ciudad':           data.get('ciudad', ''),
        'objetivo':         data.get('objetivo', ''),
        'metodologia':      data.get('metodologia', ''),
        'resultados':       data.get('resultados', ''),
        'numBeneficiarios': data.get('numBeneficiarios', 0),
        'palabrasClave':    data.get('palabrasClave', []),
        'estado':           'Pendiente',
        'estudiante':       data.get('estudiante', {}),
        'universidad':      data.get('universidad', {}),
        'evidencias':       []
    }

    result = mongo.db.proyectos.insert_one(proyecto)
    proyecto['_id'] = str(result.inserted_id)
    return jsonify({'mensaje': 'Proyecto creado', 'proyecto': proyecto}), 201


@proyecto_bp.route('/<id>', methods=['PUT'])
def actualizar(id):
    """RF3: Editar proyecto. Solo admin (validado en frontend)."""
    data = request.get_json()
    campos_editables = [
        'nombre', 'tipo', 'numeroContrato', 'fechaInicio', 'fechaFin',
        'ciudad', 'objetivo', 'metodologia', 'resultados',
        'numBeneficiarios', 'palabrasClave', 'estudiante', 'universidad'
    ]
    update = {k: data[k] for k in campos_editables if k in data}

    try:
        result = mongo.db.proyectos.update_one(
            {'_id': ObjectId(id)}, {'$set': update}
        )
        if result.matched_count == 0:
            return jsonify({'mensaje': 'Proyecto no encontrado'}), 404
        return jsonify({'mensaje': 'Proyecto actualizado'}), 200
    except Exception:
        return jsonify({'mensaje': 'Error al actualizar'}), 400


@proyecto_bp.route('/<id>/estado', methods=['PATCH'])
def cambiar_estado(id):
    """RF11: Validar proyecto. Solo admin (validado en frontend)."""
    data   = request.get_json()
    estado = data.get('estado')
    if estado not in ('Pendiente', 'Aprobado', 'Rechazado'):
        return jsonify({'mensaje': 'Estado inválido'}), 400
    try:
        mongo.db.proyectos.update_one(
            {'_id': ObjectId(id)}, {'$set': {'estado': estado}}
        )
        return jsonify({'mensaje': f'Estado cambiado a {estado}'}), 200
    except Exception:
        return jsonify({'mensaje': 'Error al cambiar estado'}), 400


@proyecto_bp.route('/<id>', methods=['DELETE'])
def eliminar(id):
    """RF4: Eliminar proyecto. Solo admin (validado en frontend)."""
    try:
        result = mongo.db.proyectos.delete_one({'_id': ObjectId(id)})
        if result.deleted_count == 0:
            return jsonify({'mensaje': 'Proyecto no encontrado'}), 404
        return jsonify({'mensaje': 'Proyecto eliminado'}), 200
    except Exception:
        return jsonify({'mensaje': 'Error al eliminar'}), 400
