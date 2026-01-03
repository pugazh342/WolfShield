import requests

class HTTPClient:
    def __init__(self, host="127.0.0.1", port=8000):
        self.url = f"http://{host}:{port}/api/logs"

    def send_logs(self, logs):
        """
        Sends a list of log dictionaries to the Analyzer.
        """
        if not logs:
            return

        try:
            response = requests.post(self.url, json=logs, timeout=2)
            
            if response.status_code == 200:
                print(f"✅ [Network] Sent {len(logs)} logs to Analyzer.")
            else:
                print(f"❌ [Network] Server Error: {response.status_code}")
                
        except requests.exceptions.ConnectionError:
            print("⚠️ [Network] Failed to connect to Analyzer. Is it running?")
        except Exception as e:
            print(f"⚠️ [Network] Error: {e}")