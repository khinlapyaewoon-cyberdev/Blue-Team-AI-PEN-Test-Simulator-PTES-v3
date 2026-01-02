#!/usr/bin/env python3
"""
PTES AI Penetration Testing Simulator (ETHICAL / DEFENSIVE)

- Full PTES phase simulation (1–12)
- Recon-driven (TXT input)
- Regex-based signal extraction ONLY
- LLaMA-based MITRE & OWASP reasoning
- Quantitative phase risk scoring (0–1)
- Explainable & auditable AI output
- SOC Playbooks
- TXT report output
"""

import os
import re
import json
import streamlit as st
from huggingface_hub import InferenceClient

# =====================================================
# PROXY CONTROL (RESET)
# =====================================================
os.environ.pop("HTTP_PROXY", None)
os.environ.pop("HTTPS_PROXY", None)
os.environ.pop("ALL_PROXY", None)

# =====================================================
# HUGGING FACE CONFIG
# =====================================================
HF_TOKEN = "HF_TOKEN"
MODEL_ID = "meta-llama/Llama-3.1-8B-Instruct"
llm = InferenceClient(MODEL_ID, token=HF_TOKEN)

# =====================================================
# REGEX-ONLY RECON SIGNAL EXTRACTION
# =====================================================
def extract_signals(text):
    t = text.lower()
    return {
        "network": {
            "open_ports": sorted(set(re.findall(r"(\d+)/tcp\s+open", t))),
            "admin_ports": any(p in t for p in ["22/tcp open", "3389/tcp open", "5900/tcp open"]),
            "waf_headers": any(h in t for h in [
                "content-security-policy", "x-frame-options", "x-xss-protection"
            ])
        },
        "web": {
            "http": "80/tcp open" in t,
            "https": "443/tcp open" in t,
            "upload_forms": "upload" in t,
            "api_paths": any(x in t for x in ["/api", "graphql", "swagger"])
        },
        "auth": {
            "login_pages": any(x in t for x in ["login", "signin"]),
            "mfa_present": any(x in t for x in ["mfa", "2fa", "otp"])
        },
        "tls_crypto": {
            "legacy_tls": any(x in t for x in ["tls 1.0", "tls 1.1"]),
            "expired_cert": "expired" in t
        },
        "cloud": {
            "storage_buckets": any(x in t for x in ["s3", "blob", "bucket"])
        },
        "monitoring": {
            "ids_edr": any(x in t for x in ["snort", "suricata", "crowdstrike", "sentinelone"])
        }
    }

# =====================================================
# QUANTITATIVE RISK SCORING
# =====================================================
def compute_phase_risk(signals):
    score = 0.05
    if signals["network"]["admin_ports"]:
        score += 0.15
    if signals["auth"]["login_pages"] and not signals["auth"]["mfa_present"]:
        score += 0.2
    if signals["web"]["upload_forms"]:
        score += 0.15
    if signals["tls_crypto"]["legacy_tls"]:
        score += 0.15
    if signals["cloud"]["storage_buckets"]:
        score += 0.2

    score = min(score, 1.0)
    confidence = "LOW" if score < 0.3 else "MEDIUM" if score < 0.6 else "HIGH"
    return round(score, 2), confidence

# =====================================================
# SOC CONTROL EFFECTIVENESS
# =====================================================
def soc_effectiveness(signals):
    return {
        "IDS_EDR": "STRONG" if signals["monitoring"]["ids_edr"] else "WEAK",
        "AUTH": "STRONG" if signals["auth"]["mfa_present"] else "WEAK"
    }

# =====================================================
# PTES PHASES
# =====================================================
PTES_PHASES = [
    (1, "Pre-Engagement"),
    (2, "Reconnaissance"),
    (3, "Enumeration"),
    (4, "Vulnerability Analysis"),
    (5, "Attack Simulation (Awareness)"),
    (6, "Post-Exploitation Impact"),
    (7, "Lateral Movement Risk"),
    (8, "Privilege Escalation Indicators"),
    (9, "Persistence"),
    (10, "Command & Control Awareness"),
    (11, "Business Impact"),
    (12, "Reporting & Remediation")
]

# =====================================================
# LLM ANALYSIS (MITRE + OWASP INCLUDED)
# =====================================================
def simulate_phase(phase_title, signals, temperature):
    risk, confidence = compute_phase_risk(signals)
    soc = soc_effectiveness(signals)

    prompt = f"""
You are a DEFENSIVE PTES analyst working with a SOC team.

PTES Phase: {phase_title}

Risk Score: {risk} / 1.0
Confidence Level: {confidence}

SOC Control Effectiveness:
- IDS / EDR: {soc['IDS_EDR']}
- Authentication: {soc['AUTH']}

Recon Signals (Regex-Derived, Non-Intrusive):
{json.dumps(signals, indent=2)}

Tasks:
1. Infer relevant MITRE ATT&CK tactics & techniques (DEFENSIVE AWARENESS ONLY)
2. Map applicable OWASP ASVS controls & OWASP Top 10 risks
3. Explain attacker feasibility at a HIGH LEVEL (NO exploitation)
4. Identify defensive gaps

5. Produce a SOC DEFENSIVE PLAYBOOK including:
   - Detection & Alerting
   - Triage & Validation
   - Containment
   - Eradication / Hardening
   - Recovery & Continuous Monitoring
   - SOC Metrics / KPIs

6. Produce a NIST INCIDENT RESPONSE (SP 800-61) PLAYBOOK including:
   - Preparation
   - Detection & Analysis
   - Containment
   - Eradication
   - Recovery
   - Lessons Learned

7. State analyst assumptions and confidence level

Rules (STRICT):
- NO exploits
- NO payloads
- NO commands
- NO step-by-step attacks
- DEFENSIVE & AWARENESS ONLY
- Enterprise SOC perspective
"""


    response = llm.chat.completions.create(
        model=MODEL_ID,
        messages=[{"role": "user", "content": prompt}],
        temperature=temperature,
        max_tokens=500
    )

    return response.choices[0].message.content.strip(), risk, confidence, soc

# =====================================================
# STREAMLIT UI
# =====================================================
st.set_page_config(page_title="PTES AI Simulator", layout="wide")
st.title("🧠 PTES AI Penetration Testing Simulator (Defensive)")

uploaded = st.file_uploader("Upload Recon TXT", type=["txt"])
temperature = st.slider("LLM Temperature", 0.0, 1.0, 0.3)

if uploaded:
    text = uploaded.read().decode(errors="ignore")
    signals = extract_signals(text)

    st.subheader("🔍 Recon Signals (Regex-Based)")
    st.json(signals)

    report = ["PTES AI SIMULATION REPORT", "=" * 60]

    for pid, title in PTES_PHASES:
        with st.expander(f"Phase {pid}: {title}"):
            output, risk, conf, soc = simulate_phase(title, signals, temperature)

            st.markdown("### 📊 Metrics")
            st.write(f"Risk Score: `{risk}` | Confidence: `{conf}`")
            st.write(f"IDS/EDR: **{soc['IDS_EDR']}**, Auth: **{soc['AUTH']}**")

            st.markdown("### 🧠 AI Analysis (MITRE + OWASP)")
            st.write(output)

            report.extend([
                f"\nPHASE {pid}: {title}",
                f"Risk: {risk} | Confidence: {conf}",
                f"SOC IDS/EDR: {soc['IDS_EDR']}, AUTH: {soc['AUTH']}",
                output
            ])

    st.download_button(
        "📄 Download PTES Report",
        "\n".join(report),
        file_name="ptes_ai_simulation_report.txt"
    )
else:
    st.info("Upload recon TXT to begin.")
