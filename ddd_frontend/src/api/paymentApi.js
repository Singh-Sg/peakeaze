import axiosClient from './axiosClient';

export const getPayments = () => axiosClient.get('/payments/all/payments/');
export const createPayment = (data) => axiosClient.post('/payments/create/payment/', data);
export const updatePayment = (id, data) => axiosClient.put(`/payments/${id}`, data);
export const deletePayment = (id) => axiosClient.delete(`/payments/${id}/`);
