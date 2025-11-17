// Huvudkomponent för React-applikationen

import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import 'bootstrap/dist/css/bootstrap.min.css';
import '@fortawesome/fontawesome-free/css/all.min.css';

// Komponenter
import Navigation from './components/Navigation';
import Dashboard from './components/Dashboard';
import DetaljplanerView from './components/DetaljplanerView';
import TommaLokaler from './components/TommaLokaler';
import Rapporter from './components/Rapporter';
import TrendAnalys from './components/TrendAnalys';

// Stilar
import './App.css';

function App() {
  return (
    <Router>
      <div className="App">
        <Navigation />
        <main className="container-fluid mt-4">
          <Routes>
            <Route path="/" element={<Dashboard />} />
            <Route path="/detaljplaner" element={<DetaljplanerView />} />
            <Route path="/tomma-lokaler" element={<TommaLokaler />} />
            <Route path="/rapporter" element={<Rapporter />} />
            <Route path="/trender" element={<TrendAnalys />} />
          </Routes>
        </main>
      </div>
    </Router>
  );
}

export default App;