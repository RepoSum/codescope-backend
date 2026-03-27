from fastapi import FastAPI
from app.controllers.analysis_controller import router as analysis_router

app = FastAPI()


# Registrar rutas del módulo de análisis
app.include_router(analysis_router)