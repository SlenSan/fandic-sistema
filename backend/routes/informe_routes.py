"""
routes/informe_routes.py
Gestión de Informes — Programas LUZ VERDE y RBC
Tipos: mensual | anual
"""

import os
import uuid
from flask import Blueprint, request, jsonify, current_app
from extensions import mongo
from bson import ObjectId
from werkzeug.utils import secure_filename

informe_bp = Blueprint('informes', __name__)


def allowed_file(filename):
    ext = filename.rsplit('.', 1)[-1].lower() if '.' in filename else ''
    return ext in current_app.config['ALLOWED_EXTENSIONS']


def informe_to_dict(i):
    i['_id'] = str(i['_id'])
    return i


# ---- CREAR INFORME + subir evidencias en una sola petición ----

@informe_bp.route('', methods=['POST'])
def crear_informe():
    """Crea un informe y opcionalmente adjunta archivos."""
    programa    = request.form.get('programa', '')       # luz_verde | rbc
    tipo        = request.form.get('tipo', '')           # mensual | anual
    anio        = request.form.get('anio', '')
    mes         = request.form.get('mes', '')            # solo si mensual
    titulo      = request.form.get('titulo', '').strip()
    descripcion = request.form.get('descripcion', '').strip()

    if not programa or not tipo or not anio or not titulo:
        return jsonify({'mensaje': 'Campos obligatorios: programa, tipo, anio, titulo'}), 400

    if programa not in ('luz_verde', 'rbc'):
        return jsonify({'mensaje': 'Programa inválido. Use luz_verde o rbc'}), 400

    if tipo not in ('mensual', 'anual'):
        return jsonify({'mensaje': 'Tipo inválido. Use mensual o anual'}), 400

    evidencias = []
    archivos = request.files.getlist('archivos')
    upload_folder = current_app.config['UPLOAD_FOLDER']
    os.makedirs(upload_folder, exist_ok=True)

    for archivo in archivos:
        if archivo and archivo.filename and allowed_file(archivo.filename):
            ext = archivo.filename.rsplit('.', 1)[-1].lower()
            nombre_unico = f"{uuid.uuid4().hex}.{ext}"
            ruta_fisica  = os.path.join(upload_folder, nombre_unico)
            archivo.save(ruta_fisica)
            evidencias.append({
                'nombreOriginal': secure_filename(archivo.filename),
                'nombreArchivo':  nombre_unico,
                'rutaArchivo':    f'/uploads/{nombre_unico}'
            })

    informe = {
        'programa':    programa,
        'tipo':        tipo,
        'anio':        int(anio),
        'mes':         int(mes) if mes and tipo == 'mensual' else None,
        'titulo':      titulo,
        'descripcion': descripcion,
        'evidencias':  evidencias
    }

    result = mongo.db.informes.insert_one(informe)
    informe['_id'] = str(result.inserted_id)
    return jsonify({'mensaje': 'Informe creado', 'informe': informe}), 201


# ---- AGREGAR EVIDENCIAS a un informe ya existente ----

@informe_bp.route('/<informe_id>/evidencias', methods=['POST'])
def agregar_evidencias(informe_id):
    archivos = request.files.getlist('archivos')
    upload_folder = current_app.config['UPLOAD_FOLDER']
    os.makedirs(upload_folder, exist_ok=True)

    nuevas = []
    for archivo in archivos:
        if archivo and archivo.filename and allowed_file(archivo.filename):
            ext = archivo.filename.rsplit('.', 1)[-1].lower()
            nombre_unico = f"{uuid.uuid4().hex}.{ext}"
            ruta_fisica  = os.path.join(upload_folder, nombre_unico)
            archivo.save(ruta_fisica)
            nuevas.append({
                'nombreOriginal': secure_filename(archivo.filename),
                'nombreArchivo':  nombre_unico,
                'rutaArchivo':    f'/uploads/{nombre_unico}'
            })

    try:
        mongo.db.informes.update_one(
            {'_id': ObjectId(informe_id)},
            {'$push': {'evidencias': {'$each': nuevas}}}
        )
        return jsonify({'mensaje': f'{len(nuevas)} evidencia(s) agregada(s)', 'evidencias': nuevas}), 200
    except Exception:
        return jsonify({'mensaje': 'Error al agregar evidencias'}), 400


