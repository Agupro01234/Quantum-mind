
import unittest
import tempfile
from pathlib import Path

from modules.database import QuantumDatabase


class TestQuantumDatabase(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()

        self.db_path = (
            Path(self.temp_dir.name) / "test_quantummind.db"
        )

        self.db = QuantumDatabase(
            database_name=str(self.db_path)
        )

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_database_creation(self):
        self.assertTrue(self.db_path.exists())

    def test_save_project(self):

        project_id = self.db.save_project(
            "Quantum Gravity",
            "Can gravity emerge from quantum information?",
            "Gravity may emerge from a deeper quantum structure."
        )

        self.assertGreater(project_id, 0)

    def test_get_projects(self):

        self.db.save_project(
            "Quantum Entanglement",
            "How does entanglement work?",
            "Testing quantum correlations."
        )

        projects = self.db.get_projects()

        self.assertEqual(len(projects), 1)

    def test_delete_project(self):

        project_id = self.db.save_project(
            "Test Project",
            "Test research question"
        )

        result = self.db.delete_project(project_id)

        self.assertTrue(result)
        self.assertEqual(len(self.db.get_projects()), 0)


if __name__ == "__main__":
    unittest.main()
