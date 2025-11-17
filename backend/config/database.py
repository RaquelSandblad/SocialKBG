# Backend-konfiguration för Bostadsförsörjningsplan Dashboard

from flask import Flask
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
import os

# Databaskonfiguration
DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///bostadsplan.db')

# Flask-appkonfiguration
class Config:
    SECRET_KEY = os.getenv('SECRET_KEY', 'din-hemliga-nyckel-här')
    SQLALCHEMY_DATABASE_URI = DATABASE_URL
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # API-konfiguration
    API_TITLE = 'Bostadsförsörjningsplan API'
    API_VERSION = 'v1'
    
    # Datauppdateringsintervall (minuter)
    DATA_UPDATE_INTERVAL = 60

def create_app():
    """Skapa och konfigurera Flask-applikationen"""
    app = Flask(__name__)
    app.config.from_object(Config)
    
    # Aktivera CORS för frontend-integration
    CORS(app)
    
    # Initiera databas
    from backend.models import db
    db.init_app(app)
    
    # Registrera API routes
    from backend.api.routes import api_bp
    app.register_blueprint(api_bp, url_prefix='/api/v1')
    
    return app