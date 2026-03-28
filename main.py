# main.py
# Execution Entry Point

import time
from blockchain_core import AuthSystem, SecureBlockchain
from crypto_utils import UniversityAuthority, KeyDistributionCenter, StreamCipher

# --- HELPER FUNCTION: VERIFICATION PORTAL ---
def run_verification_portal(chain):
    print("\n---------------------------------------")
    print("   CERTIFICATE VERIFICATION PORTAL     ")
    print("---------------------------------------")
    cert_id = input(" >> Please enter the Certificate Hash ID (from the PDF): ").strip()
    
    # 1. Search Blockchain
    block = chain.verify_certificate_by_hash(cert_id)
    
    if block:
        print("\n=== [ACCESS GRANTED] CREDENTIALS FOUND ===")
        try:
            # 2. Decrypt Degree (AES-256)
            # In a real system, we would fetch the specific key ID for this block.
            # Here, we use the active key for simulation purposes.
            dec_degree = chain.decrypt_degree_aes(bytes.fromhex(block.data['enc_degree']))
            
            # 3. Decrypt Transcript (Salsa20)
            nonce = bytes.fromhex(block.data['stream_nonce'])
            ciphertext = bytes.fromhex(block.data['enc_transcript'])
            # Salsa20 decrypt is identical to encrypt (XOR operation)
            dec_transcript = StreamCipher.decrypt(ciphertext, chain.aes_key, nonce)
            
            # 4. Display Authenticated Data
            print(f"  Student Name:  [HIDDEN IN HASH]") # Name is hashed in ID, but degree/transcript are encrypted
            print(f"  Degree Title:  {dec_degree}")
            print(f"  Transcript:    {dec_transcript}")
            print(f"  Issuer Authority: {block.data['issuer']}")
            print(f"  Date Issued:   {time.ctime(block.timestamp)}")
            print(f"  Block Index:   {block.index}")
            print("==========================================")
        except Exception as e:
            print(f" [ERROR] Decryption Failed: {e}")
            print(" (This usually happens if keys were rotated or data was tampered with.)")

# --- MAIN EXECUTION ---
if __name__ == "__main__":
    print("=== CERTCHAIN ENTERPRISE SYSTEM LAUNCHING ===\n")
    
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
    
    # --- PHASE 2: AUTHENTICATION ---
    print("\n--- [2] REGISTRAR AUTHENTICATION ---")
    auth = AuthSystem()
    auth.register("admin", "pass") # Default credentials
    
    if auth.login("admin", "pass"):
        print(" >> Login Successful. Secure Channel Established.")
        
        # --- PHASE 3: SYSTEM INITIALIZATION ---
        print("\n--- [3] BLOCKCHAIN & AUTHORITY SETUP ---")
        cui_auth = UniversityAuthority("CUI Islamabad")
        chain = SecureBlockchain()
        
        # Auto-Issue a sample certificate so you have something to demo immediately
        #print("\n >> [AUTO] Mining Sample Certificate for Demo...")
        # chain.add_block("Uswa Jamil", "BS Computer Science", "Grades: A A B+", cui_auth)
        #sample_hash = chain.chain[-1].hash
        #print(f" >> [TIP] Copy this Hash for testing: {sample_hash}")

        # --- PHASE 4: INTERACTIVE DASHBOARD ---
        while True:
            print("\n" + "="*40)
            print("      REGISTRAR CONTROL PANEL")
            print("="*40)
            print(" 1. Issue New Certificate")
            print(" 2. Verify Certificate (Public Portal)")
            print(" 3. Revoke Certificate (Admin Only)")
            print(" 4. Rotate Security Keys (Lifecycle Event)")
            print(" 5. Simulate Cyber Attack (Tamper Test)")
            print(" 6. Exit")
            print("-" * 40)
            
            choice = input(" Select Action [1-6]: ")
            
            if choice == '1':
                name = input(" Enter Student Name: ")
                degree = input(" Enter Degree Title: ")
                transcript = input(" Enter Transcript Data: ")
                chain.add_block(name, degree, transcript, cui_auth)
                
            elif choice == '2':
                run_verification_portal(chain)
                
            elif choice == '3':
                h = input(" Enter Certificate Hash to REVOKE: ")
                chain.revoke_certificate(h)
                
            elif choice == '4':
                chain.rotate_encryption_keys()
                
            elif choice == '5':
                idx = int(input(" Enter Block Index to Corrupt (e.g., 1): "))
                chain.simulate_hacking_attempt(idx)
                
            elif choice == '6':
                print(" >> Saving Ledger... Exiting.")
                break
            else:
                print(" Invalid Option.")
                
    else:
        print("Access Denied.")