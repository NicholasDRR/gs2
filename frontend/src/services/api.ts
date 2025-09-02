import axios from "axios";

const API_BASE_URL = process.env.REACT_APP_API_URL || "http://localhost:8002";

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    "Content-Type": "application/json",
  },
});

// Interceptor para adicionar token de autenticação
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem("access_token");
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Interceptor para tratamento de erros
api.interceptors.response.use(
  (response) => response,
  (error) => {
    // Não redirecionar automaticamente para login
    // Deixar o componente lidar com o erro
    return Promise.reject(error);
  }
);

export default api;
