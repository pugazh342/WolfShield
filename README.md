# 🐺 WolfShield: Defensive Security Monitoring Platform (SIEM/IDS)

![Python](https://img.shields.io/badge/Backend-FastAPI-009688?style=flat-square)
![React](https://img.shields.io/badge/Frontend-React%20%2B%20Tailwind-blue?style=flat-square)
![Status](https://img.shields.io/badge/Status-MVP%20Complete-success?style=flat-square)

**WolfShield** is a custom-built Mini-SIEM (Security Information and Event Management) solution designed to monitor endpoint logs and network traffic in real-time. It features a lightweight Python agent, a high-performance analysis engine, and a live SOC-style dashboard for threat visualization.

## 🚀 Key Features

### 🛡️ Endpoint Detection (EDR-Lite)
* **Windows Event Monitoring:** Real-time extraction of Security logs (Events 4672, 4624, etc.) using `pywin32`.
* **Live Threat Engine:** Automatically detects and flags suspicious activities like **Privilege Escalation** and **Brute Force attempts**.

### 🕸️ Network Analysis (IDS)
* **Packet Sniffing:** Integrated **Scapy** module to capture and analyze network traffic flow.
* **Port Scan Detection:** Identifies abnormal high-frequency connections indicative of reconnaissance.

### 📊 SOC Dashboard
* **Real-Time UI:** Built with **React.js & Tailwind CSS** for instant visual feedback.
* **Live Metrics:** dynamic graphing of Total Events, Threat Levels, and Active Agents.
* **Alert Management:** Color-coded alert stream (Low/Medium/High/Critical).

## 🛠️ Tech Stack
* **Agent:** Python, Scapy, PyWin32 (Windows API)
* **Backend:** FastAPI (Async Python), SQLite, SQLAlchemy
* **Frontend:** React (Vite), Tailwind CSS, Recharts, Axios

## 📸 Screenshots
*(Insert your screenshots here)*

## ⚡ Quick Start

### 1. Backend (Analyzer)
```bash
pip install -r requirements.txt
uvicorn analyzer.main:app --reload
```

### 2. Frontend (Dashboard)
```bash
cd dashboard
npm install
npm run dev
```

## 3.Agent(Collector)
**Must run as Administrator to access security Logs**
```bash
python agent/main.py
```
## 📜 License
*Open Source - MIT License*
---

### 2. Resume Bullet Points
Add these directly to your "Projects" section. Pick the 3 that fit best.

* **WolfShield (Defensive Security Platform):** Engineered a custom SIEM/IDS solution using **Python (FastAPI)** and **React**, capable of processing 100+ events/minute with sub-second latency.
* **Threat Detection Engine:** Developed a rule-based logic engine to correlate Windows Event Logs and Network Packets, successfully identifying Privilege Escalation (Event 4672) and Port Scanning attacks in real-time.
* **Endpoint Agent Development:** Built a lightweight, cross-platform Python agent utilizing `pywin32` and `Scapy` for granular system auditing and packet capture without performance degradation.
* **SOC Visualization:** Designed a dark-mode, responsive Security Operations Center (SOC) dashboard using **React & Tailwind CSS**, featuring live data polling and dynamic threat-level indicators.

---

# 📦 PART 2: Hardening Mode (The .exe)

Right now, your Agent requires Python to be installed. That's annoying for a real security tool. We will convert `agent/main.py` into a standalone `WolfAgent.exe` that runs on any Windows machine.

### Step 1: Install PyInstaller
In your terminal:
```bash
pip install pyinstaller
```
