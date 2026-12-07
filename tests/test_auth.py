# CI ID: AGRI-TST-001 | Version: 1.1
"""Unit tests for login (src/agrisense/auth.py).

Run all tests from the repository root:  python -m unittest discover -s tests -v
"""

import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src"))

from agrisense import auth  # noqa: E402


class LoginTests(unittest.TestCase):
    def test_valid_login_returns_token(self):
        """FR-01: a registered user with the right password gets a session token."""
        token = auth.login("farmer1", "agri2026")
        self.assertIsNotNone(token)
        self.assertEqual(auth.SESSIONS[token], "farmer1")

    def test_wrong_password_rejected(self):
        """FR-02: a wrong password is rejected."""
        self.assertIsNone(auth.login("farmer1", "wrong-password"))

    def test_unknown_user_rejected(self):
        """FR-02: an unknown username is rejected."""
        self.assertIsNone(auth.login("nobody", "agri2026"))

    def test_logout_ends_session(self):
        """FR-08 (CR-003): after logout the token is no longer valid."""
        token = auth.login("farmer1", "agri2026")
        self.assertEqual(auth.user_for(token), "farmer1")
        self.assertTrue(auth.logout(token))
        self.assertIsNone(auth.user_for(token))
        self.assertFalse(auth.logout(token))

    def test_passwords_are_not_stored_in_plain_text(self):
        """FR-06: users.json stores salted hashes, not passwords."""
        from agrisense import storage

        for user in storage.load_users():
            self.assertNotIn("password", user)
            self.assertEqual(len(user["password_sha256"]), 64)


if __name__ == "__main__":
    unittest.main()
