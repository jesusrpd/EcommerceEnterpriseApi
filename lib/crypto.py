import os
import json
import base64
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

KEY = bytes.fromhex(os.getenv("ENCRYPTION_KEY"))

def encrypt(data: dict) -> dict:
    aesgcm = AESGCM(KEY)
    iv = os.urandom(12)
    plaintext = json.dumps(data).encode()
    ciphertext = aesgcm.encrypt(iv, plaintext, None)
    return {
        "iv": base64.b64encode(iv).decode(),
        "ciphertext": base64.b64encode(ciphertext).decode(),
    }

def decrypt(payload: str) -> dict:
    data = json.loads(payload)
    aesgcm = AESGCM(KEY)
    iv = base64.b64decode(data["iv"])
    ciphertext = base64.b64decode(data["ciphertext"])
    plaintext = aesgcm.decrypt(iv, ciphertext, None)
    return json.loads(plaintext)