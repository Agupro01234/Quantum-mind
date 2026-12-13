import sqlite3
from pathlib import Path


class QuantumDatabase:

    def __init__(self, database_name="quantummind.db"):
        self.database_path = (
            Path(__file__).resolve().parent.parent
            / "database"
            / database_name
        )

        self.database_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        self.initialize_database()

    def connect(self):
        return sqlite3.connect(self.database_path)

    def initialize_database(self):

        with self.connect() as connection:

            connection.execute("""
                CREATE TABLE IF NOT EXISTS research_projects (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    question TEXT NOT NULL,
                    hypothesis TEXT,
                    status TEXT DEFAULT 'In Progress',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)

            connection.execute("""
                CREATE TABLE IF NOT EXISTS user_profiles (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT UNIQUE NOT NULL,
                    display_name TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)

    def save_project(self, title, question, hypothesis=""):

        with self.connect() as connection:

            cursor = connection.execute("""
                INSERT INTO research_projects
                (title, question, hypothesis)
                VALUES (?, ?, ?)
            """, (title, question, hypothesis))

            return cursor.lastrowid

    def get_projects(self):

        with self.connect() as connection:

            cursor = connection.execute("""
                SELECT * FROM research_projects
                ORDER BY created_at DESC
            """)

            return cursor.fetchall()

    def delete_project(self, project_id):

        with self.connect() as connection:

            cursor = connection.execute("""
                DELETE FROM research_projects
                WHERE id = ?
            """, (project_id,))

            return cursor.rowcount > 0


database = QuantumDatabase()
