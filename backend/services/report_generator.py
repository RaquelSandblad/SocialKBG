# Rapportgenerering för bostadsförsörjningsplanen

from backend.models import db, BostadNyckeltal, Detaljplan, TomaLokaler
from datetime import datetime, timedelta
import os
from pathlib import Path
import json
import csv
from jinja2 import Template

class ReportGenerator:
    """Klass för att generera rapporter i olika format"""
    
    def __init__(self):
        self.rapport_mapp = Path("data/exports")
        self.rapport_mapp.mkdir(parents=True, exist_ok=True)
        
    def generate_report(self, typ="Månadsrapport", period_från=None, period_till=None, format="json"):
        """Generera rapport för specificerad period"""
        
        if not period_från:
            period_från = datetime.now().replace(day=1)  # Första dagen i månaden
        if not period_till:
            period_till = datetime.now()
            
        # Hämta data för perioden
        rapport_data = self._collect_report_data(period_från, period_till)
        
        # Generera rapport baserat på format
        if format == "json":
            return self._generate_json_report(rapport_data, typ, period_från, period_till)
        elif format == "csv":
            return self._generate_csv_report(rapport_data, typ, period_från, period_till)
        elif format == "html":
            return self._generate_html_report(rapport_data, typ, period_från, period_till)
        else:
            raise ValueError(f"Okänt rapportformat: {format}")
    
    def _collect_report_data(self, period_från, period_till):
        """Samla data för rapporten"""
        
        # Hämta nyckeltal för perioden
        nyckeltal_query = BostadNyckeltal.query.filter(
            BostadNyckeltal.skapad >= period_från,
            BostadNyckeltal.skapad <= period_till
        ).order_by(BostadNyckeltal.ar, BostadNyckeltal.manad)
        
        nyckeltal_lista = nyckeltal_query.all()
        
        # Hämta detaljplaner
        detaljplaner_query = Detaljplan.query.filter(
            db.or_(
                Detaljplan.antagen_datum.between(period_från, period_till),
                Detaljplan.skapad.between(period_från, period_till)
            )
        )
        
        detaljplaner_lista = detaljplaner_query.all()
        
        # Hämta tomma lokaler
        lokaler_query = TomaLokaler.query.filter(
            TomaLokaler.inventerad_datum.between(period_från, period_till)
        )
        
        lokaler_lista = lokaler_query.all()
        
        # Beräkna sammanfattning
        sammanfattning = self._calculate_summary(nyckeltal_lista, detaljplaner_lista, lokaler_lista)
        
        return {
            'period': {
                'från': period_från.isoformat(),
                'till': period_till.isoformat()
            },
            'sammanfattning': sammanfattning,
            'nyckeltal': [self._nyckeltal_to_dict(nt) for nt in nyckeltal_lista],
            'detaljplaner': [self._detaljplan_to_dict(dp) for dp in detaljplaner_lista],
            'tomma_lokaler': [self._lokal_to_dict(lok) for lok in lokaler_lista],
            'genererad': datetime.now().isoformat()
        }
    
    def _calculate_summary(self, nyckeltal_lista, detaljplaner_lista, lokaler_lista):
        """Beräkna sammanfattning för rapporten"""
        
        # Senaste nyckeltal
        senaste_nyckeltal = nyckeltal_lista[-1] if nyckeltal_lista else None
        
        # Summering av detaljplaner
        totalt_planerade_bostader = sum(dp.antal_bostader for dp in detaljplaner_lista)
        antagna_detaljplaner = sum(1 for dp in detaljplaner_lista if dp.status == 'Antagen')
        
        # Geografisk fördelning
        geografisk_fordelning = {}
        for dp in detaljplaner_lista:
            ort = dp.ort
            if ort not in geografisk_fordelning:
                geografisk_fordelning[ort] = 0
            geografisk_fordelning[ort] += dp.antal_bostader
        
        # Måluppfyllelse
        arsmal_bostader = 500  # Från bostadsförsörjningsplanen
        aktuell_planerade = senaste_nyckeltal.planerade_bostader_detaljplaner if senaste_nyckeltal else 0
        maluppfyllelse_procent = (aktuell_planerade / arsmal_bostader * 100) if arsmal_bostader > 0 else 0
        
        return {
            'totalt_planerade_bostader': totalt_planerade_bostader,
            'antagna_detaljplaner': antagna_detaljplaner,
            'inventerade_lokaler': len(lokaler_lista),
            'geografisk_fordelning': geografisk_fordelning,
            'maluppfyllelse': {
                'arsmal': arsmal_bostader,
                'aktuell_planerade': aktuell_planerade,
                'procent_uppfyllt': maluppfyllelse_procent
            },
            'mal_1_status': 'På väg' if maluppfyllelse_procent > 80 else 'Behöver förstärkas',
            'senaste_kotid_allmanytta': senaste_nyckeltal.medel_kotid_allmanytta if senaste_nyckeltal else None
        }
    
    def _generate_json_report(self, data, typ, period_från, period_till):
        """Generera JSON-rapport"""
        
        filnamn = f"rapport_{typ}_{period_från.strftime('%Y%m%d')}_{period_till.strftime('%Y%m%d')}.json"
        filpath = self.rapport_mapp / filnamn
        
        with open(filpath, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
            
        return str(filpath)
    
    def _generate_csv_report(self, data, typ, period_från, period_till):
        """Generera CSV-rapport för nyckeltal"""
        
        filnamn = f"nyckeltal_{typ}_{period_från.strftime('%Y%m%d')}_{period_till.strftime('%Y%m%d')}.csv"
        filpath = self.rapport_mapp / filnamn
        
        with open(filpath, 'w', newline='', encoding='utf-8') as f:
            if data['nyckeltal']:
                writer = csv.DictWriter(f, fieldnames=data['nyckeltal'][0].keys())
                writer.writeheader()
                writer.writerows(data['nyckeltal'])
                
        return str(filpath)
    
    def _generate_html_report(self, data, typ, period_från, period_till):
        """Generera HTML-rapport"""
        
        html_template = """
<!DOCTYPE html>
<html lang="sv">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{ typ }} - Bostadsförsörjningsplan</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; }
        .header { background-color: #004B87; color: white; padding: 20px; margin-bottom: 30px; }
        .summary { background-color: #f5f5f5; padding: 15px; margin-bottom: 20px; }
        .goal { margin-bottom: 20px; padding: 15px; border-left: 4px solid #004B87; }
        table { width: 100%; border-collapse: collapse; margin-top: 15px; }
        th, td { border: 1px solid #ddd; padding: 8px; text-align: left; }
        th { background-color: #004B87; color: white; }
        .progress-bar { width: 100%; height: 20px; background-color: #f0f0f0; border-radius: 10px; overflow: hidden; }
        .progress-fill { height: 100%; background-color: #28a745; }
    </style>
</head>
<body>
    <div class="header">
        <h1>{{ typ }}</h1>
        <p>Bostadsförsörjningsplan för Kungsbacka kommun 2025-2029</p>
        <p>Period: {{ period.från }} till {{ period.till }}</p>
        <p>Genererad: {{ genererad }}</p>
    </div>
    
    <div class="summary">
        <h2>Sammanfattning</h2>
        <p><strong>Totalt planerade bostäder:</strong> {{ sammanfattning.totalt_planerade_bostader }}</p>
        <p><strong>Antagna detaljplaner:</strong> {{ sammanfattning.antagna_detaljplaner }}</p>
        <p><strong>Inventerade lokaler:</strong> {{ sammanfattning.inventerade_lokaler }}</p>
        <p><strong>Måluppfyllelse år:</strong> {{ sammanfattning.maluppfyllelse.procent_uppfyllt|round(1) }}%</p>
        
        <div class="progress-bar">
            <div class="progress-fill" style="width: {{ sammanfattning.maluppfyllelse.procent_uppfyllt }}%"></div>
        </div>
    </div>
    
    <div class="goal">
        <h3>Mål 1: Tillgängliggöra fler bostäder i hållbar takt</h3>
        <p>Status: {{ sammanfattning.mal_1_status }}</p>
        <p>Planerade bostäder: {{ sammanfattning.maluppfyllelse.aktuell_planerade }} av {{ sammanfattning.maluppfyllelse.arsmal }}</p>
    </div>
    
    {% if detaljplaner %}
    <h3>Detaljplaner under perioden</h3>
    <table>
        <tr>
            <th>Namn</th>
            <th>Ort</th>
            <th>Antal bostäder</th>
            <th>Status</th>
            <th>Antagen datum</th>
        </tr>
        {% for plan in detaljplaner %}
        <tr>
            <td>{{ plan.namn }}</td>
            <td>{{ plan.ort }}</td>
            <td>{{ plan.antal_bostader }}</td>
            <td>{{ plan.status }}</td>
            <td>{{ plan.antagen_datum or 'Ej antagen' }}</td>
        </tr>
        {% endfor %}
    </table>
    {% endif %}
    
</body>
</html>
        """
        
        template = Template(html_template)
        html_content = template.render(**data, typ=typ)
        
        filnamn = f"rapport_{typ}_{period_från.strftime('%Y%m%d')}_{period_till.strftime('%Y%m%d')}.html"
        filpath = self.rapport_mapp / filnamn
        
        with open(filpath, 'w', encoding='utf-8') as f:
            f.write(html_content)
            
        return str(filpath)
    
    def _nyckeltal_to_dict(self, nyckeltal):
        """Konvertera nyckeltal till dictionary"""
        return {
            'ar': nyckeltal.ar,
            'manad': nyckeltal.manad,
            'planerade_bostader_detaljplaner': nyckeltal.planerade_bostader_detaljplaner,
            'antal_inventerade_lokaler': nyckeltal.antal_inventerade_lokaler,
            'nya_hyresratter': nyckeltal.nya_hyresratter,
            'nya_bostadsratter': nyckeltal.nya_bostadsratter,
            'nya_seniorvanliga_bostader': nyckeltal.nya_seniorvanliga_bostader,
            'nya_stodbostadar': nyckeltal.nya_stodbostadar,
            'hemlosha_som_fatt_bostad': nyckeltal.hemlosha_som_fatt_bostad,
            'valdsutsatta_med_fortur': nyckeltal.valdsutsatta_med_fortur,
            'medel_kotid_allmanytta': nyckeltal.medel_kotid_allmanytta
        }
    
    def _detaljplan_to_dict(self, detaljplan):
        """Konvertera detaljplan till dictionary"""
        return {
            'namn': detaljplan.namn,
            'ort': detaljplan.ort,
            'antal_bostader': detaljplan.antal_bostader,
            'status': detaljplan.status,
            'antagen_datum': detaljplan.antagen_datum.isoformat() if detaljplan.antagen_datum else None,
            'planerad_byggstart': detaljplan.planerad_byggstart.isoformat() if detaljplan.planerad_byggstart else None,
            'beskrivning': detaljplan.beskrivning
        }
    
    def _lokal_to_dict(self, lokal):
        """Konvertera tom lokal till dictionary"""
        return {
            'adress': lokal.adress,
            'ort': lokal.ort,
            'yta_kvm': lokal.yta_kvm,
            'agare': lokal.agare,
            'status': lokal.status,
            'lamplighet': lokal.lämplighet_bostader,
            'uppskattad_antal_bostader': lokal.uppskattad_antal_bostader,
            'kommentar': lokal.kommentar,
            'inventerad_datum': lokal.inventerad_datum.isoformat()
        }