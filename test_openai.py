import requests
r = requests.post('http://localhost:8000/chat', json={'question': 'What are fractions?'})
print(r.text)
