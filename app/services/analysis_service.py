from app.schemas.analysis_schema import AnalysisRequest, AnalysisResponse


def generate_mock_analysis(request: AnalysisRequest) -> AnalysisResponse:
    return AnalysisResponse(
        summary=f"Se analizó el repositorio {request.repoUrl}. El proyecto presenta una estructura básica y entendible.",
        detected_structure=[
            "controllers",
            "services",
            "schemas",
            "main.py"
        ],
        possible_risks=[
            "Falta manejo avanzado de errores",
            "No hay autenticación implementada",
            "La validación de datos es mínima"
        ],
        recommendation="El proyecto es una buena base para seguir iterando, pero conviene reforzar validaciones, manejo de errores y cobertura de pruebas."
    )