import uuid

import pytest

from app.models.task import TaskCreate, TaskPriority, TaskStatus, TaskUpdate
from app.repositories.task_repository import TaskRepository
from app.services.priority_advisor import PriorityAdvisor
from app.services.task_service import TaskService


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------


@pytest.fixture
def service() -> TaskService:
    """TaskService com repositório em memória e advisor sem LLM."""
    return TaskService(repository=TaskRepository(), advisor=PriorityAdvisor())


@pytest.fixture
def created_task(service: TaskService):
    """Tarefa já criada para reuso nos testes."""
    payload = TaskCreate(title="Tarefa de teste", description="Descrição inicial")
    return service.create(payload)


# ---------------------------------------------------------------------------
# Criação
# ---------------------------------------------------------------------------


def test_create_task_returns_task_with_id(service: TaskService):
    payload = TaskCreate(title="Nova tarefa")
    task = service.create(payload)

    assert task.id is not None
    assert task.title == "Nova tarefa"
    assert task.status == TaskStatus.pending


def test_create_task_uses_medium_priority_by_default(service: TaskService):
    payload = TaskCreate(title="Tarefa comum")
    task = service.create(payload)

    assert task.priority == TaskPriority.medium


def test_create_task_advisor_suggests_high_priority_for_urgent_keyword(service: TaskService):
    payload = TaskCreate(title="Bug urgente em produção")
    task = service.create(payload)

    assert task.priority == TaskPriority.high


def test_create_task_advisor_suggests_low_priority_for_chore_keyword(service: TaskService):
    payload = TaskCreate(title="Chore de refactor no módulo X")
    task = service.create(payload)

    assert task.priority == TaskPriority.low


def test_create_task_persists_description(service: TaskService):
    payload = TaskCreate(title="Com descrição", description="Detalhes importantes")
    task = service.create(payload)

    assert task.description == "Detalhes importantes"


# ---------------------------------------------------------------------------
# Listagem
# ---------------------------------------------------------------------------


def test_list_returns_all_tasks(service: TaskService):
    service.create(TaskCreate(title="Tarefa A"))
    service.create(TaskCreate(title="Tarefa B"))

    tasks = service.list()

    assert len(tasks) == 2


def test_list_empty_when_no_tasks(service: TaskService):
    assert service.list() == []


def test_list_filters_by_status(service: TaskService):
    task = service.create(TaskCreate(title="Tarefa para filtrar"))
    service.update(task.id, TaskUpdate(status=TaskStatus.done))
    service.create(TaskCreate(title="Tarefa pendente"))

    done_tasks = service.list(status=TaskStatus.done)
    pending_tasks = service.list(status=TaskStatus.pending)

    assert len(done_tasks) == 1
    assert len(pending_tasks) == 1


# ---------------------------------------------------------------------------
# Busca por ID
# ---------------------------------------------------------------------------


def test_get_by_id_returns_correct_task(service: TaskService, created_task):
    task = service.get_by_id(created_task.id)

    assert task is not None
    assert task.id == created_task.id
    assert task.title == created_task.title


def test_get_by_id_returns_none_for_nonexistent_id(service: TaskService):
    result = service.get_by_id(uuid.uuid4())

    assert result is None


# ---------------------------------------------------------------------------
# Atualização
# ---------------------------------------------------------------------------


def test_update_task_title(service: TaskService, created_task):
    updated = service.update(created_task.id, TaskUpdate(title="Título atualizado"))

    assert updated is not None
    assert updated.title == "Título atualizado"


def test_update_task_status(service: TaskService, created_task):
    updated = service.update(created_task.id, TaskUpdate(status=TaskStatus.in_progress))

    assert updated is not None
    assert updated.status == TaskStatus.in_progress


def test_update_task_priority(service: TaskService, created_task):
    updated = service.update(created_task.id, TaskUpdate(priority=TaskPriority.high))

    assert updated is not None
    assert updated.priority == TaskPriority.high


def test_update_does_not_overwrite_untouched_fields(service: TaskService, created_task):
    updated = service.update(created_task.id, TaskUpdate(title="Novo título"))

    assert updated.description == created_task.description
    assert updated.status == created_task.status


def test_update_returns_none_for_nonexistent_id(service: TaskService):
    result = service.update(uuid.uuid4(), TaskUpdate(title="Qualquer"))

    assert result is None


# ---------------------------------------------------------------------------
# Exclusão
# ---------------------------------------------------------------------------


def test_delete_task_returns_true(service: TaskService, created_task):
    removed = service.delete(created_task.id)

    assert removed is True


def test_delete_task_removes_from_list(service: TaskService, created_task):
    service.delete(created_task.id)

    assert service.get_by_id(created_task.id) is None
    assert service.list() == []


def test_delete_returns_false_for_nonexistent_id(service: TaskService):
    result = service.delete(uuid.uuid4())

    assert result is False
