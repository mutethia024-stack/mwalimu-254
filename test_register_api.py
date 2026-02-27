import requests

# Test registration
r = requests.post('http://localhost:8000/auth/register', json={
    'email': 'testuser3@example.com', 
    'password': 'password123', 
    'name': 'Test User'
})
print(f"Register status: {r.status_code}")
print(f"Register response: {r.text}")

# Test login
r2 = requests.post('http://localhost:8000/auth/login', json={
    'email': 'testuser3@example.com', 
    'password': 'password123'
})
print(f"\nLogin status: {r2.status_code}")
print(f"Login response: {r2.text}")
