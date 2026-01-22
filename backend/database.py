from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "postgresql+psycopg://postgres:Ananya@localhost:5432/doctor_ai"

engine = create_engine(
    DATABASE_URL,
    echo=True  # shows SQL queries in terminal (great for learning)
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()
