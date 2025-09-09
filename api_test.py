#!/usr/bin/env python3
"""
API Test Script - Debug the 500 error
"""

import requests

def test_api():
    """Test the API endpoints"""
    base_url = "http://localhost:8000"
    
    print("🔍 Testing API endpoints...")
    
    # Test health endpoint
    try:
        response = requests.get(f"{base_url}/health", timeout=5)
        print(f"Health check: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"Health check failed: {e}")
    
    # Test prediction endpoint with simple data
    test_data = {
        "site_id": "S1",
        "slope_angle_deg": 35.0,
        "rainfall_mm_last24h": 10.0,
        "vibration_g_rms": 0.05,
        "soil_moisture_pct": 25.0,
        "rock_temp_c": 20.0,
        "prev_minor_slips_count": 1
    }
    
    try:
        print(f"\nTesting prediction with data: {test_data}")
        response = requests.post(f"{base_url}/api/predictions", json=test_data, timeout=10)
        print(f"Prediction response: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            print(f"Success: {result}")
        else:
            print(f"Error response: {response.text}")
            
    except Exception as e:
        print(f"Prediction test failed: {e}")

if __name__ == "__main__":
    test_api()
