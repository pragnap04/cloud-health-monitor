from monitor import collect_metrics
from alerts import generate_alerts
from alerts import generate_health_report


metrics = collect_metrics()

alerts = generate_alerts(
    metrics["cpu_percent"],
    metrics["memory_percent"],
    metrics["disk_percent"]
)

print("\n=== ALERTS ===")

for alert in alerts:
    print(alert)

print("\n=== REPORT ===")
print(generate_health_report(metrics))