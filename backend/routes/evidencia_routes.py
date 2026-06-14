"""
routes/evidencia_routes.py
Evidencias de proyectos universitarios
"""

import os
import uuid
from flask import Blueprint, request, jsonify, current_app
from extensions import mongo
from bson import ObjectId
from werkzeug.utils import secure_filename

evidencia_bp = Blueprint('evidencias', __name__)


def allowed_file(filename):
    ext = filename.rsplit('.', 1)[-1].lower() if '.' in filename else ''
    return ext in current_app.config['ALLOWED_EXTENSIONS']


@evidencia_bp.route('', methods=['POST'])
def subir():

    archivos = request.files.getlist('archivos')

    proyecto_id = request.form.get('proyectoId')
    tipo = request.form.get('tipoArchivo', 'Otro')

    if not proyecto_id:
        return jsonify({'mensaje': 'ID de proyecto requerido'}), 400

    if not archivos:
        return jsonify({'mensaje': 'No se enviaron archivos'}), 400

    os.makedirs(current_app.config['UPLOAD_FOLDER'], exist_ok=True)

    evidencias = []

    for archivo in archivos:

        if archivo.filename == '':
            continue

        if not allowed_file(archivo.filename):
            continue

        ext = archivo.filename.rsplit('.', 1)[-1].lower()

        nombre_unico = f"{uuid.uuid4().hex}.{ext}"

        ruta_fisica = os.path.join(
            current_app.config['UPLOAD_FOLDER'],
            nombre_unico
        )

        archivo.save(ruta_fisica)

        evidencia = {
            'nombreOriginal': secure_filename(archivo.filename),
            'nombreArchivo': nombre_unico,
            'tipoArchivo': tipo,
            'rutaArchivo': f'/uploads/{nombre_unico}'
        }

        evidencias.append(evidencia)

    mongo.db.proyectos.update_one(
        {'_id': ObjectId(proyecto_id)},
        {
            '$push': {
                'evidencias': {
                    '$each': evidencias
                }
            }
        }
    )

    return jsonify({
        'mensaje': f'{len(evidencias)} evidencia(s) subida(s)',
        'evidencias': evidencias
    }), 201


@evidencia_bp.route('/<proyecto_id>', methods=['GET'])
def listar(proyecto_id):
    try:
        p = mongo.db.proyectos.find_one(
            {'_id': ObjectId(proyecto_id)}, {'evidencias': 1}
        )
        if not p:
            return jsonify({'mensaje': 'Proyecto no encontrado'}), 404
        return jsonify(p.get('evidencias', [])), 200
    except Exception:
        return jsonify({'mensaje': 'Error al obtener evidencias'}), 400
