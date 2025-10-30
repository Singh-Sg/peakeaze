import PaymentForm from '../components/PaymentForm';
import PaymentList from '../components/PaymentList';

export default function PaymentsPage() {
  return (
    <div className="page-container">
      <h1>Manage Payments</h1>
      <PaymentForm onSuccess={() => window.location.reload()} />
      <PaymentList />
    </div>
  );
}
