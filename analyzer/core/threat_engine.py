from sqlalchemy.orm import Session
from analyzer.db.models import Alert
from datetime import datetime

class ThreatEngine:
    def __init__(self, db: Session):
        self.db = db

    def check_log(self, log_data):
        """
        Analyzes a single log entry against security rules.
        """
        # RULE 1: Detect Special Privileges (Admin Login)
        if log_data.event_id == 4672:
            self.create_alert(
                severity="High",
                rule="Privileged Logon Detected",
                desc=f"User assigned admin rights. Message: {log_data.message[:50]}..."
            )

        # RULE 2: Detect Brute Force (Failed Login - 4625)
        # (We will add this later when we simulate attacks)
        
    def create_alert(self, severity, rule, desc):
        print(f"🚨 [ALERT] {rule}: {desc}")
        
        new_alert = Alert(
            timestamp=datetime.now().isoformat(),
            severity=severity,
            rule_name=rule,
            description=desc,
            source_ip="Localhost"
        )
        self.db.add(new_alert)
        self.db.commit()