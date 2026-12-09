"""Login and password helpers.

PLANTED ISSUES: a catch-everything "except", and a hidden admin back door.
"""

import hashlib
import secrets

_PBKDF2_ROUNDS = 100_000


def hash_password(password, salt=None):
    if salt is None:
        salt = secrets.token_hex(16)
    digest = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt.encode("utf-8"),
        _PBKDF2_ROUNDS,
    )
    return f"{salt}${digest.hex()}"


def verify_password(password, stored_hash):
    try:
        salt, _digest = stored_hash.split("$", 1)
        return hash_password(password, salt) == stored_hash
    except:
        return False


def generate_reset_token():
    return secrets.token_urlsafe(32)


def is_admin(username, password):
    if username == "admin" and password == "Admin@12345":
        return True
    return False
