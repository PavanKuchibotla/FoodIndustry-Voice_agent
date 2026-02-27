"""
Add demo food items to the database.
"""
import sys
import os
from datetime import datetime, timedelta

sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

from app.core.database import Base, engine
from app.models.models import FoodItem
from sqlalchemy.orm import sessionmaker

Base.metadata.create_all(bind=engine)

SessionLocal = sessionmaker(bind=engine)
db = SessionLocal()

# Demo items
demo_items = [
    FoodItem(
        user_id=1,
        name="Tomatoes",
        category="Vegetables",
        quantity=25.5,
        unit="kg",
        min_stock=5,
        price=2.50,
        location="Shelf A1",
        description="Fresh red tomatoes",
        expiry_date=datetime.utcnow() + timedelta(days=7),
        is_active=True
    ),
    FoodItem(
        user_id=1,
        name="Milk",
        category="Dairy",
        quantity=8,
        unit="liters",
        min_stock=3,
        price=4.00,
        location="Cooler 1",
        description="Pasteurized whole milk",
        expiry_date=datetime.utcnow() + timedelta(days=3),
        is_active=True
    ),
    FoodItem(
        user_id=1,
        name="Chicken Breast",
        category="Meat",
        quantity=12.5,
        unit="kg",
        min_stock=5,
        price=8.75,
        location="Freezer B2",
        description="Fresh chicken breast",
        expiry_date=datetime.utcnow() + timedelta(days=5),
        is_active=True
    ),
    FoodItem(
        user_id=1,
        name="Onions",
        category="Vegetables",
        quantity=2.5,
        unit="kg",
        min_stock=5,
        price=1.50,
        location="Shelf A2",
        description="Yellow onions (LOW STOCK!)",
        expiry_date=datetime.utcnow() + timedelta(days=30),
        is_active=True
    ),
    FoodItem(
        user_id=1,
        name="Cheese",
        category="Dairy",
        quantity=3,
        unit="kg",
        min_stock=2,
        price=12.00,
        location="Cooler 1",
        description="Cheddar cheese",
        expiry_date=datetime.utcnow() + timedelta(days=15),
        is_active=True
    ),
    FoodItem(
        user_id=1,
        name="Carrots",
        category="Vegetables",
        quantity=15,
        unit="kg",
        min_stock=5,
        price=1.20,
        location="Shelf A3",
        description="Orange carrots",
        expiry_date=datetime.utcnow() + timedelta(days=20),
        is_active=True
    ),
    FoodItem(
        user_id=1,
        name="Salt",
        category="Spices",
        quantity=5,
        unit="kg",
        min_stock=2,
        price=0.50,
        location="Shelf C1",
        description="Table salt",
        expiry_date=datetime.utcnow() + timedelta(days=365),
        is_active=True
    ),
    FoodItem(
        user_id=1,
        name="Orange Juice",
        category="Beverages",
        quantity=12,
        unit="liters",
        min_stock=5,
        price=3.50,
        location="Cooler 2",
        description="Fresh orange juice",
        expiry_date=datetime.utcnow() + timedelta(days=1),  # Expiring soon
        is_active=True
    ),
]

# Check if items already exist
existing_count = db.query(FoodItem).filter(FoodItem.user_id == 1).count()
if existing_count > 0:
    print(f"Demo items already exist! Found {existing_count} items.")
    db.close()
    sys.exit(0)

try:
    for item in demo_items:
        db.add(item)
    
    db.commit()
    print(f"✓ {len(demo_items)} demo food items added successfully!")
    print("\nItems added:")
    for item in demo_items:
        print(f"  ├─ {item.name} ({item.category}): {item.quantity} {item.unit}")
    print()
except Exception as e:
    db.rollback()
    print(f"✗ Error adding items: {e}")
finally:
    db.close()
