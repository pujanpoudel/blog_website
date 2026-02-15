"""Pytest configuration and fixtures."""
import pytest
import asyncio
from typing import AsyncGenerator, Generator
from httpx import AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from sqlalchemy.pool import StaticPool
from moto import mock_s3
import boto3

from app.main import create_app
from app.database import Base, get_db
from app.config import settings
from app.models.admin_user import AdminUser
from app.core.security import get_password_hash


# Test database URL (in-memory SQLite)
TEST_DATABASE_URL = "sqlite+aiosqlite:///:memory:"


@pytest.fixture(scope="session")
def event_loop() -> Generator:
    """Create event loop for async tests."""
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()


@pytest.fixture(scope="function")
async def test_db() -> AsyncGenerator[AsyncSession, None]:
    """
    Create a fresh test database for each test.
    
    Yields:
        AsyncSession: Test database session
    """
    # Create async engine for test database
    engine = create_async_engine(
        TEST_DATABASE_URL,
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
        echo=False
    )
    
    # Create all tables
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    
    # Create session factory
    async_session_maker = async_sessionmaker(
        engine,
        class_=AsyncSession,
        expire_on_commit=False,
        autocommit=False,
        autoflush=False,
    )
    
    # Create session
    async with async_session_maker() as session:
        yield session
    
    # Drop all tables
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
    
    await engine.dispose()


@pytest.fixture(scope="function")
async def client(test_db: AsyncSession) -> AsyncGenerator[AsyncClient, None]:
    """
    Create HTTP client for API testing.
    
    Args:
        test_db: Test database session
        
    Yields:
        AsyncClient: HTTP client
    """
    app = create_app()
    
    # Override database dependency
    async def override_get_db():
        yield test_db
    
    app.dependency_overrides[get_db] = override_get_db
    
    async with AsyncClient(app=app, base_url="http://test") as ac:
        yield ac


@pytest.fixture(scope="function")
async def test_user(test_db: AsyncSession) -> AdminUser:
    """
    Create a test admin user.
    
    Args:
        test_db: Test database session
        
    Returns:
        AdminUser: Test user
    """
    user = AdminUser(
        email="test@example.com",
        hashed_password=get_password_hash("testpassword123"),
        full_name="Test User",
        role="admin",
        is_active=True
    )
    
    test_db.add(user)
    await test_db.commit()
    await test_db.refresh(user)
    
    return user


@pytest.fixture(scope="function")
async def auth_headers(client: AsyncClient, test_user: AdminUser) -> dict:
    """
    Get authentication headers for test requests.
    
    Args:
        client: HTTP client
        test_user: Test user
        
    Returns:
        dict: Headers with Bearer token
    """
    # Login to get token
    response = await client.post(
        "/api/v1/auth/login",
        json={
            "email": "test@example.com",
            "password": "testpassword123"
        }
    )
    
    assert response.status_code == 200
    data = response.json()
    access_token = data["access_token"]
    
    return {"Authorization": f"Bearer {access_token}"}


@pytest.fixture(scope="function")
def mock_s3_fixture():
    """Mock S3 for testing."""
    with mock_s3():
        # Create S3 client
        s3_client = boto3.client(
            's3',
            region_name=settings.AWS_REGION
        )
        
        # Create test bucket
        s3_client.create_bucket(Bucket=settings.S3_BUCKET_NAME)
        
        yield s3_client
