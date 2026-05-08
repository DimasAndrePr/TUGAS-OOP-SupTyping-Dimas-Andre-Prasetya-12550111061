from hash_manager import HashManager

from md5_hash import MD5Hash
from sha1_hash import SHA1Hash
from sha256_hash import SHA256Hash
from sha512_hash import SHA512Hash


manager = HashManager()

print("=== PROGRAM HASHING STRING ===")
print("1. MD5")
print("2. SHA1")
print("3. SHA256")
print("4. SHA512")

pilihan = input("Pilih algoritma: ")
text = input("Masukkan text: ")

if pilihan == "1":
    manager.set_algorithm(MD5Hash())

elif pilihan == "2":
    manager.set_algorithm(SHA1Hash())

elif pilihan == "3":
    manager.set_algorithm(SHA256Hash())

elif pilihan == "4":
    manager.set_algorithm(SHA512Hash())

else:
    print("Pilihan tidak valid!")
    exit()

hasil = manager.generate_hash(text)

print("\nHasil Hash:")
print(hasil)