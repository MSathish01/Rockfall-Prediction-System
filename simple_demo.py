#!/usr/bin/env python3
"""
Simple Working Demo - Start Backend and Inject Data
"""

import subprocess
import time
import requests
import sys
from pathlib import Path

def start_backend():
    """Start the backend server"""
    print("🚀 Starting backend server...")
    backend_dir = Path(__file__).parent / "backend"
    
    # Start backend
    process = subprocess.Popen(
        [sys.executable, "-m", "uvicorn", "app.main:app", "--host", "localhost", "--port", "8000"],
        cwd=backend_dir,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )
    
    # Wait for startup
    print("⏳ Waiting for backend to start...")
    time.sleep(8)
    
    # Test if server is running
    try:
        response = requests.get("http://localhost:8000/health", timeout=5)
        if response.status_code == 200:
            print("✅ Backend server is running!")
            return process
        else:
            print("❌ Backend server not responding properly")
            return None
    except requests.exceptions.RequestException:
        print("❌ Cannot connect to backend server")
        return None

def inject_sample_data():
    """Inject sample data into the system"""
    print("\n📊 Injecting sample data...")
    
    # Sample sensor readings
    sample_readings = [
        {
            "site_id": "S1",
            "slope_angle_deg": 35.2,
            "rainfall_mm_last24h": 15.5,
            "vibration_g_rms": 0.05,
            "soil_moisture_pct": 25.0,
            "rock_temp_c": 22.5,
            "prev_minor_slips_count": 1
        },
        {
            "site_id": "S2", 
            "slope_angle_deg": 42.1,
            "rainfall_mm_last24h": 35.8,
            "vibration_g_rms": 0.12,
            "soil_moisture_pct": 45.0,
            "rock_temp_c": 28.1,
            "prev_minor_slips_count": 3
        },
        {
            "site_id": "S3",
            "slope_angle_deg": 48.5,
            "rainfall_mm_last24h": 65.2,
            "vibration_g_rms": 0.25,
            "soil_moisture_pct": 55.0,
            "rock_temp_c": 32.0,
            "prev_minor_slips_count": 8
        }
    ]
    
    success_count = 0
    
    for i, reading in enumerate(sample_readings, 1):
        try:
            response = requests.post(
                "http://localhost:8000/api/predictions",
                json=reading,
                timeout=5
            )
            
            if response.status_code == 200:
                result = response.json()
                print(f"✅ Reading {i}: {result['site_id']} - {result['risk']} risk ({result['confidence']:.1%})")
                success_count += 1
                
                if result.get('alert_triggered'):
                    print(f"🚨 ALERT TRIGGERED for {result['site_id']}!")
            else:
                print(f"❌ Failed to send reading {i}: {response.status_code}")
                
        except Exception as e:
            print(f"❌ Error sending reading {i}: {e}")
        
        time.sleep(1)  # Small delay between requests
    
    print(f"\n📈 Injected {success_count}/{len(sample_readings)} readings successfully!")

def main():
    print("🏔️" + "="*60 + "🏔️")
    print("     SIMPLE ROCKFALL DEMO - WORKING VERSION")
    print("="*64)
    print("📧 Alerts configured for: icanhelpyou009@gmail.com")
    print("📱 SMS configured for: +916384574029")
    print("="*64)
    
    # Start backend
    backend_process = start_backend()
    if not backend_process:
        print("❌ Failed to start backend. Exiting.")
        return
    
    try:
        # Inject sample data
        inject_sample_data()
        
        print("\n🌐 SYSTEM STATUS:")
        print("✅ Backend API: http://localhost:8000")
        print("✅ API Docs: http://localhost:8000/docs")
        print("✅ Health Check: http://localhost:8000/health")
        print("✅ Latest Data: http://localhost:8000/latest")
        
        print("\n🎯 TO ACCESS YOUR DASHBOARD:")
        print("Open your browser and go to:")
        print("file:///C:/Users/msath/OneDrive/Desktop/Rockfall/rockfall-mvp/enhanced_dashboard.html")
        
        print("\n📱 TESTING ALERTS:")
        print("High-risk readings should trigger alerts to:")
        print("📧 icanhelpyou009@gmail.com")
        print("📱 +916384574029")
        
        print("\n⌨️  Press Ctrl+C to stop the system")
        
        # Keep running
        while True:
            time.sleep(30)
            print("💓 System running... (inject more data if needed)")
            
    except KeyboardInterrupt:
        print("\n🛑 Stopping system...")
        backend_process.terminate()
        print("✅ System stopped successfully!")

if __name__ == "__main__":
    main()
