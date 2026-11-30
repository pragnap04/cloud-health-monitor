import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from datetime import datetime

from streamlit_autorefresh import st_autorefresh

from monitor import collect_metrics
from alerts import (
    generate_alerts,
    get_alert_history,
    generate_health_report
)

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Cloud Infrastructure Health Monitor",
    page_icon="☁️",
    layout="wide"
)

# =====================================================
# AUTO REFRESH
# =====================================================

st_autorefresh(
    interval=5000,
    key="refresh_dashboard"
)

# =====================================================
# HISTORY STORAGE
# =====================================================

if "history" not in st.session_state:
    st.session_state.history = []

# =====================================================
# HEADER
# =====================================================

st.title("☁️ Cloud Infrastructure Health Monitoring Dashboard")

st.markdown("""
Monitor system resources and simulate cloud infrastructure
monitoring workflows similar to Azure Monitor, AWS CloudWatch,
and Google Cloud Monitoring.
""")

# =====================================================
# SIDEBAR
# =====================================================

st.sidebar.header("⚙️ Alert Thresholds")

cpu_threshold = st.sidebar.slider(
    "CPU Warning Threshold (%)",
    50,
    100,
    70
)

memory_threshold = st.sidebar.slider(
    "Memory Warning Threshold (%)",
    50,
    100,
    70
)

disk_threshold = st.sidebar.slider(
    "Disk Warning Threshold (%)",
    50,
    100,
    80
)

st.sidebar.markdown("---")

st.sidebar.info(
    """
    This dashboard simulates
    infrastructure monitoring
    used in cloud operations.
    """
)

# =====================================================
# METRIC COLLECTION
# =====================================================

try:

    metrics = collect_metrics()

    alerts = generate_alerts(
        metrics["cpu_percent"],
        metrics["memory_percent"],
        metrics["disk_percent"],
        cpu_threshold,
        memory_threshold,
        disk_threshold
    )

except Exception as e:

    st.error(
        f"Failed to collect system metrics: {e}"
    )

    st.stop()
    metrics["cpu_percent"] = metrics.get("cpu_percent") or 0
    metrics["memory_percent"] = metrics.get("memory_percent") or 0
    metrics["disk_percent"] = metrics.get("disk_percent") or 0

# =====================================================
# STORE TREND HISTORY
# =====================================================

st.session_state.history.append(
    {
        "Time": datetime.now().strftime("%H:%M:%S"),
        "CPU": metrics["cpu_percent"],
        "Memory": metrics["memory_percent"],
        "Disk": metrics["disk_percent"]
    }
)

if len(st.session_state.history) > 50:
    st.session_state.history.pop(0)

history_df = pd.DataFrame(
    st.session_state.history
)

# =====================================================
# CURRENT TIME
# =====================================================

st.markdown(
    f"### 🕒 Current Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
)

# =====================================================
# HEALTH STATUS BANNER
# =====================================================

status = metrics["health_status"]

if status == "HEALTHY":
    st.success("🟢 SYSTEM STATUS: HEALTHY")

elif status == "WARNING":
    st.warning("🟡 SYSTEM STATUS: WARNING")

else:
    st.error("🔴 SYSTEM STATUS: CRITICAL")

# =====================================================
# TOP METRICS
# =====================================================

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "CPU Usage",
        f"{metrics['cpu_percent']}%"
    )

with col2:
    st.metric(
        "Memory Usage",
        f"{metrics['memory_percent']}%"
    )

with col3:
    st.metric(
        "Disk Usage",
        f"{metrics['disk_percent']}%"
    )

with col4:
    st.metric(
        "Uptime",
        metrics["uptime"]
    )

st.divider()

# =====================================================
# GAUGE CHARTS
# =====================================================

st.subheader("📊 Infrastructure Resource Gauges")

g1, g2, g3 = st.columns(3)

with g1:

    cpu_gauge = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=metrics["cpu_percent"],
            title={"text": "CPU %"},
            gauge={
                "axis": {"range": [0, 100]},
                "bar": {"color": "royalblue"}
            }
        )
    )

    st.plotly_chart(
        cpu_gauge,
        use_container_width=True
    )

