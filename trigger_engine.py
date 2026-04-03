"""
GigShield — Parametric Trigger Engine
Monitors weather, AQI, and social disruption feeds.
Uses mock data where real APIs require paid plans.
"""
import random
from datetime import datetime
from dataclasses import dataclass
from typing import Optional

@dataclass
class TriggerResult:
    trigger_id: str
    event_type: str
    triggered: bool
    current_value: float
    threshold: float
    unit: str
    city: str
    pincode: str
    disruption_hours: float
    detected_at: str
    source: str

# ── Trigger Thresholds ────────────────────────────────────────────────────────
TRIGGERS = {
    "T1": {"name": "Heavy Rainfall",    "threshold": 50,  "unit": "mm/6hr"},
    "T2": {"name": "Extreme Heat",      "threshold": 45,  "unit": "°C"},
    "T3": {"name": "Severe Air Quality","threshold": 400, "unit": "AQI"},
    "T4": {"name": "Curfew / Section 144","threshold": 1, "unit": "alert"},
    "T5": {"name": "Flood Warning",     "threshold": 1,   "unit": "alert"},
}

def _estimate_disruption_hours(trigger_id: str, value: float) -> float:
    """Estimates hours of income disruption based on trigger severity."""
    if trigger_id == "T1":  # Rainfall
        if value > 100: return 8.0
        if value > 75:  return 6.0
        if value > 50:  return 3.0
        return 0.0
    if trigger_id == "T2":  # Heat
        return 6.0 if value > 47 else 3.0
    if trigger_id == "T3":  # AQI
        if value > 450: return 8.0
        if value > 400: return 4.0
        return 0.0
    if trigger_id in ("T4", "T5"):  # Curfew / Flood
        return 8.0
    return 0.0

# ── Mock API Calls (replace with real API integrations in Phase 2) ────────────

def fetch_weather_data(city: str, pincode: str) -> dict:
    """Mock OpenWeatherMap API response."""
    mock_data = {
        "Bengaluru": {"rainfall_mm_6hr": random.uniform(0, 120), "temp_celsius": random.uniform(22, 42)},
        "Delhi":     {"rainfall_mm_6hr": random.uniform(0, 80),  "temp_celsius": random.uniform(20, 48)},
        "Mumbai":    {"rainfall_mm_6hr": random.uniform(0, 150), "temp_celsius": random.uniform(24, 38)},
        "Hyderabad": {"rainfall_mm_6hr": random.uniform(0, 90),  "temp_celsius": random.uniform(24, 44)},
    }
    return mock_data.get(city, {"rainfall_mm_6hr": 10, "temp_celsius": 30})

def fetch_aqi_data(city: str) -> dict:
    """Mock IQAir / CPCB AQI response."""
    aqi_map = {
        "Delhi":     random.uniform(150, 500),
        "Bengaluru": random.uniform(50, 250),
        "Mumbai":    random.uniform(80, 300),
        "Hyderabad": random.uniform(60, 280),
    }
    return {"aqi": aqi_map.get(city, 100)}

def fetch_social_disruption(city: str) -> dict:
    """Mock government alert / news API for curfews and civil events."""
    # In production: integrate News API + government alert RSS feeds
    return {
        "curfew_active": random.choice([True, False, False, False]),  # low probability
        "flood_warning": random.choice([True, False, False, False]),
    }

# ── Main Trigger Check ────────────────────────────────────────────────────────

def check_all_triggers(city: str, pincode: str) -> list[TriggerResult]:
    """
    Checks all 5 parametric triggers for a given city/pincode.
    Returns a list of TriggerResult objects.
    """
    results = []
    now = datetime.utcnow().isoformat()

    weather = fetch_weather_data(city, pincode)
    aqi     = fetch_aqi_data(city)
    social  = fetch_social_disruption(city)

    # T1 — Heavy Rainfall
    rainfall = weather["rainfall_mm_6hr"]
    results.append(TriggerResult(
        trigger_id="T1", event_type="Heavy Rainfall",
        triggered=rainfall > TRIGGERS["T1"]["threshold"],
        current_value=round(rainfall, 1), threshold=TRIGGERS["T1"]["threshold"],
        unit="mm/6hr", city=city, pincode=pincode,
        disruption_hours=_estimate_disruption_hours("T1", rainfall),
        detected_at=now, source="OpenWeatherMap (Mock)"
    ))

    # T2 — Extreme Heat
    temp = weather["temp_celsius"]
    results.append(TriggerResult(
        trigger_id="T2", event_type="Extreme Heat",
        triggered=temp > TRIGGERS["T2"]["threshold"],
        current_value=round(temp, 1), threshold=TRIGGERS["T2"]["threshold"],
        unit="°C", city=city, pincode=pincode,
        disruption_hours=_estimate_disruption_hours("T2", temp),
        detected_at=now, source="OpenWeatherMap (Mock)"
    ))

    # T3 — Severe AQI
    aqi_val = aqi["aqi"]
    results.append(TriggerResult(
        trigger_id="T3", event_type="Severe Air Pollution",
        triggered=aqi_val > TRIGGERS["T3"]["threshold"],
        current_value=round(aqi_val, 0), threshold=TRIGGERS["T3"]["threshold"],
        unit="AQI", city=city, pincode=pincode,
        disruption_hours=_estimate_disruption_hours("T3", aqi_val),
        detected_at=now, source="IQAir/CPCB (Mock)"
    ))

    # T4 — Curfew
    curfew = 1 if social["curfew_active"] else 0
    results.append(TriggerResult(
        trigger_id="T4", event_type="Curfew / Section 144",
        triggered=bool(social["curfew_active"]),
        current_value=curfew, threshold=1,
        unit="alert", city=city, pincode=pincode,
        disruption_hours=_estimate_disruption_hours("T4", curfew),
        detected_at=now, source="News API (Mock)"
    ))

    # T5 — Flood Warning
    flood = 1 if social["flood_warning"] else 0
    results.append(TriggerResult(
        trigger_id="T5", event_type="Flood Warning",
        triggered=bool(social["flood_warning"]),
        current_value=flood, threshold=1,
        unit="alert", city=city, pincode=pincode,
        disruption_hours=_estimate_disruption_hours("T5", flood),
        detected_at=now, source="IMD (Mock)"
    ))

    return results
