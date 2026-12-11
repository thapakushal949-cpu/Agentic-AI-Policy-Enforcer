# Agentic-AI-Policy-Enforcer
# 🛡️ SHADOW SYSTEM: Least-Agency Policy Enforcer

**Student:** Kushal Thapa (ID: 15254351)  
**Module:** 601IT Individual Cyber Security Project  
**Environment:** Kali Linux (Python 3, Flask)

## 📖 Overview
This repository contains the artefact for my final-year project: a lightweight runtime policy enforcement mechanism for Agentic AI. It operationalises the principle of "least agency" to mitigate the OWASP 2026 risk of **Excessive Agency**. 

The system intercepts AI agent tool calls and evaluates them against a task-specific JSON schema, returning **ALLOW**, **BLOCK**, or **ESCALATE** decisions.

## 🚀 Key Features
- **Fail-Closed Architecture:** Unknown tasks and unlisted tools default to BLOCK.
- **Parameter Validation:** Prevents directory traversal attacks (e.g., blocking `/etc/passwd` during a `deploy_code` task).
- **Human-in-the-Loop:** High-risk actions return `ESCALATE`, requiring human approval.
- **Real-Time Dashboard:** A dark-themed Flask web interface for monitoring decisions.
- **Immutable Audit Log:** Records every decision in JSON Lines format for forensic analysis.

## 🛠️ How to Run
1. Clone the repository:
   ```bash
   git clone https://github.com/thapakushal949-cpu/Agentic-AI-Policy-Enforcer.git
   cd Agentic-AI-Policy-Enforcer/02_Code
   #2
   Install dependencies:

bash
pip install flask
#3
bash
python3 app.py
Open your browser and navigate to http://127.0.0.1:5000.
#4
📂 Repository Structure
02_Code/ : Main application folder.

app.py : Flask web server and API endpoints.

policy_enforcer.py : Core security logic.

policy_schema.json : The task-specific policy definitions.

templates/ : Frontend HTML files (Login, Dashboard, Logs, etc.).

static/ : CSS styling.


   
   
