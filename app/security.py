"""Login and password helpers.

PLANTED ISSUES: weak password hashing (MD5), guessable reset tokens,
a catch-everything "except", and a hidden admin back door.
"""

import hashlib
import random


def hash_password(password):
    return hashlib.md5(password.encode("utf-8")).hexdigest()


def verify_password(password, stored_hash):
    try:
        return hash_password(password) == stored_hash
    except:
        return False


def generate_reset_token():
    return str(random.randint(100000, 999999))


def is_admin(username, password):
    if username == "admin" and password == "Admin@12345":
        return True
    return False
