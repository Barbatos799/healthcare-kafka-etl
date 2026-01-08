from kafka import KafkaConsumer
import json
from etl.db import get_connection
from etl.transform import check_alert


consumer = KafkaConsumer(
    'patient_vitals',
    bootstrap_servers='127.0.0.1:9092',
    auto_offset_reset='earliest',
    enable_auto_commit=True,
    group_id='healthcare-group',
    value_deserializer=lambda v: json.loads(v.decode('utf-8')),
    api_version=(3, 9, 0)
)


conn = get_connection()
cursor = conn.cursor()

for message in consumer:
    data = message.value
    alerts = check_alert(data)

    cursor.execute(
        """
        INSERT INTO patient_vitals_fact
        (patient_id, heart_rate, oxygen, temperature, timestamp)
        VALUES (%s, %s, %s, %s, %s)
        """,
        (
            data["patient_id"],
            data["heart_rate"],
            data["oxygen"],
            data["temperature"],
            data["timestamp"]
        )
    )

    for alert in alerts:
        cursor.execute(
            """
            INSERT INTO alerts (patient_id, alert_message, timestamp)
            VALUES (%s, %s, %s)
            """,
            (data["patient_id"], alert, data["timestamp"])
        )

    conn.commit()
    print("Processed:", data, "Alerts:", alerts)
