from pydantic import BaseModel
from datetime import datetime

class AnalysisResponse(BaseModel):
    sector: str
    generated_at: str
    report: str

class ErrorResponse(BaseModel):
    error: str
    detail: str