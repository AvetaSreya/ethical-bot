import hashlib

def hash_email(email: str):
    return hashlib.sha256(email.strip().lower().encode()).hexdigest()
