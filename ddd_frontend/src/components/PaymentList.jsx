import { useEffect, useState } from 'react';
import { getPayments, deletePayment, updatePayment } from '../api/paymentApi';
import './Table.css';
import './Form.css';
import InvoiceList from "./InvoiceList";

export default function PaymentList() {
  const [payments, setPayments] = useState([]);
  const [editing, setEditing] = useState(null);
  const [editForm, setEditForm] = useState({
    invoice_number: '',
    amount: '',
    reference: '',
  });

  const loadPayments = async () => {
    const data = await getPayments();
    setPayments(data);
  };

  useEffect(() => {
    loadPayments();
  }, []);

  const handleDelete = async (reference) => {
    await deletePayment(reference);
    loadPayments();
  };

  const handleEditClick = (payment) => {
    setEditing(payment.reference);
    setEditForm({
      invoice_number: payment.invoice_number,
      amount: payment.amount,
      reference: payment.reference,
    });
  };

  const handleEditChange = (e) => {
    const { name, value } = e.target;
    setEditForm((prev) => ({ ...prev, [name]: value }));
  };

  const handleUpdate = async (reference) => {
    const dataToSend = {
      ...editForm,
      amount: parseFloat(editForm.amount) || 0,
    };
    await updatePayment(reference, dataToSend);
    setEditing(null);
    loadPayments();
  };

  const handleCancel = () => setEditing(null);

  return (
    <>
      <div className="table-container">
        <h3>Payments</h3>
        <table>
          <thead>
            <tr>
              <th>Invoice ID</th>
              <th>Amount Paid</th>
              <th>Reference</th>
              <th>Actions</th>
            </tr>
          </thead>
          <tbody>
            {payments.map((pay) => (
              <tr key={pay.reference}>
                {editing === pay.reference ? (
                  <>
                    <td>
                      <input
                        name="invoice_number"
                        value={editForm.invoice_number}
                        onChange={handleEditChange}
                        required
                      />
                    </td>
                    <td>
                      <input
                        name="amount"
                        type="number"
                        value={editForm.amount}
                        onChange={handleEditChange}
                        required
                      />
                    </td>
                    <td>
                      <input
                        name="reference"
                        value={editForm.reference}
                        onChange={handleEditChange}
                        required
                      />
                    </td>
                    <td>
                      <button
                        onClick={() => handleUpdate(pay.reference)}
                        className="update-btn"
                      >
                        Save
                      </button>
                      <button onClick={handleCancel} className="cancel-btn">
                        Cancel
                      </button>
                    </td>
                  </>
                ) : (
                  <>
                    <td>{pay.invoice_number}</td>
                    <td>{pay.amount}</td>
                    <td>{pay.reference}</td>
                    <td>
                      <button
                        onClick={() => handleEditClick(pay)}
                        className="edit-btn"
                      >
                        Edit
                      </button>
                      <button
                        onClick={() => handleDelete(pay.reference)}
                        className="delete-btn"
                      >
                        Delete
                      </button>
                    </td>
                  </>
                )}
              </tr>
            ))}
          </tbody>
        </table>
      </div>
      <InvoiceList />
    </>
  );
}
