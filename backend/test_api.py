"""
Simple test script to verify the API endpoints
Run this after starting the Flask server
"""

import requests
import os

# Test the home endpoint
def test_home():
    try:
        response = requests.get('http://localhost:5000/')
        print("✓ Home endpoint test:")
        print(f"  Status: {response.status_code}")
        print(f"  Response: {response.json()}")
        print()
        return True
    except Exception as e:
        print(f"✗ Home endpoint failed: {e}")
        return False

# Test the analyze endpoint (without file)
def test_analyze_no_file():
    try:
        response = requests.post('http://localhost:5000/analyze')
        print("✓ Analyze endpoint test (no file):")
        print(f"  Status: {response.status_code}")
        print(f"  Response: {response.json()}")
        print()
        return True
    except Exception as e:
        print(f"✗ Analyze endpoint failed: {e}")
        return False

if __name__ == '__main__':
    print("Testing AI Resume Analyzer API")
    print("=" * 50)
    print()
    
    print("Make sure the Flask server is running on port 5000")
    print()
    
    test_home()
    test_analyze_no_file()
    
    print("=" * 50)
    print("Basic API tests completed!")
    print()
    print("To test with a real PDF resume:")
    print("1. Start the Flask server: python app.py")
    print("2. Open the frontend: npm run dev (in frontend folder)")
    print("3. Upload a PDF resume through the web interface")
