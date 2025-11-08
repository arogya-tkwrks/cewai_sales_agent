import axios from 'axios'

// Backend base URL
const API_BASE_URL = 'http://localhost:8000'

// Create axios instance
const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
})

// Request interceptor – attach JWT token
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('token')
    if (token) {
      config.headers.Authorization = `Bearer ${token}`
    }
    return config
  },
  (error) => Promise.reject(error)
)

// Response interceptor – handle 401 unauthorized
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem('token')
      window.location.href = '/login'
    }
    return Promise.reject(error)
  }
)

// ---- AUTH API ----
export const authAPI = {
  signup: (userData) => api.post('/api/auth/signup', userData),
  login: (credentials) => api.post('/api/auth/login', credentials),
  getCurrentUser: () => api.get('/api/auth/me'),
}

// ---- CHAT API ----
export const chatAPI = {
  createChat: (title = 'New Chat') => api.post('/api/chats/', { title }),
  getUserChats: () => api.get('/api/chats/'),
  getChat: (chatId) => api.get(`/api/chats/${chatId}`),
  sendMessage: (message, chatId = null) =>
    api.post('/api/chats/message', { message, chat_id: chatId }),
  deleteChat: (chatId) => api.delete(`/api/chats/${chatId}`),
}

export default api
