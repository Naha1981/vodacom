# data_loader.py
"""
Data loader functions for Vodacom AI Suite
This module provides a clean interface between mock data and future real Vodacom data sources.
When Vodacom provides real API access, only these functions need to be updated.
"""

import json
import os
from typing import List, Dict, Any
from datetime import datetime, timedelta
import random

# Get the base directory for the project
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MOCK_DATA_DIR = os.path.join(BASE_DIR, "mock_data")

def load_fraud_data() -> Dict[str, Any]:
    """
    Load fraud detection data
    Currently: loads from mock_data/fraud_data.json
    Future: will connect to Vodacom fraud detection systems
    """
    try:
        fraud_file = os.path.join(MOCK_DATA_DIR, "fraud_data.json")
        with open(fraud_file, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        # Fallback if mock data file doesn't exist
        return {
            "fraud_transactions": [],
            "metadata": {
                "last_updated": datetime.utcnow().isoformat(),
                "total_records": 0,
                "source": "fallback_demo_data"
            }
        }

def load_churn_data() -> Dict[str, Any]:
    """
    Load customer churn prediction data
    Currently: loads from mock_data/churn_data.json
    Future: will connect to Vodacom customer analytics systems
    """
    try:
        churn_file = os.path.join(MOCK_DATA_DIR, "churn_data.json")
        with open(churn_file, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        # Fallback if mock data file doesn't exist
        return {
            "customers": [],
            "metadata": {
                "last_updated": datetime.utcnow().isoformat(),
                "total_records": 0,
                "source": "fallback_demo_data"
            }
        }

def load_maintenance_data() -> Dict[str, Any]:
    """
    Load network maintenance and device health data
    Currently: loads from mock_data/maintenance_data.json
    Future: will connect to Vodacom network monitoring systems
    """
    try:
        maintenance_file = os.path.join(MOCK_DATA_DIR, "maintenance_data.json")
        with open(maintenance_file, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        # Fallback if mock data file doesn't exist
        return {
            "devices": [],
            "metadata": {
                "last_updated": datetime.utcnow().isoformat(),
                "total_records": 0,
                "source": "fallback_demo_data"
            }
        }

# Utility functions for generating demo data when needed
def generate_demo_fraud_transaction():
    """Generate a single demo fraud transaction for testing"""
    subscriber_ids = ["266_12345678", "266_98765432", "266_55512234", "266_77788899"]
    locations = ["Maseru", "Mafeteng", "Leribe", "Mohale's Hoek", "Unknown"]
    transaction_types = ["airtime_purchase", "mobile_money_transfer", "data_bundle", "international_call"]
    
    amount = random.uniform(50, 20000)
    risk_score = random.randint(10, 100)
    
    return {
        "transaction_id": f"VF_TX_{random.randint(100000, 999999)}",
        "subscriber_id": random.choice(subscriber_ids),
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "amount": round(amount, 2),
        "transaction_type": random.choice(transaction_types),
        "location": random.choice(locations),
        "device_imei": f"35546709632{random.randint(1000, 9999)}",
        "risk_score": risk_score,
        "flagged": risk_score > 80,
        "reason": "high_risk_pattern" if risk_score > 80 else "normal_pattern"
    }

def generate_demo_churn_customer():
    """Generate a single demo customer for churn prediction testing"""
    subscriber_ids = ["266_11111111", "266_22222222", "266_33333333", "266_44444444"]
    locations = ["Maseru", "Mafeteng", "Leribe", "Mohale's Hoek"]
    plans = ["prepaid", "postpaid", "business"]
    
    tenure_months = random.randint(1, 60)
    monthly_usage = random.uniform(500, 15000)
    churn_probability = random.uniform(0.1, 0.9)
    
    return {
        "customer_id": f"CUST_{random.randint(100000, 999999)}",
        "subscriber_id": random.choice(subscriber_ids),
        "tenure_months": tenure_months,
        "monthly_usage_mb": round(monthly_usage, 2),
        "avg_monthly_spend": round(random.uniform(100, 2000), 2),
        "plan_type": random.choice(plans),
        "location": random.choice(locations),
        "support_calls": random.randint(0, 15),
        "churn_probability": round(churn_probability, 3),
        "risk_level": "high" if churn_probability > 0.7 else "medium" if churn_probability > 0.4 else "low",
        "last_updated": datetime.utcnow().isoformat() + "Z"
    }

def generate_demo_maintenance_device():
    """Generate a single demo device for maintenance prediction testing"""
    device_types = ["base_station", "router", "switch", "antenna", "power_unit"]
    locations = ["Maseru_Central", "Mafeteng_North", "Leribe_Station", "Mohales_Hoek_Tower"]
    
    temperature = random.uniform(25, 85)
    uptime_hours = random.randint(100, 8760)  # Up to 1 year
    failure_probability = random.uniform(0.05, 0.95)
    
    return {
        "device_id": f"DEV_{random.randint(100000, 999999)}",
        "device_type": random.choice(device_types),
        "location": random.choice(locations),
        "temperature_celsius": round(temperature, 1),
        "uptime_hours": uptime_hours,
        "error_count": random.randint(0, 50),
        "last_maintenance": (datetime.utcnow() - timedelta(days=random.randint(1, 180))).isoformat() + "Z",
        "failure_probability": round(failure_probability, 3),
        "priority": "critical" if failure_probability > 0.8 else "high" if failure_probability > 0.6 else "medium" if failure_probability > 0.3 else "low",
        "status": "needs_attention" if failure_probability > 0.7 else "operational",
        "last_updated": datetime.utcnow().isoformat() + "Z"
    }

# Integration-ready functions (placeholders for future Vodacom API integration)
def fetch_from_vodacom_fraud_api():
    """
    Placeholder for future Vodacom fraud detection API integration
    TODO: Replace with actual API call when Vodacom provides access
    """
    # Future implementation:
    # import requests
    # response = requests.get("https://vodacom-api.com/fraud/alerts", headers=auth_headers)
    # return response.json()
    
    print("⚠️  Vodacom fraud API not yet connected. Using mock data.")
    return load_fraud_data()

def fetch_from_vodacom_churn_api():
    """
    Placeholder for future Vodacom customer analytics API integration
    TODO: Replace with actual API call when Vodacom provides access
    """
    # Future implementation:
    # import requests
    # response = requests.get("https://vodacom-api.com/analytics/churn", headers=auth_headers)
    # return response.json()
    
    print("⚠️  Vodacom churn API not yet connected. Using mock data.")
    return load_churn_data()

def fetch_from_vodacom_maintenance_api():
    """
    Placeholder for future Vodacom network monitoring API integration
    TODO: Replace with actual API call when Vodacom provides access
    """
    # Future implementation:
    # import requests
    # response = requests.get("https://vodacom-api.com/network/devices", headers=auth_headers)
    # return response.json()
    
    print("⚠️  Vodacom maintenance API not yet connected. Using mock data.")
    return load_maintenance_data()

# Main data fetching functions (these are what the services should use)
def get_fraud_alerts(limit: int = 20) -> List[Dict[str, Any]]:
    """
    Get latest fraud alerts
    This is the main function that services should call
    """
    data = load_fraud_data()
    transactions = data.get("fraud_transactions", [])
    
    # Sort by timestamp (newest first) and limit results
    sorted_transactions = sorted(
        transactions, 
        key=lambda x: x.get("timestamp", ""), 
        reverse=True
    )
    
    return sorted_transactions[:limit]

def get_churn_predictions(limit: int = 20) -> List[Dict[str, Any]]:
    """
    Get latest churn predictions
    This is the main function that services should call
    """
    data = load_churn_data()
    customers = data.get("customers", [])
    
    # Sort by churn probability (highest risk first) and limit results
    sorted_customers = sorted(
        customers,
        key=lambda x: x.get("churn_probability", 0),
        reverse=True
    )
    
    return sorted_customers[:limit]

def get_maintenance_alerts(limit: int = 20) -> List[Dict[str, Any]]:
    """
    Get latest maintenance alerts
    This is the main function that services should call
    """
    data = load_maintenance_data()
    devices = data.get("devices", [])
    
    # Sort by failure probability (highest risk first) and limit results
    sorted_devices = sorted(
        devices,
        key=lambda x: x.get("failure_probability", 0),
        reverse=True
    )
    
    return sorted_devices[:limit]