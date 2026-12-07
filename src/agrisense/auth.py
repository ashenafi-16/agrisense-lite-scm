# CI ID: AGRI-SRC-002 | Version: 1.0
"""Login check against users.json.

Passwords are stored as salted SHA-256 hashes. This is enough for a
classroom prototype; a production system would use a slow password hash
such as bcrypt or Argon2.
"""

import hashlib
import secrets

from . import storage

# token -> username for logged-in users (kept in memory while the server runs)
SESSIONS = {}


def hash_password(password, salt):
    return hashlib.sha256((salt + password).encode("utf-8")).hexdigest()


def login(username, password):
    """Return a new session token if the credentials are valid, otherwise None."""
    for user in storage.load_users():
        if user["username"] == username and secrets.compare_digest(
            user["password_sha256"], hash_password(password, user["salt"])
        ):
            token = secrets.token_hex(16)
            SESSIONS[token] = username
            return token
    return None
