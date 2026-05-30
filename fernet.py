from cryptography.fernet import Fernet
import time

# Membuat key
key = Fernet.generate_key()
cipher = Fernet(key)

plaintext = b"Data Rahasia Kriptografi"

# Enkripsi
start_enc = time.time()
ciphertext = cipher.encrypt(plaintext)
end_enc = time.time()

# Dekripsi
start_dec = time.time()
decrypted = cipher.decrypt(ciphertext)
end_dec = time.time()

print("=== FERNET (SIMETRIS) ===")
print("Plaintext :", plaintext)
print("Ciphertext :", ciphertext)
print("Hasil Dekripsi :", decrypted)
print("Waktu Enkripsi :", (end_enc-start_enc)*1000, "ms")
print("Waktu Dekripsi :", (end_dec-start_dec)*1000, "ms")
print("Ukuran Ciphertext :", len(ciphertext), "byte")

# Tambahan Pengujian Keamanan Dasar
print("\n=== KEAMANAN DASAR ===")
print("Jenis Kriptografi : Simetris")
print("Jumlah Kunci      : 1 kunci (Secret Key)")
print("Algoritma         : AES-128 dalam Fernet")
print("Integritas Data   : Ya (menggunakan HMAC)")
print("Keamanan Dasar    : Tinggi jika kunci rahasia dijaga dengan baik")