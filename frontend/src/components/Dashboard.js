// Huvuddashboard för bostadsförsörjningsplan

import React, { useState, useEffect } from 'react';
import { Container, Row, Col, Card, ProgressBar, Alert, Spinner } from 'react-bootstrap';
import bostadsplanAPI from '../services/api';

function Dashboard() {
  const [nyckeltal, setNyckeltal] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const fetchNyckeltal = async () => {
      try {
        setLoading(true);
        const data = await bostadsplanAPI.getNyckeltal();
        setNyckeltal(data);
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    };

    fetchNyckeltal();
  }, []);

  if (loading) {
    return (
      <Container className="mt-4">
        <div className="text-center">
          <Spinner animation="border" variant="primary" />
          <p className="mt-2">Laddar nyckeltal...</p>
        </div>
      </Container>
    );
  }

  if (error) {
    return (
      <Container className="mt-4">
        <Alert variant="danger">
          <Alert.Heading>Fel vid laddning av data</Alert.Heading>
          <p>{error}</p>
        </Alert>
      </Container>
    );
  }

  const calculateProgress = (current, target) => {
    return Math.min((current / target) * 100, 100);
  };

  const getProgressVariant = (percentage) => {
    if (percentage >= 90) return 'success';
    if (percentage >= 70) return 'warning';
    return 'danger';
  };

  return (
    <Container fluid className="mt-4">
      <Row className="mb-4">
        <Col>
          <h1 className="text-kungsbacka mb-0">Bostadsförsörjningsplan Dashboard</h1>
          <p className="text-muted">Kungsbacka kommun 2025-2029 | Period: {nyckeltal?.senaste_period}</p>
        </Col>
      </Row>

      {/* Mål 1: Tillgängliggöra fler bostäder */}
      <Row className="mb-4">
        <Col>
          <Card className="dashboard-card goal-card goal-1">
            <Card.Header className="card-header-custom">
              <i className="fas fa-home me-2"></i>
              Mål 1: Tillgängliggöra fler bostäder i hållbar takt
            </Card.Header>
            <Card.Body>
              <Row>
                <Col md={6}>
                  <div className="mb-3">
                    <h2 className="stat-number">{nyckeltal?.mal_1?.planerade_bostader || 0}</h2>
                    <p className="stat-label">Planerade bostäder</p>
                    <div className="d-flex justify-content-between small text-muted">
                      <span>Årsmål: {nyckeltal?.mal_1?.mal_per_ar || 500}</span>
                      <span>{calculateProgress(nyckeltal?.mal_1?.planerade_bostader, nyckeltal?.mal_1?.mal_per_ar).toFixed(1)}%</span>
                    </div>
                    <ProgressBar
                      now={calculateProgress(nyckeltal?.mal_1?.planerade_bostader, nyckeltal?.mal_1?.mal_per_ar)}
                      variant={getProgressVariant(calculateProgress(nyckeltal?.mal_1?.planerade_bostader, nyckeltal?.mal_1?.mal_per_ar))}
                      className="progress-custom"
                    />
                  </div>
                </Col>
                <Col md={6}>
                  <div className="mb-3">
                    <h3 className="stat-number">{nyckeltal?.mal_1?.inventerade_lokaler || 0}</h3>
                    <p className="stat-label">Inventerade lokaler</p>
                    <small className="text-muted">Potentiella ombyggnationer till bostäder</small>
                  </div>
                </Col>
              </Row>
            </Card.Body>
          </Card>
        </Col>
      </Row>

      {/* Mål 2: Unga och äldre får lämplig bostad */}
      <Row className="mb-4">
        <Col>
          <Card className="dashboard-card goal-card goal-2">
            <Card.Header className="card-header-custom">
              <i className="fas fa-users me-2"></i>
              Mål 2: Unga och äldre får tillgång till lämplig bostad
            </Card.Header>
            <Card.Body>
              <Row>
                <Col md={3}>
                  <div className="text-center">
                    <h4 className="stat-number text-success">{nyckeltal?.mal_2?.nya_hyresratter || 0}</h4>
                    <p className="stat-label">Nya hyresrätter</p>
                  </div>
                </Col>
                <Col md={3}>
                  <div className="text-center">
                    <h4 className="stat-number text-info">{nyckeltal?.mal_2?.nya_bostadsratter || 0}</h4>
                    <p className="stat-label">Nya bostadsrätter</p>
                  </div>
                </Col>
                <Col md={3}>
                  <div className="text-center">
                    <h4 className="stat-number text-warning">{nyckeltal?.mal_2?.seniorvanliga_bostader || 0}</h4>
                    <p className="stat-label">Seniorvänliga bostäder</p>
                  </div>
                </Col>
                <Col md={3}>
                  <div className="text-center">
                    <h4 className="stat-number">{nyckeltal?.mal_2?.kotid_allmanytta || 'N/A'}</h4>
                    <p className="stat-label">Kötid allmännytta (år)</p>
                  </div>
                </Col>
              </Row>
            </Card.Body>
          </Card>
        </Col>
      </Row>

      {/* Mål 3: Social sammanhållning */}
      <Row className="mb-4">
        <Col>
          <Card className="dashboard-card goal-card goal-3">
            <Card.Header className="card-header-custom">
              <i className="fas fa-heart me-2"></i>
              Mål 3: Främja god social sammanhållning
            </Card.Header>
            <Card.Body>
              <Row>
                <Col md={4}>
                  <div className="text-center">
                    <h4 className="stat-number text-primary">{nyckeltal?.mal_3?.stodbostadar || 0}</h4>
                    <p className="stat-label">Nya stödbostäder</p>
                  </div>
                </Col>
                <Col md={4}>
                  <div className="text-center">
                    <h4 className="stat-number text-success">{nyckeltal?.mal_3?.hemlosha_med_bostad || 0}</h4>
                    <p className="stat-label">Hemlösa som fått bostad</p>
                  </div>
                </Col>
                <Col md={4}>
                  <div className="text-center">
                    <h4 className="stat-number text-danger">{nyckeltal?.mal_3?.valdsutsatta_fortur || 0}</h4>
                    <p className="stat-label">Våldsutsatta med förtur</p>
                  </div>
                </Col>
              </Row>
            </Card.Body>
          </Card>
        </Col>
      </Row>

      {/* Snabbåtgärder */}
      <Row>
        <Col>
          <Card className="dashboard-card">
            <Card.Header className="card-header-custom">
              <i className="fas fa-tools me-2"></i>
              Snabbåtgärder
            </Card.Header>
            <Card.Body>
              <Row>
                <Col md={3} className="text-center mb-2">
                  <button className="btn btn-outline-kungsbacka w-100">
                    <i className="fas fa-plus me-1"></i>
                    Lägg till detaljplan
                  </button>
                </Col>
                <Col md={3} className="text-center mb-2">
                  <button className="btn btn-outline-kungsbacka w-100">
                    <i className="fas fa-search me-1"></i>
                    Inventera lokaler
                  </button>
                </Col>
                <Col md={3} className="text-center mb-2">
                  <button className="btn btn-outline-kungsbacka w-100">
                    <i className="fas fa-chart-bar me-1"></i>
                    Generera rapport
                  </button>
                </Col>
                <Col md={3} className="text-center mb-2">
                  <button className="btn btn-kungsbacka w-100">
                    <i className="fas fa-sync me-1"></i>
                    Uppdatera data
                  </button>
                </Col>
              </Row>
            </Card.Body>
          </Card>
        </Col>
      </Row>
    </Container>
  );
}

export default Dashboard;