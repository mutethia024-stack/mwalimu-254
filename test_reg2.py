import requests
import time

time.sleep(2)  # Wait for server to start

r = requests.post('http://localhost:8000/auth/register', json={
    'email': 'newuser2@test.com', 
    'password': 'password123', 
    'name': 'New User'
})
print('Status:', r.status_code)
print('Response:', r.text)
