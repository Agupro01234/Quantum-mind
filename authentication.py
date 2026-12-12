import re
from modules.security import QuantumSecurity
from modules.database import database


class QuantumAuthentication:
    def __init__(self):
        self.security = QuantumSecurity()

    def register(self, username, password, display_name=""):
        username = username.strip()
        display_name = display_name.strip()

        if not username or not password:
            return False, "Username and password are required."

        valid, message = self.security.validate_username(username)
        if not valid:
            return False, message

        valid, message = self.security.validate_password(password)
        if not valid:
            return False, message

        password_hash = self.security.hash_password(password)

        try:
            with database.connect() as connection:
                connection.execute(
                    """
                    CREATE TABLE IF NOT EXISTS accounts (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        username TEXT UNIQUE NOT NULL,
                        password_hash TEXT NOT NULL,
                        display_name TEXT,
                        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                    )
                    """
                )

                connection.execute(
                    """
                    INSERT INTO accounts
                    (username, password_hash, display_name)
                    VALUES (?, ?, ?)
                    """,
                    (username, password_hash, display_name)
                )

            return True, "Account created successfully."

        except Exception as error:
            if "UNIQUE constraint failed" in str(error):
                return False, "That username is already taken."

            return False, "Account registration failed."

    def login(self, username, password):
        username = username.strip()

        if not username or not password:
            return False, "Username and password are required."

        try:
            with database.connect() as connection:
                connection.execute(
                    """
                    CREATE TABLE IF NOT EXISTS accounts (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        username TEXT UNIQUE NOT NULL,
                        password_hash TEXT NOT NULL,
                        display_name TEXT,
                        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                    )
                    """
                )

                account = connection.execute(
                    """
                    SELECT id, username, password_hash, display_name
                    FROM accounts
                    WHERE username = ?
                    """,
                    (username,)
                ).fetchone()

            if account is None:
                return False, "Invalid username or password."

            if not self.security.verify_password(
                password, account[2]
            ):
                return False, "Invalid username or password."

            return True, {
                "id": account[0],
                "username": account[1],
                "display_name": account[3]
            }

        except Exception:
            return False, "Login failed. Please try again."


authentication = QuantumAuthentication()
