from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker
from os import getenv


DATABASE_URL = getenv("DATABASE_URL", "postgresql://postgres:postgres@localhost:5432/order_db")

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)


class Base(DeclarativeBase):
    pass


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
