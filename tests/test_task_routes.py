import pytest
from fastapi.testclient import TestClient

from app.api.deps import get_task_service
from app.main import app
from app.repositories.task_repository import TaskRepository
from app.services.priority_advisor import PriorityAdvisor
from app.services.task_service import TaskService


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------


@pytest.fixture
def client() -> TestClient:
    """TestClient com repositório em memória isolado por teste."""
    isolated_service = TaskService(
        repository=TaskRepository(),
        advisor=PriorityAdvisor(),
    )
    app.dependency_overrides[get_task_service] = lambda: isolated_service
    yield TestClient(app)
    app.dependency_overrides.clear()


@pytest.fixture
def created_task(client: TestClient) -> dict:
    """Tarefa criada via API para reuso nos testes."""
    response = client.post("/tasks", json={"title": "Tarefa base", "description": "Para testes"})
    return response.json()


# ---------------------------------------------------------------------------
# POST /tasks — 201 Created
# ---------------------------------------------------------------------------


def test_create_task_returns_201(client: TestClient):
    response = client.post("/tasks", json={"title": "Nova tarefa"})

    assert response.status_code == 201


def test_create_task_response_body(client: TestClient):
    response = client.post("/tasks", json={"title": "Tarefa X", "description": "Desc"})
    body = response.json()

    assert body["title"] == "Tarefa X"
    assert body["description"] == "Desc"
    assert body["status"] == "pending"
    assert "id" in body
    assert "created_at" in body
    assert "priority" in body


def test_create_task_without_description_returns_201(client: TestClient):
    response = client.post("/tasks", json={"title": "Sem descrição"})

    assert response.status_code == 201
    assert response.json()["description"] is None


def test_create_task_without_title_returns_422(client: TestClient):
    response = client.post("/tasks", json={"description": "Sem título"})

    assert response.status_code == 422


def test_create_task_with_empty_title_returns_422(client: TestClient):
    response = client.post("/tasks", json={"title": ""})

    assert response.status_code == 422


# ---------------------------------------------------------------------------
# GET /tasks — 200 OK
# ---------------------------------------------------------------------------


def test_list_tasks_returns_200(client: TestClient):
    response = client.get("/tasks")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_list_tasks_returns_created_task(client: TestClient, created_task: dict):
    response = client.get("/tasks")
    ids = [t["id"] for t in response.json()]

    assert created_task["id"] in ids


def test_list_tasks_filter_by_status_returns_200(client: TestClient, created_task: dict):
    response = client.get("/tasks?status=pending")

    assert response.status_code == 200
    assert all(t["status"] == "pending" for t in response.json())


def test_list_tasks_filter_by_invalid_status_returns_422(client: TestClient):
    response = client.get("/tasks?status=invalido")

    assert response.status_code == 422


# ---------------------------------------------------------------------------
# GET /tasks/{id} — 200 OK / 404
# ---------------------------------------------------------------------------


def test_get_task_by_id_returns_200(client: TestClient, created_task: dict):
    response = client.get(f"/tasks/{created_task['id']}")

    assert response.status_code == 200
    assert response.json()["id"] == created_task["id"]


def test_get_task_by_nonexistent_id_returns_404(client: TestClient):
    fake_id = "00000000-0000-0000-0000-000000000000"
    response = client.get(f"/tasks/{fake_id}")

    assert response.status_code == 404


# ---------------------------------------------------------------------------
# PATCH /tasks/{id} — 200 OK / 404
# ---------------------------------------------------------------------------


def test_update_task_returns_200(client: TestClient, created_task: dict):
    response = client.patch(
        f"/tasks/{created_task['id']}",
        json={"title": "Título atualizado"},
    )

    assert response.status_code == 200
    assert response.json()["title"] == "Título atualizado"


def test_update_task_status_returns_200(client: TestClient, created_task: dict):
    response = client.patch(
        f"/tasks/{created_task['id']}",
        json={"status": "in_progress"},
    )

    assert response.status_code == 200
    assert response.json()["status"] == "in_progress"


def test_update_task_with_invalid_status_returns_422(client: TestClient, created_task: dict):
    response = client.patch(
        f"/tasks/{created_task['id']}",
        json={"status": "invalido"},
    )

    assert response.status_code == 422


def test_update_nonexistent_task_returns_404(client: TestClient):
    fake_id = "00000000-0000-0000-0000-000000000000"
    response = client.patch(f"/tasks/{fake_id}", json={"title": "Qualquer"})

    assert response.status_code == 404


# ---------------------------------------------------------------------------
# DELETE /tasks/{id} — 204 No Content / 404
# ---------------------------------------------------------------------------


def test_delete_task_returns_204(client: TestClient, created_task: dict):
    response = client.delete(f"/tasks/{created_task['id']}")

    assert response.status_code == 204


def test_delete_task_removes_from_list(client: TestClient, created_task: dict):
    client.delete(f"/tasks/{created_task['id']}")
    response = client.get(f"/tasks/{created_task['id']}")

    assert response.status_code == 404


def test_delete_nonexistent_task_returns_404(client: TestClient):
    fake_id = "00000000-0000-0000-0000-000000000000"
    response = client.delete(f"/tasks/{fake_id}")

    assert response.status_code == 404


# ---------------------------------------------------------------------------
# GET /health
# ---------------------------------------------------------------------------


def test_health_returns_200():
    """Verifica o endpoint de health sem override de dependências."""
    with TestClient(app) as c:
        response = c.get("/health")
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ok"
    assert "timestamp" in body


# ---------------------------------------------------------------------------
# deps.py — funções reais sem dependency_overrides
# ---------------------------------------------------------------------------


def test_deps_get_task_service_returns_task_service_instance():
    """Garante que get_task_service instancia TaskService sem override."""
    from app.api.deps import get_task_service
    from app.services.task_service import TaskService

    service = get_task_service()
    assert isinstance(service, TaskService)


def test_deps_returns_same_repository_instance():
    """lru_cache garante singleton do repositório entre chamadas."""
    from app.api.deps import _get_repository

    assert _get_repository() is _get_repository()


def test_deps_returns_same_advisor_instance():
    """lru_cache garante singleton do advisor entre chamadas."""
    from app.api.deps import _get_advisor

    assert _get_advisor() is _get_advisor()
