import axios from 'axios';

const axiosClient = axios.create({
  baseURL: 'http://localhost:8000/api', // 🔗 your backe/nd URL here
});

axiosClient.interceptors.response.use(
  response => response.data,
  error => Promise.reject(error.response?.data || error.message)
);

export default axiosClient;
