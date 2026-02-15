"""Script to create a test admin user"""
import asyncio
from app.database import AsyncSessionLocal, init_db
from app.models.admin_user import AdminUser
from app.core.security import get_password_hash
import uuid

async def create_test_user():
    """Create a test admin user"""
    # Initialize database tables
    await init_db()
    
    async with AsyncSessionLocal() as session:
        # Check if user already exists
        from sqlalchemy import select
        result = await session.execute(
            select(AdminUser).where(AdminUser.email == "admin@example.com")
        )
        existing_user = result.scalar_one_or_none()
        
        if existing_user:
            print("Test user already exists!")
            print(f"Email: admin@example.com")
            print(f"Password: admin123")
            return
        
        # Create new admin user
        user = AdminUser(
            id=uuid.uuid4(),
            email="admin@example.com",
            full_name="Test Admin",
            hashed_password=get_password_hash("admin123"),
            role="ADMIN",
            is_active=True,
        )
        
        session.add(user)
        await session.commit()
        
        print("✅ Test user created successfully!")
        print(f"Email: admin@example.com")
        print(f"Password: admin123")

if __name__ == "__main__":
    asyncio.run(create_test_user())
