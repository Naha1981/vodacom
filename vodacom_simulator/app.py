# Vodacom API Simulator - Realistic data for demo/pitch
from flask import Flask, jsonify
from flask_cors import CORS
import random
import datetime
import time
import threading
from typing import Dict, List

app = Flask(__name__)
CORS(app)

# Global data store for realistic streaming
live_data = {
    "network_metrics": {
        "total_users": 1250000,
        "active_users": 850000,
        "data_usage_gb": 25000,
        "call_success_rate": 98.5,
        "network_latency_ms": 45
    },
    "fraud_stats": {
        "alerts_today": 12,
        "high_risk_accounts": 3,
        "total_amount_flagged": 125000,
        "false_positive_rate": 0.15
    },
    "churn_stats": {
        "churn_rate_percent": 3.2,
        "customers_at_risk": 35000,
        "retention_success_rate": 0.78,
        "high_value_at_risk": 8500
    },
    "maintenance_stats": {
        "ongoing_issues": 2,
        "planned_maintenance": 1,
        "critical_issues": 0,
        "network_uptime": 99.7,
        "devices_monitored": 1247
    }
}

def simulate_live_changes():
    """Background thread to simulate realistic changes in telecom data"""
    while True:
        # Simulate network usage fluctuations (peak hours, etc.)
        hour = datetime.datetime.now().hour
        peak_multiplier = 1.4 if 18 <= hour <= 22 else 1.0
        
        # Update network metrics
        live_data["network_metrics"]["active_users"] = int(
            850000 + random.randint(-50000, 100000) * peak_multiplier
        )
        live_data["network_metrics"]["data_usage_gb"] = int(
            25000 + random.randint(-2000, 5000) * peak_multiplier
        )
        live_data["network_metrics"]["network_latency_ms"] = round(
            45 + random.uniform(-10, 15), 1
        )
        
        # Simulate fraud detection activity
        live_data["fraud_stats"]["alerts_today"] += random.choice([0, 0, 0, 1])
        if random.random() < 0.1:  # 10% chance of high-risk account detection
            live_data["fraud_stats"]["high_risk_accounts"] += 1
        
        # Simulate churn predictions
        live_data["churn_stats"]["churn_rate_percent"] = round(
            3.2 + random.uniform(-0.3, 0.3), 2
        )
        live_data["churn_stats"]["customers_at_risk"] += random.randint(-100, 200)
        
        # Simulate maintenance events
        if random.random() < 0.05:  # 5% chance of new maintenance issue
            live_data["maintenance_stats"]["ongoing_issues"] += 1
        if random.random() < 0.02:  # 2% chance of critical issue
            live_data["maintenance_stats"]["critical_issues"] = min(
                live_data["maintenance_stats"]["critical_issues"] + 1, 3
            )
        
        time.sleep(30)  # Update every 30 seconds

# Start background simulation
threading.Thread(target=simulate_live_changes, daemon=True).start()

@app.route("/health")
def health():
    """Health check for the simulator"""
    return jsonify({
        "service": "vodacom_simulator",
        "status": "healthy",
        "timestamp": datetime.datetime.now().isoformat(),
        "simulating": "live_vodacom_data"
    })

@app.route("/network/usage")
def network_usage():
    """Simulate Vodacom network usage data"""
    return jsonify({
        "timestamp": datetime.datetime.now().isoformat(),
        "service": "network_monitoring",
        "data": live_data["network_metrics"],
        "regions": {
            "Maseru": {
                "users": random.randint(300000, 400000),
                "coverage": round(random.uniform(96, 99), 1)
            },
            "Mafeteng": {
                "users": random.randint(80000, 120000),
                "coverage": round(random.uniform(92, 96), 1)
            },
            "Leribe": {
                "users": random.randint(60000, 90000),
                "coverage": round(random.uniform(88, 94), 1)
            }
        }
    })

