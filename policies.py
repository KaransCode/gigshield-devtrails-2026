# ── policies.py ─────────────────────────────────────────────────────
from fastapi import APIRouter
from pydantic import BaseModel
from datetime import datetime, timedelta
import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ml.premium_engine import calculate_dynamic_premium, PremiumFactors

router = APIRouter()

class PolicyCreate(BaseModel):
    worker_id: int
    tier: str
    city: str
    pincode: str
    avg_weekly_earn: float
    claims_last_4_weeks: int = 0

@router.post("/create")
def create_policy(data: PolicyCreate):
    factors = PremiumFactors(
        pincode=data.pincode,
        city=data.city,
        month=datetime.utcnow().month,
        weekly_aqi_forecast=180.0,
        worker_claims_last_4_weeks=data.claims_last_4_weeks,
        platform_downtime_risk=0.3,
    )
    premium_data = calculate_dynamic_premium(data.tier, factors)
    now = datetime.utcnow()
    return {
        "status": "success",
        "policy_id": 2001,
        "worker_id": data.worker_id,
        **premium_data,
        "week_start": now.isoformat(),
        "week_end": (now + timedelta(days=7)).isoformat(),
        "message": "Policy activated! You're covered for the week. 🛡️",
    }

@router.get("/{worker_id}/active")
def get_active_policy(worker_id: int):
    now = datetime.utcnow()
    return {
        "policy_id": 2001,
        "worker_id": worker_id,
        "tier": "standard",
        "final_premium": 57.0,
        "max_payout": 2000,
        "is_active": True,
        "week_start": now.isoformat(),
        "week_end": (now + timedelta(days=7)).isoformat(),
    }
