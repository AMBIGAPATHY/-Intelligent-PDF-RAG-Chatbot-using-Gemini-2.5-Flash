import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)

class Settings:
    gemini_api_key = os.getenv("GEMINI_API_KEY", "")
    gemini_model = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
    faiss_index_path = DATA_DIR / "index.faiss"
    faiss_meta_path = DATA_DIR / "index.pkl"
    top_k = int(os.getenv("TOP_K", 5))
    temperature = float(os.getenv("TEMPERATURE", 0.5))
    max_output_tokens = int(os.getenv("MAX_OUTPUT_TOKENS", 512))

settings = Settings()