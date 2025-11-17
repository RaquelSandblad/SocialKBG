# API-rutter för Bostadsförsörjningsplan Dashboard

from flask import Blueprint, jsonify, request
from backend.models import db, Detaljplan, BostadNyckeltal, TomaLokaler, Rapporter
from datetime import datetime
from sqlalchemy import func

api_bp = Blueprint('api', __name__, url_prefix='/api/v1')

@api_bp.route('/nyckeltal', methods=['GET'])
def get_nyckeltal():
    """Hämta sammanställda nyckeltal för dashboard"""
    try:
        # Hämta senaste nyckeltal från databasen
        latest_nyckeltal = BostadNyckeltal.query.order_by(
            BostadNyckeltal.ar.desc(), 
            BostadNyckeltal.manad.desc()
        ).first()
        
        if not latest_nyckeltal:
            return jsonify({
                'mal_1': {
                    'mal_per_ar': 500,
                    'planerade_bostader': 0,
                    'inventerade_lokaler': 0
                },
                'mal_2': {
                    'nya_hyresratter': 0,
                    'nya_bostadsratter': 0,
                    'seniorvanliga_bostader': 0,
                    'kotid_allmanytta': 0
                },
                'mal_3': {
                    'stodbostadar': 0,
                    'hemlosha_med_bostad': 0,
                    'valdsutsatta_fortur': 0
                },
                'senaste_period': datetime.now().strftime('%Y-%m')
            }), 200
        
        # Räkna planerade bostäder från aktiva detaljplaner
        planerade_bostader = db.session.query(func.sum(Detaljplan.antal_bostader)).filter(
            Detaljplan.status.in_(['Pågående', 'Antagen', 'Planerad'])
        ).scalar() or 0
        
        # Räkna inventerade lokaler
        inventerade_lokaler = TomaLokaler.query.filter(
            TomaLokaler.status != 'Ej lämplig'
        ).count()
        
        return jsonify({
            'mal_1': {
                'mal_per_ar': 500,
                'planerade_bostader': int(planerade_bostader),
                'inventerade_lokaler': inventerade_lokaler
            },
            'mal_2': {
                'nya_hyresratter': latest_nyckeltal.nya_hyresratter or 0,
                'nya_bostadsratter': latest_nyckeltal.nya_bostadsratter or 0,
                'seniorvanliga_bostader': latest_nyckeltal.nya_seniorvanliga_bostader or 0,
                'kotid_allmanytta': float(latest_nyckeltal.medel_kotid_allmanytta) if latest_nyckeltal.medel_kotid_allmanytta else 0
            },
            'mal_3': {
                'stodbostadar': latest_nyckeltal.nya_stodbostadar or 0,
                'hemlosha_med_bostad': latest_nyckeltal.hemlosha_som_fatt_bostad or 0,
                'valdsutsatta_fortur': latest_nyckeltal.valdsutsatta_med_fortur or 0
            },
            'senaste_period': f'{latest_nyckeltal.ar}-{latest_nyckeltal.manad:02d}'
        }), 200
        
    except Exception as e:
        print(f"Fel vid hämtning av nyckeltal: {str(e)}")
        return jsonify({'error': str(e)}), 500

@api_bp.route('/detaljplaner', methods=['GET'])
def get_detaljplaner():
    """Hämta alla detaljplaner"""
    try:
        detaljplaner = Detaljplan.query.all()
        
        return jsonify([{
            'id': dp.id,
            'namn': dp.namn,
            'ort': dp.ort,
            'antal_bostader': dp.antal_bostader,
            'status': dp.status,
            'startdatum': dp.antagen_datum.isoformat() if dp.antagen_datum else None,
            'slutdatum': dp.planerad_byggstart.isoformat() if dp.planerad_byggstart else None,
            'beskrivning': dp.beskrivning
        } for dp in detaljplaner]), 200
        
    except Exception as e:
        print(f"Fel vid hämtning av detaljplaner: {str(e)}")
        return jsonify({'error': str(e)}), 500

@api_bp.route('/bostader', methods=['GET'])
def get_tomma_lokaler():
    """Hämta tomma lokaler"""
    try:
        lokaler = TomaLokaler.query.all()
        
        return jsonify([{
            'id': lokal.id,
            'adress': lokal.adress,
            'ort': lokal.ort,
            'yta_kvm': lokal.yta_kvm,
            'agare': lokal.agare,
            'status': lokal.status,
            'lamplighet': lokal.lämplighet_bostader,
            'uppskattad_antal_bostader': lokal.uppskattad_antal_bostader,
            'inventerad_datum': lokal.inventerad_datum.isoformat() if lokal.inventerad_datum else None,
            'noteringar': lokal.kommentar
        } for lokal in lokaler]), 200
        
    except Exception as e:
        print(f"Fel vid hämtning av tomma lokaler: {str(e)}")
        return jsonify({'error': str(e)}), 500

@api_bp.route('/rapporter', methods=['GET'])
def get_rapporter():
    """Hämta alla rapporter"""
    try:
        rapporter = Rapporter.query.all()
        
        return jsonify([{
            'id': rapport.id,
            'titel': rapport.titel,
            'typ': rapport.typ,
            'forfattare': rapport.skapad_av or 'System',
            'status': 'Publicerad',
            'period': f"{rapport.period_från.strftime('%Y-%m')} - {rapport.period_till.strftime('%Y-%m')}",
            'skapad_datum': rapport.skapad.isoformat() if rapport.skapad else None,
            'andrad_datum': rapport.skapad.isoformat() if rapport.skapad else None,
            'beskrivning': rapport.filnamn
        } for rapport in rapporter]), 200
        
    except Exception as e:
        print(f"Fel vid hämtning av rapporter: {str(e)}")
        return jsonify({'error': str(e)}), 500

@api_bp.route('/health', methods=['GET'])
def health():
    """Hälsokontroll för API"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat()
    }), 200
