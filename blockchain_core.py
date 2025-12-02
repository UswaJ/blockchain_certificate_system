# blockchain_core.py
# Nisha Shakoor
# Do not change function names!

from crypto_utils import ElGamal, StreamCipher

import os
import hashlib
import base64

class AuthSystem:
    def __init__(self):
        self.users = {}   # Dictionary to store username → {salt, hash}

    def register(self, username, password):
        # Check if username already exists
        if username in self.users:
            return False, "Username already exists"

        # Create a random 16-byte salt
        salt = os.urandom(16)

        # Convert password to bytes
        password_bytes = password.encode()

        # Hash the password using PBKDF2-HMAC-SHA256
        hash_bytes = hashlib.pbkdf2_hmac(
            "sha256",       # Algorithm
            password_bytes, # Password in bytes
            salt,           # Random salt
            100000          # Number of iterations
        )

        # Convert salt and hash to base64 strings (easy to store)
        salt_b64 = base64.b64encode(salt).decode()
        hash_b64 = base64.b64encode(hash_bytes).decode()

        # Save user data
        self.users[username] = {
            "salt": salt_b64,
            "hash": hash_b64
        }

        return True, "User registered successfully"


    def login(self, username, password):
        # Verify PBKDF2 logic
        pass 

class Block:
    def __init__(self, index, timestamp, data, previous_hash, nonce=0):
        self.index = index
        self.timestamp = timestamp
        self.data = data
        self.previous_hash = previous_hash
        self.nonce = nonce
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        # Implement SHA-512
        pass 

    def mine_block(self, difficulty):
        # Implement Proof of Work loop
        pass

class SecureBlockchain:
    def __init__(self):
        self.chain = []
        self.difficulty = 3
        self.aes_key = None # Set this
        self.elgamal = None # Set this
        self.enc_aes_key = None # Set this

    def create_genesis_block(self):
        pass 

    def encrypt_degree_aes(self, plaintext):
        pass # Return encrypted bytes

    def decrypt_degree_aes(self, ciphertext):
        pass # Return decrypted string

    def add_block(self, student_name, degree, transcript, authority):
        # 1. Encrypt Transcript (StreamCipher)
        # 2. Encrypt Degree (AES)
        # 3. Sign Data (authority.sign_data)
        # 4. Create & Mine Block
        # 5. Generate PDF
        pass 

    def generate_certificate_pdf(self, name, degree, block_hash, signature):
        # Use FPDF here
        pass