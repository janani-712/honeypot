🛡️ Honeypot Simulation for Detecting Cyber Attacks

## 📘 Project Overview
The **Honeypot Simulation for Detecting Cyber Attacks** is a cybersecurity project designed to **simulate vulnerable servers** and **analyze potential attack attempts**.  
This system helps understand how attackers behave by capturing malicious traffic and logging attack patterns in a controlled environment.  
It serves as an educational and research tool for students and security analysts to study intrusion methods safely.

---

## 🎯 Objectives
- To simulate a vulnerable network environment that attracts cyber attackers.
- To record attack attempts and malicious payloads for further analysis.
- To understand various attack techniques (e.g., port scanning, brute force, exploitation attempts).
- To build a lightweight Python-based honeypot for security learning purposes.

---

## ⚙️ Features
- 🕸️ Simulates common open ports (e.g., HTTP, SSH, FTP).
- 📡 Captures IP addresses and timestamps of attackers.
- 💾 Logs incoming requests and suspicious behavior.
- 🔍 Analyzes frequency and type of attacks.
- ⚡ Lightweight and easy to deploy on local or cloud systems.
- 🧠 Educational — helps understand real-world cybersecurity threats.

---

## 🧩 System Requirements
| Requirement | Description |
|--------------|-------------|
| Operating System | Windows / Linux / macOS |
| Python Version | 3.8 or above |
| Dependencies | `socket`, `logging`, `datetime`, `os` |
| Tools Used | VS Code, Git, GitHub |

---

## 🛠️ Setup and Installation

Follow these steps to set up and run the Honeypot Simulation project on your local machine:

1. Prerequisites

Before starting, make sure you have the following installed:

Python 3.10+ – Download here

Git – Download here

pip (Python package manager) – usually comes with Python

Optional: Virtual Environment (recommended for isolation)

2. Clone the Repository

Open your terminal or command prompt and run:

git clone https://github.com/your-username/honeypot-simulation.git
cd honeypot-simulation


Replace your-username with your GitHub username.

3. Create a Virtual Environment (Recommended)

Creating a virtual environment helps avoid conflicts with other Python packages:

python -m venv venv


Activate it:

Windows:

venv\Scripts\activate


Linux / macOS:

source venv/bin/activate

4. Install Dependencies

Install all required Python packages:

pip install -r requirements.txt


The requirements.txt file contains all libraries needed for the Honeypot Simulation (e.g., scapy, socket, flask).

5. Configure the Project (Optional)

If your project has configurable settings (like ports, IP addresses, or logging levels), edit the config.py or .env file according to your environment.

6. Run the Honeypot Simulation

Start the honeypot server:

python main.py


The honeypot will simulate a vulnerable server and log any suspicious activity.

Logs can be viewed in the logs/ directory.

7. Access and Monitor

If your simulation includes a dashboard or web interface, open a browser and go to:

http://localhost:5000


Check console output or log files for detected attacks or interactions.

8. Deactivate the Virtual Environment

After finishing your work:

deactivate
## 🧠 How It Works

 1.The honeypot opens fake network ports and listens for incoming connections.

 2.When an attacker tries to connect, the system:

  Records the IP address

  Logs the timestamp

  Saves payload data (if available)

 3.The logs can later be analyzed to identify attack patterns, repeated IPs, or common exploit attempts.
## 📊 Analysis and Future Scope

Analysis:

 1. Helps visualize which ports attract most attacks.

 2. Useful for training Intrusion Detection Systems (IDS).

 3. Enables building IP blocklists from attack data.

Future Enhancements:

 1. Integrate with a dashboard for visual analytics.

 2. Support for multiple protocols (HTTP, SSH, FTP).

 3. AI-based classification of attack types.

 4. Cloud deployment with alerting system.
## 📚 References

  ** OWASP Honeypot Guide
  ** Python socket documentation
  ** Cybersecurity Fundamentals – NIST
  ## Project structure
  honeypot-simulation/
│
├── README.md                  
├── requirements.txt         
├── config.py                  
├── main.py                    
│
├── honeypot/                  
│   ├── __init__.py
│   ├── server.py              
│   ├── logger.py              
│   ├── detectors.py           
│   └── utils.py               
│
├── web_dashboard/             
│   ├── app.py                
│   ├── templates/             
│   │   └── index.html
│   └── static/                
│
├── logs/                      
│   └── honeypot.log
│
├── tests/                     
│   ├── test_server.py
│   └── test_detectors.py
│
└── scripts/                   
    └── reset_logs.py 
   ## 👨‍💻 Author
          Janani.S,Janani.S,Jayapriya.T
   ## 📜 License
         This project is licensed under the MIT License — feel free to modify and use for educational purposes.
   
git clone https://github.com/<your-username>/honeypot-simulation.git
cd honeypot-simulation
