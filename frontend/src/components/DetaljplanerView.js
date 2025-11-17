// Detaljplaner-vy komponent

import React, { useState, useEffect } from 'react';
import { Container, Row, Col, Card, Table, Badge, Spinner, Alert } from 'react-bootstrap';
import bostadsplanAPI from '../services/api';

function DetaljplanerView() {
  const [detaljplaner, setDetaljplaner] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const fetchDetaljplaner = async () => {
      try {
        setLoading(true);
        const data = await bostadsplanAPI.getDetaljplaner();
        setDetaljplaner(data);
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    };

    fetchDetaljplaner();
  }, []);

  const getStatusBadge = (status) => {
    const statusMap = {
      'Antagen': 'success',
      'Planerad': 'warning', 
      'Under utredning': 'secondary',
      'Under byggnad': 'info',
      'Färdig': 'primary'
    };
    
    return <Badge bg={statusMap[status] || 'secondary'}>{status}</Badge>;
  };

  if (loading) {
    return (
      <Container className="mt-4">
        <div className="text-center">
          <Spinner animation="border" variant="primary" />
          <p className="mt-2">Laddar detaljplaner...</p>
        </div>
      </Container>
    );
  }

  if (error) {
    return (
      <Container className="mt-4">
        <Alert variant="danger">
          <Alert.Heading>Fel vid laddning av detaljplaner</Alert.Heading>
          <p>{error}</p>
        </Alert>
      </Container>
    );
  }

  return (
    <Container fluid className="mt-4">
      <Row className="mb-4">
        <Col>
          <h1 className="text-kungsbacka">Detaljplaner</h1>
          <p className="text-muted">Översikt över planerade och antagna detaljplaner</p>
        </Col>
      </Row>

      <Row>
        <Col>
          <Card className="dashboard-card">
            <Card.Header className="card-header-custom">
              <i className="fas fa-map me-2"></i>
              Alla detaljplaner ({detaljplaner.length})
            </Card.Header>
            <Card.Body className="p-0">
              <Table responsive className="table-custom mb-0">
                <thead>
                  <tr>
                    <th>Namn</th>
                    <th>Ort</th>
                    <th>Antal bostäder</th>
                    <th>Status</th>
                    <th>Antagen datum</th>
                    <th>Planerad byggstart</th>
                  </tr>
                </thead>
                <tbody>
                  {detaljplaner.map((plan) => (
                    <tr key={plan.id}>
                      <td className="fw-bold">{plan.namn}</td>
                      <td>{plan.ort}</td>
                      <td className="text-end">{plan.antal_bostader}</td>
                      <td>{getStatusBadge(plan.status)}</td>
                      <td>{plan.antagen_datum ? bostadsplanAPI.formatDate(plan.antagen_datum) : 'Ej antagen'}</td>
                      <td>{plan.planerad_byggstart ? bostadsplanAPI.formatDate(plan.planerad_byggstart) : 'Ej planerad'}</td>
                    </tr>
                  ))}
                </tbody>
              </Table>
              
              {detaljplaner.length === 0 && (
                <div className="text-center p-4 text-muted">
                  <i className="fas fa-map fa-3x mb-3"></i>
                  <p>Inga detaljplaner hittades</p>
                </div>
              )}
            </Card.Body>
          </Card>
        </Col>
      </Row>
    </Container>
  );
}

export default DetaljplanerView;