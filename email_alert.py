
import smtplib
from email.mime.text import MIMEText

SENDER_EMAIL = "your_email@gmail.com"
APP_PASSWORD = "your_app_password"
RECEIVER_EMAIL = "your_email@gmail.com"

def send_email_alert(ip):
    body = f"Intrusion detected from {ip}. IP blocked."
    msg = MIMEText(body)
    msg["Subject"] = "IDS Alert"
    msg["From"] = SENDER_EMAIL
    msg["To"] = RECEIVER_EMAIL

    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login(SENDER_EMAIL, APP_PASSWORD)
    server.sendmail(SENDER_EMAIL, RECEIVER_EMAIL, msg.as_string())
    server.quit()
