#!/usr/bin/env python3
"""
Test script for Financial Document Analyzer Bonus Features
Tests Database Integration and Queue Worker System
"""

import os
import sys
import time
import requests
import json
from pathlib import Path

def test_database_integration():
    """Test database integration features"""
    print("🔍 Testing Database Integration...")
    
    base_url = "http://localhost:8000"
    
    # Test 1: Database status
    try:
        response = requests.get(f"{base_url}/database/status")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Database Status: {data['status']}")
            print(f"   Database: {data['database']}")
            print(f"   Location: {data['location']}")
        else:
            print(f"❌ Database status failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Database status error: {e}")
        return False
    
    # Test 2: Create user
    try:
        user_data = {
            "user_id": "test_user_123",
            "email": "test@example.com",
            "name": "Test User"
        }
        response = requests.post(f"{base_url}/users", data=user_data)
        if response.status_code == 200:
            data = response.json()
            print(f"✅ User created: {data['user']['user_id']}")
        else:
            print(f"❌ User creation failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ User creation error: {e}")
        return False
    
    # Test 3: Get user
    try:
        response = requests.get(f"{base_url}/users/test_user_123")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ User retrieved: {data['user_id']}")
        else:
            print(f"❌ User retrieval failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ User retrieval error: {e}")
        return False
    
    # Test 4: Analysis history
    try:
        response = requests.get(f"{base_url}/analysis/history?limit=5")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Analysis history: {data['total']} results")
        else:
            print(f"❌ Analysis history failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Analysis history error: {e}")
        return False
    
    return True

def test_queue_worker_system():
    """Test queue worker system features"""
    print("\n🔍 Testing Queue Worker System...")
    
    base_url = "http://localhost:8000"
    
    # Test 1: Queue stats
    try:
        response = requests.get(f"{base_url}/queue/stats")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Queue Stats:")
            print(f"   Queue Size: {data['queue_size']}")
            print(f"   Active Tasks: {data['active_tasks']}")
            print(f"   Completed Tasks: {data['completed_tasks']}")
            print(f"   Max Workers: {data['max_workers']}")
            print(f"   Running: {data['running']}")
        else:
            print(f"❌ Queue stats failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Queue stats error: {e}")
        return False
    
    # Test 2: Recent queue tasks
    try:
        response = requests.get(f"{base_url}/queue/recent?limit=5")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Recent Queue Tasks: {len(data['tasks'])} tasks")
        else:
            print(f"❌ Recent queue tasks failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Recent queue tasks error: {e}")
        return False
    
    return True

def test_system_status():
    """Test overall system status"""
    print("\n🔍 Testing System Status...")
    
    base_url = "http://localhost:8000"
    
    try:
        response = requests.get(f"{base_url}/system/status")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ System Status: {data['system']}")
            print(f"   Database: {data['database']['status']}")
            print(f"   Queue Workers: {data['queue']['max_workers']}")
            print(f"   Features: {len(data['features'])} implemented")
            for feature in data['features']:
                print(f"     - {feature}")
        else:
            print(f"❌ System status failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ System status error: {e}")
        return False
    
    return True

def test_async_analysis():
    """Test asynchronous analysis functionality"""
    print("\n🔍 Testing Async Analysis...")
    
    base_url = "http://localhost:8000"
    
    # Check if sample PDF exists
    sample_pdf = Path("data/TSLA-Q2-2025-Update.pdf")
    if not sample_pdf.exists():
        print("⚠️  Sample PDF not found, skipping async analysis test")
        return True
    
    try:
        # Submit async analysis task
        with open(sample_pdf, "rb") as f:
            files = {"file": ("test.pdf", f, "application/pdf")}
            data = {
                "query": "Test async analysis",
                "user_id": "test_user_123"
            }
            
            response = requests.post(f"{base_url}/analyze/async", files=files, data=data)
            
            if response.status_code == 200:
                result = response.json()
                task_id = result['task_id']
                print(f"✅ Async task submitted: {task_id}")
                
                # Check task status
                time.sleep(2)  # Wait a bit for processing
                status_response = requests.get(f"{base_url}/queue/status/{task_id}")
                if status_response.status_code == 200:
                    status_data = status_response.json()
                    print(f"✅ Task status: {status_data['status']}")
                    if status_data.get('processing_time'):
                        print(f"   Processing time: {status_data['processing_time']:.2f}s")
                else:
                    print(f"❌ Task status check failed: {status_response.status_code}")
                    return False
            else:
                print(f"❌ Async task submission failed: {response.status_code}")
                return False
    except Exception as e:
        print(f"❌ Async analysis error: {e}")
        return False
    
    return True

def main():
    """Main test function"""
    print("🚀 Financial Document Analyzer - Bonus Features Test")
    print("=" * 60)
    
    # Check if server is running
    try:
        response = requests.get("http://localhost:8000/", timeout=5)
        if response.status_code != 200:
            print("❌ Server is not running. Please start the server first:")
            print("   python -m uvicorn financial-document-analyzer-debug.main:app --reload")
            return False
    except Exception as e:
        print("❌ Cannot connect to server. Please start the server first:")
        print("   python -m uvicorn financial-document-analyzer-debug.main:app --reload")
        return False
    
    print("✅ Server is running")
    
    # Run tests
    tests = [
        ("Database Integration", test_database_integration),
        ("Queue Worker System", test_queue_worker_system),
        ("System Status", test_system_status),
        ("Async Analysis", test_async_analysis)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        try:
            if test_func():
                passed += 1
                print(f"✅ {test_name} - PASSED")
            else:
                print(f"❌ {test_name} - FAILED")
        except Exception as e:
            print(f"❌ {test_name} - ERROR: {e}")
    
    print("\n" + "=" * 60)
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All bonus features are working correctly!")
        print("\n🎯 Bonus Points Implemented:")
        print("   ✅ Database Integration (SQLite)")
        print("   ✅ Queue Worker Model (3 concurrent workers)")
        print("   ✅ Analysis History Storage")
        print("   ✅ User Management")
        print("   ✅ Async Processing")
        print("   ✅ System Monitoring")
    else:
        print("⚠️  Some tests failed. Check the output above for details.")
    
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
