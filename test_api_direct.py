import requests
import json

BASE_URL = "http://localhost:8000"

# Test health endpoint first
print("=== Testing /health ===")
try:
    r = requests.get(f"{BASE_URL}/health", timeout=5)
    print(f"Status: {r.status_code}")
    print(f"Response: {r.text}")
except Exception as e:
    print(f"Error: {e}")

print("\n=== Testing /auth/register ===")
# Test registration
payload = {
    "email": "testuser10@example.com",
    "password": "password123",
    "name": "Test User"
}
try:
    r = requests.post(f"{BASE_URL}/auth/register", json=payload, timeout=10)
    print(f"Status: {r.status_code}")
    print(f"Response: {r.text}")
    if r.status_code == 200:
        print("✓ Registration successful!")
except Exception as e:
    print(f"Error: {e}")

print("\n=== Testing /auth/login ===")
# Test login
login_payload = {
    "email": "testuser10@example.com",
    "password": "password123"
}
try:
    r = requests.post(f"{BASE_URL}/auth/login", json=login_payload, timeout=10)
    print(f"Status: {r.status_code}")
    print(f"Response: {r.text}")
    if r.status_code == 200:
        data = r.json()
        token = data.get("access_token")
        print(f"✓ Login successful! Token: {token[:20]}...")
except Exception as e:
    print(f"Error: {e}")
