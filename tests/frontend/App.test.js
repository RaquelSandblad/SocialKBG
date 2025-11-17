// Tester för frontend komponenter

import { render, screen, waitFor } from '@testing-library/react';
import { BrowserRouter } from 'react-router-dom';
import App from '../App';

// Mock API calls
jest.mock('../services/api', () => ({
  getNyckeltal: jest.fn().mockResolvedValue({
    senaste_period: "2025-11",
    mal_1: {
      planerade_bostader: 465,
      mal_per_ar: 500,
      inventerade_lokaler: 4
    },
    mal_2: {
      nya_hyresratter: 45,
      nya_bostadsratter: 23,
      seniorvanliga_bostader: 12,
      kotid_allmanytta: 6.3
    },
    mal_3: {
      stodbostadar: 3,
      hemlosha_med_bostad: 2,
      valdsutsatta_fortur: 1
    }
  }),
  getDetaljplaner: jest.fn().mockResolvedValue([]),
  getTommaLokaler: jest.fn().mockResolvedValue([]),
  getTrendData: jest.fn().mockResolvedValue([]),
  getRapporter: jest.fn().mockResolvedValue([])
}));

// Wrapper för React Router
const AppWrapper = ({ children }) => (
  <BrowserRouter>
    {children}
  </BrowserRouter>
);

describe('Bostadsförsörjningsplan Dashboard', () => {
  
  test('renderar huvudapplikationen', () => {
    render(
      <AppWrapper>
        <App />
      </AppWrapper>
    );
    
    // Kontrollera att navigationen renderas
    expect(screen.getByText(/bostadsförsörjningsplan/i)).toBeInTheDocument();
  });
  
  test('navigering fungerar', async () => {
    render(
      <AppWrapper>
        <App />
      </AppWrapper>
    );
    
    // Testa att startsidan laddas
    await waitFor(() => {
      expect(screen.getByText(/dashboard/i)).toBeInTheDocument();
    });
  });

});

// Test för enskilda komponenter kan läggas till här
describe('Komponenttester', () => {
  
  test('placeholder för framtida tester', () => {
    expect(true).toBe(true);
  });
  
});