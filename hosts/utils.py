from cryptography.fernet import Fernet
from django.conf import settings

# 注意：生产环境请从环境变量读取安全的 key
_key = settings.PASSWORD_ENCRYPTION_KEY.encode()
cipher = Fernet(_key)

def encrypt_password(password: str) -> bytes:
    return cipher.encrypt(password.encode())

def decrypt_password(encrypted: bytes) -> str:
    return cipher.decrypt(encrypted).decode()