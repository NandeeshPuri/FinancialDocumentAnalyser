#!/usr/bin/env python3
"""
Test script to verify the Financial Document Analyzer setup
"""

import sys
import os

def test_imports():
    """Test if all required modules can be imported"""
    print("🔍 Testing imports...")
    
    try:
        import fastapi
        print("✅ FastAPI imported successfully")
    except ImportError as e:
        print(f"❌ FastAPI import failed: {e}")
        return False
    
    try:
        import uvicorn
        print("✅ Uvicorn imported successfully")
    except ImportError as e:
        print(f"❌ Uvicorn import failed: {e}")
        return False
    
    try:
        from crewai import Crew, Agent
        print("✅ CrewAI core imported successfully")
    except ImportError as e:
        print(f"❌ CrewAI import failed: {e}")
        return False
    
    try:
        from langchain_openai import ChatOpenAI
        print("✅ LangChain OpenAI imported successfully")
    except ImportError as e:
        print(f"❌ LangChain OpenAI import failed: {e}")
        return False
    
    try:
        from langchain_community.document_loaders import PyPDFLoader
        print("✅ LangChain PDF loader imported successfully")
    except ImportError as e:
        print(f"❌ LangChain PDF loader import failed: {e}")
        return False
    
    return True

def test_project_imports():
    """Test if project modules can be imported"""
    print("\n🔍 Testing project imports...")
    
    try:
        sys.path.append('financial-document-analyzer-debug')
        from main import app
        print("✅ Main app imported successfully")
    except Exception as e:
        print(f"❌ Main app import failed: {e}")
        return False
    
    try:
        from agents import get_financial_analyst, get_verifier, get_investment_advisor, get_risk_assessor
        print("✅ Agent functions imported successfully")
    except Exception as e:
        print(f"❌ Agent functions import failed: {e}")
        return False
    
    try:
        from task import get_analyze_financial_document, get_verification, get_investment_analysis, get_risk_assessment
        print("✅ Task functions imported successfully")
    except Exception as e:
        print(f"❌ Task functions import failed: {e}")
        return False
    
    try:
        from tools import FinancialDocumentTool, search_tool
        print("✅ Tools imported successfully")
    except Exception as e:
        print(f"❌ Tools import failed: {e}")
        return False
    
    return True

def test_file_structure():
    """Test if required files exist"""
    print("\n🔍 Testing file structure...")
    
    required_files = [
        'financial-document-analyzer-debug/main.py',
        'financial-document-analyzer-debug/agents.py',
        'financial-document-analyzer-debug/task.py',
        'financial-document-analyzer-debug/tools.py',
        'financial-document-analyzer-debug/requirements.txt',
        'financial-document-analyzer-debug/README.md',
        'financial-document-analyzer-debug/env_example.txt'
    ]
    
    for file_path in required_files:
        if os.path.exists(file_path):
            print(f"✅ {file_path} exists")
        else:
            print(f"❌ {file_path} missing")
            return False
    
    return True

def test_virtual_environment():
    """Test if virtual environment is active"""
    print("\n🔍 Testing virtual environment...")
    
    if hasattr(sys, 'real_prefix') or (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix):
        print("✅ Virtual environment is active")
        return True
    else:
        print("❌ Virtual environment is not active")
        return False

def main():
    """Run all tests"""
    print("🚀 Financial Document Analyzer - Setup Verification")
    print("=" * 50)
    
    tests = [
        test_imports,
        test_project_imports,
        test_file_structure,
        test_virtual_environment
    ]
    
    all_passed = True
    for test in tests:
        if not test():
            all_passed = False
    
    print("\n" + "=" * 50)
    if all_passed:
        print("🎉 ALL TESTS PASSED! The setup is complete and ready to use.")
        print("\n📋 Next steps:")
        print("1. Copy env_example.txt to .env")
        print("2. Add your OpenAI API key to the .env file")
        print("3. Run: python -m uvicorn main:app --reload")
        print("4. Open http://localhost:8000/docs to see the API documentation")
    else:
        print("❌ Some tests failed. Please check the errors above.")
    
    return all_passed

if __name__ == "__main__":
    main()
