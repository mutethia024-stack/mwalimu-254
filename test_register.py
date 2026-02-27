import requests
import json

# Test registration
url = "http://localhost:8000/auth/register"
data = {
    "email": "testuser@example.com",
    "password": "Test123!",
    "name": "Test User",
    "user_type": "student",
    "grade": "Form 3"
}

try:
    response = requests.post(url, json=data)
    print(f"Status: {response.status_code}")
    print(f"Response: {response.text}")
except Exception as e:
    print(f"Error: {e}")
