"""
alerts.py

Alert management system for
Cloud Infrastructure Health Monitor
"""

from datetime import datetime

alert_history = []


def evaluate_metric(
    metric_name,
    value,
    warning_threshold,
    critical_threshold
):
    """
    Evaluate a single metric.
    """

    if value is None:
        return "NORMAL"

    if value >= critical_threshold:
        return "CRITICAL"

    elif value >= warning_threshold:
        return "WARNING"

    return "NORMAL"


def generate_alerts(
        cpu,
        memory,
        disk,
        cpu_threshold=70,
        memory_threshold=70,
        disk_threshold=80):

    alerts = []

    cpu_status = evaluate_metric(
        "CPU",
        cpu,
        cpu_threshold,
        90
    )

    memory_status = evaluate_metric(
        "Memory",
        memory,
        memory_threshold,
        90
    )

    disk_status = evaluate_metric(
        "Disk",
        disk,
        disk_threshold,
        95
    )

    resources = [
        ("CPU", cpu, cpu_status),
        ("Memory", memory, memory_status),
        ("Disk", disk, disk_status)
    ]

    for resource, value, status in resources:

        if status != "NORMAL":

            alert = {
                "timestamp": datetime.now().strftime(
                    "%Y-%m-%d %H:%M:%S"
                ),
                "resource": resource,
                "value": value,
                "status": status
            }

            alerts.append(alert)
            alert_history.append(alert)

    return alerts


def get_alert_history():

    return alert_history


def generate_recommendations(
        cpu,
        memory,
        disk):

    recommendations = []

    if cpu is not None and cpu >= 70:

        recommendations.append(
            "Check Task Manager for CPU intensive processes."
        )

    if memory is not None and memory >= 70:

        recommendations.append(
            "Close unused applications to reduce memory usage."
        )

    if disk is not None and disk >= 80:

        recommendations.append(
            "Delete unnecessary files and clear temporary data."
        )

    if not recommendations:

        recommendations.append(
            "System resources are operating normally."
        )

    return recommendations


def generate_health_report(metrics):

    recommendations = generate_recommendations(
        metrics["cpu_percent"],
        metrics["memory_percent"],
        metrics["disk_percent"]
    )

    report = f"""
================================================
SYSTEM HEALTH REPORT
================================================

Timestamp:
{metrics['timestamp']}

CPU Usage:
{metrics['cpu_percent']}%

Memory Usage:
{metrics['memory_percent']}%

Disk Usage:
{metrics['disk_percent']}%

System Uptime:
{metrics['uptime']}

Health Status:
{metrics['health_status']}

Recommendations:
"""

    for item in recommendations:
        report += f"\n- {item}"

    return report