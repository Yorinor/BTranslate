from transformers import pipeline
from .config import config
import logging

logger = logging.getLogger(__name__)

class TranslationService:
    def __init__(self):
        self.model_name = config.HF_MODEL_NAME
        self.pipe = None
        self.load_model()

    def load_model(self):
        try:
            logger.info(f"🔄 Loading model: {self.model_name}")
            self.pipe = pipeline("translation", model=self.model_name)
            logger.info("✅ Model loaded successfully")
        except Exception as e:
            logger.error(f"❌ Failed to load model: {e}")
            self.pipe = None
            raise

    def translate(self, text: str) -> str:
        if not self.pipe:
            self.load_model()
        try:
            result = self.pipe(text)
            return result[0]['translation_text']
        except Exception as e:
            logger.error(f"Translation error: {e}")
            raise

translation_service = TranslationService()