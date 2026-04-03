from fastapi import APIRouter

router = APIRouter()

@router.get("/worker/{worker_id}")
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

@router.get("/admin/overview")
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
