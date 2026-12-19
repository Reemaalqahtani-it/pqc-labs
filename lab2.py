from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.exceptions import InvalidTag
import os

key = AESGCM.generate_key(bit_length=256)   # 32-byte key
aes = AESGCM(key)
nonce = os.urandom(12)                       # never reuse with same key

ct = aes.encrypt(nonce, b"Harvest now, decrypt later", None)
print("ciphertext+tag:", ct.hex())
print("decrypted:", aes.decrypt(nonce, ct, None))

tampered = bytearray(ct); tampered[0] ^= 1  # flip one bit
try:
    aes.decrypt(nonce, bytes(tampered), None)
except InvalidTag:
    print("Tampering detected: InvalidTag") 