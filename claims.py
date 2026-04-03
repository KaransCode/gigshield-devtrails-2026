# ── claims.py ───────────────────────────────────────────────────────
from fastapi import APIRouter as ClaimsRouter
from pydantic import BaseModel
from typing import Optional
from datetime import datetime
import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ml.fraud_detection import detect_fraud, ClaimValidationInput
from ml.premium_engine import calculate_payout

router = ClaimsRouter()

class ClaimRequest(BaseModel):
    worker_id: int
    policy_id: int
    trigger_type: str
    trigger_value: float
    disruption_hours: float
    avg_weekly_earn: float
    max_payout: float
    worker_gps_lat: Optional[float] = None
    worker_gps_lng: Optional[float] = None
    event_lat: float = 12.9716
    event_lng: float = 77.5946
    peers_affected: int = 12
    total_workers_in_zone: int = 45
    claims_last_30_days: int = 0

@router.post("/submit")
def submit_claim(data: ClaimRequest):
    fraud_input = ClaimValidationInput(
        worker_id=data.worker_id,
        pincode="560001",
        city="Bengaluru",
        trigger_type=data.trigger_type,
        trigger_value=data.trigger_value,
        claimed_disruption_hours=data.disruption_hours,
        worker_gps_lat=data.worker_gps_lat,
        worker_gps_lng=data.worker_gps_lng,
        event_lat=data.event_lat,
        event_lng=data.event_lng,
        peers_affected_in_zone=data.peers_affected,
        total_workers_in_zone=data.total_workers_in_zone,
        worker_claims_last_30_days=data.claims_last_30_days,
    )
    fraud_result = detect_fraud(fraud_input)
    payout = 0.0
    status = "rejected"
    if not fraud_result["is_fraud"]:
        payout = calculate_payout(data.disruption_hours, data.avg_weekly_earn, data.max_payout)
        status = "approved"
    return {
        "claim_id": 3001,
        "worker_id": data.worker_id,
        "status": status,
        "payout_amount": payout,
        "fraud_score": fraud_result["fraud_score"],
        "fraud_flags": fraud_result["flags"],
        "decision": fraud_result["decision"],
        "review_required": fraud_result["review_required"],
        "processed_at": datetime.utcnow().isoformat(),
        "payout_message": f"₹{payout} will be credited to your UPI within 2 minutes. ✅" if status == "approved" else "Claim rejected. Contact support.",
    }

@router.get("/{worker_id}/history")
def get_claim_history(worker_id: int):
    return {"worker_id": worker_id, "claims": [
        {"claim_id": 2998, "trigger": "T1 - Heavy Rainfall", "payout": 875.0, "status": "paid", "date": "2026-03-05"},
        {"claim_id": 2999, "trigger": "T3 - Severe AQI",     "payout": 0.0,   "status": "rejected", "date": "2026-03-10"},
    ]}


# ── triggers.py ─────────────────────────────────────────────────────
from fastapi import APIRouter as TriggersRouter
import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from triggers.trigger_engine import check_all_triggers
from dataclasses import asdict

triggers_router = TriggersRouter()

@triggers_router.get("/check")
def check_triggers(city: str = "Bengaluru", pincode: str = "560001"):
    results = check_all_triggers(city, pincode)
    active = [asdict(r) for r in results if r.triggered]
    all_r  = [asdict(r) for r in results]
    return {
        "city": city,
        "pincode": pincode,
        "total_triggers_checked": len(results),
        "active_triggers": len(active),
        "triggers": all_r,
        "auto_claim_initiated": len(active) > 0,
    }

# Re-export as 'router' for main.py compatibility
router = triggers_router


# ── dashboard.py ─────────────────────────────────────────────────────
from fastapi import APIRouter as DashRouter

dashboard_router = DashRouter()

@dashboard_router.get("/worker/{worker_id}")
def worker_dashboard(worker_id: int):
    return {
        "worker_id": worker_id,
        "name": "Ravi Kumar",
        "active_coverage": True,
        "current_tier": "Standard Shield",
        "weekly_premium_paid": 57.0,
        "total_income_protected_this_week": 2000.0,
        "total_payouts_received": 875.0,
        "claims_this_week": 1,
        "current_disruption_alert": {
            "active": True,
            "type": "T1 - Heavy Rainfall",
            "value": "68mm in last 6 hours",
            "status": "Claim auto-initiated ✅"
        },
        "earnings_summary": {
            "normal_week_avg": 4200,
            "disrupted_week_actual": 2800,
            "gigshield_payout": 875,
            "effective_earnings": 3675,
        }
    }

@dashboard_router.get("/admin/overview")
def admin_dashboard():
    return {
        "total_active_workers": 1247,
        "total_active_policies": 1189,
        "premiums_collected_this_week": 62430.0,
        "claims_this_week": 143,
        "payouts_this_week": 98750.0,
        "loss_ratio": round(98750 / 62430, 3),
        "fraud_rejected_claims": 12,
        "fraud_detection_rate": "91.7%",
        "top_triggered_cities": [
            {"city": "Delhi",     "trigger": "T3 - Severe AQI", "claims": 58},
            {"city": "Bengaluru", "trigger": "T1 - Rainfall",   "claims": 42},
            {"city": "Mumbai",    "trigger": "T1 - Rainfall",   "claims": 31},
        ],
        "next_week_prediction": {
            "expected_disruption_risk": "High (Monsoon)",
            "estimated_claims": 210,
            "recommended_reserve": 145000,
        }
    }

router = dashboard_router
