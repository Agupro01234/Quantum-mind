import os
from openai import OpenAI


class QuantumAI:

    def __init__(self):
        api_key = os.getenv("OPENAI_API_KEY")

        self.client = (
            OpenAI(api_key=api_key)
            if api_key
            else None
        )

    def ask(self, question, conversation=None):

        if not question.strip():
            return "Please enter a question."

        if self.client is None:
            return (
                "QuantumMind AI is not connected yet. "
                "Please configure the OPENAI_API_KEY "
                "in GitHub Codespaces Secrets."
            )

        messages = [
            {
                "role": "system",
                "content": (
                    "You are QuantumMind, an advanced scientific "
                    "learning assistant specializing in quantum "
                    "physics, mathematics, and scientific research. "
                    "Explain difficult concepts clearly. "
                    "Distinguish established scientific facts "
                    "from hypotheses. Never invent evidence."
                )
            }
        ]

        if conversation:
            messages.extend(conversation)

        messages.append({
            "role": "user",
            "content": question
        })

        try:
            response = self.client.chat.completions.create(
                model="gpt-4.1-mini",
                messages=messages,
                temperature=0.5
            )

            return response.choices[0].message.content

        except Exception as error:
            return f"AI request failed: {error}"


quantum_ai = QuantumAI()
