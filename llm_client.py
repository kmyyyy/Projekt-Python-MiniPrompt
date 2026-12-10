import os
import requests


class LLMClient:

    def __init__(self):
        self.api_key = os.environ.get("LLM_API_KEY")
        self.model = "gemini-3.5-flash-lite"

        if not self.api_key:
            raise RuntimeError(
                "Ustaw zmienną środowiskową LLM_API_KEY."
            )

    def generate(self, prompt: str) -> str:

        url = (
            "https://generativelanguage.googleapis.com/v1beta/models/"
            + self.model + ":generateContent"
        )

        headers = {
            "x-goog-api-key": self.api_key
        }

        data = {
            "contents": [
                {"parts": [{"text": prompt}]}
            ]
        }

        try:
            response = requests.post(
                url,
                headers=headers,
                json=data,
                timeout=60
            )

        except requests.RequestException:
            raise RuntimeError(
                "Błąd połączenia. Sprawdź internet."
            ) from None

        if response.status_code == 429:
            raise RuntimeError("Przekroczono limit zapytań API.")

        if response.status_code != 200:
            raise RuntimeError(
                f"Błąd API: {response.status_code}"
            )

        try:
            parts = response.json()["candidates"][0]["content"]["parts"]
            answer = ""

            for part in parts:
                if "text" in part and not part.get("thought", False):
                    answer += part["text"]

        except (KeyError, IndexError, ValueError, TypeError):
            raise RuntimeError(
                "Nie udało się odczytać odpowiedzi AI."
            ) from None

        if not answer.strip():
            raise RuntimeError("Model nie zwrócił tekstu.")

        return answer.strip()
