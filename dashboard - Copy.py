import streamlit as st
import json
import pandas as pd
import plotly.express as px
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
# Corrected mapping based on user-provided file screenshots (image_71dde3.png and image_717c26.png)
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
        # Defaults for Live mode
        final_score = 100.00
        val_anomalies = 12
        val_unauth = 34

# --- CALCULATION ENGINE (Quant Logic from Table 3) ---
if mode == "Research Simulation Sandbox":
    # Technical Gap weighting (Afgan et al. / Dsouza et al.)
    tech_base = (sim_anomalies * 4.0)
    auth_penalty = 20 if "Weak" in sim_auth else (10 if "Standard" in sim_auth else 0)
    tech_component = tech_base + auth_penalty
    
    # Human Susceptibility (Hasan et al. / Rawat & Rajavat)
    human_component = (sim_phish * 100) * (1.5 - sim_literacy)
    
    # Combined ERS (Enterprise Risk Score)
    sim_ers = (tech_component * t_weight) + (human_component * h_weight)
    final_score = min(100.0, sim_ers)
    val_anomalies = sim_anomalies
    val_unauth = "SIMULATED"
else:
    final_score = 100.00
    val_anomalies = 12
    val_unauth = 34

# --- HEADER SECTION ---
st.markdown(f"""
    <div style="text-align: center; padding: 10px 0px;">
        <h1 style="color: #1f6feb; font-weight: 800; margin-bottom: 0;">🛡️ EXECUTIVE-TRUST</h1>
        <p style="color: #57606a; font-size: 1.1rem;">Command Centre • {mode.upper()}</p>
    </div>
    """, unsafe_allow_html=True)

# TOP METRICS (Speed Metric from Table 3)
c1, c2, c3, c4 = st.columns(4)
with c1:
    st.metric("Enterprise Risk Score", f"{final_score:.2f}", delta="CRITICAL" if final_score > 70 else "SECURE", delta_color="inverse")
with c2:
    st.metric("Neural Anomalies", f"{val_anomalies}", "Live Detection")
with c3:
    st.metric("Time to Insight", "120ms", "-85% Latency Gain")
with c4:
    st.metric("Ledger Status", "ACTIVE", "Truth Anchored")

st.write("")

# --- MAIN INTERFACE ---
col_left, col_right = st.columns([2, 1])

with col_left:
    if mode == "Live Monitoring":
        st.markdown("### 💎 Immutable Provenance Ledger")
        df_ledg = pd.DataFrame([
            {"Artifact": k, "IPFS CID": v, "Status": "Verified", "Anchored": "On-Chain"} 
            for k, v in data['artifacts'].items()
        ])
        st.dataframe(df_ledg, use_container_width=True, hide_index=True)
        
        st.write("")
        st.markdown("### 🚨 Active Mitigation Protocol")
        st.info("**THREAT LEVEL: CRITICAL** - Standardized hash matching triggered.")
        st.markdown("""
        - **Protocol:** Mandatory Out-of-Band (OOB) Voice Verification.
        - **Shield:** Birthmark Standard Consortium Validation active.
        - **Asset:** CEO Financial Authorization locked to HQ Location.
        - **Live Neural Status:** Monitoring high-frequency spatial artifacts.
        """)
    else:
        # Simulation Graphics
        st.markdown("### 📊 Multi-Vector Risk Vulnerability")
        
        # Radar Chart (Table 1/2 Dimensions)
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

        # Implications and Recommendations
        st.markdown("### 💡 Implications & Cyber Kill-Chain Status")
        with st.container():
            # KILL CHAIN LOGIC (Ishtaiwi et al., 2025)
            if final_score > 75:
                phase = "Phase: Actions on Objectives"
                color = "#ff4b4b"
                bg = "#fff2f2"
                desc = "Identity abuse & auth evasion detected."
            elif final_score > 55:
                phase = "Phase: Delivery/Exploitation"
                color = "#ffa421"
                bg = "#fffbeb"
                desc = "Deepfake content actively bypassing controls."
            elif final_score > 30:
                phase = "Phase: Weaponization"
                color = "#1f6feb"
                bg = "#eef6ff"
                desc = "AI supply-chain artifacts being prepared."
            else:
                phase = "Phase: Reconnaissance"
                color = "#28a745"
                bg = "#f0fff4"
                desc = "Proactive threat hunting in progress."

            st.markdown(f"""
                <div style="background:{bg}; padding:15px; border-radius:10px; border-left:5px solid {color}; margin-bottom:20px;">
                    <span class="kill-chain-badge" style="background:{color}; color:white;">{phase}</span>
                    <p style="margin:0; font-weight:600; color:{color};">{desc}</p>
                    <small style="color:#57606a;">Adapted Cyber-Attack Model (Ishtaiwi et al., 2025)</small>
                </div>
            """, unsafe_allow_html=True)

            st.markdown(f"**Current ERS Status:** {final_score:.2f}")
            
            # Dynamic synthesis based on sliders
            if final_score > 70:
                st.error("⚠️ **CRITICAL VULNERABILITY DETECTED**")
                st.markdown("""
                - **Implication:** High Neural Anomaly counts combined with low Digital Literacy indicate a high probability of **'Identity Abuse'** (Rahat et al., 2026).
                - **Recommendation:** Immediately deploy **AEGIS Cross-Modal Fusion** (Sardar & Pandey, 2026) to correlate audio/video cues. 
                - **Action:** Transition to **'Bravo-Lockdown'** protocols requiring physical presence for fund transfers.
                """)
            elif final_score > 40:
                st.warning("🟠 **ELEVATED ORGANIZATIONAL RISK**")
                st.markdown("""
                - **Implication:** The current Phish Rate suggests a gap in **Cognitive Persuasion Resilience** (Rawat & Rajavat, 2025).
                - **Recommendation:** Implement **Interpretive ML models** (Hasan et al., 2026) to predict user susceptibility before exploitation occurs.
                - **Action:** Initiate the **TATS Tiered Authenticity Standard** for all high-value onboardings.
                """)
            else:
                st.success("✅ **SYSTEM NOMINAL**")
                st.markdown("""
                - **Implication:** Current Digital Literacy levels are effectively acting as a psychological firewall (Njuguna, 2026).
                - **Recommendation:** Continue proactive **Autonomous Threat Hunting** (Shrirao et al., 2025) to maintain the current 85% latency reduction.
                - **Action:** Update the **Birthmark Standard** consortium keys.
                """)

    # --- TRUTH PORTAL ---
    st.write("")
    st.markdown("---")
    st.markdown("### 🔍 Truth Anchor Portal")
    st.caption("Resolving the 'Liar's Dividend' via Merkleized Ledger Logs.")
    
    check_hash = st.text_input("Enter SHA-256 Hash / CID for Proof-of-Origin:", placeholder="e.g. QmSkyt...")
    if st.button("EXECUTE VERIFICATION"):
        # We check values directly. CID lookup should work now.
        study_hashes = list(data['artifacts'].values())
        if check_hash.strip() in study_hashes:
            st.balloons()
            st.success("**VERIFIED AUTHENTIC.** Origin anchored at point of capture.")
        else:
            st.error("**REPUDIATION ALERT.** No matching record on ledger. Source is unverified or tampered.")

