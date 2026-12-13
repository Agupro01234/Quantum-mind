import unittest

from modules.security import QuantumSecurity


class TestQuantumSecurity(unittest.TestCase):

    def test_valid_username(self):
        valid, message = QuantumSecurity.validate_username("quantum_user")
        self.assertTrue(valid)

    def test_invalid_username(self):
        valid, message = QuantumSecurity.validate_username("ab")
        self.assertFalse(valid)

    def test_valid_password(self):
        valid, message = QuantumSecurity.validate_password(
            "QuantumSecure2026!"
        )
        self.assertTrue(valid)

    def test_short_password(self):
        valid, message = QuantumSecurity.validate_password("hello")
        self.assertFalse(valid)

    def test_password_hashing(self):
        password = "QuantumSecure2026!"
        hashed = QuantumSecurity.hash_password(password)

        self.assertNotEqual(password, hashed)
        self.assertTrue(
            QuantumSecurity.verify_password(password, hashed)
        )

    def test_wrong_password(self):
        hashed = QuantumSecurity.hash_password("QuantumSecure2026!")

        self.assertFalse(
            QuantumSecurity.verify_password("WrongPassword123!", hashed)
        )


if __name__ == "__main__":
    unittest.main()
