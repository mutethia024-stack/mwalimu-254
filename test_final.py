import requests

# Test /lessons
r1 = requests.get('http://localhost:8000/lessons')
print('Lessons Status:', r1.status_code, 'Count:', len(r1.json()))

# Test /chat
r2 = requests.post('http://localhost:8000/chat', json={'question': 'What is algebra?'})
print('Chat Status:', r2.status_code)
print('Answer:', r2.json().get('answer', 'N/A')[:150])
