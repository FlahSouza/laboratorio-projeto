# Task API — MVP

Micro-API RESTful para gestão de tarefas com priorização assistida por IA, voltada para uso interno de equipe.

## Sumário

- [Stack](#stack)
- [Arquitetura](#arquitetura)
- [Instalação e execução](#instalação-e-execução)
- [Endpoints](#endpoints)
- [Priorização por IA](#priorização-por-ia)
- [Testes](#testes)
- [Limitações do MVP](#limitações-do-mvp)
- [Próximos passos](#próximos-passos)

---

## Stack

| Camada | Tecnologia |
|---|---|
| Framework | [FastAPI](https://fastapi.tiangolo.com/) |
| Linguagem | Python 3.13+ |
| Validação | Pydantic v2 |
| Servidor | Uvicorn |
| Persistência | In-memory (MVP) |
| Testes | Pytest + HTTPX |
| IA (opcional) | OpenAI API — `gpt-4o-mini` |

> **Makefile disponível:** `make run`, `make test`, `make install` são atalhos para os comandos abaixo.

---

## Arquitetura

```
app/
├── main.py                  # Entry point — registra routers
├── api/
│   ├── task_routes.py       # Endpoints REST de /tasks
│   └── deps.py              # Injeção de dependências (FastAPI)
├── models/
│   └── task.py              # Schemas Pydantic: TaskCreate, TaskUpdate, TaskOut
├── services/
│   ├── task_service.py      # Regras de negócio — orquestra repository e advisor
│   └── priority_advisor.py  # Sugestão de prioridade: heurística + LLM opcional
└── repositories/
    └── task_repository.py   # Persistência em memória (substituível por SQLite/PG)

tests/
├── test_task_routes.py      # Testes de rota com TestClient
├── test_task_service.py     # Testes do TaskService
└── test_priority_advisor.py # Testes do PriorityAdvisor (heurística + fallback)
```

**Decisões de design:**
- `PriorityAdvisor` é separado do `TaskService` para que a lógica de IA possa ser substituída ou desabilitada sem afetar o CRUD
- `TaskRepository` encapsula o store em memória para facilitar a troca por SQLite/PG no futuro (ver v0.2)

**Fluxo de dados:**

```
Cliente HTTP
  └─► TaskRouter
        └─► TaskService
              ├─► PriorityAdvisor  ──► OpenAI (opcional, com fallback heurístico)
              └─► TaskRepository  ──► Store em memória
```

---

## Instalação e execução

### Pré-requisitos

- Python 3.13+
- (Opcional) Chave de API da OpenAI para priorização via LLM

### Instalação

```bash
git clone <url-do-repositorio>
cd Laboratorio-Projeto

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

pip install -r requirements.txt

cp .env.example .env             # edite conforme necessário
```

### Variáveis de ambiente

| Variável | Obrigatória | Descrição |
|---|---|---|
| `OPENAI_API_KEY` | Não | Habilita sugestão de prioridade via LLM |

### Executando

```bash
uvicorn app.main:app --reload
# Porta em uso? Adicione: --port 8001
```

API disponível em `http://localhost:8000`
Documentação interativa: `http://localhost:8000/docs`
Health check: `http://localhost:8000/health`

**Verificação rápida:**
```bash
curl http://localhost:8000/health
# Esperado: {"status": "ok"}
```

---

## Endpoints

### `POST /tasks` — Criar tarefa

```bash
curl -X POST http://localhost:8000/tasks \
  -H "Content-Type: application/json" \
  -d '{"title": "Corrigir bug urgente", "description": "Erro em produção"}'
```

```json
{
  "id": "3fa85f64-5717-4562-b3fc-2c963f66afa6",
  "title": "Corrigir bug urgente",
  "description": "Erro em produção",
  "status": "pending",
  "priority": "high",
  "created_at": "2026-04-17T19:00:00Z"
}
```

### `GET /tasks` — Listar tarefas

```bash
curl http://localhost:8000/tasks
curl "http://localhost:8000/tasks?status=pending"
```

### `GET /tasks/{id}` — Obter tarefa

```bash
curl http://localhost:8000/tasks/3fa85f64-5717-4562-b3fc-2c963f66afa6
```

### `PATCH /tasks/{id}` — Atualizar tarefa (parcial)

```bash
curl -X PATCH http://localhost:8000/tasks/3fa85f64-5717-4562-b3fc-2c963f66afa6 \
  -H "Content-Type: application/json" \
  -d '{"status": "in_progress"}'
```

### `DELETE /tasks/{id}` — Remover tarefa

```bash
curl -X DELETE http://localhost:8000/tasks/3fa85f64-5717-4562-b3fc-2c963f66afa6
```

### Status HTTP por operação

| Operação | Sucesso | Validação | Não encontrado |
|---|---|---|---|
| POST | `201` | `422` | — |
| GET (lista) | `200` | `422` | — |
| GET (por ID) | `200` | — | `404` |
| PATCH | `200` | `422` | `404` |
| DELETE | `204` | — | `404` |

---

## Priorização por IA

O componente `PriorityAdvisor` sugere automaticamente a prioridade (`low`, `medium`, `high`) de cada tarefa criada.

### Modo sem chave — padrão, sem custo

Classifica por palavras-chave no título e descrição:

| Prioridade | Palavras-chave |
|---|---|
| `high` | urgente, crítico, bloqueado, produção, hotfix, bug |
| `low` | melhoria, refactor, documentação, chore, opcional |
| `medium` | qualquer outro caso |

### Modo com `OPENAI_API_KEY`

Quando a variável está definida, o advisor consulta `gpt-4o-mini` com timeout de 5 segundos.

**Prompt enviado ao modelo:**
```
Classifique a prioridade da tarefa como exatamente uma das opções: 'low', 'medium' ou 'high'.
Título: {title}
Descrição: {description}
Responda apenas com a palavra da prioridade, sem explicação.
```

Em caso de falha (rede, rate limit, resposta fora do enum), o sistema aplica automaticamente a heurística local — sem interromper a requisição.

**Custo estimado:** ~$0,0001 por tarefa criada com `gpt-4o-mini`.

---

## Testes

```bash
pytest                              # todos os testes
pytest tests/test_task_routes.py -v
pytest tests/test_task_service.py -v
pytest tests/test_priority_advisor.py -v
pytest --cov=app --cov-report=term-missing  # com cobertura
```

| Suite | Testes | Cobertura |
|---|---|---|
| `test_task_routes.py` | 18 | Endpoints REST — status 200, 201, 204, 404, 422 |
| `test_task_service.py` | 18 | CRUD + filtros + PriorityAdvisor integrado |
| `test_priority_advisor.py` | 16 | Heurística, LLM mockado, fallback por exceção |

---

## Limitações do MVP

- **Persistência em memória:** os dados são perdidos ao reiniciar a aplicação
- **Sem autenticação:** qualquer cliente pode acessar todos os endpoints
- **Sem paginação:** `GET /tasks` retorna todas as tarefas sem limite
- **Token LLM estático:** sem controle de custo, quota ou cache de respostas
- **Single-instance:** sem suporte a múltiplos workers compartilhando estado

---

## Próximos passos

| Release | Funcionalidade |
|---|---|
| v0.2 | Persistência com SQLite e repositório substituível |
| v0.2 | Autenticação por token estático via `Authorization: Bearer` |
| v0.3 | Paginação em `GET /tasks` |
| v0.3 | Cache de sugestões do LLM por hash do conteúdo |
| v0.4 | Logs estruturados e métricas de uso |
| v1.0 | Containerização com Docker e pipeline CI/CD |

---

## Licença

MIT
