from dotenv import load_dotenv
import os

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
# print(GEMINI_API_KEY)
SECRET_KEY = os.getenv("SECRET_KEY", "fallback-secret-key")
API_KEY = os.getenv("API_KEY", "tradeapi2026")