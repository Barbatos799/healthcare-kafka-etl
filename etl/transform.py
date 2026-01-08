def check_alert(vital):
    alerts = []

    if vital["heart_rate"] > 100:
        alerts.append("High Heart Rate")

    if vital["oxygen"] < 90:
        alerts.append("Low Oxygen Level")

    if vital["temperature"] > 100:
        alerts.append("High Temperature")

    return alerts
