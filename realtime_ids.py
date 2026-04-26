try:
    import joblib
except ImportError:
    raise ImportError("joblib not found. Install it with: python -m pip install joblib")

import pandas as pd
from scapy.all import sniff, IP
from feature_engineering import extract_flow_features
import os
import logging

os.makedirs('logs', exist_ok=True)

logger = logging.getLogger('alert_system')
if not logger.handlers:
    handler = logging.FileHandler('logs/alerts.log')
    formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
    handler.setFormatter(formatter)
    logger.addHandler(handler)
    logger.setLevel(logging.INFO)

def log_alert(message: str) -> None:
    logger.info(message)
    print(message)

from firewall_blocker import block_ip
from email_alert import send_email_alert
from telegram_alert import send_telegram_alert
from sms_alert import send_sms_alert
from threat_score import update_threat_score

model = joblib.load("model/rf_model.pkl")
scaler = joblib.load("model/scaler.pkl")

def process_packet(packet):
    if not packet.haslayer(IP):
        return

    src_ip = packet[IP].src
    features = extract_flow_features(packet)

    if features:
        df = pd.DataFrame([features])
        df_scaled = scaler.transform(df)
        prediction = model.predict(df_scaled)

        if prediction[0] != 0:
            log_alert(f"Intrusion detected from {src_ip}")
            score = update_threat_score(src_ip)

            if score >= 5:
                block_ip(src_ip)
                send_email_alert(src_ip)
                send_telegram_alert(src_ip)
                send_sms_alert(src_ip)

def start_ids():
    sniff(prn=process_packet, store=0)
