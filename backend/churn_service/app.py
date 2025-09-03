# backend/churn_service/app.py
from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy.orm import Session
from datetime import datetime
import uuid
from typing import Optional
import sys
import os

# Database imports
from database import get_db, ChurnPrediction

# Add project root to path for data connector imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from data_loader import get_churn_predictions as get_vodacom_churn_data, generate_demo_churn_customer
from connectors.vodacom_db_connector import VodacomDBConnector

app = FastAPI(title="Churn Service")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChurnRequest(BaseModel):
    subscriber_id: str
    calls: int
    complaints: int
    avg_usage: float  # percent 0..100

@app.post("/predict")
def predict_churn(req: ChurnRequest, db: Session = Depends(get_db)):
    # Simple heuristic model for demo:
    # more complaints -> higher risk, lower avg_usage -> higher risk
    base = 0.02
    score = base + 0.08 * req.complaints + 0.6 * max(0, (50 - req.avg_usage) / 100)
    churn_prob = min(0.99, max(0.0, score))
    rec_id = str(uuid.uuid4())
    ts = datetime.utcnow()
    
    # Determine risk level
    if churn_prob > 0.7:
        risk_level = "high"
    elif churn_prob > 0.4:
        risk_level = "medium"
    else:
        risk_level = "low"

    # Create churn prediction record
    churn_prediction = ChurnPrediction(
        id=rec_id,
        customer_id=f"CUST_{req.subscriber_id}",
        subscriber_id=req.subscriber_id,
        support_calls=req.complaints,
        churn_probability=churn_prob,
        risk_level=risk_level,
        timestamp=ts
    )
    
    db.add(churn_prediction)
    db.commit()
    db.refresh(churn_prediction)

    return {
        "id": rec_id, 
        "subscriber_id": req.subscriber_id, 
        "churn_prob": float(churn_prob),
        "risk_level": risk_level,
        "ts": ts.isoformat()
    }

@app.get("/alerts")
def get_alerts(limit: int = 20, db: Session = Depends(get_db)):
    predictions = db.query(ChurnPrediction).order_by(ChurnPrediction.timestamp.desc()).limit(limit).all()
    return [
        {
            "id": pred.id,
            "customer_id": pred.customer_id,
            "subscriber_id": pred.subscriber_id,
            "churn_prob": pred.churn_probability,
            "risk_level": pred.risk_level,
            "support_calls": pred.support_calls,
            "ts": pred.timestamp.isoformat() if pred.timestamp else None,
        }
        for pred in predictions
    ]

# NEW: Vodacom data integration endpoints (ready for real data)
@app.get("/vodacom/predictions")
def get_vodacom_churn_predictions(limit: int = 20):
    """
    Get churn predictions from Vodacom data sources
    Currently uses mock data, but ready for real Vodacom integration
    """
    try:
        return get_vodacom_churn_data(limit=limit)
    except Exception as e:
        # Fallback to generating demo data if mock files aren't available
        return [generate_demo_churn_customer() for _ in range(min(5, limit))]

@app.get("/vodacom/customers")
def get_vodacom_customers(limit: int = 20):
    """
    Get customer data from Vodacom database connector
    Currently uses mock data, but ready for real database integration
    """
    try:
        connector = VodacomDBConnector()
        customers = connector.get_customer_data()
        return customers[:limit]
    except Exception as e:
        return {"error": "Vodacom database not connected", "using_demo_mode": True}

@app.get("/health")
def health_check():
    """
    Health check endpoint for service monitoring
    """
    return {
        "service": "churn_service", 
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "vodacom_integration": "ready",
        "demo_mode": True
    }