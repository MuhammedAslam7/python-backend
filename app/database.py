from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os
from dotenv import load_dotenv

# Reads variables from your .env file into the environment
load_dotenv()

# Gets the database URL from .env — falls back to SQLite if not set
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./test.db")

# The engine is the actual connection to the database
engine = create_engine(DATABASE_URL)

# A session is like a conversation with the database
# Each request gets its own session
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base is the parent class all your models will inherit from
Base = declarative_base()

# This function gives each API request its own fresh DB session
# and closes it automatically when the request is done
def get_db():
    db = SessionLocal()
    try:
        yield db        # ← "yield" means: give this to whoever needs it
    finally:
        db.close()      # ← always close, even if an error happened