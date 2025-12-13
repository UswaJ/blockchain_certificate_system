# blockchain_core.py
# Nisha Shakoor

import hashlib
import time
import os
import json
import qrcode
from fpdf import FPDF
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding as sym_padding
from cryptography.hazmat.backends import default_backend

from crypto_utils import ElGamal, StreamCipher, KeyLifecycleManager

class AuthSystem:
    def __init__(self):
        self.users = {} 

    def register(self, username, password):
        salt = os.urandom(16)
        key = hashlib.pbkdf2_hmac('sha512', password.encode(), salt, 200000)
        self.users[username] = {
            'salt': salt.hex(),
            'key': key.hex()
        }
        print(f" [Auth] User '{username}' Registered securely.")

    def login(self, username, password):
        if username in self.users:
            salt = bytes.fromhex(self.users[username]['salt'])
            stored_key = self.users[username]['key']
            
            new_key = hashlib.pbkdf2_hmac('sha512', password.encode(), salt, 200000).hex()
            
            if new_key == stored_key:
                return True
        return False

class Block:
    def __init__(self, index, timestamp, data, previous_hash, nonce=0):
        self.index = index
        self.timestamp = timestamp
        self.data = data
        self.previous_hash = previous_hash
        self.nonce = nonce
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        block_string = json.dumps(self.data, sort_keys=True) + str(self.index) + str(self.timestamp) + str(self.previous_hash) + str(self.nonce)
        return hashlib.sha512(block_string.encode()).hexdigest()

    def mine_block(self, difficulty):
        target = "0" * difficulty
        while self.hash[:difficulty] != target:
            self.nonce += 1
            self.hash = self.calculate_hash()
        print(f" >> Block Mined! Hash: {self.hash}")

class SecureBlockchain:
    def __init__(self):
        self.chain = []
        self.difficulty = 3
        
        self.key_manager = KeyLifecycleManager()
        self.key_id = "master_degree_key"
        self.aes_key = self.key_manager.generate_and_store_key(self.key_id, algorithm="AES")
        
        self.iv = os.urandom(16)
        self.elgamal = ElGamal()
        self.enc_aes_key = self.elgamal.encrypt_key(int.from_bytes(self.aes_key, 'big'))
        
        self.load_chain_from_disk()

    def create_genesis_block(self):
        return Block(0, time.time(), "Genesis Block", "0")

    def save_chain_to_disk(self):
        """Saves the blockchain to a JSON file (Persistence)."""
        chain_data = []
        for block in self.chain:
            chain_data.append({
                "index": block.index,
                "timestamp": block.timestamp,
                "data": block.data,
                "previous_hash": block.previous_hash,
                "hash": block.hash,
                "nonce": block.nonce
            })
        
        try:
            with open("ledger.json", "w") as f:
                json.dump(chain_data, f, indent=4)
            print(" >> [System] Ledger Saved to 'ledger.json'.")
        except Exception as e:
            print(f" >> [Error] Saving Ledger Failed: {e}")

    def load_chain_from_disk(self):
        """Loads the blockchain from JSON if it exists."""
        if os.path.exists("ledger.json"):
            try:
                with open("ledger.json", "r") as f:
                    data = json.load(f)
                    self.chain = []
                    for b_data in data:
                        blk = Block(b_data['index'], b_data['timestamp'], b_data['data'], b_data['previous_hash'], b_data['nonce'])
                        blk.hash = b_data['hash']
                        self.chain.append(blk)
                print(" >> [System] Blockchain Loaded from Disk.")
            except Exception as e:
                print(f" >> [Warning] Could not load ledger: {e}")
                self.chain = [self.create_genesis_block()]
        else:
            self.chain = [self.create_genesis_block()]

    def rotate_encryption_keys(self):
        print(" >> [System] Triggering Security Key Rotation Protocol...")
        self.aes_key = self.key_manager.rotate_key(self.key_id)
        self.enc_aes_key = self.elgamal.encrypt_key(int.from_bytes(self.aes_key, 'big'))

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
            if current.previous_hash != previous.hash:
                print(f" >> CRITICAL ALERT: Block {i} is INVALID! Previous Hash Mismatch.")
                return False
        print(" >> System Integrity Check: PASSED (Blockchain is Healthy).")
        return True

    def verify_certificate_by_hash(self, target_hash):
        if hasattr(self, 'revocation_list') and target_hash in self.revocation_list:
            print(" >> [ALERT] This Certificate exists but has been REVOKED.")
            return None

        print(f"\n[System] Searching Ledger for Certificate ID: {target_hash}...")
        for block in self.chain:
            if block.hash == target_hash:
                print(" >> MATCH FOUND! Certificate is AUTHENTIC.")
                return block
        
        print(" >> WARNING: No match found.")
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
        
        self.save_chain_to_disk()
        self.generate_certificate_pdf(student_name, degree, new_block.hash, signature.hex())

    def generate_certificate_pdf(self, name, degree, block_hash, signature):
        try:
            pdf = FPDF(orientation='L', unit='mm', format='A4')
            pdf.add_page()
            pdf.set_draw_color(0, 51, 102) 
            pdf.set_line_width(3)
            pdf.rect(5, 5, 287, 200)
            
            pdf.set_draw_color(218, 165, 32)
            pdf.set_line_width(1)
            pdf.rect(8, 8, 281, 194)
            
            pdf.set_font("Arial", 'B', 30)
            pdf.ln(20)
            pdf.cell(0, 20, "COMSATS University Islamabad", ln=True, align='C')
            
            pdf.set_font("Arial", 'I', 14)
            pdf.set_text_color(100, 100, 100)
            pdf.cell(0, 10, "OFFICIAL BLOCKCHAIN CREDENTIAL", ln=True, align='C')
            
            pdf.ln(20)
            pdf.set_text_color(0, 0, 0)
            pdf.set_font("Arial", '', 18)
            pdf.cell(0, 10, "This is to certify that", ln=True, align='C')
            
            pdf.set_font("Arial", 'B', 40)
            pdf.set_text_color(0, 51, 102) # Navy Blue
            pdf.cell(0, 25, name, ln=True, align='C')
            
            pdf.set_text_color(0, 0, 0)
            pdf.set_font("Arial", '', 18)
            pdf.cell(0, 15, "has been awarded the degree of", ln=True, align='C')
            
            pdf.set_font("Arial", 'B', 25)
            pdf.cell(0, 15, degree, ln=True, align='C')
            
            pdf.set_y(150)
    
            qr = qrcode.make(block_hash)
            qr.save("temp_qr.png")
            pdf.image("temp_qr.png", x=230, y=145, w=35)
            
            pdf.set_xy(20, 160)
            pdf.set_font("Courier", size=8)
            pdf.set_text_color(80, 80, 80)
            pdf.multi_cell(180, 5, f"BLOCKCHAIN HASH:\n{block_hash}\n\nSIGNATURE:\n{signature[:60]}...")
            
            filename = f"{name.replace(' ', '_')}_Degree.pdf"
            pdf.output(filename)
            print(f" >> [SUCCESS] Generated Official PDF: {filename}")
            
            if os.path.exists("temp_qr.png"):
                os.remove("temp_qr.png")
                
        except Exception as e:
            print(f" >> [Error] PDF Generation Failed: {e}")