from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import desc
from typing import List
from pydantic import BaseModel

from analyzer.db.database import get_db
from analyzer.db.models import Log
# NEW IMPORT:
from analyzer.core.threat_engine import ThreatEngine
from analyzer.db.models import Alert

router = APIRouter()

class LogEntry(BaseModel):
    event_id: int
    source: str
    time_generated: str
    category: int
    message: str

@router.post("/logs")
async def ingest_logs(logs: List[LogEntry], db: Session = Depends(get_db)):
    """
    Receives logs, saves them, AND checks for threats.
    """
    saved_count = 0
    threat_engine = ThreatEngine(db) # Initialize the Brain

    for log_data in logs:
        # 1. Check for Duplicates
        exists = db.query(Log).filter(
            Log.event_id == log_data.event_id,
            Log.time_generated == log_data.time_generated
        ).first()

        if not exists:
            # 2. Save to DB
            new_log = Log(
                event_id=log_data.event_id,
                source=log_data.source,
                time_generated=log_data.time_generated,
                category=log_data.category,
                message=log_data.message
            )
            db.add(new_log)
            db.commit() # Commit immediately so the ID exists
            
            # 3. Analyze for Threats
            threat_engine.check_log(new_log)
            
            saved_count += 1
    
    if saved_count > 0:
        print(f"💾 [Storage] Saved and Analyzed {saved_count} new logs.")
    else:
        print(f"⏩ [Storage] Skipped {len(logs)} duplicates.")

    return {"status": "success", "saved": saved_count}

@router.get("/logs")
async def get_recent_logs(limit: int = 10, db: Session = Depends(get_db)):
    """
    Fetch recent logs for UI. 
    """
    logs = db.query(Log).order_by(desc(Log.id)).limit(limit).all()
    count = db.query(Log).count()

    return {
        "total_events": count,
        "logs": logs
    }
@router.get("/alerts")
async def get_alerts(db:Session = Depends(get_db)):
    """
    Fetch the most recent security alerts.
    """
    alerts = db.query(Alert).order_by(desc(Alert.id)).limit(5).all()

    # Calcullate Threat Level based on recent alerts .
    threat_level = "Low"
    if len(alerts)>0:
        threat_level = "High"

    return{
        "threat_level": threat_level,
        "alerts": alerts
    }