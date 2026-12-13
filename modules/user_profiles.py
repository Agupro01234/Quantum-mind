
import sqlite3
from pathlib import Path


class UserProfiles:
    def __init__(self, database_path=None):
        if database_path is None:
            database_path = Path(__file__).parent.parent / "database" / "quantummind.db"

        self.database_path = str(database_path)
        self._create_table()

    def _connect(self):
        return sqlite3.connect(self.database_path)

    def _create_table(self):
        with self._connect() as connection:
            connection.execute("""
                CREATE TABLE IF NOT EXISTS user_profiles (
                    username TEXT PRIMARY KEY,
                    display_name TEXT NOT NULL
                )
            """)

    def create_profile(self, username, display_name):
        if not username or not display_name:
            return False

        try:
            with self._connect() as connection:
                connection.execute(
                    """
                    INSERT INTO user_profiles (username, display_name)
                    VALUES (?, ?)
                    """,
                    (username, display_name)
                )
            return True
        except sqlite3.IntegrityError:
            return False

    def get_profile(self, username):
        with self._connect() as connection:
            cursor = connection.execute(
                """
                SELECT username, display_name
                FROM user_profiles
                WHERE username = ?
                """,
                (username,)
            )
            row = cursor.fetchone()

        if row is None:
            return None

        return {
            "username": row[0],
            "display_name": row[1]
        }

    def update_display_name(self, username, new_name):
        if not new_name:
            return False

        with self._connect() as connection:
            cursor = connection.execute(
                """
                UPDATE user_profiles
                SET display_name = ?
                WHERE username = ?
                """,
                (new_name, username)
            )
            return cursor.rowcount > 0


profiles = UserProfiles()
user_profiles = profiles
