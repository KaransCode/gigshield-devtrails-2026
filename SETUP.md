# 🚀 GigShield — Setup & Run Guide

## Prerequisites
- Python 3.11+
- Node.js 18+
- (Optional) PostgreSQL — SQLite used by default for dev

---

## Backend Setup (FastAPI)

```bash
cd gigshield/backend

# Create virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the API server
uvicorn main:app --reload --port 8000
```

API will be live at: http://localhost:8000
Swagger docs at:    http://localhost:8000/docs

---

## Frontend Setup (React + Vite)

```bash
cd gigshield/frontend

# Install dependencies
npm install

# Run dev server
npm run dev
```

Frontend will be live at: http://localhost:5173

---

## Key API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | /api/workers/register | Register a new delivery partner |
| GET  | /api/workers/{id} | Get worker profile |
| POST | /api/policies/create | Create weekly policy with AI premium |
| GET  | /api/policies/{id}/active | Get active policy |
| POST | /api/claims/submit | Submit + auto-validate a claim |
| GET  | /api/claims/{id}/history | Claim history |
| GET  | /api/triggers/check | Check all 5 parametric triggers |
| GET  | /api/dashboard/worker/{id} | Worker dashboard data |
| GET  | /api/dashboard/admin/overview | Admin/Insurer overview |

---

## Project Structure

```
gigshield/
├── backend/
│   ├── main.py                        # FastAPI entry point
│   ├── requirements.txt
│   └── app/
│       ├── api/                       # Route handlers
│       │   ├── workers.py
│       │   ├── policies.py
│       │   ├── claims.py
│       │   ├── triggers.py
│       │   └── dashboard.py
│       ├── models/models.py           # DB models
│       ├── ml/
│       │   ├── premium_engine.py      # AI dynamic pricing
│       │   └── fraud_detection.py     # Fraud validation
│       └── triggers/
│           └── trigger_engine.py      # Parametric trigger monitor
└── frontend/
    ├── package.json
    └── src/
        ├── App.jsx
        ├── pages/
        │   ├── Onboarding.jsx
        │   ├── Dashboard.jsx
        │   ├── PolicyPage.jsx
        │   ├── ClaimsPage.jsx
        │   └── AdminDashboard.jsx
        ├── components/Navbar.jsx
        └── services/api.js
```
