# 🔀 Multi-Switch Flow Table Analyzer

A Python-based **SDN-inspired network flow monitoring project** that analyzes flow table entries across multiple switches.

This project simulates multiple network switches, stores flow rules, identifies **active vs unused rules**, and helps in **network traffic analysis and optimization**.

---

## 📌 Project Overview

In **Software Defined Networking (SDN)**, switches maintain **flow tables** that decide how packets are forwarded.

This project simulates that concept by:

- managing **multiple switches**
- storing **flow rules**
- checking **packet usage**
- identifying **active and unused flow entries**
- analyzing **network traffic patterns**

---

## ⚙️ Features

- 🔹 Multiple switch support
- 🔹 Flow rule management
- 🔹 Packet count tracking
- 🔹 Active vs unused rule detection
- 🔹 Dynamic rule analysis
- 🔹 Modular OOP-based design
- 🔹 Easy to extend for SDN simulations

---

## 🛠️ Project Structure

```text
multi_switch_flow_analyzer/
│
├── main.py
├── switch.py
├── flow_rule.py
├── analyzer.py
└── README.md