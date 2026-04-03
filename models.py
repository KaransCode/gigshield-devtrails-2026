from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, Enum
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime
import enum

Base = declarative_base()

class RiskLevel(str, enum.Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"

class PolicyTier(str, enum.Enum):
    BASIC = "basic"        # ₹29/week → ₹1,000 max payout
    STANDARD = "standard"  # ₹49/week → ₹2,000 max payout
    PRO = "pro"            # ₹79/week → ₹3,500 max payout

class ClaimStatus(str, enum.Enum):
    PENDING = "pending"
    VALIDATING = "validating"
    APPROVED = "approved"
    REJECTED = "rejected"
    PAID = "paid"

class Worker(Base):
    __tablename__ = "workers"
    id              = Column(Integer, primary_key=True, index=True)
    name            = Column(String)
    phone           = Column(String, unique=True)
    email           = Column(String, unique=True)
    platform        = Column(String)          # amazon_flex | flipkart | meesho
    partner_id      = Column(String, unique=True)
    city            = Column(String)
    pincode         = Column(String)
    zone            = Column(String)
    avg_weekly_earn = Column(Float)           # ₹ per week
    risk_level      = Column(Enum(RiskLevel), default=RiskLevel.MEDIUM)
    risk_score      = Column(Float, default=0.5)
    upi_id          = Column(String)
    is_active       = Column(Boolean, default=True)
    created_at      = Column(DateTime, default=datetime.utcnow)

class Policy(Base):
    __tablename__ = "policies"
    id              = Column(Integer, primary_key=True, index=True)
    worker_id       = Column(Integer)
    tier            = Column(Enum(PolicyTier))
    base_premium    = Column(Float)
    final_premium   = Column(Float)           # AI-adjusted
    max_payout      = Column(Float)
    is_active       = Column(Boolean, default=True)
    week_start      = Column(DateTime)
    week_end        = Column(DateTime)
    created_at      = Column(DateTime, default=datetime.utcnow)

class Claim(Base):
    __tablename__ = "claims"
    id              = Column(Integer, primary_key=True, index=True)
    worker_id       = Column(Integer)
    policy_id       = Column(Integer)
    trigger_type    = Column(String)          # T1–T5
    trigger_value   = Column(Float)           # e.g., 62.5 mm rainfall
    disruption_hours= Column(Float)
    payout_amount   = Column(Float)
    status          = Column(Enum(ClaimStatus), default=ClaimStatus.PENDING)
    fraud_score     = Column(Float, default=0.0)  # 0 = clean, 1 = fraud
    is_fraud        = Column(Boolean, default=False)
    event_timestamp = Column(DateTime)
    created_at      = Column(DateTime, default=datetime.utcnow)
    paid_at         = Column(DateTime, nullable=True)

class DisruptionEvent(Base):
    __tablename__ = "disruption_events"
    id              = Column(Integer, primary_key=True, index=True)
    trigger_id      = Column(String)          # T1–T5
    event_type      = Column(String)
    city            = Column(String)
    pincode         = Column(String)
    value           = Column(Float)
    threshold       = Column(Float)
    is_active       = Column(Boolean, default=True)
    detected_at     = Column(DateTime, default=datetime.utcnow)
