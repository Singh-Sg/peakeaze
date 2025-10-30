import { useState } from 'react';
import { createPayment } from '../api/paymentApi';
import './Form.css';

export default function PaymentForm({ onSuccess }) {
  const [form, setForm] = useState({ invoice_number: '', amount: '',currency:'', });

  const handleChange = e => setForm({ ...form, [e.target.name]: e.target.value });

  const handleSubmit = async e => {
    e.preventDefault();
    console.log(form,"payment data")
    await createPayment(form);
    onSuccess();
  };

  return (
    <form className="form" onSubmit={handleSubmit}>
      <h3>Create Payment</h3>
      <input name="invoice_number" placeholder="Invoice ID" onChange={handleChange} required />
      <input name="amount" placeholder="Amount" type="number" onChange={handleChange} required />
      <input name="currency" placeholder="Currency" onChange={handleChange} required  />
      <button type="submit">Create</button>
    </form>
  );
}
