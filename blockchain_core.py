# blockchain_core.py
# Nisha Shakoor

from crypto_utils import ElGamal, StreamCipher
from datetime import datetime
import os
import hashlib
import base64
import json


class AuthSystem:
    def __init__(self):
        self.users = {}   
    def register(self, username, password):
        if username in self.users:
            return False, "Username already exists"

        salt = os.urandom(16)

        
        password_bytes = password.encode()
        hash_bytes = hashlib.pbkdf2_hmac(
            "sha256",       
            password_bytes, 
            salt,           
            100000         
        )

        salt_b64 = base64.b64encode(salt).decode()
        hash_b64 = base64.b64encode(hash_bytes).decode()

        self.users[username] = {
            "salt": salt_b64,
            "hash": hash_b64
        }

        return True, "User registered successfully"

    def login(self, username, password):
       if username not in self.users:
         return False, "Invalid username"

       stored_salt = base64.b64decode(self.users[username]["salt"])
       stored_hash = base64.b64decode(self.users[username]["hash"])

       entered_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        stored_salt,
        100000
    )

       if entered_hash == stored_hash:
        return True, "Login successful"
       else:
          return False, "Incorrect password"


class Block:
    def __init__(self, index, timestamp, data, previous_hash, nonce=0):
        self.index = index
        self.timestamp = timestamp
        self.data = data
        self.previous_hash = previous_hash
        self.nonce = nonce
        self.hash = self.calculate_hash()
    def calculate_hash(self):
        block_string = json.dumps({
            "index": self.index,
            "timestamp": self.timestamp,
            "data": self.data,
            "previous_hash": self.previous_hash,
            "nonce": self.nonce
        }, sort_keys=True).encode()

        return hashlib.sha512(block_string).hexdigest()

    def mine_block(self, difficulty):
        target = "0" * difficulty
        while True:
            self.hash = self.calculate_hash()
            if self.hash.startswith(target):
                break
            self.nonce += 1


from crypto_utils import ElGamal, StreamCipher, KeyLifecycleManager  # Add KeyLifecycleManager here!

