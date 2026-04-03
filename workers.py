# ── workers.py ──────────────────────────────────────────────────────
from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from datetime import datetime

router = APIRouter()

class WorkerRegister(BaseModel):
    name: str
    phone: str
    email: str
    platform: str          # amazon_flex | flipkart | meesho
    partner_id: str
    city: str
    pincode: str
    zone: str
    avg_weekly_earn: float
    upi_id: str

@router.post("/register")
def register_worker(data: WorkerRegister):
    # In production: save to DB, run risk profiling ML model
    risk_score = 0.45 if data.city in ["Delhi", "Mumbai"] else 0.3
    risk_level = "high" if risk_score > 0.6 else ("medium" if risk_score > 0.4 else "low")
    return {
        "status": "success",
        "message": f"Welcome to GigShield, {data.name}! 🛡️",
        "worker_id": 1001,
        "risk_level": risk_level,
        "risk_score": risk_score,
        "recommended_tier": "standard",
        "registered_at": datetime.utcnow().isoformat(),
    }

@router.get("/{worker_id}")
def get_worker(worker_id: int):
    return {
        "worker_id": worker_id,
        "name": "Ravi Kumar",
        "platform": "amazon_flex",
        "city": "Bengaluru",
        "pincode": "560001",
        "avg_weekly_earn": 4200,
        "risk_level": "medium",
        "active_policy": True,
    }
