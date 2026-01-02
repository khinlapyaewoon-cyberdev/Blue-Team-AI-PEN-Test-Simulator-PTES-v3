🧠 PTES AI Penetration Testing Simulator (ETHICAL / DEFENSIVE)
***Tool Completion Date*** January 1, 2026
============================================================

🔐 Purpose
----------
PTES AI Penetration Testing Simulator is a **DEFENSIVE, ETHICAL, NON-EXPLOIT**
security analysis tool designed to simulate **PTES phases (1–12)** using
**reconnaissance TXT files only**.

It helps SOC teams, blue teams, and security students understand:
- Attacker feasibility (high-level, no exploitation)
- Defensive gaps
- Risk exposure per PTES phase
- MITRE ATT&CK & OWASP alignment
- SOC & NIST IR playbooks

⚠️ This tool DOES NOT perform attacks, payloads, exploitation, or commands.


✨ Key Features
---------------
✅ Full PTES Phase Simulation (1–12)  
✅ Recon-driven (TXT input only)  
✅ Regex-based signal extraction (NO scanning)  
✅ LLaMA-based reasoning (MITRE + OWASP)  
✅ Quantitative risk scoring (0.0 – 1.0)  
✅ Confidence level per phase (LOW / MEDIUM / HIGH)  
✅ SOC control effectiveness evaluation  
✅ SOC Defensive Playbooks  
✅ NIST SP 800-61 Incident Response Playbooks  
✅ Explainable & auditable AI output  
✅ Streamlit Web UI  
✅ Downloadable TXT report  


🧩 Architecture Overview
------------------------
Recon TXT
   ↓
Regex Signal Extraction (Non-Intrusive)
   ↓
Quantitative Risk Scoring Engine
   ↓
SOC Control Evaluation
   ↓
LLM Reasoning (Defensive Only)
   ↓
PTES Phase Analysis
   ↓
MITRE + OWASP Mapping
   ↓
SOC & NIST IR Playbooks
   ↓
TXT Report Output


🛠️ Requirements
----------------
- Python 3.9+
- Streamlit
- huggingface_hub
- Hugging Face API Token
- Internet access (for LLM inference)

Install dependencies:
pip install streamlit huggingface_hub


🔑 Configuration
----------------
Edit the following in the script:

HF_TOKEN = "YOUR_HUGGINGFACE_TOKEN"
MODEL_ID = "meta-llama/Llama-3.1-8B-Instruct"


📂 Input
---------
- Reconnaissance results in `.txt` format
- Examples:
  - Nmap output
  - Web recon logs
  - Asset discovery reports
  - Blue team recon summaries

⚠️ No live scanning is performed.


🚀 Usage
---------
Run the application:

streamlit run app.py

Steps:
1. Launch the Streamlit UI
2. Upload a recon `.txt` file
3. Adjust LLM temperature (optional)
4. Review PTES phase analysis
5. Download the generated TXT report


🧠 How It Works
----------------
1️⃣ Regex extracts observable signals from recon text  
2️⃣ Signals are grouped (Network, Web, Auth, TLS, Cloud, Monitoring)  
3️⃣ Risk score is calculated per phase (0.0 – 1.0)  
4️⃣ SOC control effectiveness is evaluated  
5️⃣ LLaMA infers:
   - MITRE ATT&CK tactics (awareness only)
   - OWASP ASVS & Top 10 mapping
   - Defensive gaps
6️⃣ SOC & NIST IR playbooks are generated  
7️⃣ Results are aggregated into a TXT report  


📊 Risk Scoring Logic
---------------------
- Base score starts low
- Increases based on:
  - Admin ports exposure
  - Missing MFA
  - Upload forms
  - Legacy TLS
  - Cloud storage exposure
- Score capped at 1.0

Confidence Levels:
- < 0.3  → LOW
- < 0.6  → MEDIUM
- ≥ 0.6  → HIGH


🛡️ SOC Perspective
-------------------
This tool is designed for:
- SOC Analysts
- Blue Teams
- IR Teams
- Security Students
- GRC & Audit Awareness
- Final Year Projects

All outputs are:
✔ Defensive
✔ Explainable
✔ Auditable
✔ Non-operational for attackers


📄 Output
---------
- Interactive Streamlit UI
- Downloadable TXT report:
  - PTES phase summaries
  - Risk & confidence metrics
  - SOC control status
  - MITRE & OWASP mappings
  - SOC & NIST IR playbooks


🚫 Strict Limitations
---------------------
❌ No exploitation  
❌ No payloads  
❌ No commands  
❌ No step-by-step attacks  
❌ No vulnerability weaponization  


📌 Version
----------
PTES AI Simulator v1.0 (Defensive / Ethical)


👤 Author 
Khin La Pyae Woon
AI-Enhanced Ethical Hacking | Cybersecurity | Digital Forensic | Analyze | Developing

🌐 Portfolio: https://khinlapyaewoon-cyberdev.vercel.app
🔗 LinkedIn: www.linkedin.com/in/khin-la-pyae-woon-ba59183a2
💬 WhatsApp: https://wa.me/qr/MJYX74CQ5VA4D1


***Use Case
--------------------
Designed for:
- Ethical cybersecurity research
- SOC simulation
- Blue team training
- Academic & final-year projects

🛑 DEFENSE FIRST. AWARENESS ALWAYS.


📜 License & Ethical Notice
-----------------
This tool is intended for **education, defense, and awareness only**.
Any misuse outside ethical and legal boundaries is strictly discouraged.

