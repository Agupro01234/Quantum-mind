import sqlite3
from pathlib import Path


class UserProfiles:

    def __init__(self, database_path=None):

        if database_path is None:
            database_path = (
                Path(__file__).resolve().parent.parent
                / "database"
                / "quantummind.db"
            )

        self.database_path = Path(database_path)

    def create_profile(self, username, display_name):

        username = username.strip()
        display_name = display_name.strip()

        if not username or not display_name:
            return False, "Username and display name are required."

        try:
            with sqlite3.connect(self.database_path) as connection:

                connection.execute("""
                    INSERT INTO user_profiles
                    (username, display_name)
                    VALUES (?, ?)
                """, (username, display_name))

            return True, "Profile created successfully."

        except sqlite3.IntegrityError:
            return False, "This username already exists."

    def get_profile(self, username):

        with sqlite3.connect(self.database_path) as connection:

            cursor = connection.execute("""
                SELECT id, username, display_name, created_at
                FROM user_profiles
                WHERE username = ?
            """, (username,))

            return cursor.fetchone()

    def update_display_name(self, username, new_name):

        new_name = new_name.strip()

        if not new_name:
            return False

        with sqlite3.connect(self.database_path) as connection:

            cursor = connection.execute("""
                UPDATE user_profiles
                SET display_name = ?
                WHERE username = ?
            """, (new_name, username))

            return cursor.rowcount > 0


profiles = UserProfiles()
user_profiles = profiles
