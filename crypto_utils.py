# crypto_utils.py
# Uswa Jamil
# Do not change function names!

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