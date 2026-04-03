from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import workers, policies, claims, triggers, dashboard

app = FastAPI(
    title="GigShield API",
    description="AI-Powered Parametric Income Insurance for E-Commerce Delivery Partners",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(workers.router,    prefix="/api/workers",   tags=["Workers"])
app.include_router(policies.router,   prefix="/api/policies",  tags=["Policies"])
app.include_router(claims.router,     prefix="/api/claims",    tags=["Claims"])
app.include_router(triggers.router,   prefix="/api/triggers",  tags=["Triggers"])
app.include_router(dashboard.router,  prefix="/api/dashboard", tags=["Dashboard"])

@app.get("/")
def root():
    return {"message": "GigShield API is live 🚀"}
