import time
from datetime import datetime

# --- Import All Collectors ---
from collectors.windows_logs import WindowsLogCollector
from collectors.packet_sniffer import NetworkCollector
from collectors.honeypot import HoneypotCollector  # The new Trap Module
from transport.http_client import HTTPClient

def main():
    print("🐺 WolfShield Agent Starting (Admin Mode)...")
    print("   [+] Initializing Modules...")

    # 1. Initialize Log Collector (Windows Events)
    try:
        win_collector = WindowsLogCollector()
        print("   ✅ Windows Log Collector: Active")
    except Exception as e:
        print(f"   ❌ Windows Log Error: {e}")
        win_collector = None

    # 2. Initialize Network Sniffer (Passive IDS)
    try:
        net_collector = NetworkCollector()
        print("   ✅ Network Sniffer: Active")
    except Exception as e:
        print(f"   ❌ Network Sniffer Error: {e}")
        net_collector = None

    # 3. Initialize & Start Honeypot (Active Trap)
    #    We listen on Port 8080. If anyone touches it -> ALARM.
    try:
        honey = HoneypotCollector(port=8080, service_name="Confidential_DB")
        honey.start() # Starts the background listener thread
        print("   ✅ Honeypot Trap: Active (Port 8080)")
    except Exception as e:
        print(f"   ❌ Honeypot Error: {e}")
        honey = None

    # 4. Initialize Network Sender
    client = HTTPClient(host="127.0.0.1", port=8000)
    
    print("\n--- 🛡️ Agent Running. Press Ctrl+C to Stop ---")

    while True:
        payload = []
        
        # --- TASK A: Collect Windows Logs ---
        if win_collector:
            logs = win_collector.read_logs(count=2)
            if logs:
                payload.extend(logs)

        # --- TASK B: Sniff Network (This takes 3 seconds) ---
        if net_collector:
            # Note: This blocks the loop for 3 seconds while it listens
            net_stats = net_collector.capture_packets(duration=3)
            if net_stats:
                # Add timestamp since the collector class might not add it
                if 'time_generated' not in net_stats:
                    net_stats['time_generated'] = datetime.now().isoformat()
                payload.append(net_stats)

        # --- TASK C: Check Honeypot Traps ---
        if honey:
            honey_logs = honey.get_logs() # Get any intruders caught since last loop
            if honey_logs:
                payload.extend(honey_logs)
                print(f"   🔥 [CRITICAL] Sending {len(honey_logs)} Honeypot Alerts!")

        # --- TASK D: Send Payload to Server ---
        if payload:
            client.send_logs(payload)
            print(f"   ✅ Sent batch of {len(payload)} events.")
        else:
            # If no data collected (rare), just print a dot or nothing
            pass
            
        # Brief pause to prevent CPU spiking
        time.sleep(2)

if __name__ == "__main__":
    main()