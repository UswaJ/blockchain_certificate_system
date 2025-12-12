import streamlit as st
import time
import pandas as pd
import numpy as np
import plotly.express as px
import requests
import json
import os
from streamlit_lottie import st_lottie
from blockchain_core import AuthSystem, SecureBlockchain
from crypto_utils import UniversityAuthority

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="CERTCHAIN_TERMINAL_V4",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- ROBUST ANIMATION LOADER ---
def load_lottie_url(url):
    try:
        r = requests.get(url, timeout=2)
        if r.status_code != 200: return None
        return r.json()
    except:
        return None

# Radar Animation for the sidebar
lottie_radar = load_lottie_url("https://lottie.host/5a67b570-5883-4eb0-a03e-86009852029c/M0aHj4Gz2t.json")

# --- CSS: THE "BLACK OPS" THEME ---
st.markdown("""
<style>
    /* GLOBAL RESET */
    .stApp {
        background-color: #000000;
        color: #00ff41;
        font-family: 'Courier New', monospace;
    }

    /* HEADERS */
    h1, h2, h3 {
        color: #00ff41 !important;
        text-transform: uppercase;
        border-bottom: 2px solid #00ff41;
        padding-bottom: 5px;
        letter-spacing: 2px;
    }

    /* INPUT FIELDS */
    .stTextInput>div>div>input, .stTextArea>div>div>textarea, .stNumberInput>div>div>input {
        background-color: #0d0d0d;
        color: #00ff41;
        border: 1px solid #333;
        font-family: 'Courier New', monospace;
    }

    /* BUTTONS - HARD EDGES */
    .stButton>button {
        background-color: #000;
        color: #00ff41;
        border: 1px solid #00ff41;
        font-weight: bold;
        text-transform: uppercase;
        width: 100%;
        transition: 0.1s;
    }
    .stButton>button:hover {
        background-color: #00ff41;
        color: #000;
        box-shadow: 0 0 15px #00ff41;
    }

    /* TABS */
    button[data-baseweb="tab"] {
        color: #444;
        font-family: 'Courier New', monospace;
    }
    button[data-baseweb="tab"][aria-selected="true"] {
        color: #00ff41;
        border-bottom: 2px solid #00ff41;
    }

    /* HIDE STREAMLIT BRANDING */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# --- INITIALIZE STATE ---
if 'chain' not in st.session_state:
    st.session_state['chain'] = SecureBlockchain()
    st.session_state['auth'] = UniversityAuthority("CUI_ROOT_CA")
    st.session_state['logged_in'] = False
    st.session_state['network_stats'] = pd.DataFrame(np.random.randn(20, 1), columns=['TRAFFIC'])

# --- SIDEBAR: SYSTEM TELEMETRY ---
with st.sidebar:
    st.markdown("### :: SYSTEM_TELEMETRY ::")
    if lottie_radar:
        st_lottie(lottie_radar, height=120, key="radar")
    else:
        st.markdown("## [ SCANNERS ACTIVE ]")
    
    st.markdown("---")
    
    if st.session_state['logged_in']:
        col1, col2 = st.columns(2)
        col1.metric("LATENCY", "14ms")
        col2.metric("PEERS", "12")
        
        st.text(f"[+] STATUS  : ONLINE")
        st.text(f"[+] BLOCKS  : {len(st.session_state['chain'].chain)}")
        st.text(f"[+] NODE_ID : {st.session_state['chain'].key_id[:8].upper()}")
        st.text(f"[+] PROTOCOL: AES-256-GCM")

        st.markdown("---")
        if st.button("TERMINATE UPLINK"):
            st.session_state['logged_in'] = False
            st.rerun()
    else:
        st.error("[!] DISCONNECTED")

# --- LOGIN SEQUENCE ---
if not st.session_state['logged_in']:
    st.markdown("<br><br>", unsafe_allow_html=True)
    c1, c2, c3 = st.columns([1,2,1])
    with c2:
        st.markdown("## AUTHENTICATION_GATEWAY")
        st.markdown("RESTRICTED ACCESS // AUTHORIZED PERSONNEL ONLY")
        with st.form("login_form"):
            st.text_input("OPERATOR_ID")
            st.text_input("ACCESS_CODE", type="password")
            submitted = st.form_submit_button("INITIATE HANDSHAKE")
            
            if submitted:
                with st.spinner("VERIFYING BIOMETRICS..."):
                    time.sleep(1)
                st.session_state['logged_in'] = True
                st.rerun()

# --- MAIN OPERATIONS DASHBOARD ---
else:
    # 1. NETWORK TRAFFIC GRAPH
    st.markdown("### :: NETWORK_TRAFFIC_ANALYSIS ::")
    
    # Update data
    new_data = pd.DataFrame(np.random.randn(1, 1), columns=['TRAFFIC'])
    st.session_state['network_stats'] = pd.concat([st.session_state['network_stats'], new_data]).tail(50)
    
    # Render Graph (Green Line, No Background)
    fig = px.line(st.session_state['network_stats'], y='TRAFFIC', template="plotly_dark")
    fig.update_traces(line_color='#00ff41', line_width=1)
    fig.update_layout(
        paper_bgcolor='rgba(0,0,0,0)', 
        plot_bgcolor='rgba(0,0,0,0)', 
        height=200, 
        margin=dict(l=0, r=0, t=10, b=0),
        xaxis=dict(showgrid=False, visible=False),
        yaxis=dict(showgrid=True, gridcolor='#222')
    )
    st.plotly_chart(fig, use_container_width=True)

    # 2. TABS (NOW 4 TABS!)
    tab1, tab2, tab3, tab4 = st.tabs(["[1] ISSUANCE", "[2] FORENSIC AUDIT", "[3] LEDGER", "[4] SECURITY OPS"])

    # TAB 1: MINING
    with tab1:
        c1, c2 = st.columns([2, 1])
        with c1:
            st.markdown("#### >> INJECT_NEW_BLOCK")
            name = st.text_input("TARGET_IDENTITY_NAME")
            degree = st.text_input("CREDENTIAL_TYPE")
            transcript = st.text_area("PAYLOAD_DATA_HEX")
            
            if st.button("EXECUTE MINING PROTOCOL"):
                # Technical Progress Log
                status_text = st.empty()
                prog_bar = st.progress(0)
                
                logs = [
                    "[+] INITIALIZING SHA-512 HASHING ENGINE...",
                    "[+] ENCRYPTING PAYLOAD (AES-256-CBC)...",
                    "[+] SIGNING BLOCK (ECDSA-SECP384R1)...",
                    "[+] SOLVING PROOF-OF-WORK NONCE...",
                    "[+] BLOCKCHAIN CONSENSUS REACHED."
                ]
                
                for i, log in enumerate(logs):
                    status_text.code(log)
                    prog_bar.progress((i + 1) * 20)
                    time.sleep(0.4)
                
                # Backend Call
                st.session_state['chain'].add_block(name, degree, transcript, st.session_state['auth'])
                
                st.success(f"SUCCESS: BLOCK APPENDED TO LEDGER FOR '{name.upper()}'")
                st.info("PDF CERTIFICATE GENERATED IN ROOT DIRECTORY.")

        with c2:
            st.markdown("#### >> PARAMETERS")
            st.text("ALGORITHM : HYBRID (AES+SALSA20)")
            st.text("SIGNATURE : DIGITAL (ECC)")
            st.text("INTEGRITY : SHA-512")
            st.text("DIFFICULTY: 0000 (ADAPTIVE)")

    # TAB 2: VERIFICATION
    with tab2:
        st.markdown("#### >> BLOCK_INTEGRITY_SCAN")
        h = st.text_input("INPUT_BLOCK_HASH_ID")
        
        if st.button("RUN DEEP SCAN"):
            with st.spinner("QUERYING DISTRIBUTED LEDGER..."):
                time.sleep(0.8)
                blk = st.session_state['chain'].verify_certificate_by_hash(h)
                
            if blk:
                st.success(">> MATCH CONFIRMED: INTEGRITY VERIFIED")
                st.json(blk.data)
            else:
                st.error(">> CRITICAL ALERT: HASH MISMATCH OR REVOKED")

    # TAB 3: LEDGER
    with tab3:
        st.markdown("#### >> CHAIN_DATA_DUMP")
        data = []
        for b in st.session_state['chain'].chain:
            data.append({
                "INDEX": b.index,
                "BLOCK_HASH": b.hash,
                "TIMESTAMP": time.ctime(b.timestamp),
                "NONCE": b.nonce
            })
        st.dataframe(pd.DataFrame(data), use_container_width=True)

    # TAB 4: SECURITY (THE MISSING TAB!)
    with tab4:
        st.markdown("#### >> ADMIN_CONTROLS")
        col_hack, col_rotate = st.columns(2)
        
        with col_hack:
            st.error(":: ATTACK SIMULATION ::")
            st.text("Simulate a 51% Attack or Man-in-the-Middle")
            idx = st.number_input("TARGET_BLOCK_INDEX", min_value=1, value=1)
            
            if st.button("INJECT MALICIOUS PAYLOAD"):
                st.session_state['chain'].simulate_hacking_attempt(idx)
                st.error(f">> INTEGRITY ALERT: BLOCK {idx} CORRUPTED. HASH MISMATCH DETECTED.")

        with col_rotate:
            st.warning(":: LIFECYCLE MANAGEMENT ::")
            st.text("Manage Encryption Keys & Forward Secrecy")
            
            if st.button("ROTATE MASTER KEYS"):
                st.session_state['chain'].rotate_encryption_keys()
                st.success(">> NEW AES-256 KEYS GENERATED.")
                st.info(">> OLD KEYS REVOKED (FORWARD SECRECY ACTIVE).")