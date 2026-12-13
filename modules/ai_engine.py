import os
from google import genai


class QuantumAI:
    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")
        self.client = genai.Client(api_key=api_key) if api_key else None

    def ask(self, question, conversation=None):
        if not question.strip():
            return "Please enter a question."

        if self.client is None:
            return "Gemini API key is not configured."

        prompt = (
            "You are QuantumMind, a scientific learning assistant "
            "specializing in quantum physics and mathematics. "
            "Explain concepts clearly and distinguish facts from hypotheses.\n\n"
        )

        if conversation:
            for message in conversation:
                prompt += f"{message.get('role')}: {message.get('content')}\n"

        prompt += f"user: {question}"

        try:
            response = self.client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt
            )
            return response.text or "No response received."

        except Exception as error:
            return f"Gemini request failed: {error}"


quantum_ai = QuantumAI()