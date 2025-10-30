import { Link } from 'react-router-dom';
import './Navbar.css';

export default function Navbar() {
  return (
    <nav className="navbar">
      <h2 className="logo">Invoice & Payment System</h2>
      <div className="nav-links">
        <Link to="/invoices">Invoices</Link>
        <Link to="/payments">Payments</Link>
      </div>
    </nav>
  );
}
