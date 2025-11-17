# Tester för backend API

import unittest
import json
from datetime import datetime
from backend.app import app
from backend.models import db
from backend.config.database import Config

class TestBostadsplanAPI(unittest.TestCase):
    
    def setUp(self):
        """Sätt upp testmiljö före varje test"""
        app.config['TESTING'] = True
        app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
        self.app = app.test_client()
        
        with app.app_context():
            db.create_all()
    
    def tearDown(self):
        """Rensa upp efter varje test"""
        with app.app_context():
            db.drop_all()
    
    def test_health_check(self):
        """Testa hälsokontroll endpoint"""
        response = self.app.get('/health')
        self.assertEqual(response.status_code, 200)
        
        data = json.loads(response.data)
        self.assertEqual(data['status'], 'healthy')
    
    def test_get_nyckeltal_empty(self):
        """Testa nyckeltal endpoint utan data"""
        response = self.app.get('/api/v1/nyckeltal')
        self.assertEqual(response.status_code, 404)
        
        data = json.loads(response.data)
        self.assertIn('error', data)
    
    def test_get_detaljplaner_empty(self):
        """Testa detaljplaner endpoint utan data"""
        response = self.app.get('/api/v1/detaljplaner')
        self.assertEqual(response.status_code, 200)
        
        data = json.loads(response.data)
        self.assertEqual(data, [])
    
    def test_get_tomma_lokaler_empty(self):
        """Testa tomma lokaler endpoint utan data"""
        response = self.app.get('/api/v1/tomma-lokaler')
        self.assertEqual(response.status_code, 200)
        
        data = json.loads(response.data)
        self.assertEqual(data, [])
    
    def test_update_data(self):
        """Testa manuell datauppdatering"""
        response = self.app.post('/api/v1/data/uppdatera')
        self.assertEqual(response.status_code, 200)
        
        data = json.loads(response.data)
        self.assertIn('message', data)
        self.assertIn('resultat', data)

if __name__ == '__main__':
    unittest.main()