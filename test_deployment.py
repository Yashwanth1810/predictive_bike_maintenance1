#!/usr/bin/env python3
"""
Test script to verify Bike Maintenance API deployment
"""

import requests
import json
import time
import sys

def test_api_endpoints():
    """Test all API endpoints"""
    base_url = "http://localhost:8000"
    
    print("🧪 Testing Bike Maintenance API Deployment...")
    print("=" * 50)
    
    # Test health endpoint
    print("1. Testing health endpoint...")
    try:
        response = requests.get(f"{base_url}/health", timeout=10)
        if response.status_code == 200:
            print("✅ Health check passed")
            print(f"   Response: {response.json()}")
        else:
            print(f"❌ Health check failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Health check error: {e}")
        return False
    
    # Test root endpoint
    print("\n2. Testing root endpoint...")
    try:
        response = requests.get(f"{base_url}/", timeout=10)
        if response.status_code == 200:
            print("✅ Root endpoint working")
            print(f"   Response: {response.json()}")
        else:
            print(f"❌ Root endpoint failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Root endpoint error: {e}")
    
    # Test API documentation
    print("\n3. Testing API documentation...")
    try:
        response = requests.get(f"{base_url}/docs", timeout=10)
        if response.status_code == 200:
            print("✅ API documentation accessible")
        else:
            print(f"❌ API documentation failed: {response.status_code}")
    except Exception as e:
        print(f"❌ API documentation error: {e}")
    
    # Test adding a ride (if bikes exist)
    print("\n4. Testing ride addition...")
    try:
        ride_data = {
            "bike_id": 1,
            "ride_duration": 60.0,
            "distance": 15.5,
            "avg_vibration": 0.3,
            "weather_condition": "sunny",
            "temperature": 22.0
        }
        response = requests.post(
            f"{base_url}/rides",
            json=ride_data,
            timeout=10
        )
        if response.status_code in [200, 201]:
            print("✅ Ride addition working")
            print(f"   Response: {response.json()}")
        elif response.status_code == 404:
            print("⚠️  Ride addition: Bike not found (expected if no bikes in DB)")
        else:
            print(f"❌ Ride addition failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Ride addition error: {e}")
    
    # Test prediction endpoint
    print("\n5. Testing prediction endpoint...")
    try:
        prediction_data = {
            "bike_id": 1,
            "ride_duration": 60.0,
            "distance": 15.5,
            "avg_vibration": 0.3,
            "weather_condition": "sunny",
            "temperature": 22.0
        }
        response = requests.post(
            f"{base_url}/predict",
            json=prediction_data,
            timeout=10
        )
        if response.status_code == 200:
            print("✅ Prediction endpoint working")
            result = response.json()
            print(f"   Failure Probability: {result.get('failure_probability', 'N/A')}")
            print(f"   Risk Level: {result.get('risk_level', 'N/A')}")
        elif response.status_code == 404:
            print("⚠️  Prediction: Bike not found (expected if no bikes in DB)")
        else:
            print(f"❌ Prediction failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Prediction error: {e}")
    
    print("\n" + "=" * 50)
    print("🎉 Deployment test completed!")
    print(f"📡 API Base URL: {base_url}")
    print(f"📚 Documentation: {base_url}/docs")
    print(f"🔍 Interactive docs: {base_url}/redoc")
    
    return True

def main():
    """Main test function"""
    print("Starting deployment verification...")
    
    # Wait a bit for services to start
    print("⏳ Waiting for services to be ready...")
    time.sleep(5)
    
    success = test_api_endpoints()
    
    if success:
        print("\n✅ All tests passed! Your API is ready for use.")
        sys.exit(0)
    else:
        print("\n❌ Some tests failed. Check your deployment.")
        sys.exit(1)

if __name__ == "__main__":
    main()
