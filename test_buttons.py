#!/usr/bin/env python3
"""
Quick Button Test Script
Tests if the dashboard buttons are working correctly by posting to the services.
"""

import requests
import json
import time
from datetime import datetime

def test_fraud_service():
    """Test fraud service button functionality"""
    print("🔒 Testing Fraud Service...")
    try:
        response = requests.post("http://localhost:8001/check", json={
            "transaction_id": f"test_tx_{int(time.time())}",
            "subscriber_id": f"266_{int(time.time() % 90000000 + 10000000)}",
            "amount": 15000
        }, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Fraud Service OK - Risk Score: {data.get('risk_score', 'N/A')}")
            return True
        else:
            print(f"❌ Fraud Service Error: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Fraud Service Connection Error: {e}")
        return False

def test_churn_service():
    """Test churn service button functionality"""
    print("📉 Testing Churn Service...")
    try:
        response = requests.post("http://localhost:8002/predict", json={
            "subscriber_id": f"266_{int(time.time() % 90000000 + 10000000)}",
            "calls": 50,
            "complaints": 3,
            "avg_usage": 25.5
        }, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Churn Service OK - Risk Level: {data.get('risk_level', 'N/A')}")
            return True
        else:
            print(f"❌ Churn Service Error: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Churn Service Connection Error: {e}")
        return False

def test_maintenance_service():
    """Test maintenance service button functionality"""
    print("🔧 Testing Maintenance Service...")
    try:
        response = requests.post("http://localhost:8003/check", json={
            "device_id": f"TEST_DEV_{int(time.time())}",
            "temperature": 85.0,
            "errors": 5
        }, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Maintenance Service OK - Priority: {data.get('priority', 'N/A')}")
            return True
        else:
            print(f"❌ Maintenance Service Error: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Maintenance Service Connection Error: {e}")
        return False

def test_aggregator_service():
    """Test aggregator service for dashboard data"""
    print("🔗 Testing Aggregator Service...")
    try:
        response = requests.get("http://localhost:8004/dashboard/alerts", timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            fraud_count = len(data.get('fraud', []))
            churn_count = len(data.get('churn', []))
            maintenance_count = len(data.get('maintenance', []))
            print(f"✅ Aggregator Service OK - Fraud: {fraud_count}, Churn: {churn_count}, Maintenance: {maintenance_count}")
            return True
        else:
            print(f"❌ Aggregator Service Error: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Aggregator Service Connection Error: {e}")
        return False

def main():
    print("🧪 Testing Dashboard Button Functionality")
    print("=" * 50)
    print("This script tests the same endpoints that your dashboard buttons use.")
    print()
    
    # Test all services
    results = []
    results.append(test_fraud_service())
    print()
    results.append(test_churn_service())
    print()
    results.append(test_maintenance_service())
    print()
    results.append(test_aggregator_service())
    print()
    
    # Summary
    print("=" * 50)
    if all(results):
        print("🎉 ALL TESTS PASSED!")
        print("✅ Your dashboard buttons should be working now.")
        print("📊 Open http://localhost:3000 and try clicking the buttons.")
    else:
        print("⚠️  Some services are not responding.")
        print("🐳 Make sure Docker containers are running:")
        print("   docker-compose up --build")
        print("   Or run: start.bat")
    
    print("\n🔍 If buttons still don't work:")
    print("1. Open browser dev tools (F12)")
    print("2. Look at Console tab for JavaScript errors")
    print("3. Look at Network tab to see if requests are being made")
    print("4. Make sure all Docker services are healthy")

if __name__ == "__main__":
    main()