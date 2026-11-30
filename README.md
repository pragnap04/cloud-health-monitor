# ☁️ Cloud Infrastructure Health Monitoring Dashboard

🌐 Live Demo
🔗 https://cloud-health-monitor.streamlit.app/

📂 GitHub Repository
🔗 https://github.com/pragnap04/cloud-health-monitor

A real-time infrastructure health monitoring dashboard built using **Python, Streamlit, Plotly, and psutil**.

This project monitors system performance by collecting and visualising CPU utilisation, memory usage, disk utilisation, and system uptime. It also features configurable alert thresholds, automated warnings, and downloadable health reports.

The application demonstrates monitoring and alerting workflows commonly used in cloud operations environments, inspired by platforms such as **Microsoft Azure Monitor, AWS CloudWatch, and Google Cloud Monitoring**.

## 🚀 Features

### 1. Real-Time System Monitoring
- Monitor CPU utilisation.
- Track RAM and memory usage.
- Monitor disk utilisation.
- Display available system memory.
- Track system uptime.
- View overall health status

### 2. Interactive Monitoring Dashboard
- Display system performance through metric cards.
- Visualise resource utilisation using interactive Plotly charts.
- Automatically refresh historical monitoring trends
- View current system health status.


### 3. Alert Management
- Configure custom CPU, memory, and disk usage thresholds.
- Generate warnings when resource utilisation exceeds configured limits.
- Trigger critical alerts when usage reaches dangerous levels.
- Maintain an alert history for tracking potential issues.

### 4. System Health Reports
- Generate system health summaries.
- Identify resources exceeding configured thresholds.
- Provide basic troubleshooting recommendations.
- Download health reports for further analysis.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| Streamlit | Interactive dashboard development |
| psutil | Collect system performance metrics |
| Plotly | Interactive data visualisation |
| Pandas | Data processing and analysis |

## 📁 Project Structure

```text
cloud-health-monitor/
│
├── app.py              # Main Streamlit application
├── monitor.py          # System performance monitoring
├── alerts.py           # Alert generation and threshold management
├── requirements.txt    # Project dependencies
├── README.md           # Project documentation
├── assets/             # Dashboard assets and images
│
└── .gitignore          # Git ignored files
```

## ⚙️ Installation and Setup

### Prerequisites

Make sure you have the following installed:

- Python 3.10 or later
- Visual Studio Code
- Git (optional, for version control)

### Step 1: Clone the Repository

```bash
git clone https://github.com/pragnap04/cloud-health-monitor.git
```

### Step 2: Navigate to the Project Directory

```bash
cd cloud-health-monitor
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Run the Application

```bash
streamlit run app.py
```
### Create Virtual Environment
```bash
python -m venv venv
```
### Windows
```bash
venv\Scripts\activate
```
### Install Dependencies
```bash
pip install -r requirements.txt
```
### Run Application
```bash
streamlit run app.py
```
### Application will start at:
```plain text
http://localhost:8501

## 📊 Monitoring Metrics

The dashboard monitors the following system parameters:

| Metric | Description |
|---|---|
| CPU Utilisation | Percentage of CPU currently being used |
| Memory Utilisation | Percentage of RAM currently being used |
| Available Memory | Amount of RAM currently available |
| Disk Utilisation | Percentage of disk space being used |
| System Uptime | Duration for which the system has been running |

## ☁️ Cloud Computing Relevance

This project demonstrates fundamental concepts used in cloud infrastructure monitoring and operations.

Its monitoring concepts are comparable to services provided by:

- **Microsoft Azure Monitor:** Collects and analyses monitoring data from Azure resources.
- **AWS CloudWatch:** Monitors AWS resources, applications, and operational metrics.
- **Google Cloud Monitoring:** Tracks performance and availability of Google Cloud resources.

The current implementation monitors the local machine. It serves as a practical demonstration of infrastructure monitoring concepts rather than a direct integration with these cloud platforms.

## ☁️ Cloud Monitoring Concepts

This project demonstrates the following infrastructure monitoring and cloud operations concepts:

- **CPU Monitoring:** Tracking processor utilisation and identifying abnormal resource consumption.
- **Memory Monitoring:** Monitoring RAM utilisation and available memory.
- **Disk Monitoring:** Tracking disk space utilisation to identify storage-related issues.
- **Threshold-Based Alerting:** Configuring resource usage thresholds to generate warnings and critical alerts.
- **Infrastructure Observability:** Analysing system performance metrics to understand infrastructure health.
- **Health Reporting:** Generating system health summaries and identifying potential performance issues.
- **Monitoring Dashboards:** Visualising infrastructure metrics through interactive dashboards and charts.

## 🎯 Learning Outcomes

Through this project, I gained practical exposure to:

- Infrastructure health monitoring.
- System resource utilisation analysis.
- Configurable monitoring thresholds.
- Alert generation and management.
- Python-based system administration.
- Interactive dashboard development.
- Basic troubleshooting and reporting.
- Cloud operations and monitoring concepts.

## 🔮 Future Enhancements

- Integrate Azure Monitor for monitoring Azure Virtual Machines.
- Implement email notifications for critical alerts.
- Add historical metric storage and analysis.
- Extend monitoring capabilities to remote servers.
- Introduce AWS CloudWatch and Google Cloud Monitoring integrations.


---


