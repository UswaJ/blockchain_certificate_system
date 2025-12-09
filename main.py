# main.py
# Execution Entry Point

from blockchain_core import AuthSystem, SecureBlockchain
from crypto_utils import UniversityAuthority, StreamCipher, KeyDistributionCenter

if __name__ == "__main__":
    print("=== CERTCHAIN ENTERPRISE LAUNCHING ===\n")
    
    # --- PHASE 1: KDC SETUP (Instructor Req) ---
    print("--- [1] INITIALIZING KEY DISTRIBUTION CENTER (KDC) ---")
    kdc = KeyDistributionCenter()
    kdc.register_node("Registrar_PC", b"secret_key_1")
    kdc.register_node("Blockchain_Node", b"secret_key_2")
    
    # Request Session Ticket
    ticket = kdc.request_session_ticket("Registrar_PC", "Blockchain_Node")
    if not ticket:
        print("KDC Failure.")
        exit()
    
    # --- PHASE 2: AUTH ---
    print("\n--- [2] REGISTRAR AUTHENTICATION ---")
    auth = AuthSystem()
    auth.register("admin", "pass")
    auth.login("admin", "pass")
    
    # --- PHASE 3: BLOCKCHAIN & LIFECYCLE ---
    print("\n--- [3] BLOCKCHAIN INITIALIZATION ---")
    cui_auth = UniversityAuthority("CUI")
    chain = SecureBlockchain()
    
    # Issue Certificate 1
    print("\n>> Issuing Certificate #1...")
    chain.add_block("Uswa Jamil", "BS Computer Science", "Transcript: A A", cui_auth)
    
    # DEMONSTRATE KEY ROTATION (Instructor Req)
    print("\n--- [4] SIMULATING KEY LIFECYCLE EVENT ---")
    chain.rotate_encryption_keys()
    
    # Issue Certificate 2 (With new key)
    print("\n>> Issuing Certificate #2 (With New Key)...")
    chain.add_block("Nisha Shakoor", "BS Software Engineering", "Transcript: A B", cui_auth)