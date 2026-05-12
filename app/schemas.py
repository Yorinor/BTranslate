from pydantic import BaseModel, Field, validator
from datetime import datetime

class AnalyzeRequest(BaseModel):
    text: str = Field(..., min_length=1)

    @validator('text')
    def validate_text(cls, v):
        if not v or not v.strip():
            raise ValueError('Text cannot be empty')
        if len(v) > 500:
            raise ValueError('Text too long. Maximum 500 characters')
        return v.strip()

class AnalyzeResponse(BaseModel):
    original_text: str
    translated_text: str
    model_name: str

class HistoryResponse(BaseModel):
    id: int
    input_text: str
    result_text: str
    model_name: str
    created_at: datetime

class HealthResponse(BaseModel):
    status: str