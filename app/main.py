from fastapi import FastAPI
from .db import init_db
from .routes import analyze, history, health
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="AI Translator API", version="1.0.0")

@app.on_event("startup")
async def startup_event():
    logger.info("🚀 Starting AI Translator API...")
    init_db()
    logger.info("✅ Service ready")

app.include_router(analyze.router)
app.include_router(history.router)
app.include_router(health.router)