from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding
import os

def encrypt(data: bytes, key: bytes) -> bytes:
    # 1. Padding: AES blocks must be 128 bits (16 bytes)
    padder = padding.PKCS7(algorithms.AES.block_size).padder()
    padded_data = padder.update(data) + padder.finalize()
    
    # 2. Encryption
    encryptor = Cipher(algorithms.AES(key), modes.ECB()).encryptor()
    cipher_text = encryptor.update(padded_data) + encryptor.finalize()
    return cipher_text

# A valid 128-bit key (16 bytes) in hex (32 characters)
# Note: In a real app, use os.urandom(16) to generate this!
key = bytes.fromhex("00112233445566778899aabbccddeeff")

try:
    with open("data.txt", "rb") as file:  # Read as bytes
        plain = file.read()
        
    cipher = encrypt(plain, key)

    with open("data.txt", "wb") as file:
        file.write(cipher)
    print("Encryption successful!")

except FileNotFoundError:
    print("Error: data.txt not found.")
except ValueError as e:
    print(f"Key Error: {e}")
