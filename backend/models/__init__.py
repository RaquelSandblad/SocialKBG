# Datamodeller för bostadsförsörjningsplanen

from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from sqlalchemy import Integer, String, DateTime, Float, Text, Boolean

db = SQLAlchemy()

class Detaljplan(db.Model):
    """Modell för detaljplaner och planerade bostäder"""
    __tablename__ = 'detaljplaner'
    
    id = db.Column(Integer, primary_key=True)
    namn = db.Column(String(200), nullable=False)
    ort = db.Column(String(100), nullable=False)  # Kungsbacka stad, Åsa, Anneberg etc.
    antal_bostader = db.Column(Integer, nullable=False)
    antagen_datum = db.Column(DateTime, nullable=True)
    planerad_byggstart = db.Column(DateTime, nullable=True)
    status = db.Column(String(50), nullable=False, default='Planerad')  # Planerad, Antagen, Under byggnad, Färdig
    beskrivning = db.Column(Text, nullable=True)
    skapad = db.Column(DateTime, default=datetime.utcnow)
    uppdaterad = db.Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class BostadNyckeltal(db.Model):
    """Modell för nyckeltal och KPI:er"""
    __tablename__ = 'bostads_nyckeltal'
    
    id = db.Column(Integer, primary_key=True)
    ar = db.Column(Integer, nullable=False)
    manad = db.Column(Integer, nullable=False)
    
    # Mål 1: Tillgängliggöra fler bostäder i hållbar takt
    planerade_bostader_detaljplaner = db.Column(Integer, default=0)
    antal_inventerade_lokaler = db.Column(Integer, default=0)
    
    # Mål 2: Unga och äldre får tillgång till lämplig bostad
    nya_hyresratter = db.Column(Integer, default=0)
    nya_bostadsratter = db.Column(Integer, default=0)
    nya_seniorvanliga_bostader = db.Column(Integer, default=0)
    
    # Mål 3: Främja god social sammanhållning
    nya_stodbostadar = db.Column(Integer, default=0)
    hemlosha_som_fatt_bostad = db.Column(Integer, default=0)
    valdsutsatta_med_fortur = db.Column(Integer, default=0)
    
    # Kvalitativa indikatorer
    medel_kotid_allmanytta = db.Column(Float, nullable=True)  # månader
    
    skapad = db.Column(DateTime, default=datetime.utcnow)
    uppdaterad = db.Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class TomaLokaler(db.Model):
    """Modell för inventering av tomma lokaler"""
    __tablename__ = 'tomma_lokaler'
    
    id = db.Column(Integer, primary_key=True)
    adress = db.Column(String(200), nullable=False)
    ort = db.Column(String(100), nullable=False)
    yta_kvm = db.Column(Float, nullable=True)
    agare = db.Column(String(100), nullable=False)  # Kommun, Eksta, Privat
    status = db.Column(String(50), nullable=False, default='Inventerad')  # Inventerad, Utreds, Planerad ombyggnad, Ej lämplig
    lämplighet_bostader = db.Column(String(20), nullable=False)  # Hög, Medel, Låg
    uppskattad_antal_bostader = db.Column(Integer, nullable=True)
    kommentar = db.Column(Text, nullable=True)
    inventerad_datum = db.Column(DateTime, default=datetime.utcnow)
    skapad = db.Column(DateTime, default=datetime.utcnow)
    uppdaterad = db.Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class Rapporter(db.Model):
    """Modell för genererade rapporter"""
    __tablename__ = 'rapporter'
    
    id = db.Column(Integer, primary_key=True)
    titel = db.Column(String(200), nullable=False)
    typ = db.Column(String(50), nullable=False)  # Månadsrapport, Årsrapport, Anpassad
    filnamn = db.Column(String(200), nullable=False)
    filpath = db.Column(String(500), nullable=False)
    period_från = db.Column(DateTime, nullable=False)
    period_till = db.Column(DateTime, nullable=False)
    skapad_av = db.Column(String(100), nullable=True)
    skapad = db.Column(DateTime, default=datetime.utcnow)