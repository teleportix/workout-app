from typing import Annotated
from fastapi import Depends
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import DeclarativeBase

from src.config import settings

engine = create_async_engine(url=settings.DATABASE_URL)
LocalSession = async_sessionmaker(bind=engine, expire_on_commit=False)

class Base(DeclarativeBase):
    pass

async def get_db():
    session = LocalSession()
    try:
        yield session
    finally:
        await session.close()


DBSession = Annotated[AsyncSession, Depends(get_db)]