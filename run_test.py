import sys
sys.path.insert(0, 'c:/workspace/backend')

import requests

output = []

# Test health endpoint
output.append("=== Testing /health endpoint ===")
try:
    health = requests.get("http://localhost:8000/health", timeout=5)
    output.append(f"Status: {health.status_code}")
    output.append(f"Response: {health.text}")
except Exception as e:
    output.append(f"Error: {e}")

# Test lessons endpoint
output.append("\n=== Testing /lessons endpoint ===")
try:
    lessons = requests.get("http://localhost:8000/lessons", timeout=5)
    output.append(f"Status: {lessons.status_code}")
    data = lessons.json()
    output.append(f"Lessons count: {len(data)}")
    for l in data:
        output.append(f"  - {l['title']} ({l['grade']}, {l['subject']})")
except Exception as e:
    output.append(f"Error: {e}")

# Test chat endpoint
output.append("\n=== Testing /chat endpoint ===")
try:
    chat_payload = {"question": "How do I solve fractions?"}
    chat = requests.post("http://localhost:8000/chat", json=chat_payload, timeout=30)
    output.append(f"Status: {chat.status_code}")
    data = chat.json()
    output.append(f"Answer: {data.get('answer', '')[:300]}...")
    output.append(f"Retrieved docs: {len(data.get('retrieved', []))}")
except Exception as e:
    output.append(f"Error: {e}")

output.append("\n=== All tests completed! ===")

# Write to file
with open('c:/workspace/test_output.txt', 'w') as f:
    f.write('\n'.join(output))

print("Output written to test_output.txt")
