from pydantic import BaseModel
from typing import List, Optional


# 📥 Request (lo que entra al endpoint)
class AnalysisRequest(BaseModel):
    repoUrl: str
    focus: Optional[List[str]] = None


# 📤 Response (lo que devuelve el endpoint)
class AnalysisResponse(BaseModel):
    summary: str
    detected_structure: List[str]
    possible_risks: List[str]
    recommendation: str