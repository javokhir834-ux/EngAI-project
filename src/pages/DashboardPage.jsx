import { useState, useEffect } from 'react'
import { Link } from 'react-router-dom'
import { useAuth } from '../AuthContext'
import { projectsApi, aiApi } from '../api'
import { MessageSquare, FolderKanban, Cpu, ArrowRight, Zap } from 'lucide-react'

const quickPrompts = [
  "Beton ustun ko'tarish quvvatini hisoblang",
  "SNiP bo'yicha yuk ko'tarish standartlari",
  "Elektr kabel kesimini hisoblash",
  "Quvur gidravlik hisob-kitob",
]

export default function DashboardPage() {
  const { user } = useAuth()
  const [projects, setProjects] = useState([])
  const [chatCount, setChatCount] = useState(0)

  useEffect(() => {
    projectsApi.list().then(r => setProjects(r.data)).catch(() => {})
    aiApi.history().then(r => setChatCount(r.data.length)).catch(() => {})
  }, [])

  const stats = [
    { label: 'Loyihalar',      value: projects.length, icon: FolderKanban, color: 'text-eng-accent'  },
    { label: 'Chat xabarlari', value: chatCount,        icon: MessageSquare, color: 'text-eng-accent2' },
  ]

  return (
    <div className="p-8 animate-fade-in">

      {/* Header */}
      <div className="mb-10">
        <h1 className="font-display text-3xl font-bold text-eng-text">
          Xush kelibsiz, {user?.name?.split(' ')[0]} 👋
        </h1>
        <p className="text-eng-muted mt-1">EngAI muhandislik yordamchingiz tayyor</p>
      </div>

      {/* Stats */}
      <div className="grid grid-cols-2 gap-4 mb-8">
        {stats.map(({ label, value, icon: Icon, color }) => (
          <div key={label} className="bg-eng-surface border border-eng-border rounded-xl p-5">
            <div className={`${color} mb-3`}><Icon size={20} strokeWidth={1.8} /></div>
            <div className="font-display text-3xl font-bold text-eng-text">{value}</div>
            <div className="text-eng-muted text-sm mt-1">{label}</div>
          </div>
        ))}
      </div>

      {/* Quick actions */}
      <div className="grid grid-cols-1 gap-4 mb-8 sm:grid-cols-2">
        <Link to="/chat"
          className="bg-eng-accent/10 border border-eng-accent/20 rounded-xl p-5 hover:bg-eng-accent/15 transition-all group">
          <div className="flex items-center justify-between mb-3">
            <Cpu size={20} className="text-eng-accent" />
            <ArrowRight size={16} className="text-eng-accent opacity-0 group-hover:opacity-100 transition-all -translate-x-2 group-hover:translate-x-0" />
          </div>
          <div className="font-display font-bold text-eng-text">AI Chat</div>
          <div className="text-eng-sub text-sm mt-1">Claude bilan muloqot</div>
        </Link>

        <Link to="/projects"
          className="bg-eng-surface border border-eng-border rounded-xl p-5 hover:border-eng-accent/30 transition-all group">
          <div className="flex items-center justify-between mb-3">
            <FolderKanban size={20} className="text-eng-sub" />
            <ArrowRight size={16} className="text-eng-sub opacity-0 group-hover:opacity-100 transition-all -translate-x-2 group-hover:translate-x-0" />
          </div>
          <div className="font-display font-bold text-eng-text">Loyihalar</div>
          <div className="text-eng-sub text-sm mt-1">Muhandislik loyihalari</div>
        </Link>
      </div>

      {/* Quick prompts */}
      <div>
        <div className="flex items-center gap-2 mb-3">
          <Zap size={14} className="text-eng-accent" />
          <span className="text-eng-sub text-xs font-mono uppercase tracking-wider">Tezkor so'rovlar</span>
        </div>
        <div className="space-y-2">
          {quickPrompts.map((prompt) => (
            <Link key={prompt} to={`/chat?q=${encodeURIComponent(prompt)}`}
              className="flex items-center justify-between w-full bg-eng-surface border border-eng-border rounded-lg px-4 py-3 text-sm text-eng-sub hover:text-eng-text hover:border-eng-accent/30 transition-all group">
              <span>{prompt}</span>
              <ArrowRight size={14} className="opacity-0 group-hover:opacity-100 text-eng-accent transition-all" />
            </Link>
          ))}
        </div>
      </div>
    </div>
  )
}