class SecureBlockchain:
    def __init__(self):
        self.chain = [self.create_genesis_block()]
        self.difficulty = 3
        
        # --- KEY LIFECYCLE INTEGRATION ---
        self.key_manager = KeyLifecycleManager()
        self.key_id = "master_degree_key"
        
        # 1. Generate Key via Manager (Instead of os.urandom directly)
        self.aes_key = self.key_manager.generate_and_store_key(self.key_id, algorithm="AES")
        
        self.iv = os.urandom(16)
        self.elgamal = ElGamal()
        self.enc_aes_key = self.elgamal.encrypt_key(int.from_bytes(self.aes_key, 'big'))

    def rotate_encryption_keys(self):
        # 2. Key Rotation Feature
        print(" >> [System] Triggering Security Key Rotation Protocol...")
        self.aes_key = self.key_manager.rotate_key(self.key_id)
        self.enc_aes_key = self.elgamal.encrypt_key(int.from_bytes(self.aes_key, 'big'))

    def create_genesis_block(self):
        return Block(0, time.time(), "Genesis Block", "0")

    def encrypt_degree_aes(self, plaintext):
        padder = sym_padding.PKCS7(128).padder()
        padded_data = padder.update(plaintext.encode()) + padder.finalize()
        cipher = Cipher(algorithms.AES(self.aes_key), modes.CBC(self.iv), backend=default_backend())
        encryptor = cipher.encryptor()
        return encryptor.update(padded_data) + encryptor.finalize()

    def decrypt_degree_aes(self, ciphertext):
        cipher = Cipher(algorithms.AES(self.aes_key), modes.CBC(self.iv), backend=default_backend())
        decryptor = cipher.decryptor()
        padded_data = decryptor.update(ciphertext) + decryptor.finalize()
        unpadder = sym_padding.PKCS7(128).unpadder()
        return (unpadder.update(padded_data) + unpadder.finalize()).decode()

    def verify_certificate_by_hash(self, target_hash):
        print(f"\n[System] Searching Ledger for Certificate ID: {target_hash}...")
        
        for block in self.chain:
            if block.hash == target_hash:
                print(" >> MATCH FOUND! Certificate is AUTHENTIC.")
                return block
        
        print(" >> WARNING: No match found. This certificate might be FAKE.")
        return None
    

    def revoke_certificate(self, target_hash):
        print(f" >> [System] REVOKING Certificate: {target_hash}...")
    
        if not hasattr(self, 'revocation_list'):
            self.revocation_list = []
        
        self.revocation_list.append(target_hash)
        print(" >> Revocation Complete. This certificate is now INVALID.")

    def simulate_hacking_attempt(self, block_index):
        print(f"\n[!!!] SIMULATING CYBER ATTACK ON BLOCK {block_index}...")
        if block_index < len(self.chain):
        
            target_block = self.chain[block_index]
            print(f" >> ORIGINAL HASH: {target_block.hash}")
            
            target_block.data['enc_transcript'] = "HACKED_DATA"
            
            print(" >> DATA CORRUPTED. Recalculating Chain Validity...")
            self.validate_chain()

    def validate_chain(self):
        for i in range(1, len(self.chain)):
            current = self.chain[i]
            previous = self.chain[i-1]
            
           
            recalc_hash = current.calculate_hash()
            
            if current.previous_hash != previous.hash:
                print(f" >> CRITICAL ALERT: Block {i} is INVALID! Previous Hash Mismatch.")
                return False
                
        print(" >> System Integrity Check: PASSED (Blockchain is Healthy).")
        return True

    def verify_certificate_by_hash(self, target_hash):
        if hasattr(self, 'revocation_list') and target_hash in self.revocation_list:
            print(" >> [ALERT] This Certificate exists but has been REVOKED by the University.")
            return None

        print(f"\n[System] Searching Ledger for Certificate ID: {target_hash}...")
        for block in self.chain:
            if block.hash == target_hash:
                print(" >> MATCH FOUND! Certificate is AUTHENTIC.")
                return block
        
        print(" >> WARNING: No match found. This certificate might be FAKE.")
        return None
   
    def add_block(self, student_name, degree, transcript, authority):
        nonce = os.urandom(8)
        enc_transcript = StreamCipher.encrypt(transcript, self.aes_key, nonce)
        enc_degree = self.encrypt_degree_aes(degree)
        
        data_to_sign = f"{student_name}{degree}".encode()
        signature = authority.sign_data(data_to_sign)

        block_data = {
            "student_id": hashlib.sha256(student_name.encode()).hexdigest(),
            "enc_degree": enc_degree.hex(),
            "enc_transcript": enc_transcript.hex(),
            "stream_nonce": nonce.hex(),
            "signature": signature.hex(),
            "issuer": authority.name
        }

        prev_block = self.chain[-1]
        new_block = Block(len(self.chain), time.time(), block_data, prev_block.hash)
        print(f"Mining block for {student_name}...")
        new_block.mine_block(self.difficulty)
        self.chain.append(new_block)
        
        self.generate_certificate_pdf(student_name, degree, new_block.hash, signature.hex())

    def generate_certificate_pdf(self, name, degree, block_hash, signature):
        pdf = FPDF(orientation='L', unit='mm', format='A4')
        pdf.add_page()
        pdf.set_font("Arial", 'B', 30)
        pdf.cell(0, 20, "COMSATS University", ln=True, align='C')
        pdf.set_font("Arial", size=15)
        pdf.cell(0, 20, f"Certified: {name}", ln=True, align='C')
        pdf.ln(20)
        pdf.set_font("Courier", size=8)
        pdf.cell(0, 10, f"Blockchain SHA-512: {block_hash[:60]}...", ln=True, align='C')
        
        qr = qrcode.make(block_hash)
        qr.save("qr_complex.png")
        pdf.image("qr_complex.png", x=240, y=150, w=30)
        pdf.output(f"{name.replace(' ','_')}_Cert.pdf")
        print(f" >> PDF Generated: {name}_Cert.pdf")