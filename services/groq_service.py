from http import client

from groq import Groq
from config.setting import Settings

class GroqService:
    def __init__(self):
        self.client=Groq(api_key=Settings.GROQ_API_KEY)
        self.model=Settings.MODEL_NAME

    def ask(self, user_message: str) -> str:
        chat = self.client.chat.completions.create(
        model = self.model,
        messages=[
                {"role": "user", "content": user_message}
            ],
            max_tokens=Settings.MAX_TOKENS

        )

        return chat.choices[0].message.content
         