with g2:

    mem_gauge = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=metrics["memory_percent"],
            title={"text": "Memory %"},
            gauge={
                "axis": {"range": [0, 100]},
                "bar": {"color": "orange"}
            }
        )
    )

    st.plotly_chart(
        mem_gauge,
        use_container_width=True
    )

with g3:

    disk_gauge = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=metrics["disk_percent"],
            title={"text": "Disk %"},
            gauge={
                "axis": {"range": [0, 100]},
                "bar": {"color": "red"}
            }
        )
    )

    st.plotly_chart(
        disk_gauge,
        use_container_width=True
    )

# =====================================================
# CURRENT RESOURCE UTILIZATION
# =====================================================

st.subheader("📈 Current Resource Utilization")

resource_df = pd.DataFrame(
    {
        "Resource": [
            "CPU",
            "Memory",
            "Disk"
        ],
        "Usage": [
            metrics["cpu_percent"],
            metrics["memory_percent"],
            metrics["disk_percent"]
        ]
    }
)

bar_fig = px.bar(
    resource_df,
    x="Resource",
    y="Usage",
    color="Resource",
    text="Usage"
)

st.plotly_chart(
    bar_fig,
    use_container_width=True
)

# =====================================================
# TREND CHART
# =====================================================

st.subheader("📉 Monitoring Trend History")

trend_fig = px.line(
    history_df,
    x="Time",
    y=[
        "CPU",
        "Memory",
        "Disk"
    ],
    markers=True
)

st.plotly_chart(
    trend_fig,
    use_container_width=True
)

# =====================================================
# SYSTEM INFORMATION
# =====================================================

st.subheader("🖥️ Infrastructure Summary")

system_info = metrics["system_info"]

c1, c2 = st.columns(2)

with c1:

    st.info(f"""
Operating System: {system_info['system']}

Release: {system_info['release']}

Machine Name: {system_info['node']}
""")

with c2:

    st.info(f"""
Processor: {system_info['processor']}

Available Memory: {metrics['available_memory_gb']} GB

System Uptime: {metrics['uptime']}
""")

# =====================================================
# ACTIVE ALERTS
# =====================================================

st.subheader("🚨 Active Alerts")

if alerts:

    for alert in alerts:

        msg = (
            f"{alert['resource']} "
            f"= {alert['value']}% "
            f"({alert['status']})"
        )

        if alert["status"] == "CRITICAL":
            st.error(msg)

        elif alert["status"] == "WARNING":
            st.warning(msg)

else:

    st.success(
        "No active alerts detected."
    )

# =====================================================
# ALERT HISTORY
# =====================================================

st.subheader("📜 Alert History")

history = get_alert_history()

if history:

    alert_df = pd.DataFrame(history)

    st.dataframe(
        alert_df.tail(10),
        use_container_width=True
    )

else:

    st.info(
        "No alerts generated yet."
    )

# =====================================================
# HEALTH REPORT
# =====================================================

st.subheader("📄 System Health Report")

report = generate_health_report(
    metrics
)

st.text_area(
    "Generated Report",
    report,
    height=280
)

st.download_button(
    label="⬇ Download Report",
    data=report,
    file_name="system_health_report.txt",
    mime="text/plain"
)

# =====================================================
# CLOUD MONITORING MAPPING
# =====================================================

st.subheader("☁️ Cloud Monitoring Mapping")

mapping_df = pd.DataFrame({
    "Local Metric": [
        "CPU Usage",
        "Memory Usage",
        "Disk Usage",
        "System Uptime"
    ],
    "Azure Monitor": [
        "Percentage CPU",
        "Available Memory",
        "Disk Space Used",
        "VM Uptime"
    ],
    "AWS CloudWatch": [
        "CPUUtilization",
        "Memory Metrics",
        "Disk Utilization",
        "Instance Health"
    ],
    "GCP Monitoring": [
        "CPU Utilization",
        "Memory Utilization",
        "Disk Utilization",
        "Instance Uptime"
    ]
})

st.dataframe(
    mapping_df,
    use_container_width=True
)

# =====================================================
# FOOTER
# =====================================================

st.divider()

st.caption(
    "Cloud Infrastructure Health Monitoring Dashboard | "
    "Python • Streamlit • Plotly • psutil"
)