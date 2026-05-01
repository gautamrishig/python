import os

class Settings:
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")
    MODEL_NAME = "llama-3.3-70b-versatile"  # ✅ New working model
    MAX_TOKENS = 1024