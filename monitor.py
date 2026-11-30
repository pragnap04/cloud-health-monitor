"""
monitor.py

Responsible for collecting system health metrics.
"""

import psutil
import datetime
import platform


def get_cpu_usage():
    """
    Returns CPU utilization percentage.
    """

    try:
        return round(psutil.cpu_percent(interval=1), 2)

    except Exception:
        return 0


def get_memory_info():
    """
    Returns memory information.
    """

    try:

        memory = psutil.virtual_memory()

        return {
            "memory_percent": round(memory.percent, 2),
            "available_memory_gb": round(
                memory.available / (1024 ** 3),
                2
            ),
            "total_memory_gb": round(
                memory.total / (1024 ** 3),
                2
            )
        }

    except Exception:

        return {
            "memory_percent": 0,
            "available_memory_gb": 0,
            "total_memory_gb": 0
        }


def get_disk_info():
    """
    Returns disk usage information.
    Compatible with Windows and Linux.
    """

    try:

        if platform.system() == "Windows":
            drive = "C:\\"
        else:
            drive = "/"

        disk = psutil.disk_usage(drive)

        return {
            "disk_percent": round(disk.percent, 2),
            "free_disk_gb": round(
                disk.free / (1024 ** 3),
                2
            ),
            "total_disk_gb": round(
                disk.total / (1024 ** 3),
                2
            )
        }

    except Exception:

        return {
            "disk_percent": 0,
            "free_disk_gb": 0,
            "total_disk_gb": 0
        }


def get_system_uptime():
    """
    Returns formatted system uptime.
    """

    try:

        boot_time = datetime.datetime.fromtimestamp(
            psutil.boot_time()
        )

        current_time = datetime.datetime.now()

        uptime = current_time - boot_time

        days = uptime.days

        hours, remainder = divmod(
            uptime.seconds,
            3600
        )

        minutes, _ = divmod(
            remainder,
            60
        )

        return f"{days}d {hours}h {minutes}m"

    except Exception:

        return "Unavailable"


def get_system_info():
    """
    Returns basic system information.
    """

    try:

        return {
            "system": platform.system(),
            "node": platform.node(),
            "release": platform.release(),
            "processor": platform.processor()
        }

    except Exception:

        return {
            "system": "Unknown",
            "node": "Unknown",
            "release": "Unknown",
            "processor": "Unknown"
        }


def get_health_status(cpu, memory, disk):
    """
    Determine overall health status safely.
    """

    cpu = cpu if cpu is not None else 0
    memory = memory if memory is not None else 0
    disk = disk if disk is not None else 0

    if cpu >= 90 or memory >= 90 or disk >= 95:
        return "CRITICAL"

    elif cpu >= 70 or memory >= 70 or disk >= 80:
        return "WARNING"

    return "HEALTHY"


def collect_metrics():
    """
    Main function used by Streamlit dashboard.
    """

    cpu = get_cpu_usage() or 0

memory_info = get_memory_info() or {
    "memory_percent": 0,
    "available_memory_gb": 0,
    "total_memory_gb": 0
}

disk_info = get_disk_info() or {
    "disk_percent": 0,
    "free_disk_gb": 0,
    "total_disk_gb": 0
}

    health_status = get_health_status(
        cpu,
        memory_info["memory_percent"],
        disk_info["disk_percent"]
    )

    return {
        "timestamp": datetime.datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        ),

        "cpu_percent": cpu,

        "memory_percent":
            memory_info["memory_percent"],

        "available_memory_gb":
            memory_info["available_memory_gb"],

        "total_memory_gb":
            memory_info["total_memory_gb"],

        "disk_percent":
            disk_info["disk_percent"],

        "free_disk_gb":
            disk_info["free_disk_gb"],

        "total_disk_gb":
            disk_info["total_disk_gb"],

        "uptime":
            get_system_uptime(),

        "health_status":
            health_status,

        "system_info":
            get_system_info()
    }


if __name__ == "__main__":

    metrics = collect_metrics()

    print("\n=== SYSTEM METRICS ===")

    for key, value in metrics.items():
        print(f"{key}: {value}")