#!/usr/bin/env python3
"""
Test script for the Bike Maintenance Prediction System
This script tests the core functionality of the system
"""

import requests
import json
import time
from ml_model import MaintenancePredictor
from feature_engineering import FeatureEngineer

def test_api_endpoints():
    """Test the FastAPI endpoints"""
    base_url = "http://localhost:8000"
    
    print("🧪 Testing API Endpoints...")
    
    try:
        # Test health endpoint
        response = requests.get(f"{base_url}/health")
        if response.status_code == 200:
            print("✅ Health endpoint working")
        else:
            print(f"❌ Health endpoint failed: {response.status_code}")
            return False
        
        # Test predictions endpoint
        response = requests.get(f"{base_url}/predictions")
        if response.status_code == 200:
            predictions = response.json()
            print(f"✅ Predictions endpoint working - {len(predictions)} predictions")
        else:
            print(f"❌ Predictions endpoint failed: {response.status_code}")
            return False
        
        # Test bikes endpoint
        response = requests.get(f"{base_url}/bikes")
        if response.status_code == 200:
            bikes = response.json()
            print(f"✅ Bikes endpoint working - {len(bikes)} bikes")
        else:
            print(f"❌ Bikes endpoint failed: {response.status_code}")
            return False
        
        # Test stats endpoint
        response = requests.get(f"{base_url}/stats")
        if response.status_code == 200:
            stats = response.json()
            print(f"✅ Stats endpoint working - {stats['total_bikes']} total bikes")
        else:
            print(f"❌ Stats endpoint failed: {response.status_code}")
            return False
        
        return True
        
    except requests.exceptions.ConnectionError:
        print("❌ Could not connect to API server. Make sure the server is running on port 8000")
        return False
    except Exception as e:
        print(f"❌ Error testing API: {str(e)}")
        return False

def test_ml_model():
    """Test the ML model directly"""
    print("\n🤖 Testing ML Model...")
    
    try:
        predictor = MaintenancePredictor()
        
        # Test predictions
        predictions = predictor.predict_all_bikes()
        if predictions:
            print(f"✅ ML model working - {len(predictions)} predictions generated")
            
            # Show top 3 predictions
            print("Top 3 high-risk bikes:")
            for i, pred in enumerate(predictions[:3]):
                print(f"  {i+1}. Bike {pred['bike_id']}: {pred['risk_level']} risk ({pred['failure_probability']:.3f})")
            
            return True
        else:
            print("❌ ML model failed to generate predictions")
            return False
            
    except Exception as e:
        print(f"❌ Error testing ML model: {str(e)}")
        return False

def test_feature_engineering():
    """Test feature engineering"""
    print("\n🔧 Testing Feature Engineering...")
    
    try:
        feature_engineer = FeatureEngineer()
        features_df = feature_engineer.get_features_dataframe()
        
        if not features_df.empty:
            print(f"✅ Feature engineering working - {len(features_df)} bikes with features")
            print("Feature statistics:")
            print(features_df.describe())
            return True
        else:
            print("❌ Feature engineering failed - no features generated")
            return False
            
    except Exception as e:
        print(f"❌ Error testing feature engineering: {str(e)}")
        return False

def main():
    """Run all tests"""
    print("🚀 Bike Maintenance Prediction System - System Test")
    print("=" * 60)
    
    # Wait a moment for server to start
    print("⏳ Waiting for server to start...")
    time.sleep(3)
    
    # Test API endpoints
    api_ok = test_api_endpoints()
    
    # Test ML model
    ml_ok = test_ml_model()
    
    # Test feature engineering
    fe_ok = test_feature_engineering()
    
    # Summary
    print("\n" + "=" * 60)
    print("📊 Test Results Summary:")
    print(f"API Endpoints: {'✅ PASS' if api_ok else '❌ FAIL'}")
    print(f"ML Model: {'✅ PASS' if ml_ok else '❌ FAIL'}")
    print(f"Feature Engineering: {'✅ PASS' if fe_ok else '❌ FAIL'}")
    
    if api_ok and ml_ok and fe_ok:
        print("\n🎉 All tests passed! The system is working correctly!")
        print("You can now:")
        print("  - Access the API at http://localhost:8000")
        print("  - View API docs at http://localhost:8000/docs")
        print("  - Use the predictions endpoint for maintenance planning")
    else:
        print("\n⚠️  Some tests failed. Please check the errors above.")
    
    print("\n🔗 API Endpoints:")
    print("  - GET /health - Health check")
    print("  - GET /predictions - Get maintenance predictions")
    print("  - GET /bikes - List all bikes")
    print("  - GET /stats - System statistics")
    print("  - POST /rides - Add new ride data")
    print("  - POST /plan_route - Plan maintenance route")

if __name__ == "__main__":
    main()
