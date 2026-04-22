from unittest.mock import MagicMock, patch

import pytest

from app.models.task import TaskCreate, TaskPriority
from app.services.priority_advisor import PriorityAdvisor


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------


@pytest.fixture
def advisor() -> PriorityAdvisor:
    return PriorityAdvisor()


def _payload(title: str, description: str | None = None, priority: TaskPriority = TaskPriority.medium) -> TaskCreate:
    return TaskCreate(title=title, description=description, priority=priority)


# ---------------------------------------------------------------------------
# Heurística local — sem OPENAI_API_KEY
# ---------------------------------------------------------------------------


def test_heuristic_suggests_high_for_keyword_in_title(advisor: PriorityAdvisor, monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    assert advisor.suggest(_payload("Bug crítico no login")) == TaskPriority.high


def test_heuristic_suggests_high_for_keyword_in_description(advisor: PriorityAdvisor, monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    assert advisor.suggest(_payload("Falha no sistema", "Bloqueado aguardando deploy")) == TaskPriority.high


def test_heuristic_suggests_high_for_each_keyword(advisor: PriorityAdvisor, monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    high_keywords = ["urgente", "crítico", "bloqueado", "produção", "hotfix", "bug"]
    for kw in high_keywords:
        result = advisor.suggest(_payload(f"Tarefa {kw}"))
        assert result == TaskPriority.high, f"Esperado high para keyword '{kw}'"


def test_heuristic_suggests_low_for_keyword_in_title(advisor: PriorityAdvisor, monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    assert advisor.suggest(_payload("Chore de limpeza do módulo")) == TaskPriority.low


def test_heuristic_suggests_low_for_keyword_in_description(advisor: PriorityAdvisor, monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    assert advisor.suggest(_payload("Ajuste interno", "Refactor da camada de repositório")) == TaskPriority.low


def test_heuristic_suggests_low_for_each_keyword(advisor: PriorityAdvisor, monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    low_keywords = ["melhoria", "refactor", "documentação", "chore", "opcional"]
    for kw in low_keywords:
        result = advisor.suggest(_payload(f"Tarefa {kw}"))
        assert result == TaskPriority.low, f"Esperado low para keyword '{kw}'"


def test_heuristic_returns_payload_priority_when_no_keyword_matches(advisor: PriorityAdvisor, monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    assert advisor.suggest(_payload("Reunião de alinhamento", priority=TaskPriority.medium)) == TaskPriority.medium


def test_heuristic_is_case_insensitive(advisor: PriorityAdvisor, monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    assert advisor.suggest(_payload("URGENTE: sistema fora do ar")) == TaskPriority.high


# ---------------------------------------------------------------------------
# Chamada LLM quando OPENAI_API_KEY está presente
# ---------------------------------------------------------------------------


def _mock_llm_response(priority_text: str) -> MagicMock:
    """Cria um mock da resposta da OpenAI com o texto de prioridade informado."""
    message = MagicMock()
    message.content = priority_text
    choice = MagicMock()
    choice.message = message
    response = MagicMock()
    response.choices = [choice]
    return response


def test_llm_is_called_when_api_key_is_set(advisor: PriorityAdvisor, monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "test-key")
    mock_response = _mock_llm_response("high")

    with patch("app.services.priority_advisor.PriorityAdvisor._suggest_via_llm", return_value=TaskPriority.high) as mock_llm:
        result = advisor.suggest(_payload("Qualquer tarefa"))

    mock_llm.assert_called_once()
    assert result == TaskPriority.high


def test_llm_returns_high_priority(advisor: PriorityAdvisor, monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "test-key")
    with patch.object(advisor, "_suggest_via_llm", return_value=TaskPriority.high):
        assert advisor.suggest(_payload("Qualquer")) == TaskPriority.high


def test_llm_returns_medium_priority(advisor: PriorityAdvisor, monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "test-key")
    with patch.object(advisor, "_suggest_via_llm", return_value=TaskPriority.medium):
        assert advisor.suggest(_payload("Qualquer")) == TaskPriority.medium


def test_llm_returns_low_priority(advisor: PriorityAdvisor, monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "test-key")
    with patch.object(advisor, "_suggest_via_llm", return_value=TaskPriority.low):
        assert advisor.suggest(_payload("Qualquer")) == TaskPriority.low


# ---------------------------------------------------------------------------
# Fallback: LLM falha → heurística local
# ---------------------------------------------------------------------------


def test_fallback_to_heuristic_when_llm_returns_none(advisor: PriorityAdvisor, monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "test-key")
    with patch.object(advisor, "_suggest_via_llm", return_value=None):
        result = advisor.suggest(_payload("Bug urgente no sistema"))
    assert result == TaskPriority.high


def test_fallback_to_heuristic_when_llm_raises_exception(advisor: PriorityAdvisor, monkeypatch):
    """_suggest_via_llm captura exceções internamente e retorna None — suggest() faz fallback."""
    monkeypatch.setenv("OPENAI_API_KEY", "test-key")

    # Simula falha na construção do client OpenAI (ex: timeout, erro de rede)
    with patch("builtins.__import__", side_effect=lambda name, *a, **kw: (_ for _ in ()).throw(Exception("timeout")) if name == "openai" else __import__(name, *a, **kw)):
        result = advisor._suggest_via_llm(_payload("Chore de limpeza"))

    assert result is None


def test_fallback_returns_payload_priority_when_llm_fails_and_no_keyword(advisor: PriorityAdvisor, monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "test-key")
    with patch.object(advisor, "_suggest_via_llm", return_value=None):
        result = advisor.suggest(_payload("Reunião semanal", priority=TaskPriority.medium))
    assert result == TaskPriority.medium


def test_llm_is_not_called_without_api_key(advisor: PriorityAdvisor, monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    with patch.object(advisor, "_suggest_via_llm") as mock_llm:
        advisor.suggest(_payload("Qualquer"))
    mock_llm.assert_not_called()


# ---------------------------------------------------------------------------
# Caminho feliz do _suggest_via_llm com client OpenAI mockado
# ---------------------------------------------------------------------------


def _make_openai_mock(priority_text: str) -> MagicMock:
    """Monta mock completo do client OpenAI simulando resposta válida."""
    message = MagicMock()
    message.content = priority_text
    choice = MagicMock()
    choice.message = message
    response = MagicMock()
    response.choices = [choice]

    client_mock = MagicMock()
    client_mock.chat.completions.create.return_value = response
    return client_mock


@pytest.mark.parametrize("llm_response,expected", [
    ("high", TaskPriority.high),
    ("medium", TaskPriority.medium),
    ("low", TaskPriority.low),
    ("  HIGH\n", TaskPriority.high),   # valida strip + lower
])
def test_suggest_via_llm_parses_response_correctly(advisor: PriorityAdvisor, monkeypatch, llm_response, expected):
    monkeypatch.setenv("OPENAI_API_KEY", "test-key")
    with patch("openai.OpenAI", return_value=_make_openai_mock(llm_response)):
        result = advisor._suggest_via_llm(_payload("Qualquer tarefa"))
    assert result == expected


def test_suggest_via_llm_sends_title_and_description_in_prompt(advisor: PriorityAdvisor, monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "test-key")
    client_mock = _make_openai_mock("medium")
    with patch("openai.OpenAI", return_value=client_mock):
        advisor._suggest_via_llm(_payload("Meu titulo", "Minha descricao"))

    call_kwargs = client_mock.chat.completions.create.call_args
    prompt_content = call_kwargs.kwargs["messages"][0]["content"]
    assert "Meu titulo" in prompt_content
    assert "Minha descricao" in prompt_content


def test_suggest_via_llm_uses_sem_descricao_when_description_is_none(advisor: PriorityAdvisor, monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "test-key")
    client_mock = _make_openai_mock("low")
    with patch("openai.OpenAI", return_value=client_mock):
        advisor._suggest_via_llm(_payload("So titulo"))

    prompt_content = client_mock.chat.completions.create.call_args.kwargs["messages"][0]["content"]
    assert "Sem descri" in prompt_content


def test_suggest_via_llm_returns_none_when_response_is_invalid_enum(advisor: PriorityAdvisor, monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "test-key")
    with patch("openai.OpenAI", return_value=_make_openai_mock("urgente")):
        result = advisor._suggest_via_llm(_payload("Qualquer"))
    assert result is None
