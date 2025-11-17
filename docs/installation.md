# Installation och Setup

## Systemkrav

- Python 3.9 eller senare
- Node.js 16 eller senare  
- Git

## Backend Setup

### 1. Förbered miljön

```bash
# Navigera till projektmappen
cd SocialKBG

# Skapa virtuell Python-miljö
python -m venv venv

# Aktivera virtuell miljö
# På Linux/Mac:
source venv/bin/activate
# På Windows:
venv\Scripts\activate
```

### 2. Installera Python-dependencies

```bash
pip install -r requirements.txt
```

### 3. Initiera databasen

```bash
# Kör initialiseringsskriptet
python init_db.py
```

Detta skapar SQLite-databasen och lägger till testdata.

### 4. Starta backend-servern

```bash
python backend/app.py
```

Backend körs nu på `http://localhost:5000`

## Frontend Setup

### 1. Navigera till frontend-mappen

```bash
cd frontend
```

### 2. Installera Node.js-dependencies

```bash
npm install
```

### 3. Starta utvecklingsservern

```bash
npm start
```

Frontend körs nu på `http://localhost:3000`

## Verifiering

### Kontrollera att backend fungerar:

```bash
curl http://localhost:5000/health
```

Ska returnera:
```json
{
  "status": "healthy",
  "database": "connected",
  "timestamp": "2025-11-17"
}
```

### Kontrollera API-endpoints:

```bash
curl http://localhost:5000/api/v1/nyckeltal
```

## Miljövariabler

Skapa en `.env`-fil i projektets root för konfiguration:

```env
# Backend-konfiguration
DATABASE_URL=sqlite:///bostadsplan.db
SECRET_KEY=din-hemliga-nyckel-här
FLASK_ENV=development

# Frontend-konfiguration  
REACT_APP_API_URL=http://localhost:5000/api/v1
```

## Databasschema

Systemet skapar automatiskt följande tabeller:

- `detaljplaner` - Planerade och antagna detaljplaner
- `bostads_nyckeltal` - KPI:er och nyckeltal per månad
- `tomma_lokaler` - Inventerade lokaler för bostadsändamål
- `rapporter` - Genererade rapporter

## Felsökning

### Backend startar inte
- Kontrollera att Python-miljön är aktiverad
- Verifiera att alla dependencies är installerade: `pip list`
- Kontrollera att port 5000 är ledig

### Frontend startar inte  
- Kontrollera Node.js-version: `node --version`
- Rensa npm-cache: `npm cache clean --force`
- Ta bort node_modules och installera om: `rm -rf node_modules && npm install`

### Databasfel
- Ta bort befintlig databas: `rm bostadsplan.db`
- Kör init_db.py igen: `python init_db.py`

## Produktionsdistribution

### Backend
```bash
# Använd Gunicorn för produktion
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 backend.app:app
```

### Frontend
```bash
# Bygga för produktion
npm run build

# Servera statiska filer (till exempel med nginx)
```

## Nästa steg

1. Konfigurera integrationer med kommunens befintliga system
2. Sätt upp schemalagda jobb för automatisk datainsamling
3. Konfigurera e-postnotifikationer för rapporter
4. Implementera användarhantering och behörigheter