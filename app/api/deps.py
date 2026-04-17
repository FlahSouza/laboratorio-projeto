from functools import lru_cache

from app.repositories.task_repository import TaskRepository
from app.services.priority_advisor import PriorityAdvisor
from app.services.task_service import TaskService


@lru_cache(maxsize=1)
def _get_repository() -> TaskRepository:
    return TaskRepository()


@lru_cache(maxsize=1)
def _get_advisor() -> PriorityAdvisor:
    return PriorityAdvisor()


def get_task_service() -> TaskService:
    """Dependência FastAPI — retorna instância compartilhada do TaskService."""
    return TaskService(repository=_get_repository(), advisor=_get_advisor())
