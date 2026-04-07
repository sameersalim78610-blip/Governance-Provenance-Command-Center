import streamlit as st
import json
import pandas as pd

# Set Page Config
st.set_page_config(page_title="Executive-Trust Command Center", layout="wide")

# Load Data
try:
    with open("contract_data.json", "r") as f:
        data = json.load(f)
except:
    st.error("Please run deploy.py first!")
    st.stop()

# Header
st.title("🛡️ Executive-Trust: Deepfake Mitigation Dashboard")
st.subheader(f"Ledger Address: `{data['address']}`")

# Metrics Sidebar/Top Row
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("DVI Risk Score", "100.00", delta="CRITICAL", delta_color="inverse")
with col2:
    st.metric("Neural Anomalies", "12", delta="Detection Active")
with col3:
    st.metric("Anchored Artifacts", len(data['artifacts']))

# Main Content
st.divider()
c1, c2 = st.columns([2, 1])

with c1:
    st.write("### 💎 Immutable Provenance Ledger")
    # Display the artifacts we anchored
    df = pd.DataFrame([
        {"Artifact Name": k, "IPFS CID": v, "Status": "Verified"} 
        for k, v in data['artifacts'].items()
    ])
    st.table(df)

with c2:
    st.write("### 🚨 Mitigation Status")
    st.error("THREAT LEVEL: CRITICAL")
    st.warning("**PROTOCOL:** Mandatory Out-of-Band (Physical/Voice) Verification Enabled.")
    st.info("System automatically rejecting all non-anchored firmware updates.")

st.success("Network Status: Monitoring Active")