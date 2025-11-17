// Navigation-komponent för bostadsförsörjningsplan dashboard

import React from 'react';
import { Navbar, Nav, Container } from 'react-bootstrap';
import { LinkContainer } from 'react-router-bootstrap';

function Navigation() {
  return (
    <Navbar bg="white" expand="lg" className="shadow-sm">
      <Container fluid>
        <LinkContainer to="/">
          <Navbar.Brand className="fw-bold text-kungsbacka">
            <i className="fas fa-home me-2"></i>
            Bostadsförsörjningsplan Dashboard
          </Navbar.Brand>
        </LinkContainer>
        
        <Navbar.Toggle aria-controls="basic-navbar-nav" />
        <Navbar.Collapse id="basic-navbar-nav">
          <Nav className="me-auto">
            <LinkContainer to="/">
              <Nav.Link>
                <i className="fas fa-tachometer-alt me-1"></i>
                Dashboard
              </Nav.Link>
            </LinkContainer>
            
            <LinkContainer to="/detaljplaner">
              <Nav.Link>
                <i className="fas fa-map me-1"></i>
                Detaljplaner
              </Nav.Link>
            </LinkContainer>
            
            <LinkContainer to="/tomma-lokaler">
              <Nav.Link>
                <i className="fas fa-building me-1"></i>
                Tomma lokaler
              </Nav.Link>
            </LinkContainer>
            
            <LinkContainer to="/trender">
              <Nav.Link>
                <i className="fas fa-chart-line me-1"></i>
                Trendanalys
              </Nav.Link>
            </LinkContainer>
            
            <LinkContainer to="/rapporter">
              <Nav.Link>
                <i className="fas fa-file-alt me-1"></i>
                Rapporter
              </Nav.Link>
            </LinkContainer>
          </Nav>
          
          <Nav>
            <Nav.Link href="https://www.kungsbacka.se" target="_blank" className="text-muted">
              <i className="fas fa-external-link-alt me-1"></i>
              Kungsbacka kommun
            </Nav.Link>
          </Nav>
        </Navbar.Collapse>
      </Container>
    </Navbar>
  );
}

export default Navigation;