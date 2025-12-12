import streamlit as st
import time
import pandas as pd
from blockchain_core import AuthSystem, SecureBlockchain
from crypto_utils import UniversityAuthority, KeyDistributionCenter

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="CertChain Enterprise Node",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- CUSTOM TERMINAL CSS ---
st.markdown("""
<style>
    /* Force Terminal Look */
    .stApp {
        background-color: #0c0c0c;
        color: #00ff41;
        font-family: 'Courier New', monospace;
    }
    
    /* Inputs */
    .stTextInput > div > div > input, .stTextArea > div > div > textarea {
        background-color: #000000;
        color: #00ff41;
        border: 1px solid #333;
        font-family: 'Courier New', monospace;
    }
    
    /* Buttons */
    .stButton > button {
        background-color: #111;
        color: #00ff41;
        border: 1px solid #00ff41;
        border-radius: 0px;
        text-transform: uppercase;
        font-family: 'Courier New', monospace;
        letter-spacing: 2px;
    }
    .stButton > button:hover {
        background-color: #00ff41;
        color: #000;
        border: 1px solid #00ff41;
    }
    
    /* Metrics */
    div[data-testid="stMetricValue"] {
        color: #00ff41;
        font-family: 'Courier New', monospace;
    }
    
    /* Hide Streamlit Decorations */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# --- INITIALIZE SYSTEM ---
if 'chain' not in st.session_state:
    cui_auth = UniversityAuthority("CUI Islamabad")
    chain = SecureBlockchain()
    st.session_state['chain'] = chain
    st.session_state['auth'] = cui_auth
    st.session_state['logged_in'] = False

# --- SIDEBAR: SYSTEM STATUS ---
st.sidebar.markdown("### SYSTEM_STATUS")
st.sidebar.markdown("---")
if st.session_state['logged_in']:
    col1, col2 = st.sidebar.columns(2)
    col1.metric("DIFFICULTY", "3")
    col2.metric("LATENCY", "24ms")
    
    st.sidebar.text(f"[+] NETWORK: ONLINE")
    st.sidebar.text(f"[+] BLOCKS : {len(st.session_state['chain'].chain)}")
    st.sidebar.text(f"[+] KEY_ID : ...{st.session_state['chain'].key_id[-6:]}")
    st.sidebar.text(f"[+] CRYPTO : AES-256")

    st.sidebar.markdown("---")
    if st.sidebar.button("TERMINATE SESSION"):
        st.session_state['logged_in'] = False
        st.rerun()
else:
    st.sidebar.text("[!] STATUS: OFFLINE")

# --- LOGIN SCREEN ---
if not st.session_state['logged_in']:
    st.markdown("<br><br><br>", unsafe_allow_html=True)
    st.markdown("<h1 style='text-align: center;'>CERTCHAIN ENTERPRISE</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; letter-spacing: 3px;'>SECURE REGISTRY V.1.0</p>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1,2,1])
    with col2:
        with st.form("login_form"):
            user = st.text_input("USERNAME")
            pwd = st.text_input("PASSWORD", type="password")
            submit = st.form_submit_button("AUTHENTICATE")
            
            if submit:
                auth = AuthSystem()
                auth.register("admin", "pass")
                if auth.login(user, pwd):
                    st.session_state['logged_in'] = True
                    st.rerun()
                else:
                    st.error(">> ACCESS DENIED")

# --- MAIN CONSOLE ---
else:
    # Metrics
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("BLOCK HEIGHT", len(st.session_state['chain'].chain))
    m2.metric("MEMPOOL", "0")
    m3.metric("NET TYPE", "MAINNET")
    m4.metric("CONSENSUS", "POW-SHA512")
    
    st.markdown("---")

    # Tabs
    tab1, tab2, tab3, tab4 = st.tabs(["ISSUANCE", "VERIFICATION", "LEDGER", "SECURITY"])

    # TAB 1: ISSUANCE
    with tab1:
        st.markdown("### :: NEW TRANSACTION ::")
        c1, c2 = st.columns([2, 1])
        with c1:
            name = st.text_input("TARGET IDENTITY (NAME)")
            degree = st.text_input("CREDENTIAL TYPE (DEGREE)")
            transcript = st.text_area("DATA PAYLOAD (TRANSCRIPT)")
        
        with c2:
            st.markdown("#### PARAMETERS")
            st.text(">> ALGO: AES-256-CBC")
            st.text(">> SIGN: ECDSA-SECP384R1")
            st.text(">> HASH: SHA-512")
            st.markdown("<br>", unsafe_allow_html=True)
            if st.button("EXECUTE MINING"):
                with st.status("PROCESSING TRANSACTION...", expanded=True) as status:
                    st.write(">> ENCRYPTING PAYLOAD...")
                    time.sleep(0.5)
                    st.write(">> SIGNING DATA...")
                    time.sleep(0.5)
                    st.write(">> CALCULATING NONCE (POW)...")
                    st.session_state['chain'].add_block(name, degree, transcript, st.session_state['auth'])
                    status.update(label="CONFIRMED", state="complete")
                
                last_block = st.session_state['chain'].chain[-1]
                st.success(f">> BLOCK APPENDED: {last_block.hash[:20]}...")

    # TAB 2: VERIFICATION
    with tab2:
        st.markdown("### :: FORENSIC AUDIT ::")
        search_hash = st.text_input("ENTER BLOCK HASH ID")
        
        if st.button("RUN INTEGRITY CHECK"):
            block = st.session_state['chain'].verify_certificate_by_hash(search_hash)
            if block:
                st.success(">> MATCH FOUND: VALID SIGNATURE")
                
                # Decrypt Data
                try:
                    dec_degree = st.session_state['chain'].decrypt_degree_aes(bytes.fromhex(block.data['enc_degree']))
                    st.code(f"""
    [DECRYPTED PAYLOAD]
    ===================
    ISSUER     : {block.data['issuer']}
    DEGREE     : {dec_degree}
    TIMESTAMP  : {time.ctime(block.timestamp)}
    INDEX      : {block.index}
                    """)
                except:
                    st.warning(">> DECRYPTION FAILED (KEY ROTATION DETECTED)")
            else:
                st.error(">> CRITICAL FAILURE: HASH MISMATCH OR REVOKED")

    # TAB 3: LEDGER
    with tab3:
        st.markdown("### :: IMMUTABLE LEDGER ::")
        data = []
        for b in st.session_state['chain'].chain:
            data.append({
                "INDEX": b.index,
                "HASH": b.hash[:20] + "...",
                "PREV_HASH": b.previous_hash[:20] + "...",
                "TIMESTAMP": time.ctime(b.timestamp)
            })
        df = pd.DataFrame(data)
        st.dataframe(df, use_container_width=True)

    # TAB 4: SECURITY
    with tab4:
        st.markdown("### :: ADMIN CONTROLS ::")
        
        c1, c2 = st.columns(2)
        with c1:
            st.markdown("#### ATTACK SIMULATION")
            idx = st.number_input("TARGET BLOCK INDEX", min_value=1, value=1)
            if st.button("INJECT MALICIOUS DATA"):
                st.session_state['chain'].simulate_hacking_attempt(idx)
                st.error(f">> INTEGRITY ALERT: BLOCK {idx} CORRUPTED")

        with c2:
            st.markdown("#### LIFECYCLE MANAGEMENT")
            if st.button("ROTATE MASTER KEYS"):
                st.session_state['chain'].rotate_encryption_keys()
                st.info(">> NEW KEYS GENERATED")