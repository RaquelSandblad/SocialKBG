// API-service för kommunikation med backend

import axios from 'axios';

// Konfigurera bas-URL för API
const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:5000/api/v1';

// Skapa axios-instans med standardkonfiguration
const apiClient = axios.create({
  baseURL: API_BASE_URL,
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json',
  },
});

// API-tjänst för bostadsförsörjningsplan
class BostadsplanAPI {
  
  // Hämta nyckeltal för dashboard
  async getNyckeltal() {
    try {
      const response = await apiClient.get('/nyckeltal');
      return response.data;
    } catch (error) {
      console.error('Fel vid hämtning av nyckeltal:', error);
      throw this.handleError(error);
    }
  }

  // Hämta alla detaljplaner
  async getDetaljplaner() {
    try {
      const response = await apiClient.get('/detaljplaner');
      return response.data;
    } catch (error) {
      console.error('Fel vid hämtning av detaljplaner:', error);
      throw this.handleError(error);
    }
  }

  // Hämta tomma lokaler
  async getTommaLokaler() {
    try {
      const response = await apiClient.get('/bostader');
      return response.data;
    } catch (error) {
      console.error('Fel vid hämtning av tomma lokaler:', error);
      throw this.handleError(error);
    }
  }

  // Hämta trenddata för grafer
  async getTrendData() {
    try {
      const response = await apiClient.get('/trend-data');
      return response.data;
    } catch (error) {
      console.error('Fel vid hämtning av trenddata:', error);
      throw this.handleError(error);
    }
  }

  // Hämta rapporter
  async getRapporter() {
    try {
      const response = await apiClient.get('/rapporter');
      return response.data;
    } catch (error) {
      console.error('Fel vid hämtning av rapporter:', error);
      throw this.handleError(error);
    }
  }

  // Generera ny rapport
  async generateReport(rapportData) {
    try {
      const response = await apiClient.post('/rapporter/generera', rapportData);
      return response.data;
    } catch (error) {
      console.error('Fel vid generering av rapport:', error);
      throw this.handleError(error);
    }
  }

  // Uppdatera data manuellt
  async updateData() {
    try {
      const response = await apiClient.post('/data/uppdatera');
      return response.data;
    } catch (error) {
      console.error('Fel vid datauppdatering:', error);
      throw this.handleError(error);
    }
  }

  // Kontrollera systemstatus
  async getHealthCheck() {
    try {
      const response = await apiClient.get('http://localhost:5000/health');
      return response.data;
    } catch (error) {
      console.error('Fel vid hälsokontroll:', error);
      throw this.handleError(error);
    }
  }

  // Felhantering
  handleError(error) {
    if (error.response) {
      // Server svarade med felstatus
      const message = error.response.data?.error || `HTTP ${error.response.status}: ${error.response.statusText}`;
      return new Error(message);
    } else if (error.request) {
      // Ingen respons från server
      return new Error('Ingen anslutning till server. Kontrollera att backend körs.');
    } else {
      // Annat fel
      return new Error(error.message || 'Okänt fel uppstod');
    }
  }

  // Hjälpmetod för att formatera datum
  formatDate(dateString) {
    if (!dateString) return 'Ej angivet';
    
    try {
      const date = new Date(dateString);
      return date.toLocaleDateString('sv-SE', {
        year: 'numeric',
        month: 'long',
        day: 'numeric'
      });
    } catch (error) {
      return dateString;
    }
  }

  // Hjälpmetod för att beräkna procentuell förändring
  calculatePercentageChange(current, previous) {
    if (!previous || previous === 0) return 0;
    return ((current - previous) / previous * 100).toFixed(1);
  }

  // Hjälpmetod för att få status-färg baserat på måluppfyllelse
  getGoalStatusColor(percentage) {
    if (percentage >= 90) return 'success';
    if (percentage >= 70) return 'warning';
    return 'danger';
  }

  // Hjälpmetod för att formatera stora tal
  formatNumber(number) {
    if (!number && number !== 0) return '-';
    
    if (number >= 1000000) {
      return (number / 1000000).toFixed(1) + 'M';
    } else if (number >= 1000) {
      return (number / 1000).toFixed(1) + 'k';
    } else {
      return number.toString();
    }
  }
}

// Exportera en singleton-instans
const bostadsplanAPI = new BostadsplanAPI();
export default bostadsplanAPI;