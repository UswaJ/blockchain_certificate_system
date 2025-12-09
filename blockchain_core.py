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


class SecureBlockchain:
    def __init__(self):
        self.chain = []
        self.difficulty = 3
        self.aes_key = None # Set this
        self.elgamal = None # Set this
        self.enc_aes_key = None # Set this

    def create_genesis_block(self):
      from datetime import datetime
      genesis = Block(0, str(datetime.now()), "Genesis Block", "0")
      genesis.mine_block(self.difficulty)
      self.chain.append(genesis)


    def encrypt_degree_aes(self, plaintext):
      nonce = os.urandom(16)
      ciphertext = StreamCipher.encrypt(plaintext.encode(), self.aes_key, nonce)
      return nonce + ciphertext

    def decrypt_degree_aes(self, ciphertext):
      nonce = ciphertext[:16]
      data = ciphertext[16:]
      return StreamCipher.decrypt(data, self.aes_key, nonce)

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
    enc_transcript = StreamCipher.encrypt(transcript.encode(), self.aes_key, os.urandom(16))
    enc_degree = self.encrypt_degree_aes(degree)
    signature = authority.sign_data(student_name.encode() + degree.encode())

    data = {
        "student": student_name,
        "degree": enc_degree.hex(),
        "transcript": enc_transcript.hex(),
        "signature": signature.hex()
    }

    index = len(self.chain)
    previous_hash = self.chain[-1].hash if self.chain else "0"

    block = Block(index, str(datetime.now()), data, previous_hash)
    block.mine_block(self.difficulty)
    self.chain.append(block)

    self.generate_certificate_pdf(student_name, degree, block.hash, signature)
    return block

def generate_certificate_pdf(self, name, degree, block_hash, signature):
    filename = f"{name}_certificate.txt"
    with open(filename, "w") as f:
        f.write("----- CERTIFICATE -----\n")
        f.write(f"Student: {name}\n")
        f.write(f"Degree: {degree}\n")
        f.write(f"Block Hash: {block_hash}\n")
        f.write(f"Signature: {signature}\n")
        f.write("-----------------------\n")
    return filename
