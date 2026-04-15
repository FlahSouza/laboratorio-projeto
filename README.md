# Task API

Micro-API para gestão de tarefas com priorização assistida por IA.

## Objetivo

Fornecer uma API leve e extensível para criação, organização e priorização de tarefas, onde um modelo de linguagem sugere automaticamente a ordem de execução com base no contexto e critérios definidos pelo usuário.

## Stack

| Camada | Tecnologia |
|---|---|
| Framework | [FastAPI](https://fastapi.tiangolo.com/) |
| Linguagem | Python 3.12+ |
| Validação | Pydantic v2 |
| Servidor | Uvicorn |
| Testes | Pytest + httpx |
| IA | OpenAI API (GPT-4o) |

## Como rodar localmente

### Pré-requisitos

- Python 3.12+
- Chave de API da OpenAI

### Instalação

```bash
# Clone o repositório
git clone <url-do-repositorio>
cd Laboratorio-Projeto

# Ative o ambiente virtual
source .venv/bin/activate

# Instale as dependências
pip install -r requirements.txt

# Configure as variáveis de ambiente
cp .env.example .env
# Edite o .env com sua OPENAI_API_KEY
```

### Executando

```bash
uvicorn app.main:app --reload
```

A documentação interativa estará disponível em `http://localhost:8000/docs`.

### Testes

```bash
pytest
```

## Estrutura do Projeto

```
.
├── app/
│   ├── main.py          # Entry point da aplicação
│   ├── routers/         # Endpoints organizados por domínio
│   ├── models/          # Modelos Pydantic
│   ├── services/        # Lógica de negócio e integração com IA
│   └── core/            # Configurações e dependências
├── tests/
├── .env.example
├── requirements.txt
└── README.md
```

## Roadmap

### v0.1 — MVP (atual)
- [ ] CRUD de tarefas
- [ ] Endpoint de priorização via IA
- [ ] Documentação automática via Swagger

### v0.2 — Persistência
- [ ] Integração com banco de dados (SQLite → PostgreSQL)
- [ ] Migrações com Alembic

### v0.3 — Autenticação
- [ ] Autenticação JWT
- [ ] Controle de acesso por usuário

### v0.4 — Qualidade & Observabilidade
- [ ] Cobertura de testes ≥ 80%
- [ ] Logs estruturados
- [ ] Health check e métricas básicas

### v1.0 — Produção
- [ ] Containerização com Docker
- [ ] CI/CD pipeline
- [ ] Deploy em cloud

## Licença

MIT
