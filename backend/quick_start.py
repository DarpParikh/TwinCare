#!/usr/bin/env python
"""
Quick Start Script for AI Digital Twin Healthcare Backend
"""

import os
import sys
import subprocess
import platform

def check_python_version():
    """Check if Python version is 3.11+"""
    if sys.version_info < (3, 11):
        print("[ERROR] Python 3.11+ required")
        sys.exit(1)
    print(f"[OK] Python {sys.version_info.major}.{sys.version_info.minor}")

def check_dependencies():
    """Check if required packages are installed"""
    required = [
        'fastapi', 'uvicorn', 'pymongo', 'pydantic', 
        'python_jose', 'passlib', 'dotenv'
    ]
    
    missing = []
    for package in required:
        try:
            __import__(package.replace('-', '_'))
        except ImportError:
            missing.append(package)
    
    if missing:
        print(f"[WARNING] Missing packages: {', '.join(missing)}")
        print("[INFO] Installing dependencies...")
        subprocess.run([sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'])
    else:
        print("[OK] All dependencies installed")

def check_env_file():
    """Check if .env file exists"""
    if not os.path.exists('.env'):
        print("[WARNING] .env file not found")
        print("[INFO] Creating .env from .env.example...")
        if os.path.exists('.env.example'):
            with open('.env.example', 'r') as f:
                content = f.read()
            with open('.env', 'w') as f:
                f.write(content)
            print("[OK] .env created. Please update with your MongoDB credentials")
        else:
            print("[ERROR] .env.example not found")
            sys.exit(1)
    else:
        print("[OK] .env file exists")

def start_backend():
    """Start the FastAPI backend"""
    print("\n" + "="*60)
    print("Starting AI Digital Twin Healthcare Backend")
    print("="*60)
    print("\nAPI Documentation: http://localhost:8000/docs")
    print("Health Check: http://localhost:8000/health-check")
    print("\nPress Ctrl+C to stop the server\n")
    
    try:
        subprocess.run([
            sys.executable, '-m', 'uvicorn', 
            'main:app', 
            '--host', '0.0.0.0', 
            '--port', '8000',
            '--reload'
        ])
    except KeyboardInterrupt:
        print("\n\n[INFO] Backend stopped")
        sys.exit(0)

def main():
    """Main startup function"""
    print("="*60)
    print("AI Digital Twin Healthcare Backend - Quick Start")
    print("="*60 + "\n")
    
    print("[1/4] Checking Python version...")
    check_python_version()
    
    print("\n[2/4] Checking dependencies...")
    check_dependencies()
    
    print("\n[3/4] Checking environment configuration...")
    check_env_file()
    
    print("\n[4/4] Starting backend...")
    start_backend()

if __name__ == '__main__':
    main()
