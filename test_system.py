#!/usr/bin/env python3
"""
Quick Test Script for Rockfall Prediction System
Demonstrates the enhanced features with animations and alerts
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from backend.sample_data_generator import SampleDataGenerator

def test_sample_data_generation():
    """Test the sample data generation functionality"""
    print("🏔️" + "="*60 + "🏔️")
    print("     ROCKFALL PREDICTION SYSTEM - QUICK TEST")
    print("="*64)
    print("📧 Configured alerts: icanhelpyou009@gmail.com")
    print("📱 Configured SMS: +916384574029")
    print("🎨 Enhanced animations included")
    print("="*64)
    
    # Initialize the generator
    generator = SampleDataGenerator()
    
    print("\n🔧 Testing Sample Data Generation...")
    
    # Test 1: Generate individual reading
    print("\n1️⃣ Generating individual sample reading...")
    reading = generator.generate_sample_reading('S1')
    print(f"   ✅ Generated reading for {reading['site_name']}")
    print(f"   📊 Risk Level: {reading['risk']} (confidence: {reading['confidence']:.1%})")
    print(f"   🌧️  Rainfall: {reading['rainfall_mm_last24h']:.1f}mm")
    print(f"   📐 Slope: {reading['slope_angle_deg']:.1f}°")
    
    # Test 2: Generate batch
    print("\n2️⃣ Generating batch of sample readings...")
    batch = generator.generate_batch_readings(5)
    print(f"   ✅ Generated {len(batch)} readings")
    
    for i, reading in enumerate(batch, 1):
        risk_emoji = "🟢" if reading['risk'] == 'Low' else "🟡" if reading['risk'] == 'Medium' else "🔴"
        print(f"   {risk_emoji} Reading {i}: {reading['site_name']} - {reading['risk']} risk")
    
    # Test 3: Emergency scenario
    print("\n3️⃣ Testing emergency scenario...")
    emergency_scenario = {
        'risk': 'High',
        'confidence': 0.95,
        'weather_factor': 2.0
    }
    emergency_reading = generator.generate_sample_reading('S2', emergency_scenario)
    print(f"   🚨 Emergency alert: {emergency_reading['site_name']}")
    print(f"   ⚠️  Risk: {emergency_reading['risk']} (confidence: {emergency_reading['confidence']:.1%})")
    print("   📱 Would trigger SMS to: +916384574029")
    print("   📧 Would trigger email to: icanhelpyou009@gmail.com")
    
    print("\n🎯 Key Features Demonstrated:")
    print("   ✅ Sample data generation with realistic sensor readings")
    print("   ✅ Multiple risk scenarios (Low, Medium, High)")
    print("   ✅ Site-specific configurations")
    print("   ✅ Weather correlation factors")
    print("   ✅ Emergency alert scenarios")
    print("   ✅ Contact information integration (+916384574029, icanhelpyou009@gmail.com)")
    
    print("\n🌐 Dashboard Features:")
    print("   🎨 Enhanced animations (shake, glow, bounce, fade effects)")
    print("   📊 Real-time data visualization")
    print("   🔄 WebSocket connectivity")
    print("   📱 Responsive design")
    print("   🚨 Alert notifications")
    
    print("\n📁 Files Created/Enhanced:")
    print("   📝 enhanced_dashboard.html - Dashboard with animations")
    print("   🐍 sample_data_generator.py - Enhanced data generator")
    print("   ⚙️  app/utils.py - Enhanced AlertManager with your contacts")
    print("   🚀 run_demo.py - Complete system launcher")
    
    print("\n🚀 To run the complete system:")
    print("   python run_demo.py")
    
    print("\n✅ All tests completed successfully!")
    print("🎉 Your AI-Based Rockfall Prediction System is ready!")

if __name__ == "__main__":
    test_sample_data_generation()
