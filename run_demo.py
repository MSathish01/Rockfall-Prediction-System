#!/usr/bin/env python3
"""
Rockfall Prediction System Demo Launcher
Starts the backend API, generates sample data, and opens the dashboard
"""

import subprocess
import time
import webbrowser
import sys
from pathlib import Path

def print_banner():
    print("🏔️" + "="*60 + "🏔️")
    print("     ROCKFALL PREDICTION SYSTEM - DEMO LAUNCHER")
    print("="*64)
    print("📧 Alerts will be sent to: icanhelpyou009@gmail.com")
    print("📱 SMS alerts will be sent to: +916384574029")
    print("🎯 Dashboard with real-time data and animations")
    print("="*64)

def start_backend():
    """Start the FastAPI backend server"""
    print("🚀 Starting FastAPI backend server...")
    backend_dir = Path(__file__).parent / "backend"
    
    try:
        # Start the backend server
        backend_process = subprocess.Popen(
            [sys.executable, "-m", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"],
            cwd=backend_dir,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
        
        print("⏳ Waiting for backend to start...")
        time.sleep(5)  # Give the server time to start
        
        return backend_process
    except Exception as e:
        print(f"❌ Error starting backend: {e}")
        return None

def start_sample_data_generator():
    """Start generating sample data"""
    print("📊 Starting sample data generator...")
    backend_dir = Path(__file__).parent / "backend"
    
    try:
        # Run the sample data generator
        generator_process = subprocess.Popen(
            [sys.executable, "sample_data_generator.py"],
            cwd=backend_dir,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
        
        return generator_process
    except Exception as e:
        print(f"❌ Error starting sample data generator: {e}")
        return None

def open_dashboard():
    """Open the dashboard in the default browser"""
    print("🌐 Opening dashboard in browser...")
    dashboard_path = Path(__file__).parent / "enhanced_dashboard.html"
    dashboard_url = f"file://{dashboard_path.absolute()}"
    
    try:
        webbrowser.open(dashboard_url)
        print(f"✅ Dashboard opened: {dashboard_url}")
    except Exception as e:
        print(f"❌ Error opening dashboard: {e}")

def main():
    print_banner()
    
    processes = []
    
    try:
        # Start backend
        backend_process = start_backend()
        if backend_process:
            processes.append(backend_process)
            print("✅ Backend server started on http://localhost:8000")
        
        # Start sample data generator
        generator_process = start_sample_data_generator()
        if generator_process:
            processes.append(generator_process)
            print("✅ Sample data generator started")
        
        # Open dashboard
        open_dashboard()
        
        print("\n🎯 Demo is now running!")
        print("📈 Check the dashboard for real-time data")
        print("🚨 High-risk alerts will trigger notifications")
        print("\n⌨️  Press Ctrl+C to stop the demo")
        
        # Keep the script running
        while True:
            time.sleep(1)
            
    except KeyboardInterrupt:
        print("\n🛑 Stopping demo...")
        
        # Terminate all processes
        for process in processes:
            try:
                process.terminate()
                process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                process.kill()
            except Exception as e:
                print(f"Error stopping process: {e}")
        
        print("✅ Demo stopped successfully")

if __name__ == "__main__":
    main()
