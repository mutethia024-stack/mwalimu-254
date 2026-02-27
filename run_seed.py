import sys
sys.path.insert(0, 'c:/workspace/backend')

import requests

try:
    r = requests.post('http://localhost:8000/seed')
    print("Status:", r.status_code)
    print("Response:", r.text)
except Exception as e:
    print("Error:", str(e))

# Also check lessons count
try:
    r = requests.get('http://localhost:8000/lessons')
    lessons = r.json()
    print("Total lessons:", len(lessons))
except Exception as e:
    print("Error getting lessons:", str(e))
