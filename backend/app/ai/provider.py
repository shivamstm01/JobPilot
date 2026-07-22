from abc import ABC, abstractmethod
import os

class AIProvider(ABC):
    @abstractmethod
    def generate_text(self, prompt: str) -> str:
        pass
    
    @abstractmethod
    def generate_embedding(self, text: str) -> list[float]:
        pass

class OpenAIProvider(AIProvider):
    def __init__(self):
        import openai
        self.client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    def generate_text(self, prompt: str) -> str:
        response = self.client.chat.completions.create(
            model="gpt-4-turbo",
            messages=[{"role": "user", "content": prompt}]
        )
        return response.choices[0].message.content

    def generate_embedding(self, text: str) -> list[float]:
        response = self.client.embeddings.create(
            input=text,
            model="text-embedding-3-small"
        )
        return response.data[0].embedding

class OllamaProvider(AIProvider):
    def __init__(self):
        import httpx
        self.base_url = os.getenv("OLLAMA_URL", "http://localhost:11434/api")
        self.model = os.getenv("OLLAMA_MODEL", "llama3")

    def generate_text(self, prompt: str) -> str:
        import httpx
        response = httpx.post(
            f"{self.base_url}/generate",
            json={"model": self.model, "prompt": prompt, "stream": False}
        )
        return response.json()["response"]

    def generate_embedding(self, text: str) -> list[float]:
        import httpx
        response = httpx.post(
            f"{self.base_url}/embeddings",
            json={"model": self.model, "prompt": text}
        )
        return response.json()["embedding"]

def get_ai_provider() -> AIProvider:
    provider_name = os.getenv("AI_PROVIDER", "ollama").lower()
    if provider_name == "openai":
        return OpenAIProvider()
    elif provider_name == "ollama":
        return OllamaProvider()
    # Add Gemini, Claude later
    raise ValueError(f"Unknown AI Provider: {provider_name}")
