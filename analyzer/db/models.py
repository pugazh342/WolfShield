from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class Log(Base):
    __tablename__ = "logs"

    id = Column(Integer, primary_key=True, index=True)
    event_id = Column(Integer, index=True)
    source = Column(String)
    # We use String for simplicity, but DateTime is better for production
    time_generated = Column(String) 
    category = Column(Integer)
    message = Column(String)
    
# ... (Keep existing imports and Log class) ...

class Alert(Base):
    __tablename__ = "alerts"

    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(String)
    severity = Column(String)  # Low, Medium, High, Critical
    rule_name = Column(String) # e.g., "Admin Login Detected"
    description = Column(String)
    source_ip = Column(String) # Optional, for later
    # New: Add a hash or unique constraint logic later to prevent duplicates
    # For now, we will just store everything.