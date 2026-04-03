// ── ClaimsPage.jsx ────────────────────────────────────────────────────
import { useState, useEffect } from "react"
import { api } from "../services/api"

export default function ClaimsPage({ workerId }) {
  const [history, setHistory] = useState([])
  const [simResult, setSimResult] = useState(null)
  const [loading, setLoading] = useState(false)

  useEffect(() => {
    api.get(`/claims/${workerId}/history`).then(r => setHistory(r.data.claims || []))
  }, [workerId])

  const simulateClaim = async () => {
    setLoading(true)
    const res = await api.post("/claims/submit", {
      worker_id: workerId, policy_id: 2001,
      trigger_type: "T1", trigger_value: 68,
      disruption_hours: 5, avg_weekly_earn: 4200,
      max_payout: 2000, worker_gps_lat: 12.97,
      worker_gps_lng: 77.59, event_lat: 12.97,
      event_lng: 77.59, peers_affected: 38,
      total_workers_in_zone: 45, claims_last_30_days: 1,
    })
    setSimResult(res.data)
    setLoading(false)
  }

  return (
    <div className="max-w-2xl mx-auto p-4 space-y-4">
      <h2 className="text-xl font-bold text-gray-800">Claims</h2>

      {/* Simulate a trigger */}
      <div className="bg-blue-50 border border-blue-200 rounded-xl p-4">
        <h3 className="font-semibold text-blue-800 mb-1">🧪 Simulate Disruption Claim</h3>
        <p className="text-sm text-blue-600 mb-3">Simulates a T1 Heavy Rainfall claim (68mm) with fraud validation</p>
        <button onClick={simulateClaim} disabled={loading}
          className="bg-blue-600 text-white px-4 py-2 rounded-lg text-sm font-semibold hover:bg-blue-700 transition disabled:opacity-50">
          {loading ? "Processing..." : "Trigger Claim Simulation"}
        </button>
      </div>

      {simResult && (
        <div className={`rounded-xl p-4 border ${simResult.status === "approved" ? "bg-green-50 border-green-200" : "bg-red-50 border-red-200"}`}>
          <p className="font-semibold">{simResult.decision}</p>
          <p className="text-sm mt-1">Payout: <strong>₹{simResult.payout_amount}</strong></p>
          <p className="text-sm">Fraud Score: <strong>{simResult.fraud_score}</strong></p>
          {simResult.fraud_flags?.length > 0 && (
            <div className="mt-2">
              {simResult.fraud_flags.map((f, i) => <p key={i} className="text-xs text-red-600">⚠️ {f}</p>)}
            </div>
          )}
          {simResult.status === "approved" && (
            <p className="text-xs text-green-700 mt-2">💰 {simResult.payout_message}</p>
          )}
        </div>
      )}

      {/* Claim History */}
      <div className="bg-white rounded-xl p-4 shadow-sm">
        <h3 className="font-semibold text-gray-800 mb-3">Claim History</h3>
        <div className="space-y-3">
          {history.map(c => (
            <div key={c.claim_id} className="flex justify-between items-center py-2 border-b border-gray-100">
              <div>
                <p className="text-sm font-medium text-gray-800">{c.trigger}</p>
                <p className="text-xs text-gray-400">{c.date}</p>
              </div>
              <div className="text-right">
                <p className="text-sm font-bold text-green-700">₹{c.payout}</p>
                <span className={`text-xs px-2 py-0.5 rounded-full ${c.status === "paid" ? "bg-green-100 text-green-700" : "bg-red-100 text-red-700"}`}>
                  {c.status}
                </span>
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  )
}
