#!/usr/bin/env python3
"""
Docker Test Script for Vodacom AI Suite
Tests all services running in Docker containers
"""

import requests
import json
import time
import sys
from datetime import datetime

class DockerTestSuite:
    def __init__(self):
        self.base_urls = {
            'fraud': 'http://localhost:8001',
            'churn': 'http://localhost:8002', 
            'maintenance': 'http://localhost:8003',
            'aggregator': 'http://localhost:8004',
            'simulator': 'http://localhost:6000',
            'dashboard': 'http://localhost:3000'
        }
        self.results = []
        
    def log(self, message: str, status: str = "INFO"):
        """Log test results with timestamp"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        print(f"[{timestamp}] [{status}] {message}")
        self.results.append({
            'timestamp': timestamp,
            'status': status,
            'message': message
        })
    
    def test_service_health(self, service: str) -> bool:
        """Test if a service is running and responsive"""
        try:
            url = f"{self.base_urls[service]}/health"
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                data = response.json()
                self.log(f"✅ {service.title()} service: {data.get('status', 'unknown')}", "PASS")
                return True
            else:
                self.log(f"❌ {service.title()} returned status {response.status_code}", "FAIL")
                return False
        except requests.exceptions.RequestException as e:
            self.log(f"❌ {service.title()} not responding: {str(e)}", "FAIL")
            return False
    
    def test_postgres_integration(self) -> bool:
        """Test PostgreSQL integration by creating test records"""
        self.log("Testing PostgreSQL integration...")
        
        try:
            # Test fraud service database
            fraud_data = {
                "transaction_id": f"test_tx_{int(time.time())}",
                "subscriber_id": "266_TEST_USER",
                "amount": 15000
            }
            response = requests.post(f"{self.base_urls['fraud']}/check", json=fraud_data, timeout=10)
            if response.status_code == 200:
                self.log("✅ Fraud service PostgreSQL integration working")
            else:
                self.log(f"❌ Fraud service DB error: {response.status_code}", "FAIL")
                return False
            
            # Test churn service database  
            churn_data = {
                "subscriber_id": f"266_TEST_{int(time.time())}",
                "calls": 50,
                "complaints": 3,
                "avg_usage": 25.5
            }
            response = requests.post(f"{self.base_urls['churn']}/predict", json=churn_data, timeout=10)
            if response.status_code == 200:
                self.log("✅ Churn service PostgreSQL integration working")
            else:
                self.log(f"❌ Churn service DB error: {response.status_code}", "FAIL")
                return False
                
            # Test maintenance service database
            maintenance_data = {
                "device_id": f"TEST_DEV_{int(time.time())}",
                "temperature": 85.0,
                "errors": 5
            }
            response = requests.post(f"{self.base_urls['maintenance']}/check", json=maintenance_data, timeout=10)
            if response.status_code == 200:
                self.log("✅ Maintenance service PostgreSQL integration working")
                return True
            else:
                self.log(f"❌ Maintenance service DB error: {response.status_code}", "FAIL")
                return False
                
        except Exception as e:
            self.log(f"❌ PostgreSQL integration test failed: {str(e)}", "FAIL")
            return False
    
    def test_vodacom_simulator(self) -> bool:
        """Test Vodacom API simulator"""
        self.log("Testing Vodacom API Simulator...")
        
        endpoints = [
            '/health',
            '/network/usage',
            '/fraud/alerts', 
            '/churn/predictions',
            '/maintenance/status',
            '/realtime/dashboard'
        ]
        
        for endpoint in endpoints:
            try:
                response = requests.get(f"{self.base_urls['simulator']}{endpoint}", timeout=10)
                if response.status_code == 200:
                    self.log(f"✅ Simulator{endpoint} working")
                else:
                    self.log(f"❌ Simulator{endpoint} failed: {response.status_code}", "FAIL")
                    return False
            except Exception as e:
                self.log(f"❌ Simulator{endpoint} error: {str(e)}", "FAIL")
                return False
        
        return True
    
    def test_vodacom_endpoints(self) -> bool:
        """Test Vodacom integration endpoints"""
        self.log("Testing Vodacom Integration Endpoints...")
        
        vodacom_endpoints = [
            ('fraud', '/vodacom/alerts'),
            ('fraud', '/vodacom/transactions'),
            ('churn', '/vodacom/predictions'),
            ('churn', '/vodacom/customers'),
            ('maintenance', '/vodacom/devices'),
            ('maintenance', '/vodacom/health')
        ]
        
        success_count = 0
        for service, endpoint in vodacom_endpoints:
            try:
                url = f"{self.base_urls[service]}{endpoint}"
                response = requests.get(url, timeout=10)
                if response.status_code == 200:
                    self.log(f"✅ {service}{endpoint} working")
                    success_count += 1
                else:
                    self.log(f"❌ {service}{endpoint} failed: {response.status_code}", "FAIL")
            except Exception as e:
                self.log(f"❌ {service}{endpoint} error: {str(e)}", "FAIL")
        
        return success_count == len(vodacom_endpoints)
    
    def test_dashboard_access(self) -> bool:
        """Test dashboard accessibility"""
        try:
            response = requests.get(self.base_urls['dashboard'], timeout=10)
            if response.status_code == 200:
                self.log("✅ Dashboard accessible")
                return True
            else:
                self.log(f"❌ Dashboard error: {response.status_code}", "FAIL")
                return False
        except Exception as e:
            self.log(f"❌ Dashboard not accessible: {str(e)}", "FAIL")
            return False
    
    def run_docker_tests(self) -> bool:
        """Run complete Docker test suite"""
        self.log("🐳 Starting Docker Integration Tests")
        self.log("="*60)
        
        # Health checks
        self.log("Testing service health...")
        health_results = []
        for service in ['fraud', 'churn', 'maintenance', 'aggregator', 'simulator']:
            health_results.append(self.test_service_health(service))
        
        if not all(health_results):
            self.log("❌ Some services are not healthy", "FAIL")
            return False
        
        # PostgreSQL integration test
        if not self.test_postgres_integration():
            self.log("❌ PostgreSQL integration failed", "FAIL")
            return False
        
        # Simulator test
        if not self.test_vodacom_simulator():
            self.log("❌ Vodacom simulator failed", "FAIL")
            return False
        
        # Vodacom endpoints test
        if not self.test_vodacom_endpoints():
            self.log("❌ Vodacom endpoints failed", "FAIL")
            return False
        
        # Dashboard test
        if not self.test_dashboard_access():
            self.log("❌ Dashboard access failed", "FAIL")
            return False
        
        self.log("="*60)
        self.log("🎉 ALL DOCKER TESTS PASSED! System ready for demo.", "SUCCESS")
        return True
    
    def print_summary(self):
        """Print test summary"""
        print("\n" + "="*60)
        print("DOCKER TEST SUMMARY")
        print("="*60)
        
        pass_count = len([r for r in self.results if r['status'] == 'PASS'])
        fail_count = len([r for r in self.results if r['status'] == 'FAIL'])
        
        print(f"Total Tests: {len(self.results)}")
        print(f"Passed: {pass_count}")
        print(f"Failed: {fail_count}")
        
        if fail_count > 0:
            print("\nFailed Tests:")
            for result in self.results:
                if result['status'] == 'FAIL':
                    print(f"  - {result['message']}")

def main():
    """Main function"""
    print("🐳 Vodacom AI Suite - Docker Integration Test")
    print("=" * 50)
    print("Testing all services running in Docker containers...")
    print("")
    
    test_suite = DockerTestSuite()
    success = test_suite.run_docker_tests()
    test_suite.print_summary()
    
    if success:
        print("\n🚀 Your Docker setup is ready for the Vodacom pitch!")
        print("📊 Access dashboard: http://localhost:3000")
        print("🔗 Simulator data: http://localhost:6000/realtime/dashboard")
    else:
        print("\n⚠️  Some tests failed. Check Docker containers with:")
        print("   docker-compose ps")
        print("   docker-compose logs <service_name>")
    
    sys.exit(0 if success else 1)

if __name__ == "__main__":
    main()