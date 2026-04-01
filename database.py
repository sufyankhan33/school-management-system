from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Password aur Port 
DB_URL = "postgresql://postgres:root@localhost:5432/school_db"

engine = create_engine(DB_URL)

# Session management
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Modern Declarative Base
Base = declarative_base()