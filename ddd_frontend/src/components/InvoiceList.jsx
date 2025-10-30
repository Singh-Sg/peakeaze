import { useEffect, useState } from 'react';
import { getInvoices, deleteInvoice, updateInvoice } from '../api/invoiceApi';
import './Table.css';
import './Form.css';

export default function InvoiceList() {
  const [invoices, setInvoices] = useState([]);
  const [editing, setEditing] = useState(null);
  const [editForm, setEditForm] = useState({
    invoice_number: '',
    client_name: '',
    currency: '',
    tax_rate: '',
    items: [{ description: '', quantity: '', unit_price: '' }],
  });

  const loadInvoices = async () => {
    const data = await getInvoices();
    setInvoices(data);
  };

  useEffect(() => {
    loadInvoices();
  }, []);

  const handleDelete = async (invoice_number) => {
    await deleteInvoice(invoice_number);
    loadInvoices();
  };

  const handleEditClick = (invoice) => {
    setEditing(invoice.invoice_number);

    // ensure items array exists
    setEditForm({
      invoice_number: invoice.invoice_number || '',
      client_name: invoice.client_name || '',
      currency: invoice.currency || '',
      tax_rate: invoice.tax_rate || '',
      items:
        invoice.items && invoice.items.length > 0
          ? invoice.items
          : [{ description: '', quantity: '', unit_price: '' }],
    });
  };

  const handleEditChange = (e) => {
    const { name, value } = e.target;
    setEditForm((prev) => ({ ...prev, [name]: value }));
  };

  const handleItemChange = (e, index) => {
    const { name, value } = e.target;
    const newItems = [...editForm.items];
    newItems[index][name] = value;
    setEditForm((prev) => ({ ...prev, items: newItems }));
  };

  const handleUpdate = async (invoice_number) => {
    const dataToSend = {
      ...editForm,
      tax_rate: parseFloat(editForm.tax_rate) || 0,
      items: editForm.items.map((item) => ({
        ...item,
        quantity: parseFloat(item.quantity) || 0,
        unit_price: parseFloat(item.unit_price) || 0,
      })),
    };

    await updateInvoice(invoice_number, dataToSend);
    setEditing(null);
    loadInvoices();
  };

  const handleCancel = () => setEditing(null);

  return (
    <div className="table-container">
      <h3>Invoices</h3>
      <table>
        <thead>
          <tr>
            <th>Invoice</th>
            <th>Client</th>
            <th>Currency</th>
            <th>Total</th>
            <th>Paid</th>
            <th>Remaining</th>
            <th>Status</th>
            <th>Actions</th>
          </tr>
        </thead>

        <tbody>
          {invoices.map((inv) => (
            <tr key={inv.invoice_number}>
              {editing === inv.invoice_number ? (
                <td colSpan="6">
                  <form
                    className="form"
                    onSubmit={(e) => {
                      e.preventDefault();
                      handleUpdate(inv.invoice_number);
                    }}
                  >
                    <h4>Edit Invoice</h4>
                    <input
                      name="invoice_number"
                      placeholder="Invoice Number"
                      value={editForm.invoice_number}
                      onChange={handleEditChange}
                      required
                    />
                    <input
                      name="client_name"
                      placeholder="Client Name"
                      value={editForm.client_name}
                      onChange={handleEditChange}
                      required
                    />
                    <input
                      name="currency"
                      placeholder="Currency"
                      value={editForm.currency}
                      onChange={handleEditChange}
                      required
                    />
                    <input
                      name="tax_rate"
                      placeholder="Tax %"
                      type="number"
                      value={editForm.tax_rate}
                      onChange={handleEditChange}
                      required
                    />

                    {/* Item Fields */}
                    <h4>Item</h4>
                    <input
                      name="description"
                      placeholder="Description"
                      value={editForm.items[0]?.description || ''}
                      onChange={(e) => handleItemChange(e, 0)}
                      required
                    />
                    <input
                      name="quantity"
                      placeholder="Quantity"
                      type="number"
                      value={editForm.items[0]?.quantity || ''}
                      onChange={(e) => handleItemChange(e, 0)}
                      required
                    />
                    <input
                      name="unit_price"
                      placeholder="Unit Price"
                      type="number"
                      value={editForm.items[0]?.unit_price || ''}
                      onChange={(e) => handleItemChange(e, 0)}
                      required
                    />

                    <div className="form-actions">
                      <button type="submit" className="update-btn">
                        Save
                      </button>
                      <button
                        type="button"
                        onClick={handleCancel}
                        className="cancel-btn"
                      >
                        Cancel
                      </button>
                    </div>
                  </form>
                </td>
              ) : (
                <>
                  <td>{inv.invoice_number}</td>
                  <td>{inv.client_name}</td>
                  <td>{inv.currency}</td>
                  <td>{inv.total_amount}</td>
                  <td>{inv.total_amount-inv.remaining_amount}</td>
                  <td>{inv.remaining_amount}</td>
                  <td>{inv.status}</td>
                  <td>
                    <div className='btn-container'>
                    <button
                      onClick={() => handleEditClick(inv)}
                      className="edit-btn"
                    >
                      Edit
                    </button>
                    <button
                      onClick={() => handleDelete(inv.invoice_number)}
                      className="delete-btn"
                    >
                      Delete
                    </button>
                    </div>
                  </td>
                </>
              )}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
