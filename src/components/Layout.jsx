import { Outlet, NavLink, useNavigate } from 'react-router-dom'
import { useAuth } from '../AuthContext'
import { LayoutDashboard, MessageSquare, FolderKanban, LogOut, Cpu } from 'lucide-react'

const navItems = [
  { to: '/',         icon: LayoutDashboard, label: 'Dashboard' },
  { to: '/chat',     icon: MessageSquare,   label: 'AI Chat'   },
  { to: '/projects', icon: FolderKanban,    label: 'Loyihalar' },
]

export default function Layout() {
  const { user, logout } = useAuth()
  const navigate = useNavigate()

  const handleLogout = async () => {
    await logout()
    navigate('/login')
  }

  return (
    <div className="flex min-h-screen bg-eng-bg">

      {/* ── Sidebar ───────────────────────────────── */}
      <aside className="w-60 flex flex-col border-r border-eng-border bg-eng-surface">

        {/* Logo */}
        <div className="px-6 py-6 border-b border-eng-border">
          <div className="flex items-center gap-2.5">
            <div className="w-8 h-8 rounded-lg bg-eng-accent flex items-center justify-center">
              <Cpu size={16} className="text-eng-bg" strokeWidth={2.5} />
            </div>
            <span className="font-display font-800 text-lg text-eng-text tracking-tight">EngAI</span>
          </div>
          <p className="text-eng-muted text-xs mt-1 font-mono">v0.6.0</p>
        </div>

        {/* Nav */}
        <nav className="flex-1 p-3 space-y-1">
          {navItems.map(({ to, icon: Icon, label }) => (
            <NavLink
              key={to}
              to={to}
              end={to === '/'}
              className={({ isActive }) =>
                `flex items-center gap-3 px-3 py-2.5 rounded-lg text-sm font-body transition-all duration-200 ${
                  isActive
                    ? 'bg-eng-accent/10 text-eng-accent border border-eng-accent/20'
                    : 'text-eng-sub hover:text-eng-text hover:bg-white/5'
                }`
              }
            >
              <Icon size={16} strokeWidth={1.8} />
              {label}
            </NavLink>
          ))}
        </nav>

        {/* User */}
        <div className="p-3 border-t border-eng-border">
          <div className="px-3 py-2 mb-1">
            <p className="text-eng-text text-sm font-medium truncate">{user?.name}</p>
            <p className="text-eng-muted text-xs truncate">{user?.email}</p>
          </div>
          <button
            onClick={handleLogout}
            className="flex items-center gap-3 w-full px-3 py-2 rounded-lg text-sm text-eng-muted hover:text-red-400 hover:bg-red-400/5 transition-all"
          >
            <LogOut size={15} strokeWidth={1.8} />
            Chiqish
          </button>
        </div>
      </aside>

      {/* ── Main ─────────────────────────────────── */}
      <main className="flex-1 overflow-auto">
        <Outlet />
      </main>
    </div>
  )
}
