CREATE TABLE patient_vitals_fact (
    id SERIAL PRIMARY KEY,
    patient_id VARCHAR(20),
    heart_rate INT,
    oxygen INT,
    temperature FLOAT,
    timestamp TIMESTAMP
);

CREATE TABLE alerts (
    id SERIAL PRIMARY KEY,
    patient_id VARCHAR(20),
    alert_message TEXT,
    timestamp TIMESTAMP
);
