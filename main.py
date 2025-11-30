# main.py
# Execution Entry Point

from blockchain_core import AuthSystem, SecureBlockchain
from crypto_utils import UniversityAuthority, StreamCipher

if __name__ == "__main__":
    print("=== CERTCHAIN SKELETON LAUNCHED ===")
    
    # 1. Test Auth
    auth = AuthSystem()
    auth.register("admin", "pass")
    
    if auth.login("admin", "pass"):
        print("Logged in (Logic pending implementation)")
        
        # 2. Test Blockchain
        cui_auth = UniversityAuthority("CUI")
        chain = SecureBlockchain()
        
        # 3. Add Block
        chain.add_block("Student Name", "Degree Title", "Transcript Data", cui_auth)
        
        print("Block addition logic pending...")
    else:
        print("Login failed.")