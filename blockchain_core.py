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

# Import your advanced crypto tools
from crypto_utils import ElGamal, StreamCipher, KeyLifecycleManager

# --- LAB 6: AUTHENTICATION ---
class AuthSystem:
    def __init__(self):
        self.users = {} 

    def register(self, username, password):
        # Simulation of Salted Hash Registration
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
            
            # Verify Hash
            new_key = hashlib.pbkdf2_hmac('sha512', password.encode(), salt, 200000).hex()
            
            if new_key == stored_key:
                return True
        return False

# --- LAB 7: BLOCKCHAIN STRUCTURE ---
class Block:
    def __init__(self, index, timestamp, data, previous_hash, nonce=0):
        self.index = index
        self.timestamp = timestamp
        self.data = data
        self.previous_hash = previous_hash
        self.nonce = nonce
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        # Create a giant string of all block data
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
        
        # --- KEY LIFECYCLE INTEGRATION ---
        self.key_manager = KeyLifecycleManager()
        self.key_id = "master_degree_key"
        self.aes_key = self.key_manager.generate_and_store_key(self.key_id, algorithm="AES")
        
        self.iv = os.urandom(16)
        self.elgamal = ElGamal()
        self.enc_aes_key = self.elgamal.encrypt_key(int.from_bytes(self.aes_key, 'big'))
        
        # Load from disk if available, else create genesis
        self.load_chain_from_disk()

    def create_genesis_block(self):
        return Block(0, time.time(), "Genesis Block", "0")

    def save_chain_to_disk(self):
        """Saves the blockchain to a JSON file (Persistence)."""
        chain_data = []
        for block in self.chain:
            # We must convert the Block object to a dictionary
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
                        # Reconstruct Block Object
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

    # --- REVOCATION & HACKER SIMULATION ---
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
        nonce = os.urandom(8) # PyCryptodome nonce
        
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
        
        # SAVE TO DISK IMMEDIATELY
        self.save_chain_to_disk()
        
        # --- PDF GENERATION CALL ---
        self.generate_certificate_pdf(student_name, degree, new_block.hash, signature.hex())

   # --- UPGRADED: PREMIUM CERTIFICATE GENERATOR ---
    def generate_certificate_pdf(self, name, degree, block_hash, signature):
        try:
            pdf = FPDF(orientation='L', unit='mm', format='A4')
            pdf.add_page()
            
            # --- COLORS & DIMENSIONS ---
            navy_blue = (0, 51, 102)
            gold_color = (218, 165, 32)
            width = 297
            height = 210
            
            # 1. ORNAMENTAL BORDERS
            # Outer Thick Border (Navy)
            pdf.set_draw_color(*navy_blue)
            pdf.set_line_width(3)
            pdf.rect(5, 5, width-10, height-10)
            
            # Inner Thin Border (Gold)
            pdf.set_draw_color(*gold_color)
            pdf.set_line_width(1)
            pdf.rect(8, 8, width-16, height-16)
            
            # 2. UNIVERSITY HEADER
            # Logo (tries to load 'logo.png' if it exists)
            if os.path.exists("logo.png"):
                pdf.image("logo.png", x=20, y=20, w=30)
            
            pdf.ln(15)
            pdf.set_font("Times", 'B', 36)
            pdf.set_text_color(*navy_blue)
            pdf.cell(0, 15, "COMSATS University Islamabad", ln=True, align='C')
            
            pdf.set_font("Arial", 'B', 12)
            pdf.set_text_color(*gold_color)
            pdf.cell(0, 10, "EXCELLENCE IN EDUCATION - SECURED BY BLOCKCHAIN", ln=True, align='C')
            pdf.ln(15)
            
            # 3. MAIN BODY
            pdf.set_text_color(0, 0, 0)
            pdf.set_font("Times", 'I', 18)
            pdf.cell(0, 10, "This is to officially certify that", ln=True, align='C')
            pdf.ln(5)
            
            # Student Name (Large & Bold)
            pdf.set_font("Helvetica", 'B', 40)
            pdf.set_text_color(40, 40, 40) # Dark Grey
            pdf.cell(0, 20, name.upper(), ln=True, align='C')
            
            # Decorative Line under name
            pdf.set_draw_color(150, 150, 150)
            pdf.set_line_width(0.5)
            pdf.line(70, pdf.get_y(), 227, pdf.get_y())
            pdf.ln(8)

            pdf.set_font("Times", '', 16)
            pdf.set_text_color(0, 0, 0)
            pdf.cell(0, 10, "Has successfully fulfilled all requirements for the degree of", ln=True, align='C')
            
            # Degree Title (Navy Blue)
            pdf.set_font("Times", 'B', 28)
            pdf.set_text_color(*navy_blue)
            pdf.cell(0, 18, degree, ln=True, align='C')
            
            pdf.set_font("Arial", '', 12)
            pdf.set_text_color(0, 0, 0)
            pdf.cell(0, 10, f"Issued on: {time.strftime('%B %d, %Y')}", ln=True, align='C')
            
            # 4. FOOTER & VALIDATION
            # Move to bottom section
            pdf.set_y(150)
            
            # QR Code (Bottom Left)
            qr = qrcode.make(block_hash)
            qr.save("temp_qr.png")
            pdf.image("temp_qr.png", x=25, y=145, w=35)
            
            # Verification Text (Next to QR)
            pdf.set_xy(65, 150)
            pdf.set_font("Arial", 'B', 10)
            pdf.cell(0, 5, "DIGITAL VERIFICATION:", ln=True)
            pdf.set_font("Courier", size=7)
            pdf.set_text_color(80, 80, 80)
            pdf.set_x(65)
            # Split hash into two lines to fit
            pdf.multi_cell(110, 4, f"Hash ID: {block_hash}\nSig: {signature[:60]}...")
            
            # 5. SIGNATURES (Bottom Right)
            pdf.set_draw_color(0, 0, 0)
            pdf.set_line_width(0.5)
            
            # Dean Signature Line
            pdf.line(210, 160, 270, 160)
            pdf.set_xy(210, 162)
            pdf.set_font("Times", 'I', 12)
            pdf.set_text_color(0, 0, 0)
            pdf.cell(60, 5, "Dean of Faculty", align='C')
            
            # Registrar Signature Line
            pdf.line(210, 180, 270, 180)
            pdf.set_xy(210, 182)
            pdf.cell(60, 5, "University Registrar", align='C')

            # 6. OUTPUT
            filename = f"{name.replace(' ', '_')}_Degree.pdf"
            pdf.output(filename)
            print(f" >> [SUCCESS] Generated Premium Certificate: {filename}")
            
            # Cleanup
            if os.path.exists("temp_qr.png"):
                os.remove("temp_qr.png")
            
        except Exception as e:
            print(f" >> [Error] PDF Generation Failed: {e}")