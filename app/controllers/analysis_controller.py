from fastapi import APIRouter
from app.schemas.analysis_schema import AnalysisRequest, AnalysisResponse
from app.services.analysis_service import generate_mock_analysis

router = APIRouter(prefix="/analysis", tags=["Analysis"])


@router.post("/mock", response_model=AnalysisResponse)
def create_mock_analysis(request: AnalysisRequest):
     # Endpoint que recibe un repo y devuelve un análisis mock fijo
    return generate_mock_analysis(request)