@app.route("/fraud/alerts")
def fraud_alerts():
    """Simulate Vodacom fraud detection alerts"""
    return jsonify({
        "timestamp": datetime.datetime.now().isoformat(),
        "service": "fraud_detection",
        "summary": live_data["fraud_stats"],
        "recent_alerts": [
            {
                "alert_id": f"FRD_{random.randint(100000, 999999)}",
                "subscriber_id": f"266_{random.randint(10000000, 99999999)}",
                "amount": round(random.uniform(5000, 50000), 2),
                "risk_score": random.randint(80, 100),
                "location": random.choice(["Maseru", "Mafeteng", "Leribe", "Mohale's Hoek"]),
                "timestamp": (datetime.datetime.now() - datetime.timedelta(minutes=random.randint(1, 60))).isoformat()
            }
            for _ in range(random.randint(2, 6))
        ]
    })

@app.route("/churn/predictions")
def churn_predictions():
    """Simulate Vodacom churn prediction data"""
    return jsonify({
        "timestamp": datetime.datetime.now().isoformat(),
        "service": "churn_analytics",
        "summary": live_data["churn_stats"],
        "high_risk_customers": [
            {
                "customer_id": f"CUST_{random.randint(100000, 999999)}",
                "subscriber_id": f"266_{random.randint(10000000, 99999999)}",
                "churn_probability": round(random.uniform(0.7, 0.95), 3),
                "tenure_months": random.randint(6, 48),
                "last_payment_days": random.randint(15, 90),
                "segment": random.choice(["postpaid", "prepaid", "business"])
            }
            for _ in range(random.randint(5, 12))
        ]
    })

@app.route("/maintenance/status")
def maintenance_status():
    """Simulate Vodacom network maintenance data"""
    return jsonify({
        "timestamp": datetime.datetime.now().isoformat(),
        "service": "network_maintenance",
        "summary": live_data["maintenance_stats"],
        "active_issues": [
            {
                "issue_id": f"MAINT_{random.randint(100000, 999999)}",
                "device_id": f"DEV_{random.randint(100000, 999999)}",
                "location": random.choice(["Maseru_Central", "Mafeteng_North", "Leribe_Station"]),
                "issue_type": random.choice(["temperature_alert", "power_fluctuation", "connectivity_issue"]),
                "severity": random.choice(["low", "medium", "high", "critical"]),
                "estimated_fix_hours": random.randint(1, 24)
            }
            for _ in range(live_data["maintenance_stats"]["ongoing_issues"])
        ]
    })

@app.route("/realtime/dashboard")
def realtime_dashboard():
    """Combined real-time dashboard data"""
    return jsonify({
        "timestamp": datetime.datetime.now().isoformat(),
        "system_status": "operational",
        "network": live_data["network_metrics"],
        "fraud": live_data["fraud_stats"],
        "churn": live_data["churn_stats"],
        "maintenance": live_data["maintenance_stats"],
        "last_updated": datetime.datetime.now().isoformat()
    })

@app.route("/customer/<subscriber_id>")
def customer_profile(subscriber_id):
    """Simulate individual customer data lookup"""
    return jsonify({
        "subscriber_id": subscriber_id,
        "status": "active",
        "plan": random.choice(["prepaid", "postpaid", "business"]),
        "tenure_months": random.randint(6, 60),
        "monthly_spend": round(random.uniform(100, 1500), 2),
        "risk_scores": {
            "fraud": random.randint(10, 90),
            "churn": round(random.uniform(0.1, 0.8), 3)
        },
        "location": random.choice(["Maseru", "Mafeteng", "Leribe"]),
        "last_activity": (datetime.datetime.now() - datetime.timedelta(hours=random.randint(1, 48))).isoformat()
    })

@app.route("/test/generate_data")
def generate_test_data():
    """Generate test data for all services"""
    return jsonify({
        "message": "Test data generation triggered",
        "fraud_alerts": random.randint(5, 15),
        "churn_predictions": random.randint(10, 25),
        "maintenance_alerts": random.randint(2, 8),
        "timestamp": datetime.datetime.now().isoformat()
    })

if __name__ == "__main__":
    print("🚀 Vodacom API Simulator starting...")
    print("📊 Simulating realistic Lesotho telecom data")
    print("🔗 Available endpoints:")
    print("   - /network/usage")
    print("   - /fraud/alerts")
    print("   - /churn/predictions") 
    print("   - /maintenance/status")
    print("   - /realtime/dashboard")
    print("   - /customer/<subscriber_id>")
    app.run(host="0.0.0.0", port=6000, debug=True)