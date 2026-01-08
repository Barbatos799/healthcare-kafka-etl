# Real-Time Healthcare ETL Pipeline using Kafka

## 📌 Overview
This project implements a real-time data streaming ETL pipeline using **Apache Kafka**, **Python**, and **PostgreSQL** to process patient vitals and generate alerts for abnormal health conditions.

---

## 🧠 Architecture
Producer → Kafka Topic → Consumer → ETL Logic → PostgreSQL



---

## ⚙️ Tech Stack
- Apache Kafka
- Python
- PostgreSQL
- kafka-python
- psycopg2

---

## 📂 Project Structure
healthcare-kafka-etl/
├── producer/
├── consumer/
├── etl/
├── sql/
├── requirements.txt
├── README.md
└── .gitignore




---

## 🔄 Data Flow
1. Producer sends patient vitals to Kafka topic `patient_vitals`
2. Consumer reads messages from Kafka
3. ETL logic checks for abnormal vitals
4. Data is stored in PostgreSQL
5. Alerts are generated for critical conditions

---

## 🚀 How to Run

### 1️⃣ Start Zookeeper
```bash
bin/windows/zookeeper-server-start.bat config/zookeeper.properties


2️⃣ Start Kafka
bin/windows/kafka-server-start.bat config/server.properties

3️⃣ Create Kafka Topic
bin/windows/kafka-topics.bat --create --topic patient_vitals --bootstrap-server localhost:9092

4️⃣ Start Producer
python -m producer.vitals_producer

5️⃣ Start Consumer
python -m consumer.vitals_consumer

📊 Database Tables

patient_vitals_fact

alerts

🧪 Sample Output

Real-time vitals are stored in PostgreSQL and alerts are generated automatically.

🏁 Future Enhancements

Add Airflow orchestration

Dockerize services

Add schema validation

Add monitoring

👤 Author

Akash Gupta


(We’ll replace name later)

---

# 🔑 STEP 5: INITIALIZE GIT REPO (LOCAL)

From project root:

```bash
git init
git status