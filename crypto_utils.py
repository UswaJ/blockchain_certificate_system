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
   # --- LAB 11: ELGAMAL ENCRYPTION ---
class ElGamal:
    """
    Implements ElGamal Public Key Cryptosystem (Lab 11).
    Used to encrypt the AES Session Key.
    """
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