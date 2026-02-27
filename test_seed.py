import requests
r = requests.post('http://localhost:8000/seed')
print("Status:", r.status_code)
print("Response:", r.text)
