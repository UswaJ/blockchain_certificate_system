# crypto_utils.py
# Uswa Jamil
# Do not change function names!

import random
import os
import datetime
import hmac
import hashlib
# Make 'cryptography' optional: use a lightweight fallback when it's not available
try:
    from cryptography import x509
    from cryptography.x509.oid import NameOID
    from cryptography.hazmat.primitives.asymmetric import ec, dh
    from cryptography.hazmat.primitives import serialization, hashes
    from cryptography.hazmat.backends import default_backend
    from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    CRYPTO_AVAILABLE = True
except Exception:
    CRYPTO_AVAILABLE = False

from Crypto.Cipher import Salsa20  # Modern, working implementation

# --- LAB 10 & 12: ADVANCED CRYPTO MATH ---
class CryptoMath:
    @staticmethod
    def gcd(a, b):
        while b:
            a, b = b, a % b
        return a

    @staticmethod
    def miller_rabin_test(n, k=5):
        if n <= 1 or n == 4: return False
        if n <= 3: return True
        d = n - 1
        while d % 2 == 0:
            d //= 2
        for _ in range(k):
            a = 2 + random.randint(1, n - 4)
            x = pow(a, d, n)
            if x == 1 or x == n - 1:
                continue
            while d != n - 1:
                x = (x * x) % n
                d *= 2
                if x == 1: return False
                if x == n - 1: break
            else:
                return False
        return True

    @staticmethod
    def generate_large_prime(bits=256):
        while True:
            num = random.getrandbits(bits)
            if CryptoMath.miller_rabin_test(num):
                return num
    
    @staticmethod
    def chinese_remainder_theorem(remainders, moduli):
        total_product = 1
        for x in moduli:
            total_product *= x
        result = 0
        for a_i, n_i in zip(remainders, moduli):
            p = total_product // n_i
            result += a_i * pow(p, -1, n_i) * p
        return result % total_product

# --- LAB 11: ELGAMAL ENCRYPTION ---
class ElGamal:
    def __init__(self, key_size=256):
        self.p = CryptoMath.generate_large_prime(key_size)
        self.g = random.randint(2, self.p - 1)
        self.x = random.randint(1, self.p - 2)
        self.h = pow(self.g, self.x, self.p)
    
    def encrypt_key(self, key_int):
        y = random.randint(1, self.p - 2)
        c1 = pow(self.g, y, self.p)
        s = pow(self.h, y, self.p)
        c2 = (key_int * s) % self.p
        return c1, c2

    def decrypt_key(self, c1, c2):
        s = pow(c1, self.x, self.p)
        s_inv = pow(s, -1, self.p)
        return (c2 * s_inv) % self.p

# --- LAB 04: STREAM CIPHER (Salsa20) ---
class StreamCipher:
    @staticmethod
    def encrypt(data, key, nonce):
        # PyCryptodome Salsa20 uses an 8-byte nonce.
        # We slice the input nonce [:8] to ensure compatibility.
        cipher = Salsa20.new(key=key, nonce=nonce[:8])
        if isinstance(data, str):
            plaintext = data.encode()
        else:
            plaintext = data
        return cipher.encrypt(plaintext)

    @staticmethod
    def decrypt(data, key, nonce):
        cipher = Salsa20.new(key=key, nonce=nonce[:8])
        result = cipher.decrypt(data)
        try:
            return result.decode()
        except Exception:
            return result

# --- LAB 09: DIFFIE-HELLMAN KEY EXCHANGE ---
class DiffieHellmanSession:
    def __init__(self):
        self.parameters = dh.generate_parameters(generator=2, key_size=2048, backend=default_backend())
        self.private_key = self.parameters.generate_private_key()
        self.public_key = self.private_key.public_key()

    def get_public_bytes(self):
        return self.public_key.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo
        )

    def generate_shared_secret(self, peer_public_bytes):
        peer_public_key = serialization.load_pem_public_key(peer_public_bytes, backend=default_backend())
        shared_key = self.private_key.exchange(peer_public_key)
        
        digest = hashes.Hash(hashes.SHA256(), backend=default_backend())
        digest.update(shared_key)
        derived_key = digest.finalize() 
        return derived_key

# --- LAB 13 & 15: AUTHORITY & PKI ---
if CRYPTO_AVAILABLE:
    class UniversityAuthority:
        def __init__(self, name):
            self.name = name
            self.private_key = ec.generate_private_key(ec.SECP384R1(), default_backend())
            self.public_key = self.private_key.public_key()
            
            subject = issuer = x509.Name([
                x509.NameAttribute(NameOID.COUNTRY_NAME, u"PK"),
                x509.NameAttribute(NameOID.ORGANIZATION_NAME, u"COMSATS"),
                x509.NameAttribute(NameOID.COMMON_NAME, name),
            ])
            
            self.cert = x509.CertificateBuilder().subject_name(
                subject
            ).issuer_name(
                issuer
            ).public_key(
                self.public_key
            ).serial_number(
                x509.random_serial_number()
            ).not_valid_before(
                datetime.datetime.utcnow()
            ).not_valid_after(
                datetime.datetime.utcnow() + datetime.timedelta(days=365)
            ).add_extension(
                x509.BasicConstraints(ca=True, path_length=None), critical=True,
            ).sign(self.private_key, hashes.SHA512(), default_backend())

            cert_filename = f"{name.replace(' ', '_')}.pem"
            with open(cert_filename, "wb") as f:
                f.write(self.cert.public_bytes(serialization.Encoding.PEM))
                print(f" [PKI] X.509 Certificate generated: {cert_filename}")

        def sign_data(self, data_bytes):
            return self.private_key.sign(data_bytes, ec.ECDSA(hashes.SHA512()))
