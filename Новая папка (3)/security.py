"""Password hashing (PBKDF2-HMAC-SHA256 with a random salt)."""
import hashlib
import hmac
import os

from config import FILE_ADMIN, DEFAULT_ADMIN_PASSWORD
from storage import load_file, save_file

ITERATIONS = 200_000


def _compute(password, salt):
    return hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, ITERATIONS)


def hash_password(password):
    """Returns {'salt': ..., 'hash': ...}. The password itself is never stored."""
    salt = os.urandom(16)
    return {"salt": salt.hex(), "hash": _compute(password, salt).hex()}


def verify_password(password, record):
    salt = bytes.fromhex(record["salt"])
    expected = bytes.fromhex(record["hash"])
    return hmac.compare_digest(_compute(password, salt), expected)


def create_admin_if_missing():
    record = load_file(FILE_ADMIN, {})
    if "salt" not in record:
        save_file(FILE_ADMIN, hash_password(DEFAULT_ADMIN_PASSWORD))


def check_admin_password(password):
    record = load_file(FILE_ADMIN, {})
    return "salt" in record and verify_password(password, record)


def change_admin_password(new_password):
    save_file(FILE_ADMIN, hash_password(new_password))
