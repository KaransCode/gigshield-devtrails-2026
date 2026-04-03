"""
GigShield — AI-Powered Dynamic Premium Engine
Uses risk factors to adjust weekly premiums per worker.
"""
from dataclasses import dataclass
from typing import Optional

TIER_CONFIG = {
    "basic":    {"base_premium": 29,  "max_payout": 1000},
    "standard": {"base_premium": 49,  "max_payout": 2000},
    "pro":      {"base_premium": 79,  "max_payout": 3500},
}

# High-risk flood/weather pincodes (mock — expand with real data)
HIGH_RISK_PINCODES = {"560001", "560068", "110001", "400001", "500001"}
MEDIUM_RISK_PINCODES = {"560100", "110085", "400063"}

MONSOON_MONTHS = {6, 7, 8, 9}  # June–September

@dataclass
class PremiumFactors:
    pincode: str
    city: str
    month: int
    weekly_aqi_forecast: float       # predicted AQI for the week
    worker_claims_last_4_weeks: int  # for no-claim bonus
    platform_downtime_risk: float    # 0.0–1.0 score

def calculate_dynamic_premium(tier: str, factors: PremiumFactors) -> dict:
    """
    Calculates the AI-adjusted weekly premium.
    Returns base premium, adjustments breakdown, and final premium.
    """
    config = TIER_CONFIG.get(tier)
    if not config:
        raise ValueError(f"Unknown tier: {tier}")

    base = config["base_premium"]
    adjustments = {}

    # 1. Zone flood/weather risk
    if factors.pincode in HIGH_RISK_PINCODES:
        zone_adj = round(base * 0.15, 2)
        adjustments["zone_risk"] = f"+₹{zone_adj} (High Risk Zone)"
    elif factors.pincode in MEDIUM_RISK_PINCODES:
        zone_adj = round(base * 0.07, 2)
        adjustments["zone_risk"] = f"+₹{zone_adj} (Medium Risk Zone)"
    else:
        zone_adj = 0
        adjustments["zone_risk"] = "₹0 (Low Risk Zone)"

    # 2. Monsoon season surcharge
    if factors.month in MONSOON_MONTHS:
        season_adj = round(base * 0.08, 2)
        adjustments["season"] = f"+₹{season_adj} (Monsoon Season)"
    else:
        season_adj = 0
        adjustments["season"] = "₹0 (Off-Season)"

    # 3. AQI forecast surcharge
    if factors.weekly_aqi_forecast > 300:
        aqi_adj = round(base * 0.03, 2)
        adjustments["aqi"] = f"+₹{aqi_adj} (High AQI Forecast: {factors.weekly_aqi_forecast})"
    else:
        aqi_adj = 0
        adjustments["aqi"] = "₹0 (Normal AQI)"

    # 4. No-claim bonus (discount)
    if factors.worker_claims_last_4_weeks == 0:
        no_claim_adj = -round(base * 0.05, 2)
        adjustments["no_claim_bonus"] = f"₹{no_claim_adj} (No Claim Bonus 🎉)"
    else:
        no_claim_adj = 0
        adjustments["no_claim_bonus"] = "₹0"

    # 5. Platform downtime risk
    platform_adj = round(base * factors.platform_downtime_risk * 0.04, 2)
    adjustments["platform_risk"] = f"+₹{platform_adj} (Platform Downtime Risk)"

    final_premium = round(
        base + zone_adj + season_adj + aqi_adj + no_claim_adj + platform_adj, 2
    )

    return {
        "tier": tier,
        "base_premium": base,
        "adjustments": adjustments,
        "final_premium": final_premium,
        "max_payout": config["max_payout"],
        "savings_vs_base": round(final_premium - base, 2),
    }


def calculate_payout(
    disruption_hours: float,
    avg_weekly_earn: float,
    max_payout: float,
    coverage_multiplier: float = 1.0
) -> float:
    """
    Calculates payout for a validated claim.
    Payout = disruption_hours × hourly_rate × multiplier, capped at max_payout.
    """
    hourly_rate = avg_weekly_earn / (6 * 8)  # 6 days × 8 hours
    raw_payout = disruption_hours * hourly_rate * coverage_multiplier
    return round(min(raw_payout, max_payout), 2)
