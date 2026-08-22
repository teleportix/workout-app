
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

from config import Settings

settings = Settings()

engine = create_engine(url=settings.database_url)
LocalSession = sessionmaker(bind=engine)
Base = declarative_base()