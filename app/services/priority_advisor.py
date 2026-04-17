import logging
import os

from app.models.task import TaskCreate, TaskPriority

logger = logging.getLogger(__name__)

_LLM_TIMEOUT = 5.0  # segundos

_KEYWORDS: dict[TaskPriority, list[str]] = {
    TaskPriority.high: ["urgente", "crítico", "bloqueado", "produção", "hotfix", "bug"],
    TaskPriority.low: ["melhoria", "refactor", "documentação", "chore", "opcional"],
}

_PROMPT_TEMPLATE = (
    "Você é um assistente de gestão de tarefas. "
    "Classifique a prioridade da tarefa abaixo como exatamente uma das opções: low, medium, high.\n\n"
    "Título: {title}\n"
    "Descrição: {description}\n\n"
    "Responda apenas com a palavra da prioridade, sem explicações."
)


class PriorityAdvisor:
    """Sugere prioridade via heurística local. Usa LLM se OPENAI_API_KEY estiver disponível."""

    def suggest(self, payload: TaskCreate) -> TaskPriority:
        """Retorna prioridade sugerida. Falha segura: sempre retorna um valor válido."""
        if os.getenv("OPENAI_API_KEY"):
            llm_result = self._suggest_via_llm(payload)
            if llm_result is not None:
                return llm_result
            logger.warning("PriorityAdvisor: LLM indisponível, usando heurística local.")

        return self._suggest_via_heuristic(payload)

    def _suggest_via_heuristic(self, payload: TaskCreate) -> TaskPriority:
        """Classifica por palavras-chave no título e descrição."""
        text = f"{payload.title} {payload.description or ''}".lower()
        for priority, keywords in _KEYWORDS.items():
            if any(kw in text for kw in keywords):
                return priority
        return payload.priority

    def _suggest_via_llm(self, payload: TaskCreate) -> TaskPriority | None:
        """Consulta a OpenAI e retorna a prioridade sugerida, ou None em caso de falha."""
        try:
            from openai import OpenAI  # importação tardia — sem custo se chave ausente

            client = OpenAI(timeout=_LLM_TIMEOUT)
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {
                        "role": "user",
                        "content": _PROMPT_TEMPLATE.format(
                            title=payload.title,
                            description=payload.description or "Sem descrição",
                        ),
                    }
                ],
                max_tokens=10,
                temperature=0,
            )
            raw = response.choices[0].message.content.strip().lower()
            return TaskPriority(raw)
        except Exception as exc:
            logger.warning("PriorityAdvisor: falha na chamada LLM (%s: %s)", type(exc).__name__, exc)
            return None
