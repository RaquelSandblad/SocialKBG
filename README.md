# Bostadsförsörjningsplan Dashboard - Kungsbacka kommun

En webbbaserad applikation för automatiserad uppföljning av Kungsbacka kommuns bostadsförsörjningsplan 2025-2029.

## 📋 Projektöversikt

Detta projekt syftar till att automatisera uppföljningen av kommunens bostadsförsörjningsplan genom en interaktiv webbapplikation som visar framsteg mot planens mål och nyckeltal i realtid.

### 🎯 Projektets mål

Skapa ett system som:
- Automatiskt samlar in data från kommunens olika system
- Visualiserar framsteg mot bostadsförsörjningsplanens mål
- Genererar rapporter för kommunstyrelsen
- Ger en överblick av bostadsutvecklingen över tid

## 📊 Bostadsförsörjningsplanens mål som följs upp

### Mål 1: Tillgängliggöra fler bostäder i hållbar takt
- **Nyckeltal**: Antal planerade bostäder i antagna detaljplaner per år (Målsättning: 500/år)
- **Nyckeltal**: Antal inventerade lokaler för bostadsändamål
- **Total målsättning**: 2500 nya bostäder 2025-2029

**Geografisk fördelning:**
- 60% Kungsbacka stad
- 15% Åsa och Anneberg  
- 25% Övriga orter (Onsala, Vallda, Frillesås, Fjärås, Kullavik, Särö)

### Mål 2: Unga och äldre får tillgång till lämplig bostad
- Blandat bostadsbestånd
- Centrumnära bostäder för äldre
- Minskad ofrivillig hemmaboende bland unga

### Mål 3: Främja god social sammanhållning  
- Fördelning av stödbostäder
- Minska hemlösheten
- Stöd till våldsutsatta

## 🏗️ Teknisk arkitektur

### Backend
- **Python Flask/Django** - Webbramverk
- **SQLite/PostgreSQL** - Databas för lagring av historisk data
- **REST API** - För datainsamling och frontend-kommunikation

### Frontend  
- **React/Vue.js** - Användarinterface
- **Chart.js/D3.js** - Datavisualisering
- **Bootstrap/Tailwind CSS** - Responsiv design

### Dataintegration
- **APIs** - Integration med kommunens befintliga system
- **Web scraping** - För offentlig data
- **CSV/Excel import** - Manuell datainmatning vid behov

## 📁 Projektstruktur

```
bostads-dashboard/
├── backend/
│   ├── app.py                 # Flask-applikation
│   ├── models/                # Datamodeller
│   │   ├── detaljplaner.py
│   │   ├── bostader.py
│   │   └── nyckeltal.py
│   ├── api/                   # API-endpoints
│   │   ├── data_collection.py
│   │   └── reports.py
│   ├── services/              # Affärslogik
│   │   ├── data_aggregator.py
│   │   └── report_generator.py
│   └── config/
│       └── database.py
├── frontend/
│   ├── src/
│   │   ├── components/        # React-komponenter
│   │   │   ├── Dashboard.js
│   │   │   ├── Charts/
│   │   │   └── Reports/
│   │   ├── services/          # API-anrop
│   │   └── App.js
│   ├── public/
│   └── package.json
├── data/
│   ├── raw/                   # Rådata
│   ├── processed/             # Bearbetad data
│   └── exports/               # Genererade rapporter
├── docs/
│   ├── api-dokumentation.md
│   └── installation.md
└── tests/
    ├── backend/
    └── frontend/
```

## 🚀 Installation och setup

### Förutsättningar
- Python 3.9+
- Node.js 16+
- Git

### Backend setup
```bash
# Klona repot
git clone https://github.com/RaquelSandblad/SocialKBG.git
cd SocialKBG

# Skapa virtuell miljö
python -m venv venv
source venv/bin/activate  # Linux/Mac
# eller
venv\Scripts\activate     # Windows

# Installera dependencies
pip install -r requirements.txt

# Initiera databas
python backend/init_db.py

# Starta utvecklingsserver
python backend/app.py
```

### Frontend setup
```bash
cd frontend
npm install
npm start
```

## 📈 Funktioner

### Dashboard
- **Översikt**: Snabb överblick över alla mål och nyckeltal
- **Trendanalys**: Utveckling över tid med grafer och diagram
- **Geografisk visualisering**: Karta över planerad bostadsutveckling
- **Måluppfyllelse**: Progress bars och indikatorer för varje mål

### Rapportering  
- **Automatiska rapporter**: Månads- och årsrapporter
- **Anpassade rapporter**: Skapa egna rapporter baserat på valda kriterier
- **Export**: PDF, Excel och CSV-export av data och rapporter

### Datahantering
- **Automatisk import**: Schemalagd datainsamling från olika källor
- **Manuell registrering**: Interface för att lägga till data manuellt
- **Datavalidering**: Kontroller för att säkerställa datakvalitet

## 🔗 Dataintegration

### Planerade integrationer
- **ByggR** - Bygglovsdata och detaljplaner
- **Kommunens ekonomisystem** - Budgetuppföljning
- **SCB (Statistiska Centralbyrån)** - Befolkningsstatistik
- **Lantmäteriet** - Fastighetsdata
- **Eksta Bostads AB** - Allmännyttans bostadsdata

### Manuell datainmatning för
- Inventering av tomma lokaler
- Kvalitativa bedömningar
- Projektspecifik information

## 📋 Utvecklingsplan

### Fas 1: Grundfunktionalitet (Vecka 1-4)
- [ ] Grundläggande Flask-applikation
- [ ] Databasschema för nyckeltal
- [ ] Enkel frontend med dashboard
- [ ] Manuell datainmatning

### Fas 2: Automatisering (Vecka 5-8)  
- [ ] API-integration för automatisk datainsamling
- [ ] Schemalagda jobb för datauppdatering
- [ ] Förbättrade visualiseringar
- [ ] Exportfunktioner

### Fas 3: Rapportering (Vecka 9-12)
- [ ] Automatiska rapporter
- [ ] E-postnotifikationer
- [ ] Avancerad analytics
- [ ] Användarhantering

## 🤝 Bidrag

Detta projekt utvecklas för Kungsbacka kommun. För att bidra:

1. Kontakta projektledningen
2. Följ kodstandarder och dokumentation
3. Testa alla ändringar innan commit
4. Använd beskrivande commit-meddelanden

## 📞 Kontakt

**Projektledning**: Kommunstyrelsens förvaltning, Kungsbacka kommun
**Teknisk support**: [Kontaktinformation]
**Kungsbacka direkt**: 0300-83 40 00

## 📄 Licens

Detta projekt är utvecklat för Kungsbacka kommun och följer kommunens riktlinjer för öppna data och systemutveckling.

---

*Skapad för att stödja uppföljningen av Bostadsförsörjningsplan för Kungsbacka kommun 2025–2029, beslutad av Kommunfullmäktige 2025-05-06 § 92.*