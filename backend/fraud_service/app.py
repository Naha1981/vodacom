# backend/fraud_service/app.py
from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy.orm import Session
from datetime import datetime
import uuid
from typing import Optional, List
import sys
import os

# Database imports
from database import get_db, FraudAlert

# Add project root to path for data connector imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from data_loader import get_fraud_alerts as get_vodacom_fraud_data, generate_demo_fraud_transaction
from connectors.vodacom_db_connector import VodacomDBConnector

app = FastAPI(title="Fraud Service")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Transaction(BaseModel):
    transaction_id: str
    subscriber_id: str
    amount: float
    calls: Optional[int] = 0

@app.post("/check")
def check(tx: Transaction, db: Session = Depends(get_db)):
    # Simple, transparent rule-based detector (clear to replace with ML later)
    threshold = 10000.0
    is_fraud = tx.amount > threshold
    risk_score = min(100, int(tx.amount / threshold * 100))  # 0..100
    reason = "amount > 10000" if is_fraud else "normal"
    rec_id = str(uuid.uuid4())
    ts = datetime.utcnow()

    # Create fraud alert record
    fraud_alert = FraudAlert(
        id=rec_id,
        transaction_id=tx.transaction_id,
        subscriber_id=tx.subscriber_id,
        amount=tx.amount,
        risk_score=risk_score,
        flagged=is_fraud,
        reason=reason,
        timestamp=ts
    )
    
    db.add(fraud_alert)
    db.commit()
    db.refresh(fraud_alert)

    return {
        "id": rec_id,
        "transaction_id": tx.transaction_id,
        "is_fraud": bool(is_fraud),
        "risk_score": risk_score,
        "reason": reason,
        "ts": ts.isoformat(),
    }

@app.get("/alerts")
def get_alerts(limit: int = 20, db: Session = Depends(get_db)):
    alerts = db.query(FraudAlert).order_by(FraudAlert.timestamp.desc()).limit(limit).all()
    result = [
        {
            "id": alert.id,
            "transaction_id": alert.transaction_id,
            "subscriber_id": alert.subscriber_id,
            "amount": alert.amount,
            "risk_score": alert.risk_score,
            "flagged": alert.flagged,
            "reason": alert.reason,
            "ts": alert.timestamp.isoformat() if alert.timestamp else None,
        }
        for alert in alerts
    ]
    return result

# NEW: Vodacom data integration endpoints (ready for real data)
@app.get("/vodacom/alerts")
def get_vodacom_alerts(limit: int = 20):
    """
    Get fraud alerts from Vodacom data sources
    Currently uses mock data, but ready for real Vodacom integration
    """
    try:
        return get_vodacom_fraud_data(limit=limit)
    except Exception as e:
        # Fallback to generating demo data if mock files aren't available
        return [generate_demo_fraud_transaction() for _ in range(min(5, limit))]

@app.get("/vodacom/transactions") 
def get_vodacom_transactions(limit: int = 20):
    """
    Get transaction data from Vodacom database connector
    Currently uses mock data, but ready for real database integration
    """
    try:
        connector = VodacomDBConnector()
        transactions = connector.get_transaction_history()
        return transactions[:limit]
    except Exception as e:
        return {"error": "Vodacom database not connected", "using_demo_mode": True}

@app.get("/health")
def health_check():
    """
    Health check endpoint for service monitoring
    """
    return {
        "service": "fraud_service",
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "vodacom_integration": "ready",
        "demo_mode": True
    }