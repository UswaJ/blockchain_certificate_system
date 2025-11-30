# crypto_utils.py
# Uswa Jamil
# Do not change function names!

class CryptoMath:
    @staticmethod
    def gcd(a, b):
        pass 

    @staticmethod
    def miller_rabin_test(n, k=5):
        pass 

    @staticmethod
    def generate_large_prime(bits=256):
        pass 
    
    @staticmethod
    def chinese_remainder_theorem(remainders, moduli):
        pass 

class ElGamal:
    def __init__(self, key_size=256):
        # Initialize p, g, x, h here
        pass
    
    def encrypt_key(self, key_int):
        pass # Return (c1, c2)

    def decrypt_key(self, c1, c2):
        pass # Return key_int

class StreamCipher:
    @staticmethod
    def encrypt(data, key, nonce):
        pass # Return bytes

    @staticmethod
    def decrypt(data, key, nonce):
        pass # Return string

class DiffieHellmanSession:
    def __init__(self):
        pass

    def get_public_bytes(self):
        pass # Return bytes

    def generate_shared_secret(self, peer_public_bytes):
        pass # Return derived key bytes

class UniversityAuthority:
    def __init__(self, name):
        # Generate ECC keys and Save X.509 .pem file here
        pass

    def sign_data(self, data_bytes):
        pass # Return signature bytes