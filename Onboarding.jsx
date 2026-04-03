import { useState } from "react"
import { api } from "../services/api"

const PLATFORMS = ["amazon_flex", "flipkart", "meesho", "myntra"]
const CITIES    = ["Bengaluru", "Delhi", "Mumbai", "Hyderabad", "Chennai", "Pune"]

export default function Onboarding({ onSuccess }) {
  const [step, setStep] = useState(1)
  const [loading, setLoading] = useState(false)
  const [form, setForm] = useState({
    name: "", phone: "", email: "", platform: "",
    partner_id: "", city: "", pincode: "", zone: "",
    avg_weekly_earn: "", upi_id: "",
  })

  const set = (k, v) => setForm(f => ({ ...f, [k]: v }))

  const handleSubmit = async () => {
    setLoading(true)
    try {
      const res = await api.post("/workers/register", {
        ...form, avg_weekly_earn: parseFloat(form.avg_weekly_earn)
      })
      onSuccess(res.data.worker_id)
    } catch {
      alert("Registration failed. Please try again.")
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-900 to-blue-700 flex items-center justify-center p-4">
      <div className="bg-white rounded-2xl shadow-2xl w-full max-w-md p-8">
        {/* Logo */}
        <div className="text-center mb-6">
          <div className="text-4xl mb-2">🛡️</div>
          <h1 className="text-2xl font-bold text-blue-900">GigShield</h1>
          <p className="text-gray-500 text-sm">Income Protection for Delivery Partners</p>
        </div>

        {/* Progress */}
        <div className="flex gap-2 mb-8">
          {[1,2,3].map(s => (
            <div key={s} className={`h-1.5 flex-1 rounded-full transition-all ${step >= s ? "bg-blue-600" : "bg-gray-200"}`} />
          ))}
        </div>

        {/* Step 1 — Personal Info */}
        {step === 1 && (
          <div className="space-y-4">
            <h2 className="font-semibold text-gray-800">Personal Details</h2>
            {[
              { label: "Full Name", key: "name", type: "text", placeholder: "Ravi Kumar" },
              { label: "Phone Number", key: "phone", type: "tel", placeholder: "9876543210" },
              { label: "Email Address", key: "email", type: "email", placeholder: "ravi@email.com" },
            ].map(f => (
              <div key={f.key}>
                <label className="text-sm text-gray-600 block mb-1">{f.label}</label>
                <input type={f.type} placeholder={f.placeholder} value={form[f.key]}
                  onChange={e => set(f.key, e.target.value)}
                  className="w-full border border-gray-200 rounded-lg px-3 py-2.5 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500" />
              </div>
            ))}
            <button onClick={() => setStep(2)}
              className="w-full bg-blue-600 text-white py-3 rounded-xl font-semibold hover:bg-blue-700 transition">
              Continue →
            </button>
          </div>
        )}

        {/* Step 2 — Platform Info */}
        {step === 2 && (
          <div className="space-y-4">
            <h2 className="font-semibold text-gray-800">Delivery Platform Details</h2>
            <div>
              <label className="text-sm text-gray-600 block mb-1">Platform</label>
              <select value={form.platform} onChange={e => set("platform", e.target.value)}
                className="w-full border border-gray-200 rounded-lg px-3 py-2.5 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500">
                <option value="">Select platform...</option>
                {PLATFORMS.map(p => <option key={p} value={p}>{p.replace("_", " ").toUpperCase()}</option>)}
              </select>
            </div>
            <div>
              <label className="text-sm text-gray-600 block mb-1">Partner ID</label>
              <input placeholder="Your platform partner ID" value={form.partner_id}
                onChange={e => set("partner_id", e.target.value)}
                className="w-full border border-gray-200 rounded-lg px-3 py-2.5 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500" />
            </div>
            <div>
              <label className="text-sm text-gray-600 block mb-1">City</label>
              <select value={form.city} onChange={e => set("city", e.target.value)}
                className="w-full border border-gray-200 rounded-lg px-3 py-2.5 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500">
                <option value="">Select city...</option>
                {CITIES.map(c => <option key={c}>{c}</option>)}
              </select>
            </div>
            <div className="grid grid-cols-2 gap-3">
              <div>
                <label className="text-sm text-gray-600 block mb-1">Pincode</label>
                <input placeholder="560001" value={form.pincode} onChange={e => set("pincode", e.target.value)}
                  className="w-full border border-gray-200 rounded-lg px-3 py-2.5 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500" />
              </div>
              <div>
                <label className="text-sm text-gray-600 block mb-1">Zone</label>
                <input placeholder="Zone A" value={form.zone} onChange={e => set("zone", e.target.value)}
                  className="w-full border border-gray-200 rounded-lg px-3 py-2.5 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500" />
              </div>
            </div>
            <div className="flex gap-3">
              <button onClick={() => setStep(1)} className="flex-1 border border-gray-300 py-3 rounded-xl font-semibold hover:bg-gray-50 transition">← Back</button>
              <button onClick={() => setStep(3)} className="flex-1 bg-blue-600 text-white py-3 rounded-xl font-semibold hover:bg-blue-700 transition">Continue →</button>
            </div>
          </div>
        )}

        {/* Step 3 — Financial Info */}
        {step === 3 && (
          <div className="space-y-4">
            <h2 className="font-semibold text-gray-800">Earnings & Payment</h2>
            <div>
              <label className="text-sm text-gray-600 block mb-1">Average Weekly Earnings (₹)</label>
              <input type="number" placeholder="4200" value={form.avg_weekly_earn}
                onChange={e => set("avg_weekly_earn", e.target.value)}
                className="w-full border border-gray-200 rounded-lg px-3 py-2.5 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500" />
              <p className="text-xs text-gray-400 mt-1">Used to calculate your payout amount</p>
            </div>
            <div>
              <label className="text-sm text-gray-600 block mb-1">UPI ID</label>
              <input placeholder="ravi@upi" value={form.upi_id} onChange={e => set("upi_id", e.target.value)}
                className="w-full border border-gray-200 rounded-lg px-3 py-2.5 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500" />
              <p className="text-xs text-gray-400 mt-1">Payouts will be sent here instantly</p>
            </div>
            <div className="bg-blue-50 rounded-xl p-3 text-sm text-blue-800">
              ✅ Coverage starts immediately after registration.<br/>
              📋 No claims for health, life, or vehicle repairs.
            </div>
            <div className="flex gap-3">
              <button onClick={() => setStep(2)} className="flex-1 border border-gray-300 py-3 rounded-xl font-semibold hover:bg-gray-50 transition">← Back</button>
              <button onClick={handleSubmit} disabled={loading}
                className="flex-1 bg-green-600 text-white py-3 rounded-xl font-semibold hover:bg-green-700 transition disabled:opacity-50">
                {loading ? "Registering..." : "Join GigShield 🛡️"}
              </button>
            </div>
          </div>
        )}
      </div>
    </div>
  )
}
