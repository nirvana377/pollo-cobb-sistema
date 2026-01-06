"""
Configuración del Sistema de Gestión de Pollos Cobb 500
"""

import os
from datetime import timedelta

class Config:
    """Configuración base de la aplicación"""
    
    # Configuración de Flask
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    DEBUG = True
    
    # Configuración de Base de Datos MariaDB
    DB_HOST = 'localhost'
    DB_PORT = 3307
    DB_USER = 'root'
    DB_PASSWORD = ''  # Contraseña vacía
    DB_NAME = 'pollo_cobb_flask'
    
    # URI de SQLAlchemy
    SQLALCHEMY_DATABASE_URI = f'mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_ECHO = True  # Mostrar queries SQL en consola (desactivar en producción)
    
    # Configuración de CORS
    CORS_HEADERS = 'Content-Type'
    
    # Configuración de JSON
    JSON_AS_ASCII = False  # Para soporte de caracteres especiales español
    JSONIFY_PRETTYPRINT_REGULAR = True
    
    # Configuración de Timezone
    TIMEZONE = 'America/Bogota'
    
    # Paginación
    ITEMS_PER_PAGE = 20


class DevelopmentConfig(Config):
    """Configuración para desarrollo"""
    DEBUG = True
    TESTING = False


class ProductionConfig(Config):
    """Configuración para producción"""
    DEBUG = False
    TESTING = False
    SQLALCHEMY_ECHO = False


class TestingConfig(Config):
    """Configuración para testing"""
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'


# Diccionario de configuraciones
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}