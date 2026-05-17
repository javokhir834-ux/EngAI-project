import axios from 'axios'

const api = axios.create({
  baseURL: '/api',
  timeout: 30000,
})

// Har bir requestga token qo'shish
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('engai_token')
  if (token) config.headers.Authorization = `Bearer ${token}`
  return config
})

// 401 bo'lsa login sahifasiga yo'naltirish
api.interceptors.response.use(
  (res) => res,
  (err) => {
    if (err.response?.status === 401) {
      localStorage.removeItem('engai_token')
      localStorage.removeItem('engai_user')
      window.location.href = '/login'
    }
    return Promise.reject(err)
  }
)

export default api

// ── Auth ──────────────────────────────────────────────
export const authApi = {
  register: (data) => api.post('/auth/register', data),
  login:    (data) => api.post('/auth/login', data),
  me:       ()     => api.get('/auth/me'),
  logout:   ()     => api.post('/auth/logout'),
  refresh:  ()     => api.post('/auth/refresh'),
}

// ── AI ────────────────────────────────────────────────
export const aiApi = {
  chat:      (data) => api.post('/ai/chat', data),
  analyze:   (data) => api.post('/ai/analyze', data),
  calculate: (data) => api.post('/ai/calculate', data),
  history:   (params) => api.get('/ai/history', { params }),
  models:    ()     => api.get('/ai/models'),
}

// ── Loyihalar ─────────────────────────────────────────
export const projectsApi = {
  list:   ()         => api.get('/projects/'),
  create: (data)     => api.post('/projects/', data),
  get:    (id)       => api.get(`/projects/${id}`),
  update: (id, data) => api.patch(`/projects/${id}`, data),
  delete: (id)       => api.delete(`/projects/${id}`),
}
