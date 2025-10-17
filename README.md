# 🎣 Simple Network Sniffer (Scapy Analyzer) 🌐

[![Python Badge](https://img.shields.io/badge/Language-Python-blue)](https://www.python.org/) [![Scapy Badge](https://img.shields.io/badge/Tool-Scapy-red)](https://scapy.net/)

A foundational command-line utility for real-time network traffic analysis. This script utilizes the Scapy library to capture, dissect, and display key information from network packets, specifically targeting HTTP (web) traffic.

---

## ✨ Features

* **Real-Time Sniffing:** Captures live packets from the network interface.
* **Protocol Dissection:** Extracts and displays the **Source/Destination IP** and **Protocol ID**.
* **Port Visibility:** Clearly shows the Source and Destination ports for **TCP** and **UDP** packets.
* **HTTP Payload Inspection:** Attempts to decode and print the payload (data) carried within unencrypted HTTP traffic (Port 80).
* **Filter Application:** Applies a BPF (Berkeley Packet Filter) string to focus capture efforts.

---

## 🧠 What I Learned from This Project

This project provided hands-on experience in critical security and networking concepts:

* **Network Traffic Analysis (NTA):** Gained direct, practical experience in reading and interpreting raw network data, a core function of a **SOC Analyst** or **Threat Hunter**.
* **OSI Model Application:** Solidified understanding of the **TCP/IP stack** by programmatically checking for and dissecting packets at the **Network (IP)** and **Transport (TCP/UDP)** layers.
* **Tool Proficiency:** Achieved working competency with **Scapy**, a foundational Python library used for packet manipulation, reconnaissance, and network testing.
* **Cleartext Data Risk:** Demonstrated the risk to **Confidentiality** by extracting and displaying unencrypted data payloads from HTTP traffic.

---

## 🚀 Getting Started

### Prerequisites

1.  **Python 3** installed.
2.  **Scapy Library:** You must install Scapy.

    ```bash
    pip install scapy
    ```

### Usage

1.  Save the code as `network_sniffer.py`.
2.  **Permissions:** On Linux/macOS, you usually need root/admin privileges to capture network traffic.

    ```bash
    # Linux/macOS
    sudo python network_sniffer.py
    
    # Windows (run command prompt as Administrator)
    python network_sniffer.py
    ```

3.  The script will start sniffing and will print packet information to the console.

---

## 💻 Code Breakdown

| Component | Purpose | Security Context |
| :--- | :--- | :--- |
| **`sniff()` function** | Starts the packet capturing process, passing captured packets to the `packet_callback` function for analysis. | **Capture** |
| **`filter_string`** | Uses a **BPF filter** (`tcp port 80 or tcp port 443`) to capture only HTTP and HTTPS traffic, significantly reducing data volume. | **Triage / Efficiency** |
| **`if IP in packet:`** | Checks the **Network Layer**. Extracts IP addresses, the most basic identifier for **Source/Destination**. | **Identification** |
| **`if packet.haslayer('Raw'):`**| Checks for the presence of the data payload in the packet, which is where application-layer content (like HTTP data) is found. | **Deep Inspection** |

---

## 💡 Areas for Improvement (Future Work)

* **HTTPS Awareness:** The current filter includes TCP port 443, but the payload will be encrypted. The script could be updated to recognize this and simply report: "Encrypted traffic (HTTPS/TLS) detected."
* **Alerting:** Implement logic to detect and report suspicious activity (e.g., high volume of failed connections, known malicious ports) rather than just passively printing data.
* **Protocol Mapping:** Use a dictionary to map protocol IDs (like 6 for TCP, 17 for UDP) to human-readable names.