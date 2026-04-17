from uuid import UUID

from app.models.task import TaskCreate, TaskOut, TaskStatus, TaskUpdate
from app.repositories.task_repository import TaskRepository
from app.services.priority_advisor import PriorityAdvisor


class TaskService:
    """Orquestra as operações de tarefas, aplicando regras de negócio."""

    def __init__(
        self,
        repository: TaskRepository,
        advisor: PriorityAdvisor,
    ) -> None:
        self._repo = repository
        self._advisor = advisor

    def create(self, payload: TaskCreate) -> TaskOut:
        """Sugere prioridade via PriorityAdvisor antes de persistir a tarefa."""
        suggested_priority = self._advisor.suggest(payload)
        enriched = payload.model_copy(update={"priority": suggested_priority})
        return self._repo.create(enriched)

    def list(self, status: TaskStatus | None = None) -> list[TaskOut]:
        """Retorna todas as tarefas, com filtro opcional por status."""
        return self._repo.list(status=status)

    def get_by_id(self, task_id: UUID) -> TaskOut | None:
        """Retorna uma tarefa pelo ID ou None se não encontrada."""
        return self._repo.get_by_id(task_id)

    def update(self, task_id: UUID, payload: TaskUpdate) -> TaskOut | None:
        """Atualiza parcialmente uma tarefa. Retorna None se não encontrada."""
        return self._repo.update(task_id, payload)

    def delete(self, task_id: UUID) -> bool:
        """Remove uma tarefa. Retorna False se não encontrada."""
        return self._repo.delete(task_id)
