
from scapy.all import *
from scapy.layers.inet import IP
import time

flow_data = {}

def extract_flow_features(packet):
    if not packet.haslayer(IP):
        return None

    flow_id = (packet[IP].src, packet[IP].dst, packet[IP].proto)

    if flow_id not in flow_data:
        flow_data[flow_id] = {
            "packet_count": 0,
            "byte_count": 0,
            "start_time": time.time()
        }

    flow_data[flow_id]["packet_count"] += 1
    flow_data[flow_id]["byte_count"] += len(packet)
    duration = time.time() - flow_data[flow_id]["start_time"]

    return [
        flow_data[flow_id]["packet_count"],
        flow_data[flow_id]["byte_count"],
        duration
    ]
