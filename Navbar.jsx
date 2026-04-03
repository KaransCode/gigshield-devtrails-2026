// ── Navbar.jsx ────────────────────────────────────────────────────────
export default function Navbar({ navigate, currentPage }) {
  const links = [
    { id: "dashboard", label: "🏠 Home" },
    { id: "policy",    label: "📋 Policy" },
    { id: "claims",    label: "💰 Claims" },
    { id: "admin",     label: "📊 Admin" },
  ]
  return (
    <nav className="bg-blue-900 text-white px-4 py-3 flex items-center justify-between sticky top-0 z-10">
      <span className="font-bold text-lg">🛡️ GigShield</span>
      <div className="flex gap-1">
        {links.map(l => (
          <button key={l.id} onClick={() => navigate(l.id)}
            className={`text-xs px-3 py-1.5 rounded-lg transition ${currentPage === l.id ? "bg-white text-blue-900 font-semibold" : "text-blue-200 hover:bg-blue-800"}`}>
            {l.label}
          </button>
        ))}
      </div>
    </nav>
  )
}
