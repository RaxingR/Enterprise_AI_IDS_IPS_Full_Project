
from twilio.rest import Client

account_sid = "your_account_sid"
auth_token = "your_auth_token"
client = Client(account_sid, auth_token)

def send_sms_alert(ip):
    client.messages.create(
        body=f"Intrusion detected from {ip}.",
        from_="+1234567890",
        to="+91XXXXXXXXXX"
    )
