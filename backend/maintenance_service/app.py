# backend/maintenance_service/app.py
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
from database import get_db, MaintenanceAlert

# Add project root to path for data connector imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from data_loader import get_maintenance_alerts as get_vodacom_maintenance_data, generate_demo_maintenance_device
from connectors.vodacom_monitoring_connector import get_device_alerts, get_system_health

app = FastAPI(title="Maintenance Service")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class MaintenanceRequest(BaseModel):
    device_id: str
    temperature: float
    errors: int

@app.post("/check")
def check_failure(req: MaintenanceRequest, db: Session = Depends(get_db)):
    # Simple rule: failure likely if errors > 3 or temperature > 80
    predicted_failure = 1 if (req.errors > 3 or req.temperature > 80) else 0
    failure_probability = 0.85 if predicted_failure else 0.15
    
    # Determine priority based on conditions
    if req.temperature > 90 or req.errors > 10:
        priority = "critical"
    elif req.temperature > 80 or req.errors > 5:
        priority = "high"
    elif req.temperature > 70 or req.errors > 3:
        priority = "medium"
    else:
        priority = "low"
    
    status = "needs_attention" if predicted_failure else "operational"
    rec_id = str(uuid.uuid4())
    ts = datetime.utcnow()
    
    # Create maintenance alert record
    maintenance_alert = MaintenanceAlert(
        id=rec_id,
        device_id=req.device_id,
        temperature_celsius=req.temperature,
        error_count=req.errors,
        failure_probability=failure_probability,
        priority=priority,
        status=status,
        timestamp=ts
    )
    
    db.add(maintenance_alert)
    db.commit()
    db.refresh(maintenance_alert)
    
    return {
        "id": rec_id,
        "device_id": req.device_id,
        "predicted_failure": bool(predicted_failure),
        "failure_probability": failure_probability,
        "priority": priority,
        "status": status,
        "ts": ts.isoformat()
    }

@app.get("/alerts")
def get_alerts(limit: int = 20, db: Session = Depends(get_db)):
    alerts = db.query(MaintenanceAlert).order_by(MaintenanceAlert.timestamp.desc()).limit(limit).all()
    return [
        {
            "id": alert.id,
            "device_id": alert.device_id,
            "device_type": alert.device_type,
            "location": alert.location,
            "temperature": alert.temperature_celsius,
            "errors": alert.error_count,
            "failure_probability": alert.failure_probability,
            "priority": alert.priority,
            "status": alert.status,
            "predicted_failure": alert.failure_probability > 0.5,
            "ts": alert.timestamp.isoformat() if alert.timestamp else None,
        }
        for alert in alerts
    ]

# NEW: Vodacom data integration endpoints (ready for real data)
@app.get("/vodacom/devices")
def get_vodacom_device_alerts(severity: str = "all", limit: int = 20):
    """
    Get device alerts from Vodacom monitoring systems
    Currently uses mock data, but ready for real Vodacom integration
    """
    try:
        alerts = get_device_alerts(severity=severity)
        return alerts[:limit]
    except Exception as e:
        # Fallback to generating demo data if mock files aren't available
        return [generate_demo_maintenance_device() for _ in range(min(5, limit))]

@app.get("/vodacom/health")
def get_vodacom_system_health():
    """
    Get system health from Vodacom monitoring connector
    Currently uses mock data, but ready for real monitoring integration
    """
    try:
        return get_system_health()
    except Exception as e:
        return {"error": "Vodacom monitoring not connected", "using_demo_mode": True}

@app.get("/health")
def health_check():
    """
    Health check endpoint for service monitoring
    """
    return {
        "service": "maintenance_service",
        "status": "healthy", 
        "timestamp": datetime.utcnow().isoformat(),
        "vodacom_integration": "ready",
        "demo_mode": True
    }