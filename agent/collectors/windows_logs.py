import win32evtlog
import win32evtlogutil
import win32security
import win32con
import json
from datetime import datetime

class WindowsLogCollector:
    def __init__(self):
        self.log_type = "Security"
        self.server = "localhost" # Local machine

    def read_logs(self, count=5):
        """
        Reads the last 'count' events from the Windows Security Log.
        """
        logs = []
        try:
            # Open the event log
            hand = win32evtlog.OpenEventLog(self.server, self.log_type)
            
            # Read events (Backwards from newest to oldest)
            flags = win32evtlog.EVENTLOG_BACKWARDS_READ | win32evtlog.EVENTLOG_SEQUENTIAL_READ
            events = win32evtlog.ReadEventLog(hand, flags, 0)
            
            # Process only the requested amount
            for event in events[:count]:
                # Get the message string (requires dll lookups, handling safely)
                try:
                    msg = win32evtlogutil.SafeFormatMessage(event, self.log_type)
                except:
                    msg = "Message content unreadable"

                log_entry = {
                    "event_id": event.EventID,
                    "source": event.SourceName,
                    "time_generated": event.TimeGenerated.isoformat(),
                    "category": event.EventCategory,
                    "message": msg.strip()
                }
                logs.append(log_entry)
                
            win32evtlog.CloseEventLog(hand)
            return logs

        except Exception as e:
            print(f"[!] Error reading logs: {e}")
            return []

# Self-test block (Runs only if you run this file directly)
if __name__ == "__main__":
    collector = WindowsLogCollector()
    print(f"[*] Reading last 3 Security events...")
    data = collector.read_logs(3)
    print(json.dumps(data, indent=2))