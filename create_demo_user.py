"""
Create a demo user in the SQLite database for testing.
"""
import sys
import os
import bcrypt

# Add backend to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

from app.core.database import Base, engine
from app.models.models import User
from sqlalchemy.orm import sessionmaker

# Create database tables
Base.metadata.create_all(bind=engine)

# Create session
SessionLocal = sessionmaker(bind=engine)
db = SessionLocal()

# Check if demo user already exists
existing_user = db.query(User).filter(User.username == "demo").first()
if existing_user:
    print("Demo user already exists!")
    print(f"Username: demo")
    print(f"Password: demo123")
    db.close()
    sys.exit(0)

# Create demo user
password = "demo123"
hashed = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

demo_user = User(
    username="demo",
    email="demo@example.com",
    full_name="Demo User",
    hashed_password=hashed,
    is_active=True
)

db.add(demo_user)
db.commit()
db.refresh(demo_user)

print("✓ Demo user created successfully!")
print(f"\nLogin Credentials:")
print(f"├─ Username: demo")
print(f"└─ Password: demo123")
print(f"\nUser ID: {demo_user.id}")

db.close()
