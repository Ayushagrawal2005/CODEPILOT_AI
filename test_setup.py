#!/usr/bin/env python3
"""
Quick setup verification script for CodePilot AI
Run this to verify your backend configuration is correct
"""

import os
import sys
import requests
from pathlib import Path

def test_backend_health():
    """Test if backend is running"""
    print("🔍 Testing backend health...")
    try:
        response = requests.get("http://localhost:8000/health", timeout=5)
        if response.status_code == 200:
            print("✅ Backend is running")
            data = response.json()
            print(f"   Status: {data.get('status')}")
            print(f"   Environment: {data.get('environment')}")
            return True
        else:
            print(f"❌ Backend returned status code: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Backend is not running")
        print("   Start it with: cd Backend && uvicorn app.main:app --reload")
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def test_env_file():
    """Test if .env file exists and has required variables"""
    print("\n🔍 Checking backend .env file...")
    env_path = Path("Backend/.env")
    
    if not env_path.exists():
        print("❌ Backend/.env file not found")
        print("   Create it from Backend/.env.example")
        return False
    
    print("✅ Backend/.env file exists")
    
    # Read and check for required variables
    with open(env_path) as f:
        content = f.read()
    
    required_vars = {
        "GITHUB_TOKEN": "your_github_token_here",
        "FRONTEND_URL": None,
        "PORT": None
    }
    
    missing = []
    placeholder = []
    
    for var, placeholder_value in required_vars.items():
        if var not in content:
            missing.append(var)
        elif placeholder_value and placeholder_value in content:
            placeholder.append(var)
    
    if missing:
        print(f"❌ Missing variables: {', '.join(missing)}")
        return False
    
    if placeholder:
        print(f"⚠️  Variables with placeholder values: {', '.join(placeholder)}")
        print("   Update these with actual values")
        return False
    
    print("✅ All required variables are set")
    return True

def test_frontend_env():
    """Test if frontend .env.local exists"""
    print("\n🔍 Checking frontend .env.local file...")
    env_path = Path("Frontend/.env.local")
    
    if not env_path.exists():
        print("❌ Frontend/.env.local file not found")
        print("   Create it with: NEXT_PUBLIC_API_URL=http://localhost:8000")
        return False
    
    print("✅ Frontend/.env.local file exists")
    
    with open(env_path) as f:
        content = f.read()
    
    if "NEXT_PUBLIC_API_URL" not in content:
        print("❌ NEXT_PUBLIC_API_URL not set")
        return False
    
    print("✅ Frontend environment configured")
    return True

def test_dependencies():
    """Test if dependencies are installed"""
    print("\n🔍 Checking dependencies...")
    
    # Check Python packages
    try:
        import fastapi
        import uvicorn
        import firebase_admin
        print("✅ Backend Python packages installed")
    except ImportError as e:
        print(f"❌ Missing Python package: {e.name}")
        print("   Install with: cd Backend && pip install -r requirements.txt")
        return False
    
    # Check if node_modules exists
    if not Path("Frontend/node_modules").exists():
        print("❌ Frontend node_modules not found")
        print("   Install with: cd Frontend && npm install")
        return False
    
    print("✅ Frontend packages installed")
    return True

def main():
    """Run all tests"""
    print("=" * 60)
    print("CodePilot AI - Setup Verification")
    print("=" * 60)
    
    results = []
    
    # Run tests
    results.append(("Dependencies", test_dependencies()))
    results.append(("Backend .env", test_env_file()))
    results.append(("Frontend .env", test_frontend_env()))
    results.append(("Backend Health", test_backend_health()))
    
    # Summary
    print("\n" + "=" * 60)
    print("Summary")
    print("=" * 60)
    
    all_passed = True
    for name, passed in results:
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"{status} - {name}")
        if not passed:
            all_passed = False
    
    print("=" * 60)
    
    if all_passed:
        print("\n🎉 All checks passed! Your setup is ready.")
        print("\nNext steps:")
        print("1. Start backend: cd Backend && uvicorn app.main:app --reload")
        print("2. Start frontend: cd Frontend && npm run dev")
        print("3. Open http://localhost:3000")
    else:
        print("\n⚠️  Some checks failed. Please fix the issues above.")
        print("\nFor detailed setup instructions, see SETUP_GUIDE.md")
    
    return 0 if all_passed else 1

if __name__ == "__main__":
    sys.exit(main())
