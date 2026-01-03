import socket
import threading
import time

class HoneypotCollector:
    def __init__(self, port=8080, service_name="Fake_HTTP"):
        self.port = port
        self.service_name = service_name
        self.intruders = []
        self.running = True

    def start(self):
        """Starts the Honeypot listener in a background thread."""
        server_thread = threading.Thread(target=self._listen, daemon=True)
        server_thread.start()
        print(f"   🍯 Honeypot active on Port {self.port} ({self.service_name})")

    def _listen(self):
        try:
            # Create a raw socket listener
            server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            server.bind(("0.0.0.0", self.port))
            server.listen(5)
            
            while self.running:
                client, addr = server.accept()
                ip = addr[0]
                
                # TRAP! Log the intruder
                alert_msg = f"HONEYPOT TRIGGERED! Intruder from {ip} tried to access {self.service_name}."
                print(f"   🚨 [HONEYPOT] Caught connection from {ip}")
                
                self.intruders.append({
                    "event_id": 6666, # Custom ID for Honeypot
                    "source": "WolfShield_Honeypot",
                    "category": 3,    # High Severity
                    "message": alert_msg,
                    "time_generated": time.strftime("%Y-%m-%dT%H:%M:%S")
                })
                
                client.close() # Kick them out immediately
                
        except Exception as e:
            print(f"   [!] Honeypot Error: {e}")

    def get_logs(self):
        """Returns any trapped intruders and clears the local buffer."""
        if self.intruders:
            data = self.intruders[:]
            self.intruders = [] # Clear buffer
            return data
        return []