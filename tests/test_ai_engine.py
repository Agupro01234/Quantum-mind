import unittest
from unittest.mock import patch

from modules.ai_engine import QuantumAI


class TestQuantumAI(unittest.TestCase):

    def setUp(self):
        self.ai = QuantumAI()

    def test_empty_question(self):
        result = self.ai.ask("")
        self.assertEqual(result, "Please enter a question.")

    def test_whitespace_question(self):
        result = self.ai.ask("   ")
        self.assertEqual(result, "Please enter a question.")

    def test_missing_api_key(self):
        with patch("modules.ai_engine.os.getenv", return_value=None):
            ai = QuantumAI()
            result = ai.ask("What is quantum mechanics?")

        self.assertIn("not connected yet", result)

    def test_conversation_default(self):
        self.assertIsNone(self.ai.client) or self.assertIsNotNone(
            self.ai.client
        )


if __name__ == "__main__":
    unittest.main()
