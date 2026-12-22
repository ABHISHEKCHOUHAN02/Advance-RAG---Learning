import os
from dotenv import load_dotenv

load_dotenv()

class settings:
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
    QUDRANT_API_KEY = os.getenv("QUADRANT_API_KEY")
    QUADRANT_URL = os.getenv("QUADRANT_CLUSTER_ENDPOINT")
    QUADRANT_COLLECTION = "ADV_RAG"
    
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")
    GROQ_MODEL = "llama-3.3-70b-versatile"
    GROQ_FALLBACK_API_KEY = os.getenv("GROQ_FALLBACK_API_KEY")


settings = settings()
