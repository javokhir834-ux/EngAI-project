import { useState } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import { useAuth } from '../AuthContext'
import { Cpu } from 'lucide-react'

export default function RegisterPage() {
  const { register } = useAuth()
  const navigate = useNavigate()
  const [form, setForm]       = useState({ name: '', email: '', password: '' })
  const [error, setError]     = useState('')
  const [loading, setLoading] = useState(false)

  const handle = async (e) => {
    e.preventDefault()
    setError('')
    if (form.password.length < 6) { setError("Parol kamida 6 ta belgi"); return }
    setLoading(true)
    try {
      await register(form.name, form.email, form.password)
      navigate('/')
    } catch (err) {
      setError(err.response?.data?.detail || "Xato yuz berdi")
    } finally {
      setLoading(false)
    }
  }

  const field = (key, label, type = 'text', placeholder = '') => (
    <div>
      <label className="block text-xs font-mono text-eng-sub mb-1.5 uppercase tracking-wider">{label}</label>
      <input
        type={type} required
        value={form[key]}
        onChange={e => setForm(f => ({ ...f, [key]: e.target.value }))}
        placeholder={placeholder}
        className="w-full bg-eng-surface border border-eng-border rounded-lg px-4 py-3 text-sm text-eng-text placeholder-eng-muted focus:outline-none focus:border-eng-accent transition-colors"
      />
    </div>
  )

  return (
    <div className="min-h-screen bg-eng-bg flex items-center justify-center p-4">
      <div className="fixed top-0 left-1/2 -translate-x-1/2 w-[600px] h-[300px] bg-eng-accent2/5 blur-[100px] rounded-full pointer-events-none" />

      <div className="w-full max-w-sm animate-slide-up">
        <div className="text-center mb-10">
          <div className="inline-flex items-center justify-center w-12 h-12 rounded-xl bg-eng-accent/10 border border-eng-accent/20 mb-4">
            <Cpu size={22} className="text-eng-accent" />
          </div>
          <h1 className="font-display text-2xl font-bold text-eng-text">Ro'yxatdan o'tish</h1>
          <p className="text-eng-muted text-sm mt-1">EngAI platformasiga qo'shiling</p>
        </div>

        <form onSubmit={handle} className="space-y-4">
          {field('name',     'Ism',   'text',     'Sardor Valiyev')}
          {field('email',    'Email', 'email',    'siz@example.com')}
          {field('password', 'Parol', 'password', '••••••••')}

          {error && (
            <div className="bg-red-500/10 border border-red-500/20 rounded-lg px-4 py-3 text-red-400 text-sm">{error}</div>
          )}

          <button type="submit" disabled={loading}
            className="w-full bg-eng-accent text-eng-bg font-display font-bold py-3 rounded-lg text-sm hover:bg-eng-accent/90 transition-all disabled:opacity-50 mt-2">
            {loading ? 'Yaratilmoqda...' : "Akkaunt yaratish →"}
          </button>
        </form>

        <p className="text-center text-eng-muted text-sm mt-6">
          Akkaunt bormi?{' '}
          <Link to="/login" className="text-eng-accent hover:underline">Kirish</Link>
        </p>
      </div>
    </div>
  )
}
