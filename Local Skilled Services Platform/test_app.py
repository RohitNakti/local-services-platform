#!/usr/bin/env python3
"""
Test script to validate the Local Skilled Services Platform application
"""

import sys
import os

def test_imports():
    """Test if all required modules can be imported"""
    try:
        from flask import Flask
        print("✓ Flask import successful")
        
        from flask_sqlalchemy import SQLAlchemy
        print("✓ Flask-SQLAlchemy import successful")
        
        from werkzeug.security import generate_password_hash, check_password_hash
        print("✓ Werkzeug security import successful")
        
        from datetime import datetime, timedelta
        print("✓ datetime import successful")
        
        return True
    except ImportError as e:
        print(f"✗ Import error: {e}")
        return False

def test_file_structure():
    """Test if all required files exist"""
    required_files = [
        'app.py',
        'requirements.txt',
        'README.md',
        'templates/base.html',
        'templates/home.html',
        'templates/search.html',
        'templates/provider_profile.html',
        'templates/register.html',
        'templates/login.html',
        'templates/dashboard.html',
        'templates/subscription.html',
        'templates/admin_login.html',
        'templates/admin_dashboard.html',
        'templates/admin_providers.html'
    ]
    
    missing_files = []
    for file_path in required_files:
        if not os.path.exists(file_path):
            missing_files.append(file_path)
        else:
            print(f"✓ {file_path} exists")
    
    if missing_files:
        print(f"✗ Missing files: {missing_files}")
        return False
    
    return True

def main():
    print("Local Skilled Services Platform - Application Test")
    print("=" * 50)
    
    print("\n1. Testing file structure...")
    files_ok = test_file_structure()
    
    print("\n2. Testing imports...")
    imports_ok = test_imports()
    
    print("\n" + "=" * 50)
    if files_ok and imports_ok:
        print("✓ All tests passed! Application is ready to run.")
        print("\nTo start the application:")
        print("1. Install dependencies: pip install -r requirements.txt")
        print("2. Run the app: python app.py")
        print("3. Open browser: http://localhost:5000")
        print("\nDefault admin credentials: admin / admin123")
    else:
        print("✗ Some tests failed. Please check the errors above.")
    
    return 0 if (files_ok and imports_ok) else 1

if __name__ == "__main__":
    sys.exit(main())