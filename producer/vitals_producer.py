from kafka import KafkaProducer
import json
import time
import random
from datetime import datetime

producer = KafkaProducer(
    bootstrap_servers='127.0.0.1:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

PATIENTS = ["P101", "P102", "P103"]

while True:
    data = {
        "patient_id": random.choice(PATIENTS),
        "heart_rate": random.randint(55, 130),
        "oxygen": random.randint(85, 100),
        "temperature": round(random.uniform(96, 104), 1),
        "timestamp": datetime.now().isoformat()
    }

    producer.send("patient_vitals", value=data)
    print("Sent:", data)
    time.sleep(3)
