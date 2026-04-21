from datetime import datetime, timezone
from fastapi import FastAPI
from pydantic import BaseModel

from app.api.task_routes import router as task_router

app = FastAPI(
    title="Task API",
    description="Micro-API para gestão de tarefas com priorização assistida por IA.",
    version="0.1.0",
)

app.include_router(task_router)


class HealthResponse(BaseModel):
    status: str
    timestamp: datetime


@app.get("/health", response_model=HealthResponse, tags=["infra"])
def health() -> HealthResponse:
    return HealthResponse(status="ok", timestamp=datetime.now(tz=timezone.utc))
