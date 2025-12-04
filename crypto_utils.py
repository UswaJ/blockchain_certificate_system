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
        
        return XSalsa20_xor(data.encode(), nonce, key)

    @staticmethod
    def decrypt(data, key, nonce):
        return XSalsa20_xor(data, nonce, key).decode()
    @staticmethod
  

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

class UniversityAuthority:
    def __init__(self, name):
        # Generate ECC keys and Save X.509 .pem file here
        pass

    def sign_data(self, data_bytes):
        pass # Return signature bytes