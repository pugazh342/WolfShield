from scapy.all import sniff, IP, TCP, UDP
from collections import Counter

class NetworkCollector:
    def __init__(self):
        self.interface = None # Scapy will auto-detect
        
    def capture_packets(self, duration=3):
        """
        Sniffs packets for 'duration' seconds and summarizes activity.
        """
        print(f"   🕸️  Sniffing network for {duration} seconds...")
        
        # Capture packets (store in memory for now)
        try:
            packets = sniff(timeout=duration, count=100, store=True)
        except Exception as e:
            print(f"   [!] Scapy Error: {e}")
            return None

        if not packets:
            return None

        # Analyze the batch
        summary_data = {
            "packet_count": len(packets),
            "src_ips": [],
            "dst_ports": []
        }

        for pkt in packets:
            if IP in pkt:
                summary_data["src_ips"].append(pkt[IP].src)
            
            if TCP in pkt:
                summary_data["dst_ports"].append(pkt[TCP].dport)
            elif UDP in pkt:
                summary_data["dst_ports"].append(pkt[UDP].dport)

        # Summarize most frequent talkers (Simulate Flow Data)
        most_active_ip = Counter(summary_data["src_ips"]).most_common(1)
        most_hit_port = Counter(summary_data["dst_ports"]).most_common(1)

        return {
            "source": "Network_Sniffer",
            "event_id": 9999, # Custom ID for Network Stats
            "category": 1,
            "message": f"Network scan: {len(packets)} packets captured. Top Source: {most_active_ip} | Top Port: {most_hit_port}",
            "time_generated": "NOW" # We'll handle time in main or use datetime
        }

# Self-Test
if __name__ == "__main__":
    net = NetworkCollector()
    print(net.capture_packets())