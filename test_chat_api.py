import requests

# Test chat with a question
question = "What is photosynthesis?"
payload = {"question": question}
r = requests.post('http://localhost:8000/chat', json=payload)
data = r.json()

print("Question:", question)
print("\nAnswer:")
print(data.get('answer', 'No answer'))
print("\nRetrieved contexts:", len(data.get('retrieved', [])))
for ctx in data.get('retrieved', [])[:2]:
    print(f"- {ctx.get('title')}: {ctx.get('content')[:80]}...")
