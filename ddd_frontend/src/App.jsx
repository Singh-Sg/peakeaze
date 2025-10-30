import { BrowserRouter, Routes, Route } from 'react-router-dom';
import Navbar from './components/Navbar';
import InvoicesPage from './pages/InvoicePage';
import PaymentsPage from './pages/PaymentPage';
import './App.css';

function App() {
  return (
    <BrowserRouter>
      <Navbar />
      <div className="main-content">
        <Routes>
          <Route path="/invoices" element={<InvoicesPage />} />
          <Route path="/payments" element={<PaymentsPage />} />
        </Routes>
      </div>
    </BrowserRouter>
  );
}

export default App;
