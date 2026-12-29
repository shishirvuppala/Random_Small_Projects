from Crypto.Cipher import AES
from Crypto.Protocol.KDF import PBKDF2
from Crypto.Util.Padding import unpad
import base64

with open("ciphertext.txt", "r") as f:
    content = f.read().strip()
    decoded = base64.b64decode(content, validate=True)


initial_salt = hashlib.sha256(passphrase).digest()[:16]

PBKDF2(passphrase, initial_salt, dkLen=16, count=100000)

aes_key = initial_salt





