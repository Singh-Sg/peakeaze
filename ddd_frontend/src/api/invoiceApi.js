import axiosClient from './axiosClient';

export const getInvoices = () => axiosClient.get('/invoices/invoices');
export const getInvoice = (id) => axiosClient.get(`/invoices/${id}`);
export const createInvoice = (data) => axiosClient.post('/invoices/create/invoice/', data);
export const updateInvoice = (id, data) => axiosClient.put(`/invoices/${id}/`, data);
export const deleteInvoice = (id) => axiosClient.delete(`/invoices/${id}/`);
