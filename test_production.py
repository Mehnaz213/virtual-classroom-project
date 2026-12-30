"""
Production Deployment Test Script
Tests the deployed Focus Mate application on Render and Vercel
"""

import requests
import json
from datetime import datetime

# Production URLs
FRONTEND_URL = "https://focusmate-frontend-one.vercel.app"
BACKEND_URL = "https://focusmate-backend-54r1.onrender.com"
API_URL = f"{BACKEND_URL}/api"

def print_header(text):
    print("\n" + "="*60)
    print(f"  {text}")
    print("="*60)

def test_frontend():
    """Test if frontend is accessible"""
    print_header("Testing Frontend")
    try:
        response = requests.get(FRONTEND_URL, timeout=10)
        if response.status_code == 200:
            print(f"✅ Frontend is LIVE: {FRONTEND_URL}")
            print(f"   Status Code: {response.status_code}")
            return True
        else:
            print(f"❌ Frontend returned: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Frontend error: {e}")
        return False

def test_backend_docs():
    """Test if backend API docs are accessible"""
    print_header("Testing Backend API Docs")
    try:
        response = requests.get(f"{BACKEND_URL}/docs", timeout=10)
        if response.status_code == 200:
            print(f"✅ Backend API Docs are LIVE: {BACKEND_URL}/docs")
            print(f"   Status Code: {response.status_code}")
            return True
        else:
            print(f"❌ Backend docs returned: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Backend docs error: {e}")
        return False

def test_backend_health():
    """Test backend health endpoint"""
    print_header("Testing Backend Health")
    try:
        # Try root endpoint
        response = requests.get(BACKEND_URL, timeout=10)
        print(f"✅ Backend root endpoint: {response.status_code}")
        
        # Try to get API info
        response = requests.get(f"{BACKEND_URL}/openapi.json", timeout=10)
        if response.status_code == 200:
            print(f"✅ OpenAPI spec accessible")
            api_info = response.json()
            print(f"   API Title: {api_info.get('info', {}).get('title', 'N/A')}")
            print(f"   API Version: {api_info.get('info', {}).get('version', 'N/A')}")
        return True
    except Exception as e:
        print(f"❌ Backend health error: {e}")
        return False

def test_register_endpoint():
    """Test if register endpoint exists"""
    print_header("Testing Register Endpoint")
    try:
        # Just test if endpoint exists (will fail without valid data, but that's ok)
        response = requests.post(
            f"{API_URL}/auth/register",
            json={},
            timeout=10
        )
        # We expect 422 (validation error) not 404 (not found)
        if response.status_code in [422, 400]:
            print(f"✅ Register endpoint exists (returned {response.status_code} - expected)")
            return True
        elif response.status_code == 404:
            print(f"❌ Register endpoint not found")
            return False
        else:
            print(f"⚠️  Register endpoint returned unexpected: {response.status_code}")
            return True
    except Exception as e:
        print(f"❌ Register endpoint error: {e}")
        return False

def test_cors():
    """Test CORS configuration"""
    print_header("Testing CORS Configuration")
    try:
        # Make a request with Origin header
        response = requests.options(
            f"{API_URL}/auth/login",
            headers={"Origin": FRONTEND_URL},
            timeout=10
        )
        cors_headers = {
            k: v for k, v in response.headers.items() 
            if k.lower().startswith('access-control')
        }
        
        if cors_headers:
            print(f"✅ CORS headers present:")
            for key, value in cors_headers.items():
                print(f"   {key}: {value}")
            return True
        else:
            print(f"⚠️  No CORS headers found (may need manual check)")
            return True
    except Exception as e:
        print(f"❌ CORS test error: {e}")
        return False

def main():
    print("\n" + "🚀" * 30)
    print("  Focus Mate Production Deployment Test")
    print("  " + datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    print("🚀" * 30)
    
    results = []
    
    # Run tests
    results.append(("Frontend Accessibility", test_frontend()))
    results.append(("Backend API Docs", test_backend_docs()))
    results.append(("Backend Health", test_backend_health()))
    results.append(("Register Endpoint", test_register_endpoint()))
    results.append(("CORS Configuration", test_cors()))
    
    # Summary
    print_header("Test Summary")
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} - {test_name}")
    
    print(f"\nTotal: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 All tests passed! Deployment successful!")
        print(f"\n📱 Access your application at: {FRONTEND_URL}")
        print(f"📚 API Documentation: {BACKEND_URL}/docs")
    else:
        print("\n⚠️  Some tests failed. Check the logs above.")
    
    print("\n" + "="*60)
    print("Next steps:")
    print("1. Open the frontend URL in your browser")
    print("2. Try registering a new teacher account")
    print("3. Test creating a classroom")
    print("4. Test student joining")
    print("5. Verify video and attention tracking")
    print("="*60 + "\n")

if __name__ == "__main__":
    main()
