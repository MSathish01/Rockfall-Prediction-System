#!/usr/bin/env python3
"""
Clean startup script for the Rockfall Prediction System
"""
import os
import sys
import subprocess
import time
import webbrowser
from pathlib import Path

def main():
    print("🏔️  AI-Based Rockfall Prediction System")
    print("=" * 50)
    
    # Change to backend directory
    script_dir = Path(__file__).parent
    backend_dir = script_dir / "backend"
    
    if not backend_dir.exists():
        print("❌ Error: Backend directory not found!")
        return
    
    os.chdir(backend_dir)
    print(f"📂 Working directory: {backend_dir}")
    
    # Start API server
    print("\n🚀 Starting API server...")
    api_process = subprocess.Popen([
        sys.executable, "-m", "uvicorn", 
        "app.main:app", "--reload", "--port", "8000"
    ], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    
    # Wait a moment for API to start
    time.sleep(3)
    
    # Start data simulator
    print("📡 Starting data simulator...")
    simulator_process = subprocess.Popen([
        sys.executable, "enhanced_simulator.py"
    ], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    
    # Wait a moment for simulator to start
    time.sleep(2)
    
    # Open dashboard
    dashboard_path = script_dir / "enhanced_dashboard.html"
    if dashboard_path.exists():
        print("🌐 Opening dashboard...")
        webbrowser.open(f"file:///{dashboard_path.absolute()}")
    
    print("\n✅ System started successfully!")
    print("-" * 50)
    print("📋 Access Points:")
    print("   • API Documentation: http://127.0.0.1:8000/docs")
    print("   • Health Check: http://127.0.0.1:8000/health")
    print("   • WebSocket: ws://localhost:8765")
    print("   • Dashboard: Enhanced UI opened in browser")
    print("-" * 50)
    print("\n⏹️  Press Ctrl+C to stop all services...")
    
    try:
        # Keep running until interrupted
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n🛑 Stopping services...")
        api_process.terminate()
        simulator_process.terminate()
        print("✅ All services stopped.")

if __name__ == "__main__":
    main()
