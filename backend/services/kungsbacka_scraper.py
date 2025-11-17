"""
Web scraper för att hämta riktig data från Kungsbacka kommun
Hämtar data om detaljplaner, bostadsproduktion och annan relevant information
"""

import requests
from bs4 import BeautifulSoup
import re
from datetime import datetime
import json

class KungsbackaScraper:
    def __init__(self):
        self.base_url = "https://www.kungsbacka.se"
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
    
    def scrape_detaljplaner(self):
        """
        Hämtar information om pågående och planerade detaljplaner från kommunens webbplats
        """
        print("🔍 Hämtar detaljplaner från Kungsbacka kommun...")
        
        detaljplaner_urls = [
            f"{self.base_url}/bygga-bo-och-miljo/samhallsplanering-och-mark/detaljplaner/pagaende-detaljplaner/",
            f"{self.base_url}/bygga-bo-och-miljo/samhallsplanering-och-mark/detaljplaner/antagna-detaljplaner/"
        ]
        
        detaljplaner = []
        
        for url in detaljplaner_urls:
            try:
                response = self.session.get(url, timeout=10)
                if response.status_code == 200:
                    soup = BeautifulSoup(response.content, 'html.parser')
                    
                    # Leta efter planlistor på sidan
                    plan_items = soup.find_all(['article', 'div'], class_=re.compile(r'plan|detaljplan', re.I))
                    
                    for item in plan_items:
                        plan_data = self._extract_plan_data(item)
                        if plan_data:
                            detaljplaner.append(plan_data)
                    
                    print(f"✅ Hämtade {len(plan_items)} planer från {url}")
                else:
                    print(f"⚠️  Kunde inte nå {url} (status: {response.status_code})")
                    
            except Exception as e:
                print(f"❌ Fel vid hämtning från {url}: {str(e)}")
        
        return detaljplaner
    
    def _extract_plan_data(self, item):
        """Extraherar plandata från HTML-element"""
        try:
            # Försök extrahera plannamn
            namn_element = item.find(['h2', 'h3', 'h4', 'a'], class_=re.compile(r'titel|rubrik|heading', re.I))
            namn = namn_element.get_text(strip=True) if namn_element else None
            
            if not namn:
                return None
            
            # Extrahera beskrivning
            beskrivning_element = item.find(['p', 'div'], class_=re.compile(r'beskrivning|preamble|ingress', re.I))
            beskrivning = beskrivning_element.get_text(strip=True) if beskrivning_element else ""
            
            # Försök hitta antal bostäder i texten
            text_content = item.get_text()
            antal_match = re.search(r'(\d+)\s*(?:nya\s+)?bost[äa]der?', text_content, re.I)
            antal_bostader = int(antal_match.group(1)) if antal_match else None
            
            # Försök identifiera ort/område
            ort = self._extract_ort(namn, beskrivning)
            
            # Status baserat på vilken URL vi hämtar från
            status = "Antagen" if "antagna" in item.get('class', ['']) or "antagna" in str(item.parent) else "Pågående"
            
            return {
                'namn': namn,
                'ort': ort,
                'antal_bostader': antal_bostader,
                'beskrivning': beskrivning[:500] if beskrivning else None,
                'status': status
            }
        except Exception as e:
            print(f"⚠️  Kunde inte extrahera plandata: {str(e)}")
            return None
    
    def _extract_ort(self, namn, beskrivning):
        """Försöker identifiera ort från namn eller beskrivning"""
        orter = ['Kungsbacka', 'Åsa', 'Onsala', 'Vallda', 'Fjärås', 'Anneberg', 'Kullavik']
        
        text = f"{namn} {beskrivning}".lower()
        
        for ort in orter:
            if ort.lower() in text:
                return ort
        
        return "Kungsbacka stad"  # Default
    
    def scrape_bostadsstatistik_scb(self):
        """
        Hämtar bostadsstatistik från SCB (Statistiska centralbyrån) för Kungsbacka
        """
        print("🔍 Hämtar bostadsstatistik från SCB...")
        
        # SCB API endpoint för bostadsbyggande per kommun
        scb_api = "https://api.scb.se/OV0104/v1/doris/sv/ssd/START/BO/BO0101/BO0101A/LagenhetNyKv07"
        
        # Query för Kungsbacka kommun (kommunkod 1384)
        query = {
            "query": [
                {
                    "code": "Region",
                    "selection": {
                        "filter": "vs:RegionKommun07",
                        "values": ["1384"]  # Kungsbacka
                    }
                },
                {
                    "code": "Hustyp",
                    "selection": {
                        "filter": "item",
                        "values": ["FLERBO", "SMAHUS"]
                    }
                }
            ],
            "response": {
                "format": "json"
            }
        }
        
        try:
            response = requests.post(scb_api, json=query, timeout=15)
            if response.status_code == 200:
                data = response.json()
                print("✅ Hämtade statistik från SCB")
                return self._parse_scb_data(data)
            else:
                print(f"⚠️  SCB API svarade med status {response.status_code}")
                return None
        except Exception as e:
            print(f"❌ Fel vid hämtning från SCB: {str(e)}")
            return None
    
    def _parse_scb_data(self, data):
        """Parsar SCB-data till användbart format"""
        try:
            if 'data' in data:
                values = data['data']
                # Senaste året
                senaste = values[-1] if values else None
                if senaste:
                    return {
                        'ar': datetime.now().year,
                        'antal_bostader': int(senaste['values'][0]) if senaste.get('values') else 0
                    }
        except Exception as e:
            print(f"⚠️  Kunde inte parsa SCB-data: {str(e)}")
        return None
    
    def scrape_oppna_data_portalen(self):
        """
        Försöker hämta data från Sveriges öppna data-portal för Kungsbacka
        """
        print("🔍 Söker i öppna data-portalen...")
        
        # Öppna data Sverige API
        api_url = "https://www.dataportal.se/api/3/action/package_search"
        
        try:
            params = {
                'q': 'Kungsbacka bostäder OR detaljplan',
                'rows': 20
            }
            
            response = requests.get(api_url, params=params, timeout=10)
            if response.status_code == 200:
                data = response.json()
                if data.get('success'):
                    results = data['result']['results']
                    print(f"✅ Hittade {len(results)} dataset i öppna data-portalen")
                    return results
            
            print("⚠️  Inga dataset hittades i öppna data-portalen")
            return []
            
        except Exception as e:
            print(f"❌ Fel vid sökning i öppna data: {str(e)}")
            return []
    
    def scrape_all(self):
        """Kör alla scrapers och returnerar samlad data"""
        print("\n" + "="*60)
        print("🚀 STARTAR DATAINSAMLING FRÅN KUNGSBACKA KOMMUN")
        print("="*60 + "\n")
        
        results = {
            'detaljplaner': [],
            'statistik': None,
            'oppna_data': [],
            'timestamp': datetime.now().isoformat()
        }
        
        # 1. Hämta detaljplaner
        results['detaljplaner'] = self.scrape_detaljplaner()
        
        # 2. Hämta statistik från SCB
        results['statistik'] = self.scrape_bostadsstatistik_scb()
        
        # 3. Sök i öppna data-portalen
        results['oppna_data'] = self.scrape_oppna_data_portalen()
        
        print("\n" + "="*60)
        print(f"✅ DATAINSAMLING KLAR!")
        print(f"   Detaljplaner: {len(results['detaljplaner'])}")
        print(f"   Statistik: {'✓' if results['statistik'] else '✗'}")
        print(f"   Öppna dataset: {len(results['oppna_data'])}")
        print("="*60 + "\n")
        
        return results


def main():
    """Test-funktion för att köra scrapern"""
    scraper = KungsbackaScraper()
    results = scraper.scrape_all()
    
    # Spara resultatet
    output_file = '/workspaces/SocialKBG/backend/data/scraped_data.json'
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(results, f, ensure_ascii=False, indent=2)
    
    print(f"💾 Data sparad i: {output_file}")
    
    return results


if __name__ == '__main__':
    main()
