# firebase_integration.py
import pyrebase
import time
import random   # For testing without hardware

# Firebase configuration
config = {
    "apiKey": "your-api-key",
    "authDomain": "your-project.firebaseapp.com",
    "databaseURL": "https://your-project.firebaseio.com",
    "storageBucket": "your-project.appspot.com"
}

firebase = pyrebase.initialize_app(config)
db = firebase.database()

print("Starting Firebase data upload...")

while True:
    # Example data (replace with real values from ESP8266 if required)
    temperature = random.uniform(25, 40)
    voltage = random.uniform(3.5, 4.2)

    data = {
        "temperature": temperature,
        "voltage": voltage
    }

    db.child("battery").push(data)
    print("Data sent to Firebase:", data)

    time.sleep(5)  # Send data every 5 seconds