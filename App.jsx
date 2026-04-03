import { useState } from "react"
import Onboarding from "./pages/Onboarding"
import Dashboard from "./pages/Dashboard"
import PolicyPage from "./pages/PolicyPage"
import ClaimsPage from "./pages/ClaimsPage"
import AdminDashboard from "./pages/AdminDashboard"
import Navbar from "./components/Navbar"

export default function App() {
  const [page, setPage] = useState("onboarding")
  const [workerId, setWorkerId] = useState(null)

  const navigate = (p) => setPage(p)

  return (
    <div className="min-h-screen bg-gray-50">
      {workerId && <Navbar navigate={navigate} currentPage={page} />}
      {page === "onboarding"  && <Onboarding  onSuccess={(id) => { setWorkerId(id); navigate("dashboard") }} />}
      {page === "dashboard"   && <Dashboard   workerId={workerId} navigate={navigate} />}
      {page === "policy"      && <PolicyPage  workerId={workerId} navigate={navigate} />}
      {page === "claims"      && <ClaimsPage  workerId={workerId} />}
      {page === "admin"       && <AdminDashboard />}
    </div>
  )
}
