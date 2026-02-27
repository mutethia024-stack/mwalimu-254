import sys
sys.path.insert(0, '.')

from app.models import User, engine, create_db_and_tables
from app.auth import get_password_hash
from sqlmodel import Session, select

# Create tables
create_db_and_tables()
print("Tables created")

# Try to create a user directly
try:
    with Session(engine) as session:
        # Check if user exists
        existing = session.exec(select(User).where(User.email == "direct@test.com")).first()
        if existing:
            print("User already exists")
        else:
            # Create user
            user = User(
                email="direct@test.com",
                password_hash=get_password_hash("password123"),
                name="Direct Test"
            )
            session.add(user)
            session.commit()
            session.refresh(user)
            print(f"User created: {user.id}, {user.email}")
except Exception as e:
    import traceback
    print(f"Error: {e}")
    traceback.print_exc()
