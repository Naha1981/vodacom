#!/usr/bin/env python3
"""
Vodacom AI Suite - Comprehensive Test Script

This script tests all services and endpoints to verify the system is working correctly.
It can be used for:
- Development testing
- Pre-deployment verification
- Demo preparation
- Health checks
"""

import requests
import json
import time
import sys
from datetime import datetime
from typing import Dict, List, Any

class VodacomTestSuite:
    def __init__(self):
        self.base_urls = {
            'fraud': 'http://127.0.0.1:8001',
            'churn': 'http://127.0.0.1:8002', 
            'maintenance': 'http://127.0.0.1:8003',
            'aggregator': 'http://127.0.0.1:8004'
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
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                self.log(f"✅ {service.title()} service is healthy", "PASS")
                return True
            else:
                self.log(f"❌ {service.title()} service returned status {response.status_code}", "FAIL")
                return False
        except requests.exceptions.RequestException as e:
            self.log(f"❌ {service.title()} service is not responding: {str(e)}", "FAIL")
            return False
    
    def test_fraud_service(self) -> bool:
        """Test fraud detection service functionality"""
        self.log("Testing Fraud Detection Service...")
        
        # Test basic alerts endpoint
        try:
            response = requests.get(f"{self.base_urls['fraud']}/alerts")
            if response.status_code == 200:
                alerts = response.json()
                self.log(f"✅ Fraud alerts endpoint working - {len(alerts)} alerts found")
            else:
                self.log(f"❌ Fraud alerts endpoint failed: {response.status_code}", "FAIL")
                return False
        except Exception as e:
            self.log(f"❌ Fraud alerts test failed: {str(e)}", "FAIL")
            return False
        
        # Test transaction submission
        try:
            test_transaction = {
                "transaction_id": f"test_tx_{int(time.time())}",
                "subscriber_id": "266_TEST_USER",
                "amount": 5000,
                "calls": 10
            }
            
            response = requests.post(f"{self.base_urls['fraud']}/check", json=test_transaction)
            if response.status_code == 200:
                result = response.json()
                self.log(f"✅ Fraud check working - Risk: {result.get('risk_level', 'Unknown')}")
                return True
            else:
                self.log(f"❌ Fraud check failed: {response.status_code}", "FAIL")
                return False
        except Exception as e:
            self.log(f"❌ Fraud transaction test failed: {str(e)}", "FAIL")
            return False
    
    def test_churn_service(self) -> bool:
        """Test churn prediction service functionality"""
        self.log("Testing Churn Prediction Service...")
        
        # Test alerts endpoint
        try:
            response = requests.get(f"{self.base_urls['churn']}/alerts")
            if response.status_code == 200:
                alerts = response.json()
                self.log(f"✅ Churn alerts endpoint working - {len(alerts)} alerts found")
            else:
                self.log(f"❌ Churn alerts endpoint failed: {response.status_code}", "FAIL")
                return False
        except Exception as e:
            self.log(f"❌ Churn alerts test failed: {str(e)}", "FAIL")
            return False
        
        # Test prediction submission
        try:
            test_customer = {
                "subscriber_id": f"266_TEST_CUSTOMER_{int(time.time())}",
                "calls": 25,
                "complaints": 2,
                "avg_usage": 45
            }
            
            response = requests.post(f"{self.base_urls['churn']}/predict", json=test_customer)
            if response.status_code == 200:
                result = response.json()
                self.log(f"✅ Churn prediction working - Probability: {result.get('churn_prob', 'Unknown')}")
                return True
            else:
                self.log(f"❌ Churn prediction failed: {response.status_code}", "FAIL")
                return False
        except Exception as e:
            self.log(f"❌ Churn prediction test failed: {str(e)}", "FAIL")
            return False
    
    def test_maintenance_service(self) -> bool:
        """Test maintenance prediction service functionality"""
        self.log("Testing Maintenance Prediction Service...")
        
        # Test alerts endpoint
        try:
            response = requests.get(f"{self.base_urls['maintenance']}/alerts")
            if response.status_code == 200:
                alerts = response.json()
                self.log(f"✅ Maintenance alerts endpoint working - {len(alerts)} alerts found")
            else:
                self.log(f"❌ Maintenance alerts endpoint failed: {response.status_code}", "FAIL")
                return False
        except Exception as e:
            self.log(f"❌ Maintenance alerts test failed: {str(e)}", "FAIL")
            return False
        
        # Test device check submission
        try:
            test_device = {
                "device_id": f"TEST_DEV_{int(time.time())}",
                "temperature": 75,
                "errors": 2
            }
            
            response = requests.post(f"{self.base_urls['maintenance']}/check", json=test_device)
            if response.status_code == 200:
                result = response.json()
                self.log(f"✅ Maintenance check working - Failure predicted: {result.get('predicted_failure', 'Unknown')}")
                return True
            else:
                self.log(f"❌ Maintenance check failed: {response.status_code}", "FAIL")
                return False
        except Exception as e:
            self.log(f"❌ Maintenance device test failed: {str(e)}", "FAIL")
            return False
    
    def test_aggregator_service(self) -> bool:
        """Test aggregator service functionality"""
        self.log("Testing Aggregator Service...")
        
        # Test dashboard alerts
        try:
            response = requests.get(f"{self.base_urls['aggregator']}/dashboard/alerts")
            if response.status_code == 200:
                data = response.json()
                fraud_count = len(data.get('fraud', []))
                churn_count = len(data.get('churn', []))
                maintenance_count = len(data.get('maintenance', []))
                
                self.log(f"✅ Aggregator dashboard working - Fraud: {fraud_count}, Churn: {churn_count}, Maintenance: {maintenance_count}")
                return True
            else:
                self.log(f"❌ Aggregator dashboard failed: {response.status_code}", "FAIL")
                return False
        except Exception as e:
            self.log(f"❌ Aggregator dashboard test failed: {str(e)}", "FAIL")
            return False
    
    def test_vodacom_endpoints(self) -> bool:
        """Test Vodacom-specific endpoints (Phase 11 integration)"""
        self.log("Testing Vodacom Integration Endpoints...")
        
        vodacom_endpoints = [
            ('fraud', '/vodacom/alerts'),
            ('fraud', '/vodacom/transactions'),
            ('churn', '/vodacom/predictions'),
            ('churn', '/vodacom/customers'),
            ('maintenance', '/vodacom/devices'),
            ('maintenance', '/vodacom/health'),
            ('aggregator', '/vodacom/dashboard')
        ]
        
        success_count = 0
        for service, endpoint in vodacom_endpoints:
            try:
                url = f"{self.base_urls[service]}{endpoint}"
                response = requests.get(url, timeout=5)
                if response.status_code == 200:
                    self.log(f"✅ {service}{endpoint} working")
                    success_count += 1
                else:
                    self.log(f"❌ {service}{endpoint} failed: {response.status_code}", "FAIL")
            except Exception as e:
                self.log(f"❌ {service}{endpoint} error: {str(e)}", "FAIL")
        
        if success_count == len(vodacom_endpoints):
            self.log(f"✅ All {len(vodacom_endpoints)} Vodacom endpoints working!")
            return True
        else:
            self.log(f"❌ Only {success_count}/{len(vodacom_endpoints)} Vodacom endpoints working", "FAIL")
            return False
    
    def run_full_test_suite(self) -> bool:
        """Run all tests and return overall success status"""
        self.log("🚀 Starting Vodacom AI Suite Comprehensive Tests")
        self.log("="*60)
        
        # Health checks first
        health_results = []
        for service in self.base_urls.keys():
            health_results.append(self.test_service_health(service))
        
        if not all(health_results):
            self.log("❌ Some services are not healthy. Please start all services first.", "FAIL")
            return False
        
        self.log("")
        
        # Functional tests
        test_results = []
        test_results.append(self.test_fraud_service())
        test_results.append(self.test_churn_service())
        test_results.append(self.test_maintenance_service())
        test_results.append(self.test_aggregator_service())
        test_results.append(self.test_vodacom_endpoints())
        
        self.log("")
        self.log("="*60)
        
        if all(test_results):
            self.log("🎉 ALL TESTS PASSED! System is ready for demo/production.", "SUCCESS")
            return True
        else:
            failed_count = len([r for r in test_results if not r])
            self.log(f"❌ {failed_count} test(s) failed. Please check the logs above.", "FAIL")
            return False
    
    def print_summary(self):
        """Print a summary of test results"""
        print("\n" + "="*60)
        print("TEST SUMMARY")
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
    """Main function to run tests"""
    print("Vodacom AI Suite - Comprehensive Test Script")
    print("============================================")
    print("")
    print("This script will test all services and endpoints.")
    print("Make sure all services are running before proceeding.")
    print("")
    
    # Ask user if they want to continue
    user_input = input("Do you want to start the tests? (y/N): ").lower().strip()
    if user_input not in ['y', 'yes']:
        print("Tests cancelled.")
        return
    
    print("\nStarting tests...\n")
    
    # Create and run test suite
    test_suite = VodacomTestSuite()
    success = test_suite.run_full_test_suite()
    test_suite.print_summary()
    
    # Exit with appropriate code
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()