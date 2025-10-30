import InvoiceForm from '../components/InvoiceForm';
import InvoiceList from '../components/InvoiceList';

export default function InvoicesPage() {
  return (
    <div className="page-container">
      <h1 style={{ color: "black" }}>Manage Invoices</h1>
      <InvoiceForm onSuccess={() => window.location.reload()} />
      <InvoiceList />
    </div>
  );
}
