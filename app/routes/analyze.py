from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from ..schemas import AnalyzeRequest, AnalyzeResponse
from ..ml_service import translation_service
from ..models import RequestHistory
from ..db import get_db
import logging

router = APIRouter(prefix="/analyze", tags=["Analysis"])
logger = logging.getLogger(__name__)

@router.post("", response_model=AnalyzeResponse)
async def analyze_text(request: AnalyzeRequest, db: Session = Depends(get_db)):
    try:
        logger.info(f"📝 Received text: {request.text[:50]}...")

        translated = translation_service.translate(request.text)

        history = RequestHistory(
            input_text=request.text,
            result_text=translated,
            model_name=translation_service.model_name
        )
        db.add(history)
        db.commit()

        logger.info("✅ Translation saved to database")

        return AnalyzeResponse(
            original_text=request.text,
            translated_text=translated,
            model_name=translation_service.model_name
        )

    except Exception as e:
        logger.error(f"❌ Error in analyze: {e}")
        raise HTTPException(status_code=500, detail=str(e))