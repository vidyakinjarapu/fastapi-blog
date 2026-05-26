# from sqlalchemy import create_engine
# from sqlalchemy.orm import DeclarativeBase, sessionmaker

from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase
from config import settings

# Tells SQL alchemy where to connect
# SQLALCHEMY_DATABASE_URL = "sqlite+aiosqlite:///./blog.db"


# Connecting to database and allowing multiple threads to access it
engine = create_async_engine(settings.database_url)

# Factory that creates database sessions
AsyncSessionLocal = async_sessionmaker(
    engine,
    class_= AsyncSession,
    expire_on_commit=False,
    )

# Base class for our models to inherit from
class Base(DeclarativeBase):
    pass

# context manager to get a database session and ensure it's properly closed after use

async def get_db():
    async with AsyncSessionLocal() as session:
        yield session
