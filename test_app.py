#!/usr/bin/env python3
"""
Simple test script to verify the Financial Document Analyzer application
"""

import requests
import json
import time
import os
from pathlib import Path

def test_health_check(base_url="http://localhost:8000"):
    """Test the health check endpoint"""
    print("Testing health check...")
    try:
        response = requests.get(f"{base_url}/")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Health check passed: {data['message']}")
            return True
        else:
            print(f"❌ Health check failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Health check error: {e}")
        return False

def test_system_status(base_url="http://localhost:8000"):
    """Test the system status endpoint"""
    print("Testing system status...")
    try:
        response = requests.get(f"{base_url}/system/status")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ System status: {data['system']}")
            print(f"   Database: {data.get('database', {}).get('status', 'unknown')}")
            print(f"   Queue: {data.get('queue', {}).get('running', False)}")
            return True
        else:
            print(f"❌ System status failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ System status error: {e}")
        return False

def test_database_status(base_url="http://localhost:8000"):
    """Test the database status endpoint"""
    print("Testing database status...")
    try:
        response = requests.get(f"{base_url}/database/status")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Database status: {data['status']}")
            return True
        else:
            print(f"❌ Database status failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Database status error: {e}")
        return False

def test_queue_stats(base_url="http://localhost:8000"):
    """Test the queue statistics endpoint"""
    print("Testing queue statistics...")
    try:
        response = requests.get(f"{base_url}/queue/stats")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Queue stats: {data['active_tasks']} active, {data['completed_tasks']} completed")
            return True
        else:
            print(f"❌ Queue stats failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Queue stats error: {e}")
        return False

def test_analysis_history(base_url="http://localhost:8000"):
    """Test the analysis history endpoint"""
    print("Testing analysis history...")
    try:
        response = requests.get(f"{base_url}/analysis/history?limit=5")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Analysis history: {data['total']} results found")
            return True
        else:
            print(f"❌ Analysis history failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Analysis history error: {e}")
        return False

def test_user_creation(base_url="http://localhost:8000"):
    """Test user creation endpoint"""
    print("Testing user creation...")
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
            return True
        else:
            print(f"❌ User creation failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ User creation error: {e}")
        return False

def main():
    """Run all tests"""
    print("🚀 Starting Financial Document Analyzer Tests")
    print("=" * 50)
    
    base_url = "http://localhost:8000"
    
    # Check if server is running
    print("Checking if server is running...")
    try:
        response = requests.get(f"{base_url}/", timeout=5)
        print("✅ Server is running")
    except requests.exceptions.ConnectionError:
        print("❌ Server is not running. Please start the server with: python main.py")
        return
    except Exception as e:
        print(f"❌ Error connecting to server: {e}")
        return
    
    # Run tests
    tests = [
        test_health_check,
        test_system_status,
        test_database_status,
        test_queue_stats,
        test_analysis_history,
        test_user_creation
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        try:
            if test(base_url):
                passed += 1
        except Exception as e:
            print(f"❌ Test failed with exception: {e}")
        print()
    
    print("=" * 50)
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! The application is working correctly.")
    else:
        print("⚠️  Some tests failed. Check the application logs for more details.")
    
    print("\n📝 Next steps:")
    print("1. Upload a PDF financial document using the /analyze endpoint")
    print("2. Check the interactive API docs at http://localhost:8000/docs")
    print("3. Monitor the application logs for any issues")

if __name__ == "__main__":
    main()
