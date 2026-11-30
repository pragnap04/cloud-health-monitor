from monitor import collect_metrics

metrics = collect_metrics()

print("\n=== SYSTEM METRICS ===")

for key, value in metrics.items():
    print(f"{key}: {value}")