# ---- LISTAR INFORMES (filtrar por programa y/o año) ----

@informe_bp.route('', methods=['GET'])
def listar_informes():
    programa = request.args.get('programa', '')
    anio     = request.args.get('anio', '')

    filtro = {}
    if programa:
        filtro['programa'] = programa
    if anio:
        try:
            filtro['anio'] = int(anio)
        except ValueError:
            pass

    informes = list(mongo.db.informes.find(filtro).sort([('anio', -1), ('mes', -1)]))
    return jsonify([informe_to_dict(i) for i in informes]), 200


# ---- DETALLE ----

@informe_bp.route('/<informe_id>', methods=['GET'])
def detalle_informe(informe_id):
    try:
        i = mongo.db.informes.find_one({'_id': ObjectId(informe_id)})
        if not i:
            return jsonify({'mensaje': 'Informe no encontrado'}), 404
        return jsonify(informe_to_dict(i)), 200
    except Exception:
        return jsonify({'mensaje': 'ID inválido'}), 400

# ---- ACTUALIZAR INFORME ----

@informe_bp.route('/<informe_id>', methods=['PUT'])
def actualizar_informe(informe_id):

    try:

        informe = mongo.db.informes.find_one({
            '_id': ObjectId(informe_id)
        })

        if not informe:
            return jsonify({
                'mensaje': 'Informe no encontrado'
            }), 404

        datos_actualizar = {
            'titulo': request.form.get(
                'titulo',
                informe.get('titulo')
            ),
            'descripcion': request.form.get(
                'descripcion',
                informe.get('descripcion')
            ),
            'tipo': request.form.get(
                'tipo',
                informe.get('tipo')
            ),
            'anio': int(
                request.form.get(
                    'anio',
                    informe.get('anio')
                )
            ),
            'mes': int(
                request.form.get(
                    'mes',
                    informe.get('mes') or 1
                )
            ) if request.form.get('tipo', informe.get('tipo')) == 'mensual' else None
        }

        mongo.db.informes.update_one(
            {'_id': ObjectId(informe_id)},
            {'$set': datos_actualizar}
        )

        # Si subieron archivos nuevos, agregarlos
        archivos = request.files.getlist('archivos')

        if archivos:

            upload_folder = current_app.config['UPLOAD_FOLDER']

            nuevas = []

            for archivo in archivos:

                if archivo and archivo.filename and allowed_file(archivo.filename):

                    ext = archivo.filename.rsplit('.', 1)[-1].lower()

                    nombre_unico = f"{uuid.uuid4().hex}.{ext}"

                    ruta_fisica = os.path.join(
                        upload_folder,
                        nombre_unico
                    )

                    archivo.save(ruta_fisica)

                    nuevas.append({
                        'nombreOriginal': secure_filename(
                            archivo.filename
                        ),
                        'nombreArchivo': nombre_unico,
                        'rutaArchivo': f'/uploads/{nombre_unico}'
                    })

            if nuevas:

                mongo.db.informes.update_one(
                    {'_id': ObjectId(informe_id)},
                    {
                        '$push': {
                            'evidencias': {
                                '$each': nuevas
                            }
                        }
                    }
                )

        return jsonify({
            'mensaje': 'Informe actualizado'
        }), 200

    except Exception as e:

        return jsonify({
            'mensaje': str(e)
        }), 400

# ---- ELIMINAR ----

@informe_bp.route('/<informe_id>', methods=['DELETE'])
def eliminar_informe(informe_id):
    try:
        result = mongo.db.informes.delete_one({'_id': ObjectId(informe_id)})
        if result.deleted_count == 0:
            return jsonify({'mensaje': 'Informe no encontrado'}), 404
        return jsonify({'mensaje': 'Informe eliminado'}), 200
    except Exception:
        return jsonify({'mensaje': 'Error al eliminar'}), 400


# ---- AÑOS DISPONIBLES por programa ----

@informe_bp.route('/anios/<programa>', methods=['GET'])
def anios_disponibles(programa):
    pipeline = [
        {'$match': {'programa': programa}},
        {'$group': {'_id': '$anio'}},
        {'$sort': {'_id': -1}}
    ]
    anios = [doc['_id'] for doc in mongo.db.informes.aggregate(pipeline)]
    return jsonify(anios), 200
