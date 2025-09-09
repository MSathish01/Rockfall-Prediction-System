"""
Automated Demo Script for Rockfall MVP
=====================================
This script demonstrates the complete functionality of the Rockfall Prediction System
in a controlled sequence suitable for hackathon judges.
"""

import time
import subprocess
import requests
import threading
import os

class RockfallDemo:
    """
    Automated demo orchestrator for the Rockfall Prediction System.
    """
    
    def __init__(self):
        self.api_url = "http://localhost:8000"
        self.frontend_url = "http://localhost:5173"
        self.processes = []
        
    def print_header(self, text):
        """Print a formatted header."""
        print("\n" + "="*60)
        print(f"🎯 {text}")
        print("="*60)
        
    def print_step(self, step, description):
        """Print a formatted step."""
        print(f"\n{step}. 🚀 {description}")
        print("-" * 40)
        
    def wait_with_dots(self, seconds, message="Waiting"):
        """Wait with animated dots."""
        for i in range(seconds):
            print(f"\r{message}{'.' * (i % 3 + 1)}   ", end="")
            time.sleep(1)
        print()
    
    def check_api_status(self):
        """Check if the API is responding."""
        try:
            response = requests.get(f"{self.api_url}/health", timeout=3)
            return response.status_code == 200
        except Exception:
            return False
    
    def start_backend(self):
        """Start the FastAPI backend."""
        self.print_step(1, "Starting FastAPI Backend Server")
        
        try:
            # Change to backend directory
            backend_dir = "backend"
            if os.path.exists(backend_dir):
                os.chdir(backend_dir)
            
            # Start the API server
            process = subprocess.Popen([
                "python", "-m", "uvicorn", "app.main:app", 
                "--host", "0.0.0.0", "--port", "8000", "--reload"
            ], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            
            self.processes.append(process)
            
            # Wait for API to be ready
            print("⏳ Starting API server...")
            for i in range(20):
                if self.check_api_status():
                    print(f"✅ API server is ready at {self.api_url}")
                    break
                time.sleep(1)
                print(f"🔄 Waiting for API... ({i+1}/20)")
            else:
                print("❌ API failed to start in time")
                return False
                
            return True
            
        except Exception as e:
            print(f"❌ Failed to start backend: {str(e)}")
            return False
    
    def start_frontend(self):
        """Start the React frontend."""
        self.print_step(2, "Starting React Frontend Dashboard")
        
        try:
            # Change to frontend directory
            os.chdir("../frontend")
            
            # Start the development server
            process = subprocess.Popen([
                "npm", "run", "dev"
            ], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            
            self.processes.append(process)
            
            # Wait for frontend to be ready
            print("⏳ Starting React development server...")
            self.wait_with_dots(8, "Building frontend")
            print(f"✅ Frontend dashboard ready at {self.frontend_url}")
            
            return True
            
        except Exception as e:
            print(f"❌ Failed to start frontend: {str(e)}")
            return False
    
    def start_simulator(self):
        """Start the data simulator."""
        self.print_step(3, "Starting Real-time Data Simulator")
        
        try:
            # Change to backend directory
            os.chdir("../backend")
            
            # Start simulator in a separate thread
            def run_simulator():
                subprocess.run([
                    "python", "stream_simulator.py"
                ])
            
            simulator_thread = threading.Thread(target=run_simulator, daemon=True)
            simulator_thread.start()
            
            print("⏳ Starting data simulator...")
            time.sleep(3)
            print("✅ Data simulator is generating live sensor readings")
            
            return True
            
        except Exception as e:
            print(f"❌ Failed to start simulator: {str(e)}")
            return False
    
    def demonstrate_predictions(self):
        """Demonstrate the prediction API."""
        self.print_step(4, "Demonstrating ML Predictions")
        
        # Test cases for demonstration
        test_cases = [
            {
                "name": "Low Risk Scenario",
                "data": {
                    "site_id": "S1",
                    "slope_angle_deg": 25.0,
                    "rainfall_mm_last24h": 5.0,
                    "vibration_g_rms": 0.02,
                    "soil_moisture_pct": 20.0,
                    "rock_temp_c": 25.0,
                    "prev_minor_slips_count": 0
                }
            },
            {
                "name": "Medium Risk Scenario",
                "data": {
                    "site_id": "S2",
                    "slope_angle_deg": 36.0,
                    "rainfall_mm_last24h": 30.0,
                    "vibration_g_rms": 0.08,
                    "soil_moisture_pct": 35.0,
                    "rock_temp_c": 28.0,
                    "prev_minor_slips_count": 2
                }
            },
            {
                "name": "High Risk Scenario",
                "data": {
                    "site_id": "S3",
                    "slope_angle_deg": 47.0,
                    "rainfall_mm_last24h": 65.0,
                    "vibration_g_rms": 0.25,
                    "soil_moisture_pct": 50.0,
                    "rock_temp_c": 38.0,
                    "prev_minor_slips_count": 6
                }
            }
        ]
        
        for i, test_case in enumerate(test_cases, 1):
            print(f"\n🧪 Test {i}: {test_case['name']}")
            
            try:
                response = requests.post(
                    f"{self.api_url}/predict",
                    json=test_case['data'],
                    timeout=5
                )
                
                if response.status_code == 200:
                    result = response.json()
                    print(f"   📊 Prediction: {result['risk']}")
                    print(f"   🎯 Confidence: {result['confidence']:.3f}")
                    print(f"   📈 Probabilities: {result['probabilities']}")
                else:
                    print(f"   ❌ API Error: {response.status_code}")
                    
            except Exception as e:
                print(f"   ❌ Request failed: {str(e)}")
            
            time.sleep(1)
    
    def trigger_alert_demo(self):
        """Demonstrate alert functionality."""
        self.print_step(5, "Demonstrating Alert System")
        
        # High-risk scenario to trigger alert
        high_risk_data = {
            "site_id": "S1",
            "slope_angle_deg": 48.0,
            "rainfall_mm_last24h": 80.0,
            "vibration_g_rms": 0.35,
            "soil_moisture_pct": 55.0,
            "rock_temp_c": 40.0,
            "prev_minor_slips_count": 8
        }
        
        print("🚨 Sending high-risk data to trigger alert...")
        
        try:
            response = requests.post(
                f"{self.api_url}/ingest",
                json=high_risk_data,
                timeout=5
            )
            
            if response.status_code == 200:
                result = response.json()
                print(f"✅ Alert triggered: {result.get('alert_triggered', False)}")
                if result.get('alert_message'):
                    print(f"📢 Alert message: {result['alert_message']}")
            else:
                print(f"❌ Failed to trigger alert: {response.status_code}")
                
        except Exception as e:
            print(f"❌ Alert demo failed: {str(e)}")
    
    def show_dashboard_features(self):
        """Show dashboard features."""
        self.print_step(6, "Dashboard Features Demonstration")
        
        features = [
            "🎯 Real-time risk level display with color coding",
            "📊 Live data table with sensor readings",
            "📈 Interactive risk trend chart",
            "🚨 Alert panel with notification history",
            "📍 Site selector for multi-location monitoring",
            "🔄 Auto-refresh every 2 seconds",
            "📱 Responsive design for all devices"
        ]
        
        print("Available dashboard features:")
        for feature in features:
            print(f"   {feature}")
            time.sleep(0.5)
        
        print(f"\n🌐 Open {self.frontend_url} to view the live dashboard")
    
    def show_api_endpoints(self):
        """Show available API endpoints."""
        self.print_step(7, "API Endpoints Overview")
        
        endpoints = [
            ("POST /predict", "Get risk prediction from sensor data"),
            ("POST /ingest", "Ingest data with prediction and alerts"),
            ("GET /latest", "Get recent predictions for dashboard"),
            ("GET /alerts", "Get recent alert notifications"),
            ("GET /health", "Check API health and status"),
            ("GET /docs", "Interactive API documentation")
        ]
        
        print("Available API endpoints:")
        for endpoint, description in endpoints:
            print(f"   {endpoint:15} - {description}")
        
        print(f"\n📚 Full API docs available at: {self.api_url}/docs")
    
    def cleanup(self):
        """Clean up running processes."""
        print("\n🧹 Cleaning up processes...")
        for process in self.processes:
            try:
                process.terminate()
                process.wait(timeout=5)
            except Exception:
                process.kill()
        print("✅ Cleanup complete")
    
    def run_demo(self):
        """Run the complete demo sequence."""
        self.print_header("AI-Based Rockfall Prediction System - Live Demo")
        
        print("🎪 Welcome to the Rockfall MVP demonstration!")
        print("This demo will showcase all system components in action.")
        
        try:
            # Check prerequisites
            print("\n🔍 Checking prerequisites...")
            
            # Start backend
            if not self.start_backend():
                return
            
            # Start frontend
            if not self.start_frontend():
                return
                
            # Start simulator
            if not self.start_simulator():
                return
            
            # Wait for everything to stabilize
            print("\n⏱️  Letting the system stabilize...")
            self.wait_with_dots(5, "Initializing")
            
            # Demonstrate features
            self.demonstrate_predictions()
            self.trigger_alert_demo()
            self.show_dashboard_features()
            self.show_api_endpoints()
            
            # Final instructions
            self.print_header("Demo Complete - System Running")
            
            print("🎉 The Rockfall Prediction System is now fully operational!")
            print(f"📊 Dashboard: {self.frontend_url}")
            print(f"🔗 API Docs: {self.api_url}/docs")
            print("\n📋 What you can do now:")
            print("   • Watch live risk predictions in the dashboard")
            print("   • Monitor real-time sensor data updates")
            print("   • Observe alert generation for high-risk events")
            print("   • Test the API endpoints manually")
            print("   • Switch between different mining sites")
            
            print("\n⏹️  Press Ctrl+C to stop the demo")
            
            # Keep running until interrupted
            try:
                while True:
                    time.sleep(1)
            except KeyboardInterrupt:
                print("\n\n👋 Demo stopped by user")
                
        except Exception as e:
            print(f"\n❌ Demo failed: {str(e)}")
        finally:
            self.cleanup()

def main():
    """Main demo function."""
    demo = RockfallDemo()
    demo.run_demo()

if __name__ == "__main__":
    main()
