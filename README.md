# 🔐 Security Log Analyzer

A Python-based security log analysis tool developed as part of the **TechnoHacks Cybersecurity & Digital Forensics Internship – Task 8**.

The project analyzes authentication logs, detects failed login attempts, tracks suspicious IP addresses, and generates security alerts when an IP exceeds a predefined threshold.

## 🎯 Objective

The objective of this project is to demonstrate basic security log analysis and automate the detection of potentially suspicious login activity using Python.

## 🚀 Features

* Reads security log files automatically
* Detects failed login attempts
* Counts total failed login attempts
* Tracks failed attempts by IP address
* Identifies suspicious IP addresses
* Generates automated security alerts
* Uses a configurable alert threshold

## 🛠️ Technologies Used

* **Python 3**
* **VS Code**
* **Git & GitHub**
* **Security Log Analysis**

## 📂 Project Structure

```text
log_analyzer/
│
├── log_analyzer.py
├── security.log
└── README.md
```

## ⚙️ How It Works

The analyzer follows this process:

```text
Security Log
     ↓
Read Log File
     ↓
Detect FAILED_LOGIN Entries
     ↓
Count Failed Attempts
     ↓
Track IP Addresses
     ↓
Compare Against Alert Threshold
     ↓
Generate Security Alert
```

## ▶️ How to Run

### 1. Clone the repository

```bash
git clone https://github.com/Namankumar24/log_analyzer.git
```

### 2. Open the project directory

```bash
cd log_analyzer
```

### 3. Run the analyzer

```bash
python log_analyzer.py
```

## 📊 Sample Output

```text
===================================
       SECURITY LOG ANALYZER
===================================

Total Failed Login Attempts: 10

Failed Login Attempts by IP:
192.168.1.10 -> 4 failed attempts
192.168.1.15 -> 1 failed attempts
192.168.1.20 -> 1 failed attempts
192.168.1.25 -> 4 failed attempts

Security Alerts:

[ALERT] Suspicious IP detected: 192.168.1.10
        Reason: 4 failed login attempts

[ALERT] Suspicious IP detected: 192.168.1.25
        Reason: 4 failed login attempts

===================================
```

## 🔎 Detection Logic

The script uses a configurable threshold to identify potentially suspicious activity.

An IP address generating **3 or more failed login attempts** is flagged as suspicious in this demonstration.

> **Note:** The threshold is configurable and is intended for demonstration purposes. Real-world detection thresholds should be determined according to the organization's security requirements and normal user behavior.

## 🔐 Example Use Case

This type of log analyzer can help security teams identify patterns such as:

* Repeated failed authentication attempts
* Potential brute-force activity
* Suspicious source IP addresses
* Abnormal login behavior

## 🔮 Future Improvements

Possible future enhancements include:

* Real-time log monitoring
* CSV/JSON report generation
* Graphical dashboard
* Email or notification alerts
* Automatic IP reputation checking
* Integration with a SIEM platform
* Detection of additional attack patterns
* Multiple log-format support

## 📚 Internship

**TechnoHacks Cybersecurity & Digital Forensics Internship**

**Task 8:** Develop a Simple Python Script for Log Analysis

## 👨‍💻 Author

**Naman Kumar**

GitHub: [Namankumar24](https://github.com/Namankumar24)

---

⭐ If you find this project useful, consider giving the repository a star.
