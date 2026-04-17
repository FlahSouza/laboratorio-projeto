from datetime import datetime, timezone
from uuid import UUID, uuid4

from app.models.task import TaskCreate, TaskOut, TaskPriority, TaskStatus, TaskUpdate


class _TaskRecord:
    """Representação interna de uma tarefa no repositório."""

    __slots__ = ("id", "title", "description", "status", "priority", "created_at")

    def __init__(
        self,
        id: UUID,
        title: str,
        description: str | None,
        status: TaskStatus,
        priority: TaskPriority,
        created_at: datetime,
    ) -> None:
        self.id = id
        self.title = title
        self.description = description
        self.status = status
        self.priority = priority
        self.created_at = created_at

    def to_out(self) -> TaskOut:
        return TaskOut(
            id=self.id,
            title=self.title,
            description=self.description,
            status=self.status,
            priority=self.priority,
            created_at=self.created_at,
        )


class TaskRepository:
    """Repositório em memória para tarefas. Substituível por implementação persistente."""

    def __init__(self) -> None:
        self._store: dict[UUID, _TaskRecord] = {}

    def create(self, payload: TaskCreate) -> TaskOut:
        """Persiste uma nova tarefa e retorna o objeto criado."""
        record = _TaskRecord(
            id=uuid4(),
            title=payload.title,
            description=payload.description,
            status=TaskStatus.pending,
            priority=payload.priority,
            created_at=datetime.now(timezone.utc),
        )
        self._store[record.id] = record
        return record.to_out()

    def list(self, status: TaskStatus | None = None) -> list[TaskOut]:
        """Retorna todas as tarefas, com filtro opcional por status."""
        records = self._store.values()
        if status is not None:
            records = (r for r in records if r.status == status)
        return [r.to_out() for r in records]

    def get_by_id(self, task_id: UUID) -> TaskOut | None:
        """Retorna uma tarefa pelo ID ou None se não encontrada."""
        record = self._store.get(task_id)
        return record.to_out() if record else None

    def update(self, task_id: UUID, payload: TaskUpdate) -> TaskOut | None:
        """Aplica atualização parcial e retorna o objeto atualizado, ou None se não encontrado."""
        record = self._store.get(task_id)
        if record is None:
            return None

        if payload.title is not None:
            record.title = payload.title
        if payload.description is not None:
            record.description = payload.description
        if payload.status is not None:
            record.status = payload.status
        if payload.priority is not None:
            record.priority = payload.priority

        return record.to_out()

    def delete(self, task_id: UUID) -> bool:
        """Remove uma tarefa. Retorna True se removida, False se não encontrada."""
        return self._store.pop(task_id, None) is not None
