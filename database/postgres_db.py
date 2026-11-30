from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase, Session
from dotenv import load_dotenv

import os
load_dotenv()

postgres_connection = os.getenv("POSTGRES_CONNECTION_STRING")

if postgres_connection is None:
    raise ValueError("POSTGRES_CONNECTION_STRING environment variable is not set.")

engine= create_engine(postgres_connection)

SessionLocal= sessionmaker(autocommit=False, autoflush=False, bind=engine)

class Base(DeclarativeBase):
    pass

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

