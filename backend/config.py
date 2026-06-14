"""config.py — Configuración de la aplicación FANDIC"""
import os

class Config:
    # MongoDB — usa variable de entorno (Docker) o valor local por defecto
    MONGO_URI = os.environ.get('MONGO_URI', 'mongodb://localhost:27017/fandic_db')

    # Archivos — hasta 1 GB para soportar evidencia fotográfica pesada
    UPLOAD_FOLDER = os.path.join(os.path.dirname(__file__), 'uploads')
    MAX_CONTENT_LENGTH = 1024 * 1024 * 1024  # 1 GB

    # Seguridad
    SECRET_KEY = os.environ.get('SECRET_KEY', 'fandic-secret-key-2025')

    # Extensiones permitidas
    ALLOWED_EXTENSIONS = {
        'pdf', 'doc', 'docx', 'ppt', 'pptx',
        'xls', 'xlsx', 'jpg', 'jpeg', 'png',
        'gif', 'webp', 'mp4', 'avi', 'mov',
        'mkv', 'webm', 'zip', 'rar'
    }
