import sys
sys.path.insert(0, 'c:/workspace/backend')

print("Testing imports...")
from app.models import User, UserType, Lesson
print("✓ Models imported")

from app.auth import get_password_hash, verify_password
print("✓ Auth imported")

# Test password hashing
pwd = "Test123!"
hashed = get_password_hash(pwd)
print(f"✓ Hash created: {hashed[:50]}...")

verified = verify_password(pwd, hashed)
print(f"✓ Verify: {verified}")

print("\nAll imports and auth functions working!")
