#!/usr/bin/env python3
"""
Quick Health Check Script
Tests if all Docker services are responding correctly.
"""

import requests
import time
from datetime import datetime

def check_service(name, url, timeout=5):
    """Check if a service is healthy"""
    try:
        response = requests.get(url, timeout=timeout)
        if response.status_code == 200:
            print(f"✅ {name} - HEALTHY ({response.status_code})")
            return True
        else:
            print(f"⚠️  {name} - UNHEALTHY ({response.status_code})")
            return False
    except requests.ConnectionError:
        print(f"❌ {name} - CONNECTION FAILED")
        return False
    except requests.Timeout:
        print(f"⏱️  {name} - TIMEOUT")
        return False
    except Exception as e:
        print(f"❌ {name} - ERROR: {str(e)}")
        return False

def main():
    print("🏥 Vodacom AI Suite - Health Check")
    print("=" * 50)
    print(f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    services = [
        ("PostgreSQL", "http://localhost:5432"),  # This will fail but that's expected
        ("Fraud Service", "http://localhost:8001/health"),
        ("Churn Service", "http://localhost:8002/health"),
        ("Maintenance Service", "http://localhost:8003/health"),
        ("Aggregator Service", "http://localhost:8004/health"),
        ("Vodacom Simulator", "http://localhost:6000/health"),
        ("Dashboard", "http://localhost:3001"),
    ]
    
    healthy_count = 0
    total_count = len(services) - 1  # Exclude PostgreSQL
    
    for name, url in services:
        if name == "PostgreSQL":
            print(f"ℹ️  {name} - PostgreSQL (check via Docker logs)")
            continue
            
        if check_service(name, url):
            healthy_count += 1
        time.sleep(0.5)  # Small delay between checks
    
    print()
    print("=" * 50)
    if healthy_count == total_count:
        print(f"🎉 ALL SERVICES HEALTHY! ({healthy_count}/{total_count})")
        print("✅ Your Vodacom AI Suite is ready!")
        print("🌐 Open http://localhost:3001 to see the dashboard")
    else:
        print(f"⚠️  {healthy_count}/{total_count} services are healthy")
        print("🔧 Some services need attention")
        
        # Try to test service endpoints
        print("\n🧪 Testing Service Endpoints:")
        test_endpoints = [
            ("Fraud Service", "http://localhost:8001/alerts"),
            ("Churn Service", "http://localhost:8002/alerts"),
            ("Maintenance Service", "http://localhost:8003/alerts"),
            ("Aggregator", "http://localhost:8004/dashboard/alerts"),
        ]
        
        for name, url in test_endpoints:
            check_service(f"{name} Data", url)

if __name__ == "__main__":
    main()