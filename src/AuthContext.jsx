import { createContext, useContext, useState, useEffect } from 'react'
import { authApi } from './api'

const AuthContext = createContext(null)

export function AuthProvider({ children }) {
  const [user, setUser]       = useState(null)
  const [loading, setLoading] = useState(true)

  // Sahifa ochilganda tokenni tekshirish
  useEffect(() => {
    const token = localStorage.getItem('engai_token')
    if (token) {
      authApi.me()
        .then(res => setUser(res.data))
        .catch(() => {
          localStorage.removeItem('engai_token')
          localStorage.removeItem('engai_user')
        })
        .finally(() => setLoading(false))
    } else {
      setLoading(false)
    }
  }, [])

  const login = async (email, password) => {
    const res = await authApi.login({ email, password })
    localStorage.setItem('engai_token', res.data.access_token)
    setUser({ id: res.data.user_id, email: res.data.email, name: res.data.name })
    return res.data
  }

  const register = async (name, email, password) => {
    const res = await authApi.register({ name, email, password })
    localStorage.setItem('engai_token', res.data.access_token)
    setUser({ id: res.data.user_id, email: res.data.email, name: res.data.name })
    return res.data
  }

  const logout = async () => {
    try { await authApi.logout() } catch {}
    localStorage.removeItem('engai_token')
    localStorage.removeItem('engai_user')
    setUser(null)
  }

  return (
    <AuthContext.Provider value={{ user, loading, login, register, logout }}>
      {children}
    </AuthContext.Provider>
  )
}

export const useAuth = () => useContext(AuthContext)
