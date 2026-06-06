# windows-process-monitor
# INTERNSHIP PROJECT REPORT

### **Project Title:** Windows Service & Process Monitoring Agent
**Developer Name:** Pavan Kalyan Jallu  
**Date:** June 6, 2026  
**Domain:** Systems & Cybersecurity Operations  

---

## 1. Project Overview
This project is a lightweight, host-based Security Monitoring Agent written in Python. It runs continuously in the background of a Windows operating system to track the operational status of critical processes and applications (tested using notepad.exe). It acts as an automated system health monitor, immediately alerting system administrators if a critical software service crashes or is unexpectedly closed.

---

## 2. Core Features Developed
* **System Process Scanning:** Pulls live process identification metrics directly from the Windows OS kernel.
* **Continuous Monitoring Loop:** Scans system memory states at fixed intervals (3 seconds).
* **State Change Tracking:** Identifies differences between past and current process execution states to prevent duplicate logging.
* **Instant Alert System:** Triggers an immediate command-line warning banner with a precise timestamp and an audio notification beep when a process drops offline.

---

## 3. Technology Stack Used
* **Programming Language:** Python 3.12+
* **Primary Library:** psutil (Process and System Utilities API)
* **Development Environment (IDE):** Visual Studio Code (VS Code)
* **Execution Terminal:** PowerShell / Windows Command Prompt

---

## 4. Testing & Verification
The agent was successfully tested locally on a Windows platform using the following steps:
1. **Normal Operation:** Launched notepad.exe. Executed the script. The agent accurately verified execution, displaying: [STATUS] notepad.exe is running normally.
2. **Failure Simulation:** Manually closed the Notepad application window.
3. **Alert Trigger:** The monitoring agent immediately caught the process termination, played a system chime, and printed the following diagnostic log:
   ALERT: notepad.exe has stopped running! Time: 14:23:44
