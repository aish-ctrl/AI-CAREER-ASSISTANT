from dotenv import load_dotenv
import os

load_dotenv()

# FastAPI
BACKEND_HOST = os.getenv("BACKEND_HOST", "127.0.0.1")
BACKEND_PORT = int(os.getenv("BACKEND_PORT", 8000))

# Groq
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Database (Supabase / mock)
DATABASE_URL = os.getenv("DATABASE_URL")

# Debug
DEBUG = os.getenv("DEBUG", "false").lower() == "true"

if DEBUG:
    print("DEBUG MODE: true")