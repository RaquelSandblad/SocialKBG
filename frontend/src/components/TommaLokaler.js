// Tomma lokaler komponent

import React, { useState, useEffect } from 'react';
import { Container, Row, Col, Card, Table, Badge, Spinner, Alert } from 'react-bootstrap';
import bostadsplanAPI from '../services/api';

function TommaLokaler() {
  const [lokaler, setLokaler] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const fetchLokaler = async () => {
      try {
        setLoading(true);
        const data = await bostadsplanAPI.getTommaLokaler();
        setLokaler(data);
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    };

    fetchLokaler();
  }, []);

  const getStatusBadge = (status) => {
    const statusMap = {
      'Inventerad': 'secondary',
      'Utreds': 'warning',
      'Planerad ombyggnad': 'info',
      'Ej lämplig': 'danger'
    };
    
    return <Badge bg={statusMap[status] || 'secondary'}>{status}</Badge>;
  };

  const getLamplighetBadge = (lamplighet) => {
    const lamplighetMap = {
      'Hög': 'success',
      'Medel': 'warning',
      'Låg': 'danger'
    };
    
    return <Badge bg={lamplighetMap[lamplighet] || 'secondary'}>{lamplighet}</Badge>;
  };

  if (loading) {
    return (
      <Container className="mt-4">
        <div className="text-center">
          <Spinner animation="border" variant="primary" />
          <p className="mt-2">Laddar tomma lokaler...</p>
        </div>
      </Container>
    );
  }

  if (error) {
    return (
      <Container className="mt-4">
        <Alert variant="danger">
          <Alert.Heading>Fel vid laddning av tomma lokaler</Alert.Heading>
          <p>{error}</p>
        </Alert>
      </Container>
    );
  }

  const totalYta = lokaler.reduce((sum, lokal) => sum + (lokal.yta_kvm || 0), 0);
  const totalBostader = lokaler.reduce((sum, lokal) => sum + (lokal.uppskattad_antal_bostader || 0), 0);

  return (
    <Container fluid className="mt-4">
      <Row className="mb-4">
        <Col>
          <h1 className="text-kungsbacka">Tomma lokaler</h1>
          <p className="text-muted">Inventering av lokaler med potential för bostadsändamål</p>
        </Col>
      </Row>

      <Row className="mb-4">
        <Col md={3}>
          <Card className="dashboard-card text-center">
            <Card.Body>
              <h3 className="stat-number">{lokaler.length}</h3>
              <p className="stat-label">Inventerade lokaler</p>
            </Card.Body>
          </Card>
        </Col>
        <Col md={3}>
          <Card className="dashboard-card text-center">
            <Card.Body>
              <h3 className="stat-number">{bostadsplanAPI.formatNumber(totalYta)}</h3>
              <p className="stat-label">Total yta (kvm)</p>
            </Card.Body>
          </Card>
        </Col>
        <Col md={3}>
          <Card className="dashboard-card text-center">
            <Card.Body>
              <h3 className="stat-number text-success">{totalBostader}</h3>
              <p className="stat-label">Uppskattade bostäder</p>
            </Card.Body>
          </Card>
        </Col>
        <Col md={3}>
          <Card className="dashboard-card text-center">
            <Card.Body>
              <h3 className="stat-number text-warning">{lokaler.filter(l => l.lamplighet === 'Hög').length}</h3>
              <p className="stat-label">Hög lämplighet</p>
            </Card.Body>
          </Card>
        </Col>
      </Row>

      <Row>
        <Col>
          <Card className="dashboard-card">
            <Card.Header className="card-header-custom">
              <i className="fas fa-building me-2"></i>
              Alla tomma lokaler
            </Card.Header>
            <Card.Body className="p-0">
              <Table responsive className="table-custom mb-0">
                <thead>
                  <tr>
                    <th>Adress</th>
                    <th>Ort</th>
                    <th>Yta (kvm)</th>
                    <th>Ägare</th>
                    <th>Status</th>
                    <th>Lämplighet</th>
                    <th>Uppsk. bostäder</th>
                    <th>Inventerad</th>
                  </tr>
                </thead>
                <tbody>
                  {lokaler.map((lokal) => (
                    <tr key={lokal.id}>
                      <td className="fw-bold">{lokal.adress}</td>
                      <td>{lokal.ort}</td>
                      <td className="text-end">{lokal.yta_kvm}</td>
                      <td>{lokal.agare}</td>
                      <td>{getStatusBadge(lokal.status)}</td>
                      <td>{getLamplighetBadge(lokal.lamplighet)}</td>
                      <td className="text-end">{lokal.uppskattad_antal_bostader || 0}</td>
                      <td>{bostadsplanAPI.formatDate(lokal.inventerad_datum)}</td>
                    </tr>
                  ))}
                </tbody>
              </Table>
              
              {lokaler.length === 0 && (
                <div className="text-center p-4 text-muted">
                  <i className="fas fa-building fa-3x mb-3"></i>
                  <p>Inga tomma lokaler inventerade</p>
                </div>
              )}
            </Card.Body>
          </Card>
        </Col>
      </Row>
    </Container>
  );
}

export default TommaLokaler;