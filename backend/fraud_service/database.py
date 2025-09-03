# backend/fraud_service/database.py
import os
from sqlalchemy import create_engine, Column, String, Float, Integer, DateTime, Boolean, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy.sql import func
import uuid

# Database configuration
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://vodacom_user:vodacom_password_2024@localhost:5432/vodacom_ai")

# Create SQLAlchemy engine
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

class FraudAlert(Base):
    __tablename__ = "fraud_alerts"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    transaction_id = Column(String, nullable=False)
    subscriber_id = Column(String, nullable=False)
    amount = Column(Float, nullable=False)
    transaction_type = Column(String)
    location = Column(String)
    device_imei = Column(String)
    risk_score = Column(Integer, nullable=False)
    flagged = Column(Boolean, default=False)
    reason = Column(Text)
    timestamp = Column(DateTime(timezone=True), server_default=func.now())
    created_at = Column(DateTime(timezone=True), server_default=func.now())

# Create tables
Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_db_session():
    """Get database session for direct use"""
    return SessionLocal()