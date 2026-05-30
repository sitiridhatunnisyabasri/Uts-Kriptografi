from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes
import time

# Generate key RSA
private_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048
)

public_key = private_key.public_key()

plaintext = b"Data Rahasia Kriptografi"

# Enkripsi
start_enc = time.time()
ciphertext = public_key.encrypt(
    plaintext,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)
end_enc = time.time()

# Dekripsi
start_dec = time.time()
decrypted = private_key.decrypt(
    ciphertext,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)
end_dec = time.time()

print("=== RSA (ASIMETRIS) ===")
print("Plaintext :", plaintext)
print("Ciphertext :", ciphertext)
print("Hasil Dekripsi :", decrypted)
print("Waktu Enkripsi :", (end_enc - start_enc) * 1000, "ms")
print("Waktu Dekripsi :", (end_dec - start_dec) * 1000, "ms")
print("Ukuran Ciphertext :", len(ciphertext), "byte")

# Tambahan Pengujian Keamanan Dasar
print("\n=== KEAMANAN DASAR ===")
print("Jenis Kriptografi : Asimetris")
print("Jumlah Kunci      : 2 kunci (Public Key dan Private Key)")
print("Ukuran Kunci      : 2048 bit")
print("Algoritma Hash    : SHA-256")
print("Padding           : OAEP")
print("Keamanan Dasar    : Tinggi karena menggunakan pasangan kunci publik dan privat")