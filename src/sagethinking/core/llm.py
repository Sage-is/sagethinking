from openai import OpenAI
import os

class LLM:
    """
    A wrapper for Large Language Models. Conceptually, this serves as the **Logos**
    in the Sagethinking framework—a source of knowledge and linguistic intuition
    where the Sage connects an inference from the Logos or LLM.
    """
    def __init__(self, model: str = "gpt-4o"):
        self.client = OpenAI()
        self.model = model

    def generate(self, system_prompt: str, user_input: str) -> str:
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_input}
            ]
        )
        return response.choices[0].message.content
