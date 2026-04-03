// ── AdminDashboard.jsx ───────────────────────────────────────────────
import { useEffect, useState } from "react"
import { api } from "../services/api"

export default function AdminDashboard() {
  const [data, setData] = useState(null)
  useEffect(() => { api.get("/dashboard/admin/overview").then(r => setData(r.data)) }, [])
  if (!data) return <div className="flex items-center justify-center h-64 text-blue-700">Loading admin data...</div>

  return (
    <div className="max-w-2xl mx-auto p-4 space-y-4">
      <h2 className="text-xl font-bold text-gray-800">📊 Insurer Dashboard</h2>

      <div className="grid grid-cols-2 gap-3">
        {[
          { label: "Active Workers",   value: data.total_active_workers,   icon: "👥" },
          { label: "Active Policies",  value: data.total_active_policies,  icon: "📋" },
          { label: "Premiums (Week)",  value: `₹${data.premiums_collected_this_week.toLocaleString()}`, icon: "💳" },
          { label: "Payouts (Week)",   value: `₹${data.payouts_this_week.toLocaleString()}`, icon: "💰" },
          { label: "Loss Ratio",       value: data.loss_ratio,             icon: "📈" },
          { label: "Fraud Rejected",   value: data.fraud_rejected_claims,  icon: "🚫" },
        ].map(s => (
          <div key={s.label} className="bg-white rounded-xl p-4 shadow-sm">
            <p className="text-xs text-gray-500">{s.label}</p>
            <p className="text-xl font-bold text-blue-800 mt-1">{s.icon} {s.value}</p>
          </div>
        ))}
      </div>

      <div className="bg-white rounded-xl p-4 shadow-sm">
        <h3 className="font-semibold text-gray-800 mb-3">Top Triggered Cities</h3>
        {data.top_triggered_cities.map(c => (
          <div key={c.city} className="flex justify-between items-center py-2 border-b border-gray-100 last:border-0">
            <div>
              <p className="text-sm font-medium">{c.city}</p>
              <p className="text-xs text-gray-400">{c.trigger}</p>
            </div>
            <span className="text-sm font-bold text-blue-700">{c.claims} claims</span>
          </div>
        ))}
      </div>

      <div className="bg-orange-50 border border-orange-200 rounded-xl p-4">
        <h3 className="font-semibold text-orange-800 mb-2">📅 Next Week Prediction</h3>
        <p className="text-sm text-orange-700">Risk: <strong>{data.next_week_prediction.expected_disruption_risk}</strong></p>
        <p className="text-sm text-orange-700">Est. Claims: <strong>{data.next_week_prediction.estimated_claims}</strong></p>
        <p className="text-sm text-orange-700">Recommended Reserve: <strong>₹{data.next_week_prediction.recommended_reserve.toLocaleString()}</strong></p>
      </div>
    </div>
  )
}
