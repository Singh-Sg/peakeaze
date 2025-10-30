import { useState } from 'react';
import { createInvoice } from '../api/invoiceApi';
import './Form.css';

export default function InvoiceForm({ onSuccess }) {
  const [form, setForm] = useState({
    invoice_number: "",
    client_name: "",
    currency: "",
    tax_rate: "",
    items: [{ description: "", quantity: "", unit_price: "" }],
  });

  const handleChange = (e) => {
    const { name, value } = e.target;
    setForm((prev) => ({
      ...prev,
      [name]: value,
    }));
  };

  // handle changes for items (like description, quantity, etc.)
  const handleItemChange = (e, index) => {
    const { name, value } = e.target;
    const newItems = [...form.items];
    newItems[index][name] = value;
    setForm((prev) => ({
      ...prev,
      items: newItems,
    }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    const dataToSend = {
      ...form,
      tax_rate: parseFloat(form.tax_rate) || 0,
      items: form.items.map((item) => ({
        ...item,
        quantity: parseFloat(item.quantity) || 0,
        unit_price: parseFloat(item.unit_price) || 0,
      })),
    };
    console.log("Data being sent:", dataToSend);

    await createInvoice(dataToSend);
    onSuccess();
  };

  return (
    <form className="form" onSubmit={handleSubmit}>
      <h3>Create Invoice</h3>
      <input
        name="invoice_number"
        placeholder="Invoice Number"
        value={form.invoice_number}
        onChange={handleChange}
        required
      />
      <input
        name="client_name"
        placeholder="Client Name"
        value={form.client_name}
        onChange={handleChange}
        required
      />
      <input
        name="currency"
        placeholder="Currency"
        value={form.currency}
        onChange={handleChange}
        required
      />
      <input
        name="tax_rate"
        placeholder="Tax %"
        type="number"
        value={form.tax_rate}
        onChange={handleChange}
        required
      />

      {/* Item Fields */}
      <h4>Item</h4>
      <input
        name="description"
        placeholder="Description"
        value={form.items[0].description}
        onChange={(e) => handleItemChange(e, 0)}
        required
      />
      <input
        name="quantity"
        placeholder="Quantity"
        type="number"
        value={form.items[0].quantity}
        onChange={(e) => handleItemChange(e, 0)}
        required
      />
      <input
        name="unit_price"
        placeholder="Unit Price"
        type="number"
        value={form.items[0].unit_price}
        onChange={(e) => handleItemChange(e, 0)}
        required
      />

      <button type="submit">Create</button>
    </form>
  );
}
