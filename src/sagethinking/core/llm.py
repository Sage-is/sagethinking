import os
import httpx
from typing import Optional

class LLM:
    """
    A wrapper for Large Language Models. Conceptually, this serves as the **Logos**
    in the Sagethinking framework—a source of knowledge and linguistic intuition
    where the Sage connects an inference from the Logos or LLM.
    """
    def __init__(
        self, 
        model: Optional[str] = None,
        base_url: Optional[str] = None,
        api_key: Optional[str] = None
    ):
        # 1. Resolve Configuration
        self.api_key = api_key or os.getenv("SAGETHINKING_API_KEY") or os.getenv("OPENAI_API_KEY")
        self.base_url = base_url or os.getenv("SAGETHINKING_BASE_URL") or os.getenv("OPENAI_BASE_URL") or "https://api.openai.com/v1"
        self.model = model or os.getenv("SAGETHINKING_MODEL") or os.getenv("LLM_MODEL") or "gpt-4o"
        self.temperature = float(os.getenv("SAGETHINKING_TEMPERATURE") or os.getenv("LLM_TEMPERATURE") or 0)

    def generate(self, system_prompt: str, user_input: str) -> str:
        headers = {
            "Content-Type": "application/json"
        }
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"
        
        # Basic chat completion payload
        payload = {
            "model": self.model,
            "temperature": self.temperature,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_input}
            ]
        }
        
        # Ensure URL is correct. We assume base_url points to the API root causing the v1/chat/completions to be appended.
        # Common convention: 
        # OpenAI: https://api.openai.com/v1
        # Ollama: http://localhost:11434/v1
        target_url = f"{self.base_url.rstrip('/')}/chat/completions"

        try:
            with httpx.Client(timeout=60.0) as client:
                response = client.post(target_url, json=payload, headers=headers)
                response.raise_for_status()
                data = response.json()
                return data["choices"][0]["message"]["content"]
                
        except httpx.HTTPStatusError as e:
            return f"Error connecting to Logos (HTTP {e.response.status_code}): {e.response.text}"
        except Exception as e:
            return f"Error connecting to Logos: {str(e)}"
