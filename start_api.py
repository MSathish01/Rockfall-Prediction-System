#!/usr/bin/env python3
"""
Startup script for the Rockfall Prediction API
"""
import os
import sys
import subprocess

def main():
    # Change to backend directory
    backend_dir = os.path.join(os.path.dirname(__file__), 'backend')
    os.chdir(backend_dir)
    
    print(f"🚀 Starting Rockfall API from: {os.getcwd()}")
    print("📋 Available endpoints:")
    print("   - http://127.0.0.1:8000/docs (API Documentation)")
    print("   - http://127.0.0.1:8000/predict (Prediction endpoint)")
    print("   - http://127.0.0.1:8000/latest (Latest readings)")
    print("=" * 50)
    
    # Start uvicorn
    try:
        subprocess.run([
            sys.executable, "-m", "uvicorn", 
            "app.main:app", 
            "--reload", 
            "--port", "8000",
            "--host", "127.0.0.1"
        ])
    except KeyboardInterrupt:
        print("\n🛑 API server stopped")

if __name__ == "__main__":
    main()
