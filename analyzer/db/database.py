from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from .models import Base

DATABASE_URL = "sqlite:///./wolfshield.db"

# create_engine establishes the connection
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

# sessionmaker creates a "Session" for each request
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def init_db():
    """Creates the tables if they don't exist."""
    print("🛠️  Initializing Database...")
    Base.metadata.create_all(bind=engine)
    print("✅  Database Ready.")

def get_db():
    """Dependency for FastAPI to get a DB session."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()