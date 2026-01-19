"""
Quick API Test Script
Run this after starting your Flask app to verify all endpoints work
"""

import requests
import json

API_URL = "http://127.0.0.1:5000/api"

def print_section(title):
    print("\n" + "="*60)
    print(f"🧪 {title}")
    print("="*60)

def test_health_check():
    print_section("Testing Health Check")
    try:
        response = requests.get(f"{API_URL}/health")
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        return response.status_code == 200
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def test_registration():
    print_section("Testing User Registration")
    
    user_data = {
        "first_name": "API",
        "middle_name": "Test",
        "last_name": "User",
        "email": "apitest@example.com",
        "phone": "9876543210",
        "dob": "1995-05-15",
        "age": 28,
        "location": "Test City",
        "state": "Test State",
        "land_size": 5.5,
        "current_crop": "Wheat",
        "password": "test123456"
    }
    
    try:
        response = requests.post(
            f"{API_URL}/register",
            json=user_data,
            headers={"Content-Type": "application/json"}
        )
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        
        if response.status_code == 201:
            print("✅ Registration successful!")
            return True, response.json().get('user_id')
        elif response.status_code == 400 and "already registered" in response.json().get('message', ''):
            print("⚠️ User already exists (this is OK for testing)")
            return True, None
        else:
            print("❌ Registration failed")
            return False, None
    except Exception as e:
        print(f"❌ Error: {e}")
        return False, None

def test_login():
    print_section("Testing User Login")
    
    login_data = {
        "email": "apitest@example.com",
        "password": "test123456"
    }
    
    try:
        session = requests.Session()
        response = session.post(
            f"{API_URL}/login",
            json=login_data,
            headers={"Content-Type": "application/json"}
        )
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        
        if response.status_code == 200:
            print("✅ Login successful!")
            return True, session
        else:
            print("❌ Login failed")
            return False, None
    except Exception as e:
        print(f"❌ Error: {e}")
        return False, None

def test_session_check(session):
    print_section("Testing Session Check")
    
    try:
        response = session.get(f"{API_URL}/check-session")
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        
        data = response.json()
        if data.get('logged_in'):
            print("✅ Session is active!")
            return True
        else:
            print("❌ Session not found")
            return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def test_chat(session):
    print_section("Testing Chat Endpoint")
    
    chat_data = {
        "message": "How do I water my tomato plants?",
        "language": "en"
    }
    
    try:
        response = session.post(
            f"{API_URL}/chat",
            json=chat_data,
            headers={"Content-Type": "application/json"}
        )
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        
        if response.status_code == 200:
            print("✅ Chat working!")
            return True
        else:
            print("❌ Chat failed")
            return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def test_languages():
    print_section("Testing Languages Endpoint")
    
    try:
        response = requests.get(f"{API_URL}/languages")
        print(f"Status Code: {response.status_code}")
        data = response.json()
        print(f"Available Languages: {len(data.get('languages', []))}")
        
        if response.status_code == 200:
            print("✅ Languages endpoint working!")
            return True
        else:
            print("❌ Languages endpoint failed")
            return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def test_logout(session):
    print_section("Testing Logout")
    
    try:
        response = session.post(f"{API_URL}/logout")
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        
        if response.status_code == 200:
            print("✅ Logout successful!")
            return True
        else:
            print("❌ Logout failed")
            return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def main():
    print("\n🌾 AI FARMING CHATBOT - API TEST SUITE")
    print("Make sure your Flask app is running on http://127.0.0.1:5000\n")
    
    results = []
    
    # Test 1: Health Check
    results.append(("Health Check", test_health_check()))
    
    # Test 2: Registration
    reg_success, user_id = test_registration()
    results.append(("User Registration", reg_success))
    
    # Test 3: Login
    login_success, session = test_login()
    results.append(("User Login", login_success))
    
    if login_success and session:
        # Test 4: Session Check
        results.append(("Session Check", test_session_check(session)))
        
        # Test 5: Chat
        results.append(("Chat Endpoint", test_chat(session)))
        
        # Test 6: Logout
        results.append(("User Logout", test_logout(session)))
    
    # Test 7: Languages
    results.append(("Languages", test_languages()))
    
    # Summary
    print("\n" + "="*60)
    print("📊 TEST SUMMARY")
    print("="*60)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{test_name:.<40} {status}")
    
    print("="*60)
    print(f"Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 All tests passed! Your API is working correctly!")
    else:
        print(f"\n⚠️ {total - passed} test(s) failed. Please check the errors above.")
    
    print("\n📝 Note: To test disease prediction, you need to:")
    print("   1. Login via the web interface")
    print("   2. Upload a plant image")
    print("   3. Check the 'uploads' folder for saved images")
    print("   4. Check the database for detection history\n")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nTests interrupted by user")
    except Exception as e:
        print(f"\n\n❌ Unexpected error: {e}")