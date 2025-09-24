import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, scoped_session
import config

engine = create_engine(config.DATABASE_URL, connect_args={"check_same_thread": False}, poolclass=None)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Session = scoped_session(SessionLocal)

Base = declarative_base()

def get_db():
    db = Session()
    try:
        yield db
    finally:
        db.close()