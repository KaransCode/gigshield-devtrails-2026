import { useEffect, useState } from "react"
import { api } from "../services/api"

const StatCard = ({ label, value, sub, color = "blue", icon }) => (
  <div className={`bg-white rounded-xl p-4 shadow-sm border border-${color}-100`}>
    <div className="flex justify-between items-start">
      <div>
        <p className="text-xs text-gray-500 mb-1">{label}</p>
        <p className={`text-2xl font-bold text-${color}-700`}>{value}</p>
        {sub && <p className="text-xs text-gray-400 mt-1">{sub}</p>}
      </div>
      <span className="text-2xl">{icon}</span>
    </div>
  </div>
)

export default function Dashboard({ workerId, navigate }) {
  const [data, setData] = useState(null)
  const [triggers, setTriggers] = useState([])

  useEffect(() => {
    api.get(`/dashboard/worker/${workerId}`).then(r => setData(r.data))
    api.get("/triggers/check?city=Bengaluru&pincode=560001").then(r => setTriggers(r.data.triggers || []))
  }, [workerId])

  if (!data) return <div className="flex items-center justify-center h-screen text-blue-700">Loading your dashboard...</div>

  return (
    <div className="max-w-2xl mx-auto p-4 space-y-4">
      {/* Header */}
      <div className="bg-gradient-to-r from-blue-900 to-blue-700 rounded-2xl p-5 text-white">
        <p className="text-blue-200 text-sm">Welcome back</p>
        <h1 className="text-xl font-bold">{data.name} 👋</h1>
        <div className="flex items-center gap-2 mt-2">
          <span className={`text-xs px-2 py-0.5 rounded-full font-medium ${data.active_coverage ? "bg-green-400 text-green-900" : "bg-red-400 text-red-900"}`}>
            {data.active_coverage ? "✅ Coverage Active" : "❌ No Coverage"}
          </span>
          <span className="text-blue-200 text-xs">{data.current_tier}</span>
        </div>
      </div>

      {/* Active Alert */}
      {data.current_disruption_alert?.active && (
        <div className="bg-orange-50 border border-orange-200 rounded-xl p-4">
          <div className="flex items-center gap-2 mb-1">
            <span className="text-orange-500">⚠️</span>
            <span className="font-semibold text-orange-800 text-sm">Active Disruption Detected</span>
          </div>
          <p className="text-sm text-orange-700">{data.current_disruption_alert.type}</p>
          <p className="text-xs text-orange-600">{data.current_disruption_alert.value}</p>
          <p className="text-xs font-medium text-green-700 mt-1">{data.current_disruption_alert.status}</p>
        </div>
      )}

      {/* Stats */}
      <div className="grid grid-cols-2 gap-3">
        <StatCard label="Weekly Premium" value={`₹${data.weekly_premium_paid}`} sub="Auto-renewed Monday" icon="💳" color="blue" />
        <StatCard label="Max Payout" value={`₹${data.total_income_protected_this_week}`} sub="This week" icon="🛡️" color="green" />
        <StatCard label="Payouts Received" value={`₹${data.total_payouts_received}`} sub="All time" icon="💰" color="purple" />
        <StatCard label="Claims This Week" value={data.claims_this_week} sub="Auto-processed" icon="📋" color="orange" />
      </div>

      {/* Earnings Protection */}
      <div className="bg-white rounded-xl p-4 shadow-sm">
        <h3 className="font-semibold text-gray-800 mb-3">Earnings This Week</h3>
        {[
          { label: "Normal Week Average", value: data.earnings_summary.normal_week_avg, color: "bg-gray-200" },
          { label: "Actual Disrupted Earnings", value: data.earnings_summary.disrupted_week_actual, color: "bg-red-200" },
          { label: "GigShield Payout", value: data.earnings_summary.gigshield_payout, color: "bg-green-300" },
          { label: "Effective Total", value: data.earnings_summary.effective_earnings, color: "bg-blue-400" },
        ].map(row => (
          <div key={row.label} className="flex items-center justify-between mb-2">
            <span className="text-sm text-gray-600">{row.label}</span>
            <div className="flex items-center gap-2">
              <div className={`h-2 rounded-full ${row.color}`} style={{ width: `${(row.value / 5000) * 80}px` }} />
              <span className="text-sm font-semibold text-gray-800">₹{row.value}</span>
            </div>
          </div>
        ))}
      </div>

      {/* Live Triggers */}
      <div className="bg-white rounded-xl p-4 shadow-sm">
        <h3 className="font-semibold text-gray-800 mb-3">Live Disruption Monitor</h3>
        <div className="space-y-2">
          {triggers.map(t => (
            <div key={t.trigger_id} className={`flex items-center justify-between p-2 rounded-lg text-sm ${t.triggered ? "bg-red-50" : "bg-gray-50"}`}>
              <span className={t.triggered ? "text-red-700 font-medium" : "text-gray-600"}>
                {t.triggered ? "🔴" : "🟢"} {t.event_type}
              </span>
              <span className={`text-xs px-2 py-0.5 rounded-full ${t.triggered ? "bg-red-200 text-red-800" : "bg-gray-200 text-gray-600"}`}>
                {t.current_value} {t.unit}
              </span>
            </div>
          ))}
        </div>
      </div>

      {/* Actions */}
      <div className="grid grid-cols-2 gap-3">
        <button onClick={() => navigate("policy")} className="bg-blue-600 text-white py-3 rounded-xl font-semibold hover:bg-blue-700 transition text-sm">
          📋 Manage Policy
        </button>
        <button onClick={() => navigate("claims")} className="bg-green-600 text-white py-3 rounded-xl font-semibold hover:bg-green-700 transition text-sm">
          💰 View Claims
        </button>
      </div>
    </div>
  )
}
