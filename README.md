# gigshield-devtrails-2026
AI-Powered Parametric Insurance for E-Commerce Delivery Partners.

# 📦 GigShield — AI-Powered Parametric Income Insurance for E-Commerce Delivery Partners

> **Guidewire DEVTrails 2026 | Team Submission | Phase 1**


## 🎯 Problem Statement

India's e-commerce delivery partners working with platforms like **Amazon, Flipkart, Meesho, and Myntra** face a silent financial crisis. When external disruptions strike — extreme weather events, city-wide curfews, or sudden zone closures — their deliveries halt completely, and so does their income.

These workers earn **₹15,000–₹25,000/month** on average. A single disrupted week can wipe out **20–30% of their monthly earnings**, with zero compensation and no safety net.

**GigShield** is a fully automated, AI-driven parametric income insurance platform built exclusively to protect e-commerce delivery partners against income loss from uncontrollable external disruptions.

---

## 👤 Persona: E-Commerce Delivery Partner

### Who We're Protecting

| Attribute | Details |
|---|---|
| **Platforms** | Amazon Flex, Flipkart Delivery, Meesho Logistics, Myntra |
| **Work Pattern** | 6–8 hours/day, 6 days/week |
| **Average Weekly Earnings** | ₹3,500 – ₹6,000 |
| **Primary Risk Zones** | Urban metros & tier-2 cities |
| **Pain Point** | No income during external disruptions; no existing protection |

### Persona-Based Scenario

**Scenario 1 — Ravi, Amazon Flex Partner, Bengaluru:**
Ravi completes 25–30 deliveries per day during normal conditions. When Bengaluru receives heavy rainfall (>50mm/day), Amazon suspends delivery operations in waterlogged zones. Ravi loses 2–3 full working days, amounting to a ₹1,200–₹1,800 income loss that week — with no recourse.

**Scenario 2 — Priya, Flipkart Partner, Delhi:**
During a sudden curfew following local unrest, Priya cannot access her pickup hub for 36 hours. She loses ₹1,500 in delivery income. Under GigShield, a parametric trigger automatically detects the curfew via a government alert API and initiates her claim — no action needed from Priya.

---

## 🔄 Application Workflow

```
[Worker Onboarding] 
        ↓
[Risk Profiling & AI Premium Calculation]
        ↓
[Weekly Policy Activation & Payment]
        ↓
[Real-Time Disruption Monitoring — 24/7]
        ↓
[Parametric Trigger Detected]
        ↓
[Fraud Validation Engine]
        ↓
[Auto Claim Initiation — Zero Touch]
        ↓
[Instant Payout to Worker's UPI/Bank]
        ↓
[Dashboard Update & Notification]
```

### Detailed Flow

1. **Onboarding:** Worker registers using their platform partner ID (Amazon Flex ID / Flipkart Partner ID), city/zone, and average weekly earnings. KYC via Aadhaar/PAN.
2. **Risk Profiling:** AI model scores the worker based on their delivery zone's historical disruption frequency, seasonal risk, and platform-specific downtime patterns.
3. **Policy Activation:** Worker selects a coverage tier and pays a weekly premium (auto-deducted every Monday). Policy is active immediately.
4. **Monitoring:** GigShield continuously monitors weather APIs, traffic disruption feeds, and government alert systems for the worker's active delivery zones.
5. **Trigger Detection:** When a qualifying disruption event is detected (e.g., rainfall > 50mm, AQI > 400, curfew alert), the system cross-references the worker's active zone and scheduled hours.
6. **Fraud Validation:** AI engine validates the claim against GPS history, platform login data, and peer-zone comparison before approving.
7. **Payout:** Approved claims are processed instantly to the worker's UPI ID or bank account — no forms, no waiting.

---

## 💰 Weekly Premium Model

### Why Weekly?

E-commerce delivery partners are paid weekly by their platforms. Aligning insurance premiums to this cycle ensures affordability and reduces dropout rates. No monthly commitments — workers subscribe week to week.

### Coverage Tiers

| Tier | Weekly Premium | Max Weekly Payout | Coverage Hours/Day |
|---|---|---|---|
| 🥉 Basic Shield | ₹29 | ₹1,000 | Up to 4 hrs lost |
| 🥈 Standard Shield | ₹49 | ₹2,000 | Up to 6 hrs lost |
| 🥇 Pro Shield | ₹79 | ₹3,500 | Up to 8 hrs lost |

### Dynamic Premium Calculation (AI-Driven)

The base premium is adjusted weekly by our ML model using:

| Factor | Impact on Premium |
|---|---|
| Delivery Zone Flood History | +5% to +15% if high-risk zone |
| Current Season (Monsoon/Winter) | +8% during monsoon months |
| AQI Forecast for the week | +3% if AQI predicted > 300 |
| Worker's Claim History | -5% for 0 claims in last 4 weeks (no-claim bonus) |
| Platform Downtime Patterns | +4% for zones with frequent app-level disruptions |

**Example:** Ravi (Standard Shield) in Bengaluru during monsoon:
> Base ₹49 + Zone Risk (+₹6) + Monsoon Season (+₹4) − No-Claim Bonus (−₹2) = **₹57/week**

---

## ⚡ Parametric Triggers

These are the automated, objective conditions that initiate a claim — no manual filing required.

