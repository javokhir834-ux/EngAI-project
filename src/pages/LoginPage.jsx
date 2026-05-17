import { useState } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import { useAuth } from '../AuthContext'
import { Cpu, Eye, EyeOff } from 'lucide-react'

export default function LoginPage() {
  const { login } = useAuth()
  const navigate  = useNavigate()
  const [form, setForm]     = useState({ email: '', password: '' })
  const [error, setError]   = useState('')
  const [loading, setLoading] = useState(false)
  const [showPw, setShowPw] = useState(false)

  const handle = async (e) => {
    e.preventDefault()
    setError('')
    setLoading(true)
    try {
      await login(form.email, form.password)
      navigate('/')
    } catch (err) {
      setError(err.response?.data?.detail || 'Login xatosi')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="min-h-screen bg-eng-bg flex items-center justify-center p-4">

      {/* Background glow */}
      <div className="fixed top-0 left-1/2 -translate-x-1/2 w-[600px] h-[300px] bg-eng-accent/5 blur-[100px] rounded-full pointer-events-none" />

      <div className="w-full max-w-sm animate-slide-up">

        {/* Logo */}
        <div className="text-center mb-10">
          <div className="inline-flex items-center justify-center w-12 h-12 rounded-xl bg-eng-accent/10 border border-eng-accent/20 mb-4">
            <Cpu size={22} className="text-eng-accent" />
          </div>
          <h1 className="font-display text-2xl font-bold text-eng-text">EngAI</h1>
          <p className="text-eng-muted text-sm mt-1">Muhandislik AI platformasi</p>
        </div>

        {/* Form */}
        <form onSubmit={handle} className="space-y-4">
          <div>
            <label className="block text-xs font-mono text-eng-sub mb-1.5 uppercase tracking-wider">Email</label>
            <input
              type="email" required
              value={form.email}
              onChange={e => setForm(f => ({ ...f, email: e.target.value }))}
              placeholder="siz@example.com"
              className="w-full bg-eng-surface border border-eng-border rounded-lg px-4 py-3 text-sm text-eng-text placeholder-eng-muted focus:outline-none focus:border-eng-accent transition-colors"
            />
          </div>

          <div>
            <label className="block text-xs font-mono text-eng-sub mb-1.5 uppercase tracking-wider">Parol</label>
            <div className="relative">
              <input
                type={showPw ? 'text' : 'password'} required
                value={form.password}
                onChange={e => setForm(f => ({ ...f, password: e.target.value }))}
                placeholder="••••••••"
                className="w-full bg-eng-surface border border-eng-border rounded-lg px-4 py-3 pr-11 text-sm text-eng-text placeholder-eng-muted focus:outline-none focus:border-eng-accent transition-colors"
              />
              <button type="button" onClick={() => setShowPw(s => !s)}
                className="absolute right-3 top-1/2 -translate-y-1/2 text-eng-muted hover:text-eng-sub">
                {showPw ? <EyeOff size={16} /> : <Eye size={16} />}
              </button>
            </div>
          </div>

          {error && (
            <div className="bg-red-500/10 border border-red-500/20 rounded-lg px-4 py-3 text-red-400 text-sm">
              {error}
            </div>
          )}

          <button type="submit" disabled={loading}
            className="w-full bg-eng-accent text-eng-bg font-display font-bold py-3 rounded-lg text-sm hover:bg-eng-accent/90 transition-all disabled:opacity-50 disabled:cursor-not-allowed mt-2">
            {loading ? 'Kirish...' : 'Kirish →'}
          </button>
        </form>

        <p className="text-center text-eng-muted text-sm mt-6">
          Akkaunt yo'qmi?{' '}
          <Link to="/register" className="text-eng-accent hover:underline">Ro'yxatdan o'ting</Link>
        </p>
      </div>
    </div>
  )
}