else:
    class UniversityAuthority:
        def __init__(self, name):
            self.name = name
            self.private_key = os.urandom(32)
            self.public_key = None
            cert_filename = f"{name.replace(' ', '_')}.pem"
            with open(cert_filename, "wb") as f:
                f.write(b"-----BEGIN DUMMY CERTIFICATE-----\n")
                f.write(f"Issuer: {name}\n".encode())
                f.write(b"-----END DUMMY CERTIFICATE-----\n")
            print(f" [PKI] Dummy X.509 Certificate generated: {cert_filename}")

        def sign_data(self, data_bytes):
            return hmac.new(self.private_key, data_bytes, hashlib.sha512).digest()


class KeyLifecycleManager:
    def __init__(self):
        self.key_store = {}
        self.key_expiry = {}
    
    def generate_and_store_key(self, key_id, algorithm="AES"):
        if algorithm == "AES":
            key = os.urandom(32)
        elif algorithm == "Salsa20":
            key = os.urandom(32)
        else:
            key = os.urandom(32)
        
        self.key_store[key_id] = key
        
        self.key_expiry[key_id] = datetime.datetime.now() + datetime.timedelta(hours=1)
        print(f" [Lifecycle] Key '{key_id}' Generated. Valid for 1 hour.")
        return key

    def rotate_key(self, key_id):
        if key_id in self.key_store:
            print(f" [Lifecycle] Rotating Key '{key_id}'...")
            self.destroy_key(key_id)
            return self.generate_and_store_key(key_id)

    def destroy_key(self, key_id):
        if key_id in self.key_store:
            del self.key_store[key_id]
            del self.key_expiry[key_id]
            print(f" [Lifecycle] Key '{key_id}' DESTROYED/REVOKED.")


class KeyDistributionCenter:
    def __init__(self):
        self.master_keys = {}
        
    def register_node(self, node_id, master_key):
        self.master_keys[node_id] = master_key
        
    def request_session_ticket(self, initiator_id, target_id):
        if initiator_id in self.master_keys and target_id in self.master_keys:
            session_key = os.urandom(32)
            
            ticket = {
                "session_key": session_key,
                "valid_for": target_id,
                "timestamp": str(datetime.datetime.now())
            }
            print(f" [KDC] Authenticated {initiator_id} & {target_id}. Issued Session Key.")
            return ticket
        else:
            print(" [KDC] Auth Failed: Unknown Node.")
            return None

class KeyLifecycleManager:
    def __init__(self):
        self.key_store = {}
        self.key_expiry = {}
    
    def generate_and_store_key(self, key_id, algorithm="AES"):
        # Generates a fresh key and sets a 1-hour expiration
        if algorithm == "AES":
            key = os.urandom(32)
        elif algorithm == "Salsa20":
            key = os.urandom(32)
        
        self.key_store[key_id] = key
        self.key_expiry[key_id] = datetime.datetime.now() + datetime.timedelta(hours=1)
        print(f" [Lifecycle] Key '{key_id}' Generated. Valid for 1 hour.")
        return key

    def rotate_key(self, key_id):
        # Rotates the key (destroys old, creates new)
        if key_id in self.key_store:
            print(f" [Lifecycle] Rotating Key '{key_id}'...")
            self.destroy_key(key_id)
            return self.generate_and_store_key(key_id)

    def destroy_key(self, key_id):
        if key_id in self.key_store:
            del self.key_store[key_id]
            del self.key_expiry[key_id]
            print(f" [Lifecycle] Key '{key_id}' DESTROYED/REVOKED.")

class KeyDistributionCenter:
    def __init__(self):
        self.master_keys = {}
        
    def register_node(self, node_id, master_key):
        self.master_keys[node_id] = master_key
        
    def request_session_ticket(self, initiator_id, target_id):
        # Simulates KDC issuing a session ticket
        if initiator_id in self.master_keys and target_id in self.master_keys:
            session_key = os.urandom(32)
            ticket = {
                "session_key": session_key,
                "valid_for": target_id,
                "timestamp": str(datetime.datetime.now())
            }
            print(f" [KDC] Authenticated {initiator_id} & {target_id}. Issued Session Key.")
            return ticket
        else:
            print(" [KDC] Auth Failed: Unknown Node.")
            return None