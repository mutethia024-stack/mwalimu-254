import requests
import json

# Test the chat endpoint like the frontend would
question = "What is algebra?"

response = requests.post(
    "http://localhost:8000/chat",
    json={"question": question}
)

print(f"Question: {question}")
print(f"Status: {response.status_code}")
print(f"Response:")
data = response.json()
print(json.dumps(data, indent=2))

# Save result to file
with open("c:/workspace/chat_test_result.txt", "w") as f:
    f.write(json.dumps(data, indent=2))
