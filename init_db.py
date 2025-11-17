# Initialiseringsskript för databas

from backend.app import app
from backend.models import db, Detaljplan, BostadNyckeltal, TomaLokaler
from backend.services.data_aggregator import DataAggregator
from datetime import datetime

def init_database():
    """Initiera databasen med grundläggande data"""
    
    with app.app_context():
        # Skapa alla tabeller
        db.create_all()
        print("✅ Databastabeller skapade")
        
        # Kontrollera om vi redan har data
        if Detaljplan.query.count() > 0:
            print("ℹ️  Databas innehåller redan data")
            return
        
        print("📊 Lägger till testdata...")
        
        # Lägg till testdata för detaljplaner
        test_detaljplaner = [
            Detaljplan(
                namn="Kungsbacka Södra Centrum",
                ort="Kungsbacka stad",
                antal_bostader=150,
                status="Antagen",
                antagen_datum=datetime(2025, 3, 15),
                planerad_byggstart=datetime(2025, 9, 1),
                beskrivning="Blandat bostadsbestånd med hyresrätter och bostadsrätter i centralt läge"
            ),
            Detaljplan(
                namn="Åsa Stationsområde Fas 2",
                ort="Åsa",
                antal_bostader=85,
                status="Under utredning",
                beskrivning="Stationsnära bostäder med fokus på kollektivtrafik och hållbar utveckling"
            ),
            Detaljplan(
                namn="Anneberg Centrum",
                ort="Anneberg",
                antal_bostader=120,
                status="Planerad",
                beskrivning="Seniorvänliga bostäder och familjebostäder nära service"
            ),
            Detaljplan(
                namn="Onsala Kyrkby",
                ort="Onsala",
                antal_bostader=65,
                status="Antagen",
                antagen_datum=datetime(2025, 1, 20),
                planerad_byggstart=datetime(2025, 8, 15),
                beskrivning="Småskalig utveckling i befintlig by-struktur"
            ),
            Detaljplan(
                namn="Vallda Småhusområde",
                ort="Vallda",
                antal_bostader=45,
                status="Planerad",
                beskrivning="Familjevänliga småhus med närhet till natur"
            )
        ]
        
        # Lägg till testdata för tomma lokaler
        test_lokaler = [
            TomaLokaler(
                adress="Storgatan 15",
                ort="Kungsbacka stad",
                yta_kvm=450.0,
                agare="Kommun",
                status="Utreds",
                lämplighet_bostader="Hög",
                uppskattad_antal_bostader=8,
                kommentar="Tidigare kommunkontor, bra läge centralt med närhet till kollektivtrafik"
            ),
            TomaLokaler(
                adress="Järnvägsgatan 22",
                ort="Åsa",
                yta_kvm=280.0,
                agare="Eksta",
                status="Planerad ombyggnad",
                lämplighet_bostader="Medel",
                uppskattad_antal_bostader=4,
                kommentar="Behöver viss ombyggnad för bostadsändamål men bra läge nära station"
            ),
            TomaLokaler(
                adress="Hamngatan 7",
                ort="Kungsbacka stad",
                yta_kvm=320.0,
                agare="Kommun",
                status="Inventerad",
                lämplighet_bostader="Hög",
                uppskattad_antal_bostader=6,
                kommentar="Tidigare bibliotekslokal, mycket bra standard"
            ),
            TomaLokaler(
                adress="Skolvägen 12",
                ort="Anneberg",
                yta_kvm=180.0,
                agare="Kommun",
                status="Ej lämplig",
                lämplighet_bostader="Låg",
                uppskattad_antal_bostader=0,
                kommentar="Tekniska hinder gör ombyggnad till bostäder oekonomisk"
            )
        ]
        
        # Lägg till nyckeltal för aktuell månad
        aktuellt_nyckeltal = BostadNyckeltal(
            ar=2025,
            manad=11,
            planerade_bostader_detaljplaner=465,  # Summering av antagna detaljplaner
            antal_inventerade_lokaler=4,
            nya_hyresratter=45,
            nya_bostadsratter=23,
            nya_seniorvanliga_bostader=12,
            nya_stodbostadar=3,
            hemlosha_som_fatt_bostad=2,
            valdsutsatta_med_fortur=1,
            medel_kotid_allmanytta=6.3
        )
        
        # Lägg till historiska nyckeltal för trendanalys
        historiska_nyckeltal = [
            BostadNyckeltal(ar=2025, manad=1, planerade_bostader_detaljplaner=320, antal_inventerade_lokaler=2, nya_hyresratter=38, nya_bostadsratter=15, medel_kotid_allmanytta=6.5),
            BostadNyckeltal(ar=2025, manad=2, planerade_bostader_detaljplaner=340, antal_inventerade_lokaler=2, nya_hyresratter=42, nya_bostadsratter=18, medel_kotid_allmanytta=6.4),
            BostadNyckeltal(ar=2025, manad=3, planerade_bostader_detaljplaner=365, antal_inventerade_lokaler=3, nya_hyresratter=39, nya_bostadsratter=21, medel_kotid_allmanytta=6.3),
            BostadNyckeltal(ar=2025, manad=4, planerade_bostader_detaljplaner=365, antal_inventerade_lokaler=3, nya_hyresratter=41, nya_bostadsratter=19, medel_kotid_allmanytta=6.2),
            BostadNyckeltal(ar=2025, manad=5, planerade_bostader_detaljplaner=380, antal_inventerade_lokaler=3, nya_hyresratter=44, nya_bostadsratter=22, medel_kotid_allmanytta=6.1),
            BostadNyckeltal(ar=2025, manad=6, planerade_bostader_detaljplaner=400, antal_inventerade_lokaler=4, nya_hyresratter=47, nya_bostadsratter=25, medel_kotid_allmanytta=6.0),
            BostadNyckeltal(ar=2025, manad=7, planerade_bostader_detaljplaner=420, antal_inventerade_lokaler=4, nya_hyresratter=43, nya_bostadsratter=20, medel_kotid_allmanytta=6.1),
            BostadNyckeltal(ar=2025, manad=8, planerade_bostader_detaljplaner=435, antal_inventerade_lokaler=4, nya_hyresratter=46, nya_bostadsratter=23, medel_kotid_allmanytta=6.2),
            BostadNyckeltal(ar=2025, manad=9, planerade_bostader_detaljplaner=450, antal_inventerade_lokaler=4, nya_hyresratter=48, nya_bostadsratter=24, medel_kotid_allmanytta=6.2),
            BostadNyckeltal(ar=2025, manad=10, planerade_bostader_detaljplaner=460, antal_inventerade_lokaler=4, nya_hyresratter=44, nya_bostadsratter=22, medel_kotid_allmanytta=6.3)
        ]
        
        # Spara all testdata
        try:
            for plan in test_detaljplaner:
                db.session.add(plan)
                
            for lokal in test_lokaler:
                db.session.add(lokal)
                
            for nyckeltal in historiska_nyckeltal:
                db.session.add(nyckeltal)
                
            db.session.add(aktuellt_nyckeltal)
            
            db.session.commit()
            print("✅ Testdata tillagd framgångsrikt")
            
            # Kör initial datauppdatering
            aggregator = DataAggregator()
            aggregator.update_nyckeltal()
            print("✅ Initial datauppdatering slutförd")
            
        except Exception as e:
            db.session.rollback()
            print(f"❌ Fel vid tillägg av testdata: {str(e)}")
            raise e

if __name__ == '__main__':
    init_database()
    print("\n🎉 Databas initialiserad och redo för användning!")
    print("🚀 Starta applikationen med: python backend/app.py")