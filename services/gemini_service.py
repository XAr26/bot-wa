from google import genai
from config import settings


class GeminiService:
    def __init__(self):
        self.client = genai.Client(api_key=settings.GEMINI_API_KEY)

    def chat(self, text: str):
        response = self.client.models.generate_content(
            model="gemini-1.5-flash",
            contents=text
        )

        return response.text


# supaya bisa dipanggil di file lain
gemini_service = GeminiService()
