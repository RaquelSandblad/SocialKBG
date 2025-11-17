"""
Excel-import system för att ladda in riktig data från Kungsbacka kommun
Stödjer import av detaljplaner, nyckeltal och tomma lokaler från Excel-filer
"""

import pandas as pd
from datetime import datetime
import sys
import os

# Lägg till backend till path
sys.path.insert(0, '/workspaces/SocialKBG')

from backend.models import db, Detaljplan, BostadNyckeltal, TomaLokaler, Rapporter
from backend.config.database import create_app


class ExcelImporter:
    def __init__(self):
        self.app = create_app()
        
    def import_detaljplaner(self, excel_file):
        """
        Importera detaljplaner från Excel
        
        Förväntat format:
        - Kolumn A: Namn
        - Kolumn B: Ort
        - Kolumn C: Antal bostäder
        - Kolumn D: Status (Planerad/Antagen/Pågående/Färdig)
        - Kolumn E: Beskrivning
        - Kolumn F: Antagen datum (YYYY-MM-DD)
        - Kolumn G: Planerad byggstart (YYYY-MM-DD)
        """
        print(f"📊 Importerar detaljplaner från {excel_file}...")
        
        try:
            df = pd.read_excel(excel_file, sheet_name='Detaljplaner')
            
            with self.app.app_context():
                imported = 0
                for _, row in df.iterrows():
                    try:
                        # Parsa datum
                        antagen_datum = pd.to_datetime(row.get('Antagen datum'), errors='coerce')
                        byggstart = pd.to_datetime(row.get('Planerad byggstart'), errors='coerce')
                        
                        plan = Detaljplan(
                            namn=row['Namn'],
                            ort=row.get('Ort', 'Kungsbacka stad'),
                            antal_bostader=int(row.get('Antal bostäder', 0)),
                            status=row.get('Status', 'Planerad'),
                            beskrivning=row.get('Beskrivning', ''),
                            antagen_datum=antagen_datum if pd.notna(antagen_datum) else None,
                            planerad_byggstart=byggstart if pd.notna(byggstart) else None
                        )
                        
                        db.session.add(plan)
                        imported += 1
                        
                    except Exception as e:
                        print(f"⚠️  Kunde inte importera rad: {str(e)}")
                        continue
                
                db.session.commit()
                print(f"✅ Importerade {imported} detaljplaner")
                return imported
                
        except Exception as e:
            print(f"❌ Fel vid import: {str(e)}")
            return 0
    
    def import_nyckeltal(self, excel_file):
        """
        Importera nyckeltal från Excel
        
        Förväntat format:
        - Kolumn A: År
        - Kolumn B: Månad
        - Kolumn C: Nya hyresrätter
        - Kolumn D: Nya bostadsrätter
        - Kolumn E: Seniorvänliga bostäder
        - Kolumn F: Stödbostäder
        - Kolumn G: Hemlösa som fått bostad
        - Kolumn H: Våldsutsatta med förtur
        - Kolumn I: Kötid allmännyttan (månader)
        """
        print(f"📊 Importerar nyckeltal från {excel_file}...")
        
        try:
            df = pd.read_excel(excel_file, sheet_name='Nyckeltal')
            
            with self.app.app_context():
                imported = 0
                for _, row in df.iterrows():
                    try:
                        nyckeltal = BostadNyckeltal(
                            ar=int(row['År']),
                            manad=int(row['Månad']),
                            nya_hyresratter=int(row.get('Nya hyresrätter', 0)),
                            nya_bostadsratter=int(row.get('Nya bostadsrätter', 0)),
                            nya_seniorvanliga_bostader=int(row.get('Seniorvänliga bostäder', 0)),
                            nya_stodbostadar=int(row.get('Stödbostäder', 0)),
                            hemlosha_som_fatt_bostad=int(row.get('Hemlösa som fått bostad', 0)),
                            valdsutsatta_med_fortur=int(row.get('Våldsutsatta med förtur', 0)),
                            medel_kotid_allmanytta=float(row.get('Kötid allmännyttan', 0))
                        )
                        
                        db.session.add(nyckeltal)
                        imported += 1
                        
                    except Exception as e:
                        print(f"⚠️  Kunde inte importera rad: {str(e)}")
                        continue
                
                db.session.commit()
                print(f"✅ Importerade {imported} nyckeltal")
                return imported
                
        except Exception as e:
            print(f"❌ Fel vid import: {str(e)}")
            return 0
    
    def import_tomma_lokaler(self, excel_file):
        """
        Importera tomma lokaler från Excel
        
        Förväntat format:
        - Kolumn A: Adress
        - Kolumn B: Ort
        - Kolumn C: Yta (kvm)
        - Kolumn D: Ägare
        - Kolumn E: Status
        - Kolumn F: Lämplighet (Hög/Medel/Låg)
        - Kolumn G: Uppskattad antal bostäder
        - Kolumn H: Kommentar
        """
        print(f"📊 Importerar tomma lokaler från {excel_file}...")
        
        try:
            df = pd.read_excel(excel_file, sheet_name='Tomma lokaler')
            
            with self.app.app_context():
                imported = 0
                for _, row in df.iterrows():
                    try:
                        lokal = TomaLokaler(
                            adress=row['Adress'],
                            ort=row.get('Ort', 'Kungsbacka stad'),
                            yta_kvm=float(row.get('Yta (kvm)', 0)),
                            agare=row.get('Ägare', 'Okänd'),
                            status=row.get('Status', 'Inventerad'),
                            lämplighet_bostader=row.get('Lämplighet', 'Medel'),
                            uppskattad_antal_bostader=int(row.get('Uppskattad antal bostäder', 0)),
                            kommentar=row.get('Kommentar', '')
                        )
                        
                        db.session.add(lokal)
                        imported += 1
                        
                    except Exception as e:
                        print(f"⚠️  Kunde inte importera rad: {str(e)}")
                        continue
                
                db.session.commit()
                print(f"✅ Importerade {imported} tomma lokaler")
                return imported
                
        except Exception as e:
            print(f"❌ Fel vid import: {str(e)}")
            return 0
    
    def create_template(self, output_file='/workspaces/SocialKBG/backend/data/import_mall.xlsx'):
        """Skapar en Excel-mall för import"""
        print(f"📝 Skapar importmall...")
        
        # Skapa exempel-data för varje sheet
        detaljplaner_exempel = pd.DataFrame({
            'Namn': ['Kungsbacka Södra Centrum', 'Åsa Station Fas 2'],
            'Ort': ['Kungsbacka stad', 'Åsa'],
            'Antal bostäder': [150, 85],
            'Status': ['Antagen', 'Planerad'],
            'Beskrivning': ['Blandat bostadsbestånd centralt', 'Stationsnära bostäder'],
            'Antagen datum': ['2025-03-15', ''],
            'Planerad byggstart': ['2025-09-01', '2026-01-01']
        })
        
        nyckeltal_exempel = pd.DataFrame({
            'År': [2025, 2025],
            'Månad': [10, 11],
            'Nya hyresrätter': [45, 50],
            'Nya bostadsrätter': [23, 25],
            'Seniorvänliga bostäder': [12, 15],
            'Stödbostäder': [3, 4],
            'Hemlösa som fått bostad': [2, 3],
            'Våldsutsatta med förtur': [1, 2],
            'Kötid allmännyttan': [6.3, 6.2]
        })
        
        tomma_lokaler_exempel = pd.DataFrame({
            'Adress': ['Storgatan 15', 'Järnvägsgatan 22'],
            'Ort': ['Kungsbacka stad', 'Åsa'],
            'Yta (kvm)': [450, 280],
            'Ägare': ['Kommun', 'Eksta'],
            'Status': ['Utreds', 'Planerad ombyggnad'],
            'Lämplighet': ['Hög', 'Medel'],
            'Uppskattad antal bostäder': [8, 4],
            'Kommentar': ['Tidigare kommunkontor', 'Behöver viss ombyggnad']
        })
        
        # Skapa Excel med alla sheets
        with pd.ExcelWriter(output_file, engine='openpyxl') as writer:
            detaljplaner_exempel.to_excel(writer, sheet_name='Detaljplaner', index=False)
            nyckeltal_exempel.to_excel(writer, sheet_name='Nyckeltal', index=False)
            tomma_lokaler_exempel.to_excel(writer, sheet_name='Tomma lokaler', index=False)
        
        print(f"✅ Importmall skapad: {output_file}")
        print(f"\n📋 Fyll i mallen med riktig data och importera med:")
        print(f"   python services/excel_importer.py import {output_file}")


def main():
    import sys
    
    importer = ExcelImporter()
    
    if len(sys.argv) < 2:
        print("Användning:")
        print("  Skapa mall:     python excel_importer.py template")
        print("  Importera data: python excel_importer.py import <excel-fil>")
        return
    
    command = sys.argv[1]
    
    if command == 'template':
        importer.create_template()
    elif command == 'import' and len(sys.argv) == 3:
        excel_file = sys.argv[2]
        if not os.path.exists(excel_file):
            print(f"❌ Filen finns inte: {excel_file}")
            return
        
        print("\n" + "="*60)
        print("📥 IMPORTERAR DATA FRÅN EXCEL")
        print("="*60 + "\n")
        
        # Importera alla sheets
        importer.import_detaljplaner(excel_file)
        importer.import_nyckeltal(excel_file)
        importer.import_tomma_lokaler(excel_file)
        
        print("\n" + "="*60)
        print("✅ IMPORT KLAR!")
        print("="*60)
    else:
        print("❌ Ogiltigt kommando")


if __name__ == '__main__':
    main()
