import requests

# Check lessons count
r = requests.get('http://localhost:8000/lessons')
lessons = r.json()
print("Total lessons:", len(lessons))
print("\nFirst 5 lessons:")
for l in lessons[:5]:
    print(f"- {l['title']} ({l['subject']}, {l['grade']})")