| Trigger ID | Event | Threshold | Data Source |
|---|---|---|---|
| T1 | Heavy Rainfall | > 50mm in 6 hours in active zone | OpenWeatherMap API |
| T2 | Extreme Heat | Temperature > 45°C for 3+ consecutive hours | OpenWeatherMap API |
| T3 | Severe Air Pollution | AQI > 400 (Severe) in delivery zone | CPCB API / IQAir API |
| T4 | Curfew / Section 144 | Government-issued zone restriction alert | News API + Government Alert Feed |
| T5 | Flash Floods / Natural Disaster | IMD flood warning issued for pincode | IMD API (mock) |

**Claim Payout Formula:**
```
Payout = (Disruption Hours × Worker's Hourly Rate) × Coverage Multiplier
Max Payout capped at selected tier limit
```

---

## 🤖 AI/ML Integration Plan

### 1. Dynamic Premium Engine
- **Model:** Gradient Boosted Trees (XGBoost / LightGBM)
- **Features:** Zone risk score, historical disruption frequency, season, AQI forecast, worker claim history
- **Output:** Adjusted weekly premium per worker
- **Training Data:** Historical IMD weather data, CPCB AQI data, mock delivery downtime logs

### 2. Fraud Detection System
- **Anomaly Detection:** Isolation Forest to flag statistically unusual claim patterns
- **Location Validation:** Cross-reference worker's GPS history with declared zone during disruption
- **Peer Comparison:** If only 1 worker claims in a zone where 50 others did not, flag for review
- **Duplicate Prevention:** Hash-based deduplication on Trigger ID + Worker ID + Date
- **GPS Spoofing Detection:** Velocity checks — if worker location jumps impossibly fast, reject

### 3. Risk Profiling Model
- **Model:** Logistic Regression / Random Forest classifier
- **Input:** Pincode, delivery platform, working hours, historical zone data
- **Output:** Risk Score (Low / Medium / High) that determines base premium tier

### 4. Predictive Disruption Alerts
- **Model:** Time-series forecasting (Prophet / LSTM)
- **Use:** Predict likelihood of disruption next week → proactively recommend coverage upgrades to workers

---

## 🏗️ Tech Stack

### Frontend
| Component | Technology |
|---|---|
| Framework | React.js (Vite) |
| UI Library | Tailwind CSS + shadcn/ui |
| State Management | Zustand |
| Charts/Analytics | Recharts |
| Maps | Leaflet.js |

### Backend
| Component | Technology |
|---|---|
| Framework | Python + FastAPI |
| Database | PostgreSQL (primary) + Redis (caching) |
| ML/AI | scikit-learn, XGBoost, Prophet |
| Task Queue | Celery + Redis (for async trigger monitoring) |
| Authentication | JWT + OAuth2 |

### Integrations
| Service | Purpose | Mode |
|---|---|---|
| OpenWeatherMap API | Weather trigger monitoring | Free tier |
| IQAir / CPCB API | AQI monitoring | Free tier / Mock |
| News API | Curfew / social disruption detection | Mock |
| Razorpay (Test Mode) | Premium collection + payout simulation | Sandbox |
| IMD API | Flood/disaster alerts | Mock |

### Infrastructure
| Component | Technology |
|---|---|
| Hosting | AWS EC2 / Render |
| CI/CD | GitHub Actions |
| Containerization | Docker |
| Monitoring | Basic logging + Sentry |

---

## 📁 Repository Structure (Planned)

```
gigshield/
├── frontend/                  # React app
│   ├── src/
│   │   ├── pages/             # Onboarding, Dashboard, Policy, Claims
│   │   ├── components/        # Reusable UI components
│   │   └── services/          # API calls
├── backend/                   # FastAPI app
│   ├── app/
│   │   ├── api/               # Route handlers
│   │   ├── models/            # DB models (SQLAlchemy)
│   │   ├── services/          # Business logic
│   │   ├── ml/                # AI/ML models
│   │   └── triggers/          # Parametric trigger engine
├── ml_models/                 # Training scripts & saved models
├── mock_data/                 # Simulated API responses
├── docs/                      # Architecture diagrams
└── README.md
```

---

## 🗓️ Development Plan

### Phase 1 (March 4–20) — Ideation & Foundation ✅
- [x] Persona research and scenario definition
- [x] Weekly premium model design
- [x] Parametric trigger identification
- [x] Tech stack finalization

### Phase 2 (March 21 – April 4) — Build Core
- [ ] Worker registration & onboarding flow
- [ ] Dynamic premium calculation API
- [ ] Policy creation and management module
- [ ] 3–5 parametric trigger integrations (weather, AQI, curfew)
- [ ] Basic claims management workflow
- [ ] Initial fraud detection (anomaly flagging)

### Phase 3 (April 5–17) — Scale & Polish
- [ ] Advanced fraud detection (GPS spoofing, peer comparison)
- [ ] Razorpay sandbox payout simulation
- [ ] Worker dashboard (earnings protected, active coverage)
- [ ] Admin/Insurer dashboard (loss ratios, predictive analytics)
- [ ] 5-minute demo video + final pitch deck

---


## 👥 Team

> *Team Rocket*
- 1. Karan Singh
- 2. Vishal Mehta
- 3. Arpit
- 4. Tanya Arora

---
