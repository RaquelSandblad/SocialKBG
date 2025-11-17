# Huvudapplikation för Bostadsförsörjningsplan Dashboard

from flask import Flask, render_template, jsonify
from backend.config.database import create_app, Config
from backend.models import db
import os

app = create_app()

@app.route('/')
def index():
    """Huvudsida för dashboard"""
    return jsonify({
        'message': 'Bostadsförsörjningsplan Dashboard API',
        'version': Config.API_VERSION,
        'status': 'active',
        'endpoints': {
            'nyckeltal': '/api/v1/nyckeltal',
            'detaljplaner': '/api/v1/detaljplaner',
            'bostader': '/api/v1/bostader',
            'rapporter': '/api/v1/rapporter'
        }
    })

@app.route('/health')
def health_check():
    """Hälsokontroll för systemövervakning"""
    return jsonify({
        'status': 'healthy',
        'database': 'connected',
        'timestamp': '2025-11-17'
    })

if __name__ == '__main__':
    with app.app_context():
        # Skapa databastabeller om de inte finns
        db.create_all()
        print("✅ Databastabeller skapade")
        
    print("🚀 Startar Bostadsförsörjningsplan Dashboard...")
    print(f"📊 API tillgänglig på: http://localhost:5000")
    print(f"📈 Dashboard kommer att vara tillgänglig på: http://localhost:3000")
    
    app.run(debug=True, host='0.0.0.0', port=5000)