from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

from backend.src.config import Settings

settings = Settings()

engine = create_engine(url=settings.database_url)
LocalSession = sessionmaker(bind=engine)

class Base(DeclarativeBase):
    pass