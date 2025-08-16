# twilio_alert.py
from twilio.rest import Client
import pyrebase
import time

# Firebase configuration
config = {
    "apiKey": "your-api-key",
    "authDomain": "your-project.firebaseapp.com",
    "databaseURL": "https://your-project.firebaseio.com",
    "storageBucket": "your-project.appspot.com"
}

firebase = pyrebase.initialize_app(config)
db = firebase.database()

# Twilio configuration
account_sid = "your_account_sid"
auth_token = "your_auth_token"
twilio_number = "+1234567890"
target_number = "+919876543210"   # Replace with your phone number

client = Client(account_sid, auth_token)

def send_alert(message):
    client.messages.create(
        body=message,
        from_=twilio_number,
        to=target_number
    )
    print("Alert sent:", message)

print("Starting Twilio alert monitoring...")

while True:
    battery_data = db.child("battery").order_by_key().limit_to_last(1).get()
    for record in battery_data.each():
        values = record.val()
        temp = values.get("temperature", 0)
        volt = values.get("voltage", 0)

        if temp > 40:
            send_alert(f"⚠ ALERT: Battery overheating! Temp = {temp}°C")
        if volt > 4.2 or volt < 3.0:
            send_alert(f"⚠ ALERT: Battery voltage abnormal! Voltage = {volt}V")

    time.sleep(10)