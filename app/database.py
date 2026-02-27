from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import os
from app.settings import settings

DATABASE_URL = settings.database_url

print("DB_URL", DATABASE_URL)

engine = create_engine(
    DATABASE_URL,
    # echo=True,        # shows SQL queries in console
    pool_pre_ping=True
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()
