import { Routes, Route, Navigate } from 'react-router-dom'
import { useAuth } from './AuthContext'
import LoginPage    from './pages/LoginPage'
import RegisterPage from './pages/RegisterPage'
import DashboardPage from './pages/DashboardPage'
import ChatPage     from './pages/ChatPage'
import ProjectsPage from './pages/ProjectsPage'
import Layout       from './components/Layout'

function PrivateRoute({ children }) {
  const { user, loading } = useAuth()
  if (loading) return (
    <div className="flex items-center justify-center min-h-screen bg-eng-bg">
      <div className="text-eng-accent font-mono text-sm animate-pulse">EngAI yuklanmoqda...</div>
    </div>
  )
  return user ? children : <Navigate to="/login" replace />
}

export default function App() {
  return (
    <Routes>
      <Route path="/login"    element={<LoginPage />} />
      <Route path="/register" element={<RegisterPage />} />
      <Route path="/" element={
        <PrivateRoute>
          <Layout />
        </PrivateRoute>
      }>
        <Route index          element={<DashboardPage />} />
        <Route path="chat"    element={<ChatPage />} />
        <Route path="projects" element={<ProjectsPage />} />
      </Route>
    </Routes>
  )
}
