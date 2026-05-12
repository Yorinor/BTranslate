import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:postgres123@db:5432/translator_db")
    HF_MODEL_NAME = os.getenv("HF_MODEL_NAME", "Helsinki-NLP/opus-mt-en-ru")
    MAX_TEXT_LENGTH = int(os.getenv("MAX_TEXT_LENGTH", 500))

config = Config()