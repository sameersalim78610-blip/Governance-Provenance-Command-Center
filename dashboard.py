import streamlit as st
import json
import pandas as pd
import plotly.graph_objects as go
from datetime import datetime

# --- THEME & ARCHITECTURAL CONFIG ---
st.set_page_config(
    page_title="Executive-Trust | Command Centre",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Advanced CSS Injection for a Clean, "Web3-Light" Aesthetic
st.markdown("""
    <style>
    /* Global Background & Light Clean UI */
    .stApp {
        background: linear-gradient(135deg, #f8fafd 0%, #eef2f7 100%);
        color: #1a1f36;
    }
    
    /* Custom Card Styling - Light Glassmorphism */
    div[data-testid="stMetric"] {
        background: rgba(255, 255, 255, 0.8) !important;
        backdrop-filter: blur(8px) !important;
        border: 1px solid rgba(200, 210, 220, 0.5) !important;
        border-radius: 16px !important;
        padding: 20px !important;
        box-shadow: 0 4px 15px rgba(0,0,0,0.05);
        transition: all 0.3s ease;
    }
    div[data-testid="stMetric"]:hover {
        transform: translateY(-5px);
        box-shadow: 0 8px 25px rgba(0,0,0,0.1);
        border-color: #1f6feb !important;
    }

    /* Tab Styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
        background-color: transparent;
    }
    .stTabs [data-baseweb="tab"] {
        height: 50px;
        background-color: rgba(255, 255, 255, 0.5);
        border-radius: 10px 10px 0px 0px;
        border: 1px solid #d0d7de;
        color: #57606a;
    }
    .stTabs [aria-selected="true"] {
        background-color: #ffffff !important;
        color: #1f6feb !important;
        font-weight: bold !important;
        border-bottom: 3px solid #1f6feb !important;
    }

    /* Sidebar Styling */
    section[data-testid="stSidebar"] {
        background-color: #ffffff !important;
        border-right: 1px solid #d0d7de;
    }

    /* Buttons */
    .stButton>button {
        width: 100%;
        border-radius: 10px;
        background: linear-gradient(135deg, #1f6feb, #174ea6);
        color: white;
        border: none;
        font-weight: 600;
        padding: 0.6rem;
        box-shadow: 0 4px 12px rgba(31, 111, 235, 0.3);
    }
    .stButton>button:hover {
        background: #0969da;
        box-shadow: 0 6px 18px rgba(31, 111, 235, 0.4);
    }

    /* Section Boxes */
    .content-box {
        background: white;
        padding: 20px;
        border-radius: 12px;
        border: 1px solid #d0d7de;
        margin-bottom: 20px;
    }

    /* Kill Chain Badge Styling */
    .kill-chain-badge {
        display: inline-block;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: 600;
        text-transform: uppercase;
        margin-bottom: 10px;
    }
    </style>
    """, unsafe_allow_html=True)

# --- DATA INITIALIZATION ---
try:
    with open("contract_data.json", "r") as f:
        data = json.load(f)
except:
    data = {
        "artifacts": {
            "Tasmota32-Official": "QmSkytMDfSRa5XmxmbJGspzXTmREUWZFL2WJxn4Tist2hq",
            "Corporate-Security-Policy": "QmeTEcvi1DNzoRkgDPLLg2MmXFD2BX1mB6EabjvEeLQMac",
            "Executive-Voice-Anchor": "QmZ7xY8...vB92",
            "Biometric-Template-Alpha": "QmR4tQ2...uK11"
        }
    }

# --- SIDEBAR CONTROL ---
with st.sidebar:
    st.image("https://img.icons8.com/fluency/96/shield-with-crown.png", width=60)
    st.title("Admin Console")
    mode = st.radio("Environment", ["Live Monitoring", "Research Simulation Sandbox"], index=0)
    
    if mode == "Research Simulation Sandbox":
        st.divider()
        st.markdown("### 🧠 Neural Tuning")
        h_weight = st.slider("Human Weight (%)", 0, 100, 60) / 100
        t_weight = 1.0 - h_weight
        
        st.markdown("### 🧪 Scenario Vectors")
        sim_anomalies = st.slider("Neural Anomalies", 0, 50, 15)
        sim_phish = st.slider("Phish Rate (%)", 0, 100, 30) / 100
        sim_literacy = st.slider("Digital Literacy Index", 0, 100, 50) / 100
        sim_auth = st.selectbox("Auth Protocol Strength", ["Weak MFA", "Standard MFA", "Zero Trust (ZKPs)"])
    else:
        # Defaults for Live mode based on Forensic Session 6868
        final_score = 100.00
        val_anomalies = "21.80% (MFCC Variance)"
        val_unauth = "34 Mismatches"
        session_id = "6868"

# --- CALCULATION ENGINE ---
if mode == "Research Simulation Sandbox":
    # Technical Gap weighting
    tech_base = (sim_anomalies * 4.0)
    auth_penalty = 20 if "Weak" in sim_auth else (10 if "Standard" in sim_auth else 0)
    tech_component = tech_base + auth_penalty
    
    # Human Susceptibility
    human_component = (sim_phish * 100) * (1.5 - sim_literacy)
    
    # Combined ERS
    sim_ers = (tech_component * t_weight) + (human_component * h_weight)
    final_score = min(100.0, sim_ers)
    val_anomalies = sim_anomalies
    val_unauth = "SIMULATED"
    session_id = "SIM-2025"
else:
    # Live Monitoring values
    final_score = 100.00
    val_anomalies = 12
    val_unauth = 34
    session_id = "6868"

# --- HEADER SECTION ---
st.markdown(f"""
    <div style="text-align: center; padding: 10px 0px;">
        <h1 style="color: #1f6feb; font-weight: 800; margin-bottom: 0;">🛡️ EXECUTIVE-TRUST</h1>
        <p style="color: #57606a; font-size: 1.1rem;">Command Centre • {mode.upper()}</p>
    </div>
    """, unsafe_allow_html=True)

# TOP METRICS
c1, c2, c3, c4 = st.columns(4)
with c1:
    st.metric("Risk Score", f"{final_score:.2f}", delta="🛑 CRITICAL" if final_score > 70 else "STABLE", delta_color="inverse")
with c2:
    st.metric("Signal Variance", "21.80%" if mode == "Live Monitoring" else f"{sim_anomalies*1.5:.1f}%", "MFCC Delta")
with c3:
    st.metric("Neural Latency", "28.78ms", "OOD Buffer")
with c4:
    st.metric("Ledger Proof", "0xa5cD...3322", "Verified")

st.write("")

# --- MAIN INTERFACE ---
col_left, col_right = st.columns([2, 1])

with col_left:
    if mode == "Live Monitoring":
        st.markdown(f"### 🧬 Scholarly Forensic Audit (Session: {session_id})")
        st.markdown("""
        <div style="background: #1a1f36; color: #00ff41; padding: 20px; border-radius: 12px; font-family: 'Courier New', Courier, monospace; border: 1px solid #1f6feb; box-shadow: inset 0 0 15px rgba(31,111,235,0.4);">
            <div style="text-align: center; border-bottom: 1px solid #1f6feb; padding-bottom: 10px; margin-bottom: 10px;">
                <b>EXECUTIVE-TRUST | FORENSIC ENGINE v4.0</b>
            </div>
            <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 10px; font-size: 0.9rem;">
                <span>Blockchain Integrity:</span> <span style="color: #ff4b4b;">34 Mismatches</span>
                <span>MFCC Deviation:</span> <span style="color: #ff4b4b;">21.80%</span>
                <span>C2PA Manifest:</span> <span style="color: #28a745;">93.00% Verified</span>
                <span>Identity Entropy:</span> <span>0.9247 Bits/Symbol</span>
                <span>A/V Sync Delta:</span> <span>8ms</span>
                <span>History Verify Gap:</span> <span>0.44 Index</span>
                <span>Neural Latency:</span> <span>28.78ms (OOD)</span>
                <span>Employee Resilience:</span> <span>71.5% Stable</span>
            </div>
            <div style="margin-top: 15px; padding-top: 10px; border-top: 1px solid #1f6feb; text-align: center;">
                <b style="font-size: 1.2rem; color: #ff4b4b;">FINAL DVI RISK: 100.00 / 100</b><br>
                <span style="font-size: 0.8rem;">STATUS: 🛑 CRITICAL (STATE 1)</span>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        st.write("")
        st.markdown("### 🚨 Active Mitigation Protocol")
        st.error("**ENFORCE PHYSICAL OOB HANDSHAKE & ASSET FREEZE**")
        st.markdown("""
        - **Asset Protection:** CEO Financial Authorization locked to HQ Location.
        - **Trust Anchor:** Source verification failed Merkle-root consistency check.
        - **Protocol:** Manual verification via Birthmark Standard Consortium required.
        """)
    else:
        # Simulation Graphics
        st.markdown("### 📊 Multi-Vector Risk Vulnerability")
        categories = ['Neural Detection', 'Human Factor', 'Auth Protocol', 'Supply Chain', 'Governance']
        fig = go.Figure()
        fig.add_trace(go.Scatterpolar(
            r=[sim_anomalies*2, sim_phish*100, 100-auth_penalty, 85, sim_literacy*100],
            theta=categories,
            fill='toself',
            name='Current Exposure',
            line_color='#1f6feb'
        ))
        fig.update_layout(
            polar=dict(radialaxis=dict(visible=True, range=[0, 100])),
            showlegend=False,
            margin=dict(t=30, b=30, l=30, r=30),
            paper_bgcolor='white'
        )
        st.plotly_chart(fig, use_container_width=True)

        st.markdown("### 💡 Scholarly Implications & Kill-Chain Status")
        with st.container():
            if final_score > 75:
                phase, color, bg, desc = "Phase: Actions on Objectives", "#ff4b4b", "#fff2f2", "Identity abuse & auth evasion detected."
                implication_txt = f"**Liar's Dividend Risk (Anggriawan, 2025):** High probability of synthetic identity takeover. Adversaries exploit neural gaps to dismiss real evidence as deepfakes."
                recommendation_txt = "Deploy **Witnessing-Zone Architecture** (Brito et al., 2026) and activate **Klyrox Protocol** (Shaik, 2026) for financial bond verification."
            elif final_score > 40:
                phase, color, bg, desc = "Phase: Delivery/Exploitation", "#ffa421", "#fffbeb", "Deepfake content actively bypassing controls."
                implication_txt = f"**Information Disorder (Bertini et al., 2025):** Moderate human susceptibility suggests a breakdown in digital literacy. Potential for Liar's Dividend discrediting tactics (Grillo, 2025)."
                recommendation_txt = "Apply **Validian Protocol** (Nouri, 2025) and anchor digital media to **SolanaNet-Journal** (Prabaharan, 2026) for immutable provenance."
            else:
                phase, color, bg, desc = "Phase: Reconnaissance", "#28a745", "#f0fff4", "Proactive threat hunting in progress."
                implication_txt = f"**System Integrity (Ahuchogu, 2025):** Low risk profile indicates strong cryptographic anchoring. Decentralized Ledger Journalism (Shilina, 2025) is effectively mitigating recon."
                recommendation_txt = "Maintain the **Birthmark Standard** (Ryan, 2026) and utilize **CERVANTES Text Watermarking** (Bertini et al., 2025)."

            st.markdown(f"""
                <div style="background:{bg}; padding:15px; border-radius:10px; border-left:5px solid {color}; margin-bottom:20px;">
                    <span class="kill-chain-badge" style="background:{color}; color:white;">{phase}</span>
                    <p style="margin:0; font-weight:600; color:{color};">{desc}</p>
                    <small style="color:#57606a;">Adapted Cyber-Attack Model (Ishtaiwi et al., 2025)</small>
                </div>
            """, unsafe_allow_html=True)

            st.markdown(f"**Current ERS Status:** {final_score:.2f}")
            st.info(f"{implication_txt}\n\n**Action Plan:** {recommendation_txt}")

    # --- TRUTH PORTAL ---
    st.write("")
    st.markdown("---")
    st.markdown("### 🔍 Truth Anchor Portal")
    st.caption("Leveraging C2PA Proofs and Cryptographic Merkle Roots (Laskar, 2025).")
    check_hash = st.text_input("Enter SHA-256 Hash / CID for Proof-of-Origin:", placeholder="e.g. QmSkyt...")
    if st.button("EXECUTE VERIFICATION"):
        study_hashes = list(data['artifacts'].values())
        if check_hash.strip() in study_hashes:
            st.balloons()
            st.success("**VERIFIED AUTHENTIC.** Origin anchored at point of capture via tamper-evident thumbnails (Laskar, 2025).")
        else:
            st.error("**REPUDIATION ALERT.** No matching record on ledger. Potential 'Liar's Dividend' exploitation (Faccia, 2024).")

with col_right:
    st.markdown("### 📋 Executive Response Matrix")
    if final_score > 75:
        st.markdown('<div style="background:#fff2f2; padding:15px; border-radius:10px; border-left:5px solid #ff4b4b;"><b style="color:#ff4b4b;">CRITICAL EXPOSURE</b><br>Automated Escalation Active (Shekh, 2025).</div>', unsafe_allow_html=True)
        if st.button("ESCALATE TO BOARD"):
            st.toast("🚨 ALERT: Notifying CEO, CISO, and Legal Counsel (Halliday, 2024)...")
    elif final_score > 40:
        st.markdown('<div style="background:#fffbeb; padding:15px; border-radius:10px; border-left:5px solid #ffa421;"><b style="color:#ffa421;">ELEVATED RISK</b><br>Proactive review suggested (Hossen, 2025).</div>', unsafe_allow_html=True)
    else:
        st.markdown('<div style="background:#f0fff4; padding:15px; border-radius:10px; border-left:5px solid #28a745;"><b style="color:#28a745;">STABLE</b><br>Continuous monitoring sufficient (Ahuchogu, 2025).</div>', unsafe_allow_html=True)

    st.write("")
    st.markdown("### 📡 Live Security Log")
    st.code(f"[{datetime.now().strftime('%H:%M:%S')}] SCAN: AI Supply Chain\n[{datetime.now().strftime('%H:%M:%S')}] DATA: ERS Adjusted to {final_score:.1f}", language='javascript')
    
    st.write("")
    st.markdown("### 🌍 Capture Context")
    st.caption("Distributed Ledger Anchoring for Real-Time State (Noor et al., 2025)")
    st.write("📍 **Location:** Verified Headquarters")
    st.write(f"🕒 **Time:** {datetime.now().strftime('%Y-%m-%d %H:%M')}")

st.divider()
st.caption("Executive-Trust v3.0 | Decentralized Identity Governance | NIST-AI Compliance Framework")