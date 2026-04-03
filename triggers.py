from fastapi import APIRouter
import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from triggers.trigger_engine import check_all_triggers
from dataclasses import asdict

router = APIRouter()

@router.get("/check")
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
