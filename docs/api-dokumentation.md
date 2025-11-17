# API Dokumentation

## Bas-URL
`http://localhost:5000/api/v1`

## Autentisering
För närvarande ingen autentisering krävs. Kommer att implementeras i senare fas.

## Endpoints

### System

#### GET `/health`
Hälsokontroll för systemövervakning

**Response:**
```json
{
  "status": "healthy",
  "database": "connected", 
  "timestamp": "2025-11-17"
}
```

### Nyckeltal

#### GET `/nyckeltal`
Hämta senaste nyckeltal för dashboard

**Response:**
```json
{
  "senaste_period": "2025-11",
  "mal_1": {
    "planerade_bostader": 465,
    "mal_per_ar": 500,
    "inventerade_lokaler": 4
  },
  "mal_2": {
    "nya_hyresratter": 45,
    "nya_bostadsratter": 23,
    "seniorvanliga_bostader": 12,
    "kotid_allmanytta": 6.3
  },
  "mal_3": {
    "stodbostadar": 3,
    "hemlosha_med_bostad": 2,
    "valdsutsatta_fortur": 1
  }
}
```

#### GET `/trend-data`
Hämta historiska nyckeltal för trendanalys

**Response:**
```json
[
  {
    "period": "2025-01",
    "planerade_bostader": 320,
    "inventerade_lokaler": 2,
    "nya_hyresratter": 38,
    "nya_bostadsratter": 15,
    "kotid_allmanytta": 6.5
  }
]
```

### Detaljplaner

#### GET `/detaljplaner`
Hämta alla detaljplaner

**Response:**
```json
[
  {
    "id": 1,
    "namn": "Kungsbacka Södra Centrum",
    "ort": "Kungsbacka stad", 
    "antal_bostader": 150,
    "status": "Antagen",
    "antagen_datum": "2025-03-15T00:00:00",
    "planerad_byggstart": "2025-09-01T00:00:00"
  }
]
```

**Statusvärden:**
- `Planerad` - Detaljplan är påbörjad men inte antagen
- `Under utredning` - Pågående utredningsarbete
- `Antagen` - Detaljplan är antagen av kommunfullmäktige
- `Under byggnad` - Byggarbete pågår
- `Färdig` - Bostäder färdigställda

### Tomma lokaler

#### GET `/tomma-lokaler`
Hämta inventerade tomma lokaler

**Response:**
```json
[
  {
    "id": 1,
    "adress": "Storgatan 15",
    "ort": "Kungsbacka stad",
    "yta_kvm": 450.0,
    "agare": "Kommun",
    "status": "Utreds", 
    "lamplighet": "Hög",
    "uppskattad_antal_bostader": 8,
    "inventerad_datum": "2025-11-17T10:30:00"
  }
]
```

**Statusvärden:**
- `Inventerad` - Lokalen är registrerad
- `Utreds` - Pågående utredning för ombyggnad
- `Planerad ombyggnad` - Beslut fattat om ombyggnad
- `Ej lämplig` - Bedömd som olämplig för bostäder

**Lämplighet:**
- `Hög` - Väl lämpad för ombyggnad till bostäder
- `Medel` - Lämplig med vissa anpassningar
- `Låg` - Svår eller oekonomisk att bygga om

### Rapporter

#### GET `/rapporter`
Hämta alla genererade rapporter

**Response:**
```json
[
  {
    "id": 1,
    "titel": "Månadsrapport 2025-11",
    "typ": "Månadsrapport",
    "filnamn": "rapport_Månadsrapport_20251101_20251130.json",
    "period_från": "2025-11-01T00:00:00",
    "period_till": "2025-11-30T23:59:59", 
    "skapad": "2025-11-17T14:30:00"
  }
]
```

#### POST `/rapporter/generera`
Generera ny rapport

**Request Body:**
```json
{
  "typ": "Månadsrapport",
  "period_från": "2025-11-01T00:00:00",
  "period_till": "2025-11-30T23:59:59"
}
```

**Response:**
```json
{
  "message": "Rapport genererad framgångsrikt",
  "rapport_id": 1,
  "filpath": "/data/exports/rapport_Månadsrapport_20251101_20251130.json"
}
```

### Data

#### POST `/data/uppdatera`
Manuell datauppdatering från externa källor

**Response:**
```json
{
  "message": "Data uppdaterad framgångsrikt",
  "resultat": {
    "detaljplaner": {
      "nya_detaljplaner": 2,
      "totalt_detaljplaner": 8,
      "status": "Framgång"
    },
    "tomma_lokaler": {
      "nya_lokaler": 1,
      "totalt_lokaler": 4,
      "status": "Framgång"  
    },
    "nyckeltal": {
      "ar": 2025,
      "manad": 11,
      "planerade_bostader": 465,
      "inventerade_lokaler": 4,
      "status": "Framgång"
    }
  },
  "tidpunkt": "2025-11-17T15:45:30"
}
```

## Felhantering

Alla endpoints returnerar lämpliga HTTP-statuskoder:

- `200` - Framgång
- `400` - Felaktig förfrågan
- `404` - Resurs inte hittad  
- `500` - Serverfel

**Felformat:**
```json
{
  "error": "Beskrivning av fel"
}
```

## Rate Limiting

För närvarande ingen rate limiting implementerad.

## Pagination

Stora dataset kan komma att pagineras i framtida versioner.

## Versionshantering

API:et är för närvarande version 1 (`/api/v1/`). Bakåtkompatibilitet kommer att bevaras vid framtida uppdateringar.

## Exempel med curl

```bash
# Hämta nyckeltal
curl -X GET http://localhost:5000/api/v1/nyckeltal

# Uppdatera data
curl -X POST http://localhost:5000/api/v1/data/uppdatera

# Generera rapport
curl -X POST http://localhost:5000/api/v1/rapporter/generera \
  -H "Content-Type: application/json" \
  -d '{
    "typ": "Månadsrapport",
    "period_från": "2025-11-01T00:00:00",
    "period_till": "2025-11-30T23:59:59"
  }'
```