import streamlit as st
import time
from blockchain_core import AuthSystem, SecureBlockchain
from crypto_utils import UniversityAuthority, KeyDistributionCenter

# --- PAGE CONFIG ---
st.set_page_config(page_title="CertChain Secure", page_icon="🔒", layout="wide")

# --- INITIALIZE SYSTEM (SESSION STATE) ---
if 'chain' not in st.session_state:
    # Initialize the Blockchain once
    cui_auth = UniversityAuthority("CUI Islamabad")
    chain = SecureBlockchain()
    # Auto-mine a sample
    chain.add_block("Uswa Jamil", "BS CS", "Sample Data", cui_auth)
    st.session_state['chain'] = chain
    st.session_state['auth'] = cui_auth
    st.session_state['logged_in'] = False

# --- SIDEBAR: SYSTEM LOGS ---
st.sidebar.title("🔒 System Status")
st.sidebar.success("● Network Active")
st.sidebar.info("Encryption: AES-256 + Salsa20")
st.sidebar.warning(f"Blocks Mined: {len(st.session_state['chain'].chain)}")

# --- LOGIN SCREEN ---
if not st.session_state['logged_in']:
    st.title("🛡️ CertChain Admin Access")
    user = st.text_input("Username")
    pwd = st.text_input("Password", type="password")
    if st.button("Login"):
        auth = AuthSystem()
        auth.register("admin", "pass") # Mock DB
        if auth.login(user, pwd):
            st.session_state['logged_in'] = True
            st.rerun()
        else:
            st.error("Invalid Credentials")

# --- MAIN DASHBOARD ---
else:
    # TABS FOR NAVIGATION
    tab1, tab2, tab3 = st.tabs(["📝 Issue Degree", "🔍 Verify Portal", "⚠️ Security Ops"])

    # TAB 1: ISSUE DEGREE
    with tab1:
        st.header("Issue New Credential")
        col1, col2 = st.columns(2)
        with col1:
            name = st.text_input("Student Name")
            degree = st.text_input("Degree Title")
        with col2:
            transcript = st.text_area("Transcript Data")
        
        if st.button("⛏️ Mine & Issue Certificate", type="primary"):
            with st.status("Processing Cryptography...", expanded=True) as status:
                st.write("1. Encrypting Data (AES-256)...")
                time.sleep(0.5)
                st.write("2. Signing with ECDSA...")
                time.sleep(0.5)
                st.write("3. Mining Block (PoW)...")
                st.session_state['chain'].add_block(name, degree, transcript, st.session_state['auth'])
                status.update(label="Block Mined Successfully!", state="complete", expanded=False)
            
            st.success(f"Certificate Issued! Hash: {st.session_state['chain'].chain[-1].hash}")
            st.balloons()

    # TAB 2: VERIFICATION
    with tab2:
        st.header("Public Verification Ledger")
        search_hash = st.text_input("Enter Certificate Hash ID to Verify")
        
        if st.button("Verify Credential"):
            block = st.session_state['chain'].verify_certificate_by_hash(search_hash)
            if block:
                st.success("✅ CERTIFICATE VERIFIED & AUTHENTIC")
                st.json({
                    "Student": "Hidden (Privacy)",
                    "Issuer": block.data['issuer'],
                    "Timestamp": time.ctime(block.timestamp),
                    "Block Index": block.index
                })
            else:
                st.error("❌ INVALID / REVOKED / FAKE CERTIFICATE")

    # TAB 3: HACKER MODE
    with tab3:
        st.header("Security & Penetration Testing")
        
        col_hack, col_rotate = st.columns(2)
        
        with col_hack:
            st.subheader("🔴 Simulate Cyber Attack")
            block_idx = st.number_input("Block Index to Corrupt", min_value=0, value=1)
            if st.button("Inject Malicious Data"):
                st.session_state['chain'].simulate_hacking_attempt(block_idx)
                st.error(f"ATTACK EXECUTED ON BLOCK {block_idx}")

        with col_rotate:
            st.subheader("🟡 Key Lifecycle")
            if st.button("Rotate Encryption Keys"):
                st.session_state['chain'].rotate_encryption_keys()
                st.info("Keys Rotated Successfully.")

    # LOGOUT
    if st.sidebar.button("Logout"):
        st.session_state['logged_in'] = False
        st.rerun()
