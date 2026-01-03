import requests
import datetime

# The Analyzer Endpoint
URL = "http://127.0.0.1:8000/api/logs"

# A fake "Admin Login" event (ID 4672 triggers the Threat Engine)
attack_log = [{
    "event_id": 4672,
    "source": "Simulation_Script",
    "time_generated": datetime.datetime.now().isoformat(),
    "category": 1,
    "message": "Special privileges assigned to new logon. Account Name: SYSTEM. (Simulated Attack)"
}]

print("🔫 Firing simulated attack at WolfShield...")
try:
    r = requests.post(URL, json=attack_log)
    if r.status_code == 200:
        print("✅ Attack Sent! Check your Dashboard.")
    else:
        print(f"❌ Failed: {r.status_code}")
except Exception as e:
    print(f"❌ Error: {e}")