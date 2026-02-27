import requests
r = requests.post('http://localhost:8000/auth/register', json={'email': 'debug7@test.com', 'password': 'test123', 'name': 'Debug'})
print("Status:", r.status_code)
print("Response:", r.text)
