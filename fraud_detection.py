"""
GigShield — Fraud Detection Engine
Validates claims using anomaly detection, GPS, and peer comparison.
"""
from dataclasses import dataclass
from typing import Optional
import math

@dataclass
class ClaimValidationInput:
    worker_id: int
    pincode: str
    city: str
    trigger_type: str
    trigger_value: float
    claimed_disruption_hours: float
    worker_gps_lat: Optional[float]
    worker_gps_lng: Optional[float]
    event_lat: float
    event_lng: float
    peers_affected_in_zone: int       # how many other workers triggered same event
    total_workers_in_zone: int        # total active workers in the zone
    worker_claims_last_30_days: int

def haversine_distance(lat1, lng1, lat2, lng2) -> float:
    """Returns distance in km between two GPS coordinates."""
    R = 6371
    d_lat = math.radians(lat2 - lat1)
    d_lng = math.radians(lng2 - lng1)
    a = (math.sin(d_lat/2)**2 +
         math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(d_lng/2)**2)
    return R * 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

def detect_fraud(data: ClaimValidationInput) -> dict:
    """
    Returns fraud_score (0.0 = clean, 1.0 = definite fraud) and flags.
    """
    fraud_score = 0.0
    flags = []

    # ── 1. GPS Distance Check ─────────────────────────────────────────
    if data.worker_gps_lat and data.worker_gps_lng:
        dist_km = haversine_distance(
            data.worker_gps_lat, data.worker_gps_lng,
            data.event_lat, data.event_lng
        )
        if dist_km > 50:
            fraud_score += 0.4
            flags.append(f"GPS_DISTANCE: Worker {dist_km:.1f}km from disruption zone (>50km)")
        elif dist_km > 20:
            fraud_score += 0.15
            flags.append(f"GPS_DISTANCE: Worker {dist_km:.1f}km from disruption zone (>20km)")
    else:
        fraud_score += 0.1
        flags.append("GPS_MISSING: No GPS data available for this claim")

    # ── 2. Peer Zone Comparison ───────────────────────────────────────
    if data.total_workers_in_zone > 5:
        peer_ratio = data.peers_affected_in_zone / data.total_workers_in_zone
        if peer_ratio < 0.05:
            fraud_score += 0.35
            flags.append(
                f"PEER_ANOMALY: Only {data.peers_affected_in_zone}/{data.total_workers_in_zone} "
                f"workers claimed ({peer_ratio*100:.1f}%) — suspicious isolation"
            )
        elif peer_ratio < 0.15:
            fraud_score += 0.1
            flags.append(f"PEER_LOW: Low peer claim ratio ({peer_ratio*100:.1f}%)")

    # ── 3. Claimed Hours vs Trigger Severity ─────────────────────────
    max_reasonable_hours = _max_hours_for_trigger(data.trigger_type, data.trigger_value)
    if data.claimed_disruption_hours > max_reasonable_hours:
        fraud_score += 0.3
        flags.append(
            f"HOURS_EXCESS: Claimed {data.claimed_disruption_hours}h but "
            f"trigger severity suggests max {max_reasonable_hours}h"
        )

    # ── 4. Claim Frequency Check ──────────────────────────────────────
    if data.worker_claims_last_30_days >= 4:
        fraud_score += 0.2
        flags.append(
            f"FREQ_HIGH: {data.worker_claims_last_30_days} claims in last 30 days"
        )

    fraud_score = min(round(fraud_score, 3), 1.0)
    is_fraud = fraud_score >= 0.5

    return {
        "fraud_score": fraud_score,
        "is_fraud": is_fraud,
        "flags": flags,
        "decision": "REJECTED — Fraud Detected 🚫" if is_fraud else "APPROVED — Claim Valid ✅",
        "review_required": 0.3 <= fraud_score < 0.5,
    }

def _max_hours_for_trigger(trigger_type: str, value: float) -> float:
    """Estimates max reasonable disruption hours based on trigger and its severity."""
    limits = {
        "T1": 8 if value > 100 else (6 if value > 50 else 3),   # rainfall mm
        "T2": 6 if value > 47 else 3,                            # temperature °C
        "T3": 8 if value > 450 else (4 if value > 400 else 2),  # AQI
        "T4": 8,                                                  # curfew — full day possible
        "T5": 8,                                                  # flood — full day possible
    }
    return limits.get(trigger_type, 4)
