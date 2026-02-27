import requests

BASE_URL = "http://localhost:8000"

# Test 1: Health check
print("1. Testing /health...")
r = requests.get(f"{BASE_URL}/health")
print(f"   Status: {r.status_code}, Response: {r.json()}")

# Test 2: Register a parent
print("\n2. Testing /auth/register...")
r = requests.post(f"{BASE_URL}/auth/register", json={
    "email": "parent@test.com",
    "password": "test123",
    "name": "Test Parent"
})
print(f"   Status: {r.status_code}, Response: {r.text}")

# Test 3: Login
print("\n3. Testing /auth/login...")
r = requests.post(f"{BASE_URL}/auth/login", json={
    "email": "parent@test.com",
    "password": "test123"
})
print(f"   Status: {r.status_code}")
if r.status_code == 200:
    token = r.json()["access_token"]
    print(f"   Token received: {token[:20]}...")
    headers = {"Authorization": f"Bearer {token}"}
else:
    print(f"   Response: {r.text}")
    headers = {}

# Test 4: Get grades
print("\n4. Testing /grades...")
r = requests.get(f"{BASE_URL}/grades")
print(f"   Status: {r.status_code}, Response: {r.json()}")

# Test 5: Create a child profile
print("\n5. Testing /children (create)...")
if headers:
    r = requests.post(f"{BASE_URL}/children", json={
        "name": "John Doe",
        "grade": "Primary 4"
    }, headers=headers)
    print(f"   Status: {r.status_code}, Response: {r.text}")
    child_id = r.json().get("id") if r.status_code == 200 else None
else:
    print("   Skipped - no auth token")
    child_id = None

# Test 6: Get lessons
print("\n6. Testing /lessons...")
r = requests.get(f"{BASE_URL}/lessons")
lessons = r.json()
print(f"   Status: {r.status_code}, Total lessons: {len(lessons)}")
if lessons:
    print(f"   Sample: {lessons[0]['title']} ({lessons[0]['grade']})")

print("\n✅ API Tests Complete!")
