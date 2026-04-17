from datetime import datetime
from enum import Enum
from uuid import UUID

from pydantic import BaseModel, Field


class TaskStatus(str, Enum):
    """Status válidos de uma tarefa."""

    pending = "pending"
    in_progress = "in_progress"
    done = "done"


class TaskPriority(str, Enum):
    """Nível de prioridade de uma tarefa."""

    low = "low"
    medium = "medium"
    high = "high"


class TaskCreate(BaseModel):
    """Payload para criação de uma nova tarefa."""

    title: str = Field(..., min_length=1, max_length=255)
    description: str | None = Field(default=None, max_length=1000)
    priority: TaskPriority = TaskPriority.medium


class TaskUpdate(BaseModel):
    """Payload para atualização parcial de uma tarefa."""

    title: str | None = Field(default=None, min_length=1, max_length=255)
    description: str | None = Field(default=None, max_length=1000)
    status: TaskStatus | None = None
    priority: TaskPriority | None = None


class TaskOut(BaseModel):
    """Representação de uma tarefa retornada pela API."""

    id: UUID
    title: str
    description: str | None
    status: TaskStatus
    priority: TaskPriority
    created_at: datetime

    model_config = {"from_attributes": True}
