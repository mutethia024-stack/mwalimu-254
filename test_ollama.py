import requests
import json

output = []

output.append("Testing /chat endpoint with Ollama...")
try:
    chat_payload = {"question": "How do I solve fractions?"}
    chat = requests.post("http://localhost:8000/chat", json=chat_payload, timeout=60)
    output.append(f"Status: {chat.status_code}")
    data = chat.json()
    output.append(f"Answer: {data.get('answer', '')[:500]}...")
    output.append(f"Retrieved docs: {len(data.get('retrieved', []))}")
    if 'error' in data:
        output.append(f"Error: {data.get('error')}")
except Exception as e:
    output.append(f"Exception: {e}")

# Write to file
with open('c:/workspace/ollama_test_output.txt', 'w') as f:
    f.write('\n'.join(output))

print("Done")
