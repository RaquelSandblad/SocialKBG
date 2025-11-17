// Rapporter komponent för dokumenthantering

import React, { useState, useEffect } from 'react';
import { Container, Row, Col, Card, Table, Badge, Button, Modal, Form, Spinner, Alert } from 'react-bootstrap';
import bostadsplanAPI from '../services/api';

function Rapporter() {
  const [rapporter, setRapporter] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [showModal, setShowModal] = useState(false);
  const [selectedRapport, setSelectedRapport] = useState(null);
  const [filterStatus, setFilterStatus] = useState('alla');

  useEffect(() => {
    const fetchRapporter = async () => {
      try {
        setLoading(true);
        const data = await bostadsplanAPI.getRapporter();
        setRapporter(data);
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    };

    fetchRapporter();
  }, []);

  const getStatusBadge = (status) => {
    const statusMap = {
      'Utkast': 'secondary',
      'Under granskning': 'warning',
      'Godkänd': 'success',
      'Publicerad': 'info',
      'Arkiverad': 'dark'
    };
    
    return <Badge bg={statusMap[status] || 'secondary'}>{status}</Badge>;
  };

  const getTypBadge = (typ) => {
    const typMap = {
      'Årsrapport': 'primary',
      'Delrapport': 'info',
      'Uppföljning': 'success',
      'Analys': 'warning'
    };
    
    return <Badge bg={typMap[typ] || 'secondary'}>{typ}</Badge>;
  };

  const handleShowDetails = (rapport) => {
    setSelectedRapport(rapport);
    setShowModal(true);
  };

  const handleCloseModal = () => {
    setShowModal(false);
    setSelectedRapport(null);
  };

  if (loading) {
    return (
      <Container className="mt-4">
        <div className="text-center">
          <Spinner animation="border" variant="primary" />
          <p className="mt-2">Laddar rapporter...</p>
        </div>
      </Container>
    );
  }

  if (error) {
    return (
      <Container className="mt-4">
        <Alert variant="danger">
          <Alert.Heading>Fel vid laddning av rapporter</Alert.Heading>
          <p>{error}</p>
        </Alert>
      </Container>
    );
  }

  // Filtrera rapporter baserat på status
  const filteredRapporter = filterStatus === 'alla' 
    ? rapporter 
    : rapporter.filter(r => r.status === filterStatus);

  const rapportStats = {
    total: rapporter.length,
    utkast: rapporter.filter(r => r.status === 'Utkast').length,
    granskning: rapporter.filter(r => r.status === 'Under granskning').length,
    godkanda: rapporter.filter(r => r.status === 'Godkänd').length,
    publicerade: rapporter.filter(r => r.status === 'Publicerad').length
  };

  return (
    <Container fluid className="mt-4">
      <Row className="mb-4">
        <Col>
          <h1 className="text-kungsbacka">Rapporter</h1>
          <p className="text-muted">Hantering av rapporter och dokumentation för bostadsförsörjningsplanen</p>
        </Col>
      </Row>

      <Row className="mb-4">
        <Col md={2}>
          <Card className="dashboard-card text-center">
            <Card.Body>
              <h3 className="stat-number">{rapportStats.total}</h3>
              <p className="stat-label">Totalt rapporter</p>
            </Card.Body>
          </Card>
        </Col>
        <Col md={2}>
          <Card className="dashboard-card text-center">
            <Card.Body>
              <h3 className="stat-number text-secondary">{rapportStats.utkast}</h3>
              <p className="stat-label">Utkast</p>
            </Card.Body>
          </Card>
        </Col>
        <Col md={2}>
          <Card className="dashboard-card text-center">
            <Card.Body>
              <h3 className="stat-number text-warning">{rapportStats.granskning}</h3>
              <p className="stat-label">Under granskning</p>
            </Card.Body>
          </Card>
        </Col>
        <Col md={2}>
          <Card className="dashboard-card text-center">
            <Card.Body>
              <h3 className="stat-number text-success">{rapportStats.godkanda}</h3>
              <p className="stat-label">Godkända</p>
            </Card.Body>
          </Card>
        </Col>
        <Col md={2}>
          <Card className="dashboard-card text-center">
            <Card.Body>
              <h3 className="stat-number text-info">{rapportStats.publicerade}</h3>
              <p className="stat-label">Publicerade</p>
            </Card.Body>
          </Card>
        </Col>
        <Col md={2}>
          <div className="d-grid">
            <Button variant="primary" size="lg">
              <i className="fas fa-plus me-2"></i>
              Ny rapport
            </Button>
          </div>
        </Col>
      </Row>

      <Row className="mb-3">
        <Col>
          <Form.Select 
            value={filterStatus} 
            onChange={(e) => setFilterStatus(e.target.value)}
            style={{width: 'auto'}}
          >
            <option value="alla">Alla rapporter</option>
            <option value="Utkast">Utkast</option>
            <option value="Under granskning">Under granskning</option>
            <option value="Godkänd">Godkända</option>
            <option value="Publicerad">Publicerade</option>
            <option value="Arkiverad">Arkiverade</option>
          </Form.Select>
        </Col>
      </Row>

      <Row>
        <Col>
          <Card className="dashboard-card">
            <Card.Header className="card-header-custom">
              <i className="fas fa-file-alt me-2"></i>
              Rapporter ({filteredRapporter.length})
            </Card.Header>
            <Card.Body className="p-0">
              <Table responsive className="table-custom mb-0">
                <thead>
                  <tr>
                    <th>Titel</th>
                    <th>Typ</th>
                    <th>Författare</th>
                    <th>Status</th>
                    <th>Period</th>
                    <th>Skapad</th>
                    <th>Åtgärder</th>
                  </tr>
                </thead>
                <tbody>
                  {filteredRapporter.map((rapport) => (
                    <tr key={rapport.id}>
                      <td className="fw-bold">{rapport.titel}</td>
                      <td>{getTypBadge(rapport.typ)}</td>
                      <td>{rapport.forfattare}</td>
                      <td>{getStatusBadge(rapport.status)}</td>
                      <td>{rapport.period}</td>
                      <td>{bostadsplanAPI.formatDate(rapport.skapad_datum)}</td>
                      <td>
                        <Button 
                          variant="outline-primary" 
                          size="sm" 
                          className="me-2"
                          onClick={() => handleShowDetails(rapport)}
                        >
                          <i className="fas fa-eye"></i>
                        </Button>
                        <Button variant="outline-success" size="sm" className="me-2">
                          <i className="fas fa-download"></i>
                        </Button>
                        <Button variant="outline-secondary" size="sm">
                          <i className="fas fa-edit"></i>
                        </Button>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </Table>
              
              {filteredRapporter.length === 0 && (
                <div className="text-center p-4 text-muted">
                  <i className="fas fa-file-alt fa-3x mb-3"></i>
                  <p>Inga rapporter hittades för vald filtrering</p>
                </div>
              )}
            </Card.Body>
          </Card>
        </Col>
      </Row>

      {/* Rapport detalj modal */}
      <Modal show={showModal} onHide={handleCloseModal} size="lg">
        <Modal.Header closeButton>
          <Modal.Title>
            {selectedRapport?.titel}
          </Modal.Title>
        </Modal.Header>
        <Modal.Body>
          {selectedRapport && (
            <div>
              <Row className="mb-3">
                <Col md={6}>
                  <strong>Typ:</strong> {getTypBadge(selectedRapport.typ)}
                </Col>
                <Col md={6}>
                  <strong>Status:</strong> {getStatusBadge(selectedRapport.status)}
                </Col>
              </Row>
              
              <Row className="mb-3">
                <Col md={6}>
                  <strong>Författare:</strong> {selectedRapport.forfattare}
                </Col>
                <Col md={6}>
                  <strong>Period:</strong> {selectedRapport.period}
                </Col>
              </Row>
              
              <Row className="mb-3">
                <Col md={6}>
                  <strong>Skapad:</strong> {bostadsplanAPI.formatDate(selectedRapport.skapad_datum)}
                </Col>
                <Col md={6}>
                  <strong>Senast ändrad:</strong> {bostadsplanAPI.formatDate(selectedRapport.andrad_datum)}
                </Col>
              </Row>
              
              {selectedRapport.beskrivning && (
                <Row className="mb-3">
                  <Col>
                    <strong>Beskrivning:</strong>
                    <p className="mt-2">{selectedRapport.beskrivning}</p>
                  </Col>
                </Row>
              )}
              
              {selectedRapport.nyckeltal && (
                <Row className="mb-3">
                  <Col>
                    <strong>Nyckeltal i rapporten:</strong>
                    <ul className="mt-2">
                      <li>Färdigställda bostäder: {selectedRapport.nyckeltal.fardigstallda || 'N/A'}</li>
                      <li>Påbörjade bostäder: {selectedRapport.nyckeltal.paborjade || 'N/A'}</li>
                      <li>Beviljade bygglov: {selectedRapport.nyckeltal.bygglov || 'N/A'}</li>
                      <li>Måluppfyllelse: {selectedRapport.nyckeltal.maluppfyllelse || 'N/A'}%</li>
                    </ul>
                  </Col>
                </Row>
              )}
            </div>
          )}
        </Modal.Body>
        <Modal.Footer>
          <Button variant="success" className="me-2">
            <i className="fas fa-download me-2"></i>
            Ladda ner
          </Button>
          <Button variant="primary" className="me-2">
            <i className="fas fa-edit me-2"></i>
            Redigera
          </Button>
          <Button variant="secondary" onClick={handleCloseModal}>
            Stäng
          </Button>
        </Modal.Footer>
      </Modal>
    </Container>
  );
}

export default Rapporter;