with col_right:
    # --- ESCALATION LOGIC ---
    st.markdown("### 📋 Executive Response Matrix")
    
    if final_score > 75:
        st.markdown("""<div style="background:#fff2f2; padding:15px; border-radius:10px; border-left:5px solid #ff4b4b;">
            <b style="color:#ff4b4b;">CRITICAL EXPOSURE</b><br>
            Automated Escalation Active.</div>""", unsafe_allow_html=True)
        
        if st.button("ESCALATE TO BOARD (Board-Level Authority)"):
            st.toast("🚨 ALERT: Notifying CEO, CISO, and Legal Counsel...")
            st.write("---")
            st.write("**Recommended Actions (Halliday, 2024):**")
            st.write("1. Pause all wire transfers > $50k.")
            st.write("2. Force Biometric Re-Auth.")
            st.write("3. Deploy Fragile Watermark check.")
    elif final_score > 40:
        st.markdown("""<div style="background:#fffbeb; padding:15px; border-radius:10px; border-left:5px solid #ffa421;">
            <b style="color:#ffa421;">ELEVATED RISK</b><br>
            CISO Review Suggested.</div>""", unsafe_allow_html=True)
        st.button("Notify Security Operations")
    else:
        st.markdown("""<div style="background:#f0fff4; padding:15px; border-radius:10px; border-left:5px solid #28a745;">
            <b style="color:#28a745;">STABLE</b><br>
            Passive monitoring sufficient.</div>""", unsafe_allow_html=True)

    st.write("")
    st.markdown("### 📡 Live Security Log")
    with st.container():
        st.code(f"""
[{datetime.now().strftime('%H:%M:%S')}] PING: Ledger Node 4
[{datetime.now().strftime('%H:%M:%S')}] SCAN: AI Supply Chain
[{datetime.now().strftime('%H:%M:%S')}] DATA: ERS Adjusted to {final_score:.1f}
[{datetime.now().strftime('%H:%M:%S')}] LOG: C2PA Metadata Signed
        """, language='javascript')
        
    st.write("")
    st.markdown("### 🌍 Capture Context")
    st.caption("Witnessing-Zone Architecture (Brito et al., 2026)")
    st.write("📍 **Location:** Verified Headquarters")
    st.write("🕒 **Time:** Device Root of Trust Synced")

st.divider()
st.caption("Executive-Trust v3.0 | Decentralized Identity Governance | NIST-AI Compliance Framework")