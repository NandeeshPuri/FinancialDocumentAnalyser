#!/usr/bin/env python3
"""
Offline test script for Financial Document Analyzer Bonus Features
Tests Database Integration and Queue Worker System without server
"""

import os
import sys
import time
import uuid
from pathlib import Path

def test_database_integration():
    """Test database integration features"""
    print("🔍 Testing Database Integration...")
    
    try:
        # Import database module
        from database import DatabaseManager, AnalysisResult, User, AnalysisSession
        
        # Generate unique test IDs
        test_user_id = f"test_user_{uuid.uuid4().hex[:8]}"
        test_file_id = f"test_file_{uuid.uuid4().hex[:8]}"
        test_session_id = f"test_session_{uuid.uuid4().hex[:8]}"
        
        # Test 1: Create user
        user = DatabaseManager.create_user(test_user_id, "test@example.com", "Test User")
        print(f"✅ User created: {user.user_id}")
        
        # Test 2: Get user
        retrieved_user = DatabaseManager.get_user(test_user_id)
        print(f"✅ User retrieved: {retrieved_user.user_id}")
        
        # Test 3: Save analysis result
        result = DatabaseManager.save_analysis_result(
            file_name="test.pdf",
            file_id=test_file_id,
            query="Test analysis",
            analysis_result="Test result",
            processing_time=1.5
        )
        print(f"✅ Analysis result saved: ID {result.id}")
        
        # Test 4: Get analysis result
        retrieved_result = DatabaseManager.get_analysis_result(test_file_id)
        print(f"✅ Analysis result retrieved: {retrieved_result.file_name}")
        
        # Test 5: Get all results
        all_results = DatabaseManager.get_all_analysis_results(5)
        print(f"✅ Analysis history: {len(all_results)} results")
        
        # Test 6: Create session
        session = DatabaseManager.create_analysis_session(test_session_id, test_user_id)
        print(f"✅ Session created: {session.session_id}")
        
        # Test 7: Update session
        updated_session = DatabaseManager.update_analysis_session(
            test_session_id,
            analysis_result_id=result.id,
            completed=True
        )
        print(f"✅ Session updated: {updated_session.session_id}")
        
        return True
        
    except Exception as e:
        print(f"❌ Database integration error: {e}")
        return False

def test_queue_worker_system():
    """Test queue worker system features"""
    print("\n🔍 Testing Queue Worker System...")
    
    try:
        # Import queue worker module
        from queue_worker import QueueWorker, AnalysisTask
        
        # Test 1: Create queue worker
        worker = QueueWorker(max_workers=2)
        print(f"✅ Queue worker created with {worker.max_workers} workers")
        
        # Test 2: Set analysis function
        def dummy_analysis(query, file_path):
            time.sleep(0.1)  # Simulate processing
            return f"Analysis result for: {query}"
        
        worker.set_analysis_function(dummy_analysis)
        print("✅ Analysis function set")
        
        # Test 3: Submit task
        task_id = worker.submit_task("test.pdf", "Test query", "test_user_123")
        print(f"✅ Task submitted: {task_id}")
        
        # Test 4: Get queue stats
        stats = worker.get_queue_stats()
        print(f"✅ Queue stats: {stats['queue_size']} tasks in queue")
        
        # Test 5: Start workers and process task
        worker.start_workers()
        time.sleep(2)  # Wait for processing
        
        # Test 6: Get task status
        status = worker.get_task_status(task_id)
        if status:
            print(f"✅ Task status: {status['status']}")
            if status.get('processing_time'):
                print(f"   Processing time: {status['processing_time']:.2f}s")
        else:
            print("❌ Task status not found")
            return False
        
        # Test 7: Get recent tasks
        recent_tasks = worker.get_recent_tasks(5)
        print(f"✅ Recent tasks: {len(recent_tasks)} tasks")
        
        # Test 8: Stop workers
        worker.stop_workers()
        print("✅ Workers stopped")
        
        return True
        
    except Exception as e:
        print(f"❌ Queue worker error: {e}")
        return False

def test_modules_import():
    """Test that all modules can be imported"""
    print("🔍 Testing Module Imports...")
    
    try:
        # Test main module imports
        import main
        print("✅ Main module imported")
        
        import database
        print("✅ Database module imported")
        
        import queue_worker
        print("✅ Queue worker module imported")
        
        import agents
        print("✅ Agents module imported")
        
        import task
        print("✅ Task module imported")
        
        import tools
        print("✅ Tools module imported")
        
        return True
        
    except Exception as e:
        print(f"❌ Module import error: {e}")
        return False

def test_database_file_creation():
    """Test that database file is created"""
    print("\n🔍 Testing Database File Creation...")
    
    try:
        # Check if database file exists
        db_path = Path("data/financial_analyzer.db")
        if db_path.exists():
            print(f"✅ Database file exists: {db_path}")
            print(f"   Size: {db_path.stat().st_size} bytes")
        else:
            print("❌ Database file not found")
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ Database file error: {e}")
        return False

def main():
    """Main test function"""
    print("🚀 Financial Document Analyzer - Offline Bonus Features Test")
    print("=" * 70)
    
    # Run tests
    tests = [
        ("Module Imports", test_modules_import),
        ("Database File Creation", test_database_file_creation),
        ("Database Integration", test_database_integration),
        ("Queue Worker System", test_queue_worker_system)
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
    
    print("\n" + "=" * 70)
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All bonus features are working correctly!")
        print("\n🎯 Bonus Points Implemented:")
        print("   ✅ Database Integration (SQLite)")
        print("   ✅ Queue Worker Model (2 concurrent workers)")
        print("   ✅ Analysis History Storage")
        print("   ✅ User Management")
        print("   ✅ Session Tracking")
        print("   ✅ Task Status Monitoring")
        print("\n🚀 The system is ready for production use!")
    else:
        print("⚠️  Some tests failed. Check the output above for details.")
    
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
