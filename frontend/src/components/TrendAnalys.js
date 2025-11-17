// Trendanalys komponent med Chart.js visualiseringar

import React, { useState, useEffect } from 'react';
import { Container, Row, Col, Card, Button, ButtonGroup, Spinner, Alert } from 'react-bootstrap';
import { Line, Bar, Pie } from 'react-chartjs-2';
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend,
  BarElement,
  ArcElement,
} from 'chart.js';
import bostadsplanAPI from '../services/api';

// Registrera Chart.js komponenter
ChartJS.register(
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend,
  BarElement,
  ArcElement
);

function TrendAnalys() {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [activeChart, setActiveChart] = useState('trend');

  useEffect(() => {
    const fetchData = async () => {
      try {
        setLoading(true);
        const [nyckeltal, detaljplaner] = await Promise.all([
          bostadsplanAPI.getNyckeltal(),
          bostadsplanAPI.getDetaljplaner()
        ]);
        setData({ nyckeltal, detaljplaner });
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    };

    fetchData();
  }, []);

  if (loading) {
    return (
      <Container className="mt-4">
        <div className="text-center">
          <Spinner animation="border" variant="primary" />
          <p className="mt-2">Laddar trendanalys...</p>
        </div>
      </Container>
    );
  }

  if (error) {
    return (
      <Container className="mt-4">
        <Alert variant="danger">
          <Alert.Heading>Fel vid laddning av trendanalys</Alert.Heading>
          <p>{error}</p>
        </Alert>
      </Container>
    );
  }

  if (!data) return null;

  // Bostadsproduktion trend data
  const trendChartData = {
    labels: ['2020', '2021', '2022', '2023', '2024', '2025', '2026', '2027', '2028', '2029'],
    datasets: [
      {
        label: 'Färdigställda bostäder',
        data: [380, 420, 456, 478, 485, 500, 510, 520, 530, 540],
        borderColor: 'rgb(75, 192, 192)',
        backgroundColor: 'rgba(75, 192, 192, 0.2)',
        tension: 0.1
      },
      {
        label: 'Målsättning',
        data: [500, 500, 500, 500, 500, 500, 500, 500, 500, 500],
        borderColor: 'rgb(255, 99, 132)',
        backgroundColor: 'rgba(255, 99, 132, 0.2)',
        borderDash: [5, 5]
      }
    ]
  };

  // Geografisk fördelning data
  const geografiskData = {
    labels: data.detaljplaner.map(d => d.namn).slice(0, 10),
    datasets: [
      {
        label: 'Antal bostäder',
        data: data.detaljplaner.map(d => d.antal_bostader).slice(0, 10),
        backgroundColor: [
          'rgba(255, 99, 132, 0.8)',
          'rgba(54, 162, 235, 0.8)',
          'rgba(255, 205, 86, 0.8)',
          'rgba(75, 192, 192, 0.8)',
          'rgba(153, 102, 255, 0.8)',
          'rgba(255, 159, 64, 0.8)',
          'rgba(199, 199, 199, 0.8)',
          'rgba(83, 102, 255, 0.8)',
          'rgba(255, 99, 255, 0.8)',
          'rgba(99, 255, 132, 0.8)'
        ]
      }
    ]
  };

  // Bostadstyper fördelning
  const bostadstyperData = {
    labels: ['Småhus', 'Flerbostadshus', 'Äldreboende', 'Studentbostäder', 'Övrigt'],
    datasets: [
      {
        data: [45, 35, 10, 7, 3],
        backgroundColor: [
          '#FF6384',
          '#36A2EB',
          '#FFCE56',
          '#4BC0C0',
          '#9966FF'
        ]
      }
    ]
  };

  const chartOptions = {
    responsive: true,
    plugins: {
      legend: {
        position: 'top',
      },
      title: {
        display: true,
        text: 'Bostadsproduktion - Trend och prognos'
      }
    },
    scales: {
      y: {
        beginAtZero: true
      }
    }
  };

  const barOptions = {
    responsive: true,
    plugins: {
      legend: {
        position: 'top',
      },
      title: {
        display: true,
        text: 'Bostadsproduktion per detaljplan'
      }
    },
    scales: {
      y: {
        beginAtZero: true
      }
    }
  };

  const pieOptions = {
    responsive: true,
    plugins: {
      legend: {
        position: 'right',
      },
      title: {
        display: true,
        text: 'Fördelning bostadstyper (%)'
      }
    }
  };

  return (
    <Container fluid className="mt-4">
      <Row className="mb-4">
        <Col>
          <h1 className="text-kungsbacka">Trendanalys</h1>
          <p className="text-muted">Analys av bostadsutvecklingen i Kungsbacka kommun</p>
        </Col>
      </Row>

      <Row className="mb-4">
        <Col>
          <Card className="dashboard-card">
            <Card.Header className="card-header-custom d-flex justify-content-between align-items-center">
              <span><i className="fas fa-chart-line me-2"></i>Visualiseringar</span>
              <ButtonGroup>
                <Button
                  variant={activeChart === 'trend' ? 'primary' : 'outline-primary'}
                  onClick={() => setActiveChart('trend')}
                  size="sm"
                >
                  Trend
                </Button>
                <Button
                  variant={activeChart === 'geografisk' ? 'primary' : 'outline-primary'}
                  onClick={() => setActiveChart('geografisk')}
                  size="sm"
                >
                  Geografisk
                </Button>
                <Button
                  variant={activeChart === 'typer' ? 'primary' : 'outline-primary'}
                  onClick={() => setActiveChart('typer')}
                  size="sm"
                >
                  Bostadstyper
                </Button>
              </ButtonGroup>
            </Card.Header>
            <Card.Body>
              {activeChart === 'trend' && (
                <Line data={trendChartData} options={chartOptions} />
              )}
              
              {activeChart === 'geografisk' && (
                <Bar data={geografiskData} options={barOptions} />
              )}
              
              {activeChart === 'typer' && (
                <Row>
                  <Col lg={8}>
                    <Pie data={bostadstyperData} options={pieOptions} />
                  </Col>
                </Row>
              )}
            </Card.Body>
          </Card>
        </Col>
      </Row>

      <Row>
        <Col md={6}>
          <Card className="dashboard-card">
            <Card.Header className="card-header-custom">
              <i className="fas fa-chart-area me-2"></i>
              Nyckeltal utveckling
            </Card.Header>
            <Card.Body>
              <div className="mb-3">
                <div className="d-flex justify-content-between align-items-center mb-2">
                  <span>Måluppfyllelse 2024</span>
                  <strong className="text-success">97%</strong>
                </div>
                <div className="progress mb-2">
                  <div className="progress-bar bg-success" style={{width: '97%'}}></div>
                </div>
              </div>
              
              <div className="mb-3">
                <div className="d-flex justify-content-between align-items-center mb-2">
                  <span>Sociala bostäder (%)</span>
                  <strong className="text-info">23%</strong>
                </div>
                <div className="progress mb-2">
                  <div className="progress-bar bg-info" style={{width: '23%'}}></div>
                </div>
              </div>
              
              <div className="mb-3">
                <div className="d-flex justify-content-between align-items-center mb-2">
                  <span>Planreserv (år)</span>
                  <strong className="text-warning">7.2</strong>
                </div>
                <div className="progress mb-2">
                  <div className="progress-bar bg-warning" style={{width: '72%'}}></div>
                </div>
              </div>
            </Card.Body>
          </Card>
        </Col>
        
        <Col md={6}>
          <Card className="dashboard-card">
            <Card.Header className="card-header-custom">
              <i className="fas fa-trophy me-2"></i>
              Prestationssammanfattning
            </Card.Header>
            <Card.Body>
              <div className="row text-center">
                <div className="col-4">
                  <h4 className="text-success">485</h4>
                  <small className="text-muted">Bostäder 2024</small>
                </div>
                <div className="col-4">
                  <h4 className="text-primary">2,550</h4>
                  <small className="text-muted">Totalt planerat</small>
                </div>
                <div className="col-4">
                  <h4 className="text-warning">15</h4>
                  <small className="text-muted">Aktiva planer</small>
                </div>
              </div>
              
              <hr className="my-3"/>
              
              <div className="text-center">
                <p className="text-muted mb-1">Genomsnittlig produktionstid</p>
                <h5 className="text-info">3.2 år</h5>
                <small className="text-muted">Från planstart till inflyttning</small>
              </div>
            </Card.Body>
          </Card>
        </Col>
      </Row>
    </Container>
  );
}

export default TrendAnalys;