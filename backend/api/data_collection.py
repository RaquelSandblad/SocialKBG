# API endpoints för datainsamling och rapporter

from flask import Blueprint, jsonify, request
from backend.models import db, Detaljplan, BostadNyckeltal, TomaLokaler, Rapporter
from backend.services.data_aggregator import DataAggregator
from backend.services.report_generator import ReportGenerator
from datetime import datetime, timedelta
import json

api_bp = Blueprint('api', __name__)

# Instanser av tjänster
data_aggregator = DataAggregator()
report_generator = ReportGenerator()

@api_bp.route('/nyckeltal')
def get_nyckeltal():
    """Hämta alla nyckeltal för dashboard"""
    try:
        # Hämta senaste data
        senaste_nyckeltal = BostadNyckeltal.query.order_by(
            BostadNyckeltal.ar.desc(), 
            BostadNyckeltal.manad.desc()
        ).first()
        
        if not senaste_nyckeltal:
            return jsonify({'error': 'Ingen data tillgänglig'}), 404
            
        return jsonify({
            'senaste_period': f"{senaste_nyckeltal.ar}-{senaste_nyckeltal.manad:02d}",
            'mal_1': {
                'planerade_bostader': senaste_nyckeltal.planerade_bostader_detaljplaner,
                'mal_per_ar': 500,
                'inventerade_lokaler': senaste_nyckeltal.antal_inventerade_lokaler
            },
            'mal_2': {
                'nya_hyresratter': senaste_nyckeltal.nya_hyresratter,
                'nya_bostadsratter': senaste_nyckeltal.nya_bostadsratter,
                'seniorvanliga_bostader': senaste_nyckeltal.nya_seniorvanliga_bostader,
                'kotid_allmanytta': senaste_nyckeltal.medel_kotid_allmanytta
            },
            'mal_3': {
                'stodbostadar': senaste_nyckeltal.nya_stodbostadar,
                'hemlosha_med_bostad': senaste_nyckeltal.hemlosha_som_fatt_bostad,
                'valdsutsatta_fortur': senaste_nyckeltal.valdsutsatta_med_fortur
            }
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/detaljplaner')
def get_detaljplaner():
    """Hämta alla detaljplaner"""
    try:
        detaljplaner = Detaljplan.query.all()
        
        result = []
        for plan in detaljplaner:
            result.append({
                'id': plan.id,
                'namn': plan.namn,
                'ort': plan.ort,
                'antal_bostader': plan.antal_bostader,
                'status': plan.status,
                'antagen_datum': plan.antagen_datum.isoformat() if plan.antagen_datum else None,
                'planerad_byggstart': plan.planerad_byggstart.isoformat() if plan.planerad_byggstart else None
            })
            
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/tomma-lokaler')
def get_tomma_lokaler():
    """Hämta inventerade tomma lokaler"""
    try:
        lokaler = TomaLokaler.query.all()
        
        result = []
        for lokal in lokaler:
            result.append({
                'id': lokal.id,
                'adress': lokal.adress,
                'ort': lokal.ort,
                'yta_kvm': lokal.yta_kvm,
                'agare': lokal.agare,
                'status': lokal.status,
                'lamplighet': lokal.lämplighet_bostader,
                'uppskattad_antal_bostader': lokal.uppskattad_antal_bostader,
                'inventerad_datum': lokal.inventerad_datum.isoformat()
            })
            
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/trend-data')
def get_trend_data():
    """Hämta trenddata för grafer över tid"""
    try:
        # Hämta data för de senaste 24 månaderna
        start_datum = datetime.now() - timedelta(days=730)  # ~24 månader
        
        nyckeltal = BostadNyckeltal.query.filter(
            BostadNyckeltal.skapad >= start_datum
        ).order_by(BostadNyckeltal.ar, BostadNyckeltal.manad).all()
        
        trend_data = []
        for nt in nyckeltal:
            trend_data.append({
                'period': f"{nt.ar}-{nt.manad:02d}",
                'planerade_bostader': nt.planerade_bostader_detaljplaner,
                'inventerade_lokaler': nt.antal_inventerade_lokaler,
                'nya_hyresratter': nt.nya_hyresratter,
                'nya_bostadsratter': nt.nya_bostadsratter,
                'kotid_allmanytta': nt.medel_kotid_allmanytta
            })
            
        return jsonify(trend_data)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/rapporter', methods=['GET'])
def get_rapporter():
    """Hämta alla genererade rapporter"""
    try:
        rapporter = Rapporter.query.order_by(Rapporter.skapad.desc()).all()
        
        result = []
        for rapport in rapporter:
            result.append({
                'id': rapport.id,
                'titel': rapport.titel,
                'typ': rapport.typ,
                'filnamn': rapport.filnamn,
                'period_från': rapport.period_från.isoformat(),
                'period_till': rapport.period_till.isoformat(),
                'skapad': rapport.skapad.isoformat()
            })
            
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/rapporter/generera', methods=['POST'])
def generera_rapport():
    """Generera ny rapport"""
    try:
        data = request.get_json()
        
        rapport_typ = data.get('typ', 'Månadsrapport')
        period_från = datetime.fromisoformat(data['period_från'])
        period_till = datetime.fromisoformat(data['period_till'])
        
        # Generera rapporten
        rapport_path = report_generator.generate_report(
            typ=rapport_typ,
            period_från=period_från,
            period_till=period_till
        )
        
        # Spara rapportinformation i databasen
        ny_rapport = Rapporter(
            titel=f"{rapport_typ} {period_från.strftime('%Y-%m')} - {period_till.strftime('%Y-%m')}",
            typ=rapport_typ,
            filnamn=rapport_path.split('/')[-1],
            filpath=rapport_path,
            period_från=period_från,
            period_till=period_till,
            skapad_av="System"
        )
        
        db.session.add(ny_rapport)
        db.session.commit()
        
        return jsonify({
            'message': 'Rapport genererad framgångsrikt',
            'rapport_id': ny_rapport.id,
            'filpath': rapport_path
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/data/uppdatera', methods=['POST'])
def uppdatera_data():
    """Manuell datauppdatering"""
    try:
        # Kör datauppdatering
        resultat = data_aggregator.update_all_data()
        
        return jsonify({
            'message': 'Data uppdaterad framgångsrikt',
            'resultat': resultat,
            'tidpunkt': datetime.now().isoformat()
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500