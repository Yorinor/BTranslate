from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from sqlalchemy import desc
from ..schemas import HistoryResponse
from ..models import RequestHistory
from ..db import get_db
from typing import List

router = APIRouter(prefix="/history", tags=["History"])

@router.get("", response_model=List[HistoryResponse])
async def get_history(db: Session = Depends(get_db)):
    history = db.query(RequestHistory).order_by(desc(RequestHistory.created_at)).limit(20).all()
    return history

@router.get("/{history_id}", response_model=HistoryResponse)
async def get_history_item(history_id: int, db: Session = Depends(get_db)):
    item = db.query(RequestHistory).filter(RequestHistory.id == history_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="History entry not found")
    return item