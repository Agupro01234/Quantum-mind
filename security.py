import bcrypt
import re


class QuantumSecurity:

    @staticmethod
    def validate_username(username):

        if not username:
            return False, "Username is required."

        if len(username) < 3 or len(username) > 30:
            return False, "Username must be 3–30 characters."

        if not re.fullmatch(r"[a-zA-Z0-9_]+", username):
            return False, "Use only letters, numbers, and underscores."

        return True, "Username is valid."

    @staticmethod
    def validate_password(password):

        if not password:
            return False, "Password is required."

        if len(password) < 12:
            return False, "Password must be at least 12 characters."

        return True, "Password is valid."

    @staticmethod
    def hash_password(password):

        password_bytes = password.encode("utf-8")

        hashed = bcrypt.hashpw(
            password_bytes,
            bcrypt.gensalt()
        )

        return hashed.decode("utf-8")

    @staticmethod
    def verify_password(password, password_hash):

        try:
            return bcrypt.checkpw(
                password.encode("utf-8"),
                password_hash.encode("utf-8")
            )

        except (ValueError, TypeError):
            return False


security = QuantumSecurity()
