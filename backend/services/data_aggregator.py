# Datainsamling och aggregering från olika källor

from backend.models import db, BostadNyckeltal, Detaljplan, TomaLokaler
from datetime import datetime, date
import logging
import requests
import json

class DataAggregator:
    """Klass för att samla in och aggregera data från olika källor"""
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        
    def update_all_data(self):
        """Uppdatera all data från alla källor"""
        try:
            resultat = {}
            
            # Uppdatera detaljplaner
            resultat['detaljplaner'] = self.update_detaljplaner()
            
            # Uppdatera tomma lokaler
            resultat['tomma_lokaler'] = self.update_tomma_lokaler()
            
            # Uppdatera nyckeltal
            resultat['nyckeltal'] = self.update_nyckeltal()
            
            self.logger.info(f"Datauppdatering slutförd: {resultat}")
            return resultat
            
        except Exception as e:
            self.logger.error(f"Fel vid datauppdatering: {str(e)}")
            raise e
    
    def update_detaljplaner(self):
        """Uppdatera detaljplaner från kommunens system"""
        try:
            # För nu simulerar vi data - i verkligheten skulle detta komma från ByggR eller liknande
            
            # Exempel på testdata för detaljplaner
            test_detaljplaner = [
                {
                    'namn': 'Kungsbacka Södra Centrum',
                    'ort': 'Kungsbacka stad',
                    'antal_bostader': 150,
                    'status': 'Antagen',
                    'antagen_datum': datetime(2025, 3, 15),
                    'planerad_byggstart': datetime(2025, 9, 1),
                    'beskrivning': 'Blandat bostadsbestånd med hyresrätter och bostadsrätter'
                },
                {
                    'namn': 'Åsa Stationsområde Fas 2',
                    'ort': 'Åsa',
                    'antal_bostader': 85,
                    'status': 'Under utredning',
                    'beskrivning': 'Stationsnära bostäder med fokus på kollektivtrafik'
                },
                {
                    'namn': 'Anneberg Centrum',
                    'ort': 'Anneberg',
                    'antal_bostader': 120,
                    'status': 'Planerad',
                    'beskrivning': 'Seniorvänliga bostäder och familjebostäder'
                }
            ]
            
            nya_planer = 0
            for plan_data in test_detaljplaner:
                # Kontrollera om planen redan finns
                befintlig = Detaljplan.query.filter_by(
                    namn=plan_data['namn']
                ).first()
                
                if not befintlig:
                    ny_plan = Detaljplan(**plan_data)
                    db.session.add(ny_plan)
                    nya_planer += 1
                    
            db.session.commit()
            
            return {
                'nya_detaljplaner': nya_planer,
                'totalt_detaljplaner': Detaljplan.query.count(),
                'status': 'Framgång'
            }
            
        except Exception as e:
            db.session.rollback()
            raise e
    
    def update_tomma_lokaler(self):
        """Uppdatera inventering av tomma lokaler"""
        try:
            # Testdata för tomma lokaler
            test_lokaler = [
                {
                    'adress': 'Storgatan 15',
                    'ort': 'Kungsbacka stad',
                    'yta_kvm': 450.0,
                    'agare': 'Kommun',
                    'status': 'Utreds',
                    'lämplighet_bostader': 'Hög',
                    'uppskattad_antal_bostader': 8,
                    'kommentar': 'Tidigare kontor, bra läge centralt'
                },
                {
                    'adress': 'Järnvägsgatan 22',
                    'ort': 'Åsa',
                    'yta_kvm': 280.0,
                    'agare': 'Eksta',
                    'status': 'Planerad ombyggnad',
                    'lämplighet_bostader': 'Medel',
                    'uppskattad_antal_bostader': 4,
                    'kommentar': 'Behöver viss ombyggnad för bostadsändamål'
                }
            ]
            
            nya_lokaler = 0
            for lokal_data in test_lokaler:
                befintlig = TomaLokaler.query.filter_by(
                    adress=lokal_data['adress']
                ).first()
                
                if not befintlig:
                    ny_lokal = TomaLokaler(**lokal_data)
                    db.session.add(ny_lokal)
                    nya_lokaler += 1
                    
            db.session.commit()
            
            return {
                'nya_lokaler': nya_lokaler,
                'totalt_lokaler': TomaLokaler.query.count(),
                'status': 'Framgång'
            }
            
        except Exception as e:
            db.session.rollback()
            raise e
    
    def update_nyckeltal(self):
        """Uppdatera aktuella nyckeltal"""
        try:
            nu = datetime.now()
            aktuell_ar = nu.year
            aktuell_manad = nu.month
            
            # Kontrollera om vi redan har data för denna månad
            befintlig = BostadNyckeltal.query.filter_by(
                ar=aktuell_ar,
                manad=aktuell_manad
            ).first()
            
            if befintlig:
                # Uppdatera befintlig data
                nyckeltal = befintlig
            else:
                # Skapa ny post
                nyckeltal = BostadNyckeltal(ar=aktuell_ar, manad=aktuell_manad)
            
            # Beräkna nyckeltal från andra tabeller
            totalt_planerade_bostader = db.session.query(
                db.func.sum(Detaljplan.antal_bostader)
            ).filter_by(status='Antagen').scalar() or 0
            
            totalt_inventerade_lokaler = TomaLokaler.query.count()
            
            # Uppdatera värden (här skulle vi hämta från riktiga system)
            nyckeltal.planerade_bostader_detaljplaner = totalt_planerade_bostader
            nyckeltal.antal_inventerade_lokaler = totalt_inventerade_lokaler
            
            # Simulera övrig data (ersätts med verkliga API-anrop)
            nyckeltal.nya_hyresratter = 45  # Från Eksta Bostads AB
            nyckeltal.nya_bostadsratter = 23  # Från privata byggare
            nyckeltal.nya_seniorvanliga_bostader = 12
            nyckeltal.nya_stodbostadar = 3
            nyckeltal.hemlosha_som_fatt_bostad = 2
            nyckeltal.valdsutsatta_med_fortur = 1
            nyckeltal.medel_kotid_allmanytta = 6.3
            
            if not befintlig:
                db.session.add(nyckeltal)
                
            db.session.commit()
            
            return {
                'ar': aktuell_ar,
                'manad': aktuell_manad,
                'planerade_bostader': totalt_planerade_bostader,
                'inventerade_lokaler': totalt_inventerade_lokaler,
                'status': 'Framgång'
            }
            
        except Exception as e:
            db.session.rollback()
            raise e
    
    def fetch_from_scb(self):
        """Hämta befolkningsdata från SCB:s API"""
        try:
            # SCB API för befolkningsstatistik Kungsbacka
            # (Detta är ett exempel - behöver rätt API-nyckel och endpoint)
            
            scb_url = "https://api.scb.se/OV0104/v1/doris/sv/ssd/BE/BE0101/BE0101A/BefolkningNy"
            
            # Här skulle vi göra riktiga API-anrop
            # response = requests.get(scb_url, headers={'User-Agent': 'KungsbackaKommun/1.0'})
            
            # För nu returnerar vi mockdata
            return {
                'befolkning_total': 88500,
                'befolkning_andring_procent': 0.5,
                'hushall_total': 39200,
                'medel_hushallsstorlek': 2.26
            }
            
        except Exception as e:
            self.logger.error(f"Fel vid hämtning från SCB: {str(e)}")
            return None