// ── PolicyPage.jsx ───────────────────────────────────────────────────
import { useState } from "react"
import { api } from "../services/api"

const TIERS = [
  { id: "basic",    name: "Basic Shield",    premium: "₹29/week", payout: "₹1,000", hours: "4 hrs", color: "border-gray-300 hover:border-gray-400" },
  { id: "standard", name: "Standard Shield", premium: "₹49/week", payout: "₹2,000", hours: "6 hrs", color: "border-blue-400 hover:border-blue-600", recommended: true },
  { id: "pro",      name: "Pro Shield",      premium: "₹79/week", payout: "₹3,500", hours: "8 hrs", color: "border-purple-400 hover:border-purple-600" },
]

export function PolicyPage({ workerId }) {
  const [selected, setSelected] = useState("standard")
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)

  const activate = async () => {
    setLoading(true)
    const res = await api.post("/policies/create", {
      worker_id: workerId, tier: selected,
      city: "Bengaluru", pincode: "560001",
      avg_weekly_earn: 4200, claims_last_4_weeks: 0,
    })
    setResult(res.data)
    setLoading(false)
  }

  return (
    <div className="max-w-2xl mx-auto p-4 space-y-4">
      <h2 className="text-xl font-bold text-gray-800">Choose Your Coverage</h2>
      <p className="text-gray-500 text-sm">Weekly pricing. Cancel or change anytime. AI-adjusted premium shown at checkout.</p>

      <div className="space-y-3">
        {TIERS.map(t => (
          <div key={t.id} onClick={() => setSelected(t.id)}
            className={`border-2 rounded-xl p-4 cursor-pointer transition-all ${selected === t.id ? "border-blue-600 bg-blue-50" : t.color + " bg-white"}`}>
            <div className="flex justify-between items-center">
              <div>
                <div className="flex items-center gap-2">
                  <span className="font-semibold text-gray-800">{t.name}</span>
                  {t.recommended && <span className="text-xs bg-blue-600 text-white px-2 py-0.5 rounded-full">Recommended</span>}
                </div>
                <p className="text-sm text-gray-500 mt-1">Up to {t.hours} covered · Max payout {t.payout}</p>
              </div>
              <div className="text-right">
                <p className="font-bold text-blue-700">{t.premium}</p>
                <div className={`w-5 h-5 rounded-full border-2 mt-1 ml-auto ${selected === t.id ? "bg-blue-600 border-blue-600" : "border-gray-300"}`} />
              </div>
            </div>
          </div>
        ))}
      </div>

      {result ? (
        <div className="bg-green-50 border border-green-200 rounded-xl p-4">
          <p className="font-semibold text-green-800">✅ Policy Activated!</p>
          <p className="text-sm text-green-700 mt-1">AI-adjusted premium: <strong>₹{result.final_premium}/week</strong></p>
          <p className="text-sm text-green-700">Max payout: <strong>₹{result.max_payout}</strong></p>
          <div className="mt-2 space-y-1">
            {Object.entries(result.adjustments || {}).map(([k, v]) => (
              <p key={k} className="text-xs text-gray-500">{k.replace(/_/g," ")}: {v}</p>
            ))}
          </div>
        </div>
      ) : (
        <button onClick={activate} disabled={loading}
          className="w-full bg-blue-600 text-white py-3 rounded-xl font-semibold hover:bg-blue-700 transition disabled:opacity-50">
          {loading ? "Calculating premium..." : "Activate Weekly Coverage 🛡️"}
        </button>
      )}
    </div>
  )
}

export default PolicyPage
