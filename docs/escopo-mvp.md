# Escopo MVP — Micro-API de Tarefas

## Objetivo

Desenvolver uma Micro-API RESTful para gerenciamento de tarefas destinada ao uso interno de equipe. O MVP deve permitir criar, listar, atualizar e remover tarefas, com autenticação básica e persistência de dados, sem dependências externas complexas.

---

## Requisitos Funcionais

### Tarefas (Tasks)

| ID   | Descrição |
|------|-----------|
| RF01 | Criar uma tarefa com título, descrição opcional, status e data de criação |
| RF02 | Listar todas as tarefas com suporte a filtro por status |
| RF03 | Obter detalhes de uma tarefa pelo seu identificador único |
| RF04 | Atualizar título, descrição e/ou status de uma tarefa existente |
| RF05 | Remover uma tarefa pelo seu identificador único |

### Status de Tarefas

Os status válidos são: `pending`, `in_progress`, `done`.

### Autenticação

| ID   | Descrição |
|------|-----------|
| RF06 | Autenticar requisições via token estático no header `Authorization: Bearer <token>` |
| RF07 | Rejeitar requisições sem token ou com token inválido com resposta `401 Unauthorized` |

---

## Requisitos Não Funcionais

| ID    | Descrição |
|-------|-----------|
| RNF01 | API deve responder em menos de 300ms para operações simples (CRUD) |
| RNF02 | Formato de troca de dados exclusivamente JSON |
| RNF03 | Persistência em banco de dados relacional leve (SQLite) para simplicidade de deploy |
| RNF04 | Código versionado em repositório Git com estrutura de projeto documentada |
| RNF05 | Endpoints documentados via OpenAPI/Swagger ou arquivo README com exemplos de requisição |
| RNF06 | Variáveis sensíveis (token, caminho do banco) gerenciadas via arquivo `.env` |
| RNF07 | Deploy executável com um único comando (ex: `docker compose up` ou `uvicorn`) |

---

## Fora de Escopo

- Interface gráfica (frontend) de qualquer tipo
- Autenticação multi-usuário, OAuth, JWT ou gerenciamento de sessões
- Controle de permissões por papéis (RBAC)
- Notificações (e-mail, push, webhooks)
- Integração com ferramentas externas (Jira, Trello, Slack, etc.)
- Histórico de alterações / auditoria de tarefas
- Suporte a múltiplos projetos ou workspaces
- Alta disponibilidade, replicação ou banco de dados em nuvem

---

## Critérios de Aceite do MVP

- Todos os endpoints de CRUD funcionando e validados via testes ou chamadas manuais documentadas
- Autenticação por token estático operacional
- Aplicação inicializável a partir do repositório com no máximo dois comandos
- Documentação mínima de endpoints disponível no `README.md`
