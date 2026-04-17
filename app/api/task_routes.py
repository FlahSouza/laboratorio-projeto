from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query, status

from app.models.task import TaskCreate, TaskOut, TaskStatus, TaskUpdate
from app.services.task_service import TaskService
from app.api.deps import get_task_service

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.post("", response_model=TaskOut, status_code=status.HTTP_201_CREATED)
def create_task(payload: TaskCreate, service: TaskService = Depends(get_task_service)):
    """Cria uma nova tarefa. Prioridade pode ser sugerida automaticamente."""
    return service.create(payload)


@router.get("", response_model=list[TaskOut], status_code=status.HTTP_200_OK)
def list_tasks(
    task_status: TaskStatus | None = Query(default=None, alias="status"),
    service: TaskService = Depends(get_task_service),
):
    """Lista todas as tarefas. Filtra por status se informado."""
    return service.list(status=task_status)


@router.get("/{task_id}", response_model=TaskOut, status_code=status.HTTP_200_OK)
def get_task(task_id: UUID, service: TaskService = Depends(get_task_service)):
    """Retorna uma tarefa pelo ID."""
    task = service.get_by_id(task_id)
    if task is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Tarefa não encontrada.")
    return task


@router.patch("/{task_id}", response_model=TaskOut, status_code=status.HTTP_200_OK)
def update_task(
    task_id: UUID,
    payload: TaskUpdate,
    service: TaskService = Depends(get_task_service),
):
    """Atualiza parcialmente uma tarefa."""
    task = service.update(task_id, payload)
    if task is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Tarefa não encontrada.")
    return task


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: UUID, service: TaskService = Depends(get_task_service)):
    """Remove uma tarefa pelo ID."""
    removed = service.delete(task_id)
    if not removed:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Tarefa não encontrada.")
