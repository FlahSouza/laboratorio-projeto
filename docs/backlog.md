# Backlog MVP — Micro-API de Tarefas

> Organizado em 3 releases: **Core**, **Qualidade** e **Entrega Final**.
> IDs de requisito seguem o padrão `RF` (funcional) e `RT` (técnico/não-funcional).

---

## Release 1 — Core

> Funcionalidades mínimas para que a API seja operável.

### RF01 — Criar tarefa

- [ ] `POST /tasks` aceita payload JSON com `title` (obrigatório), `description` (opcional)
- [ ] Tarefa criada com `id` único (UUID), `status` padrão `pending` e `created_at` gerado automaticamente
- [ ] Retorna `201 Created` com o objeto da tarefa criada
- [ ] Retorna `422 Unprocessable Entity` se `title` estiver ausente ou vazio

### RF02 — Listar tarefas

- [ ] `GET /tasks` retorna array JSON com todas as tarefas
- [ ] Suporta query param `?status=` para filtrar por `pending`, `in_progress` ou `done`
- [ ] Retorna `200 OK` com array vazio `[]` quando não há tarefas
- [ ] Retorna `400 Bad Request` se o valor de `?status=` for inválido

### RF03 — Obter tarefa por ID

- [ ] `GET /tasks/{id}` retorna o objeto completo da tarefa
- [ ] Retorna `200 OK` com o objeto da tarefa
- [ ] Retorna `404 Not Found` se o `id` não existir

### RF04 — Atualizar tarefa

- [ ] `PATCH /tasks/{id}` aceita um ou mais campos: `title`, `description`, `status`
- [ ] Apenas os campos enviados são atualizados (atualização parcial)
- [ ] Retorna `200 OK` com o objeto atualizado
- [ ] Retorna `404 Not Found` se o `id` não existir
- [ ] Retorna `422 Unprocessable Entity` se `status` receber valor inválido

### RF05 — Remover tarefa

- [ ] `DELETE /tasks/{id}` remove a tarefa do banco de dados
- [ ] Retorna `204 No Content` em caso de sucesso
- [ ] Retorna `404 Not Found` se o `id` não existir

### RT01 — Persistência (RNF03)

- [ ] Banco de dados SQLite configurado e inicializado automaticamente na primeira execução
- [ ] Caminho do arquivo `.db` configurável via variável de ambiente

### RT02 — Variáveis de ambiente (RNF06)

- [ ] Arquivo `.env.example` presente no repositório com todas as variáveis necessárias
- [ ] Aplicação não inicia sem as variáveis obrigatórias definidas

---

## Release 2 — Qualidade

> Autenticação, testes e documentação técnica.

### RF06 — Autenticação por token estático

- [ ] Todas as rotas exigem header `Authorization: Bearer <token>`
- [ ] Token configurado via variável de ambiente `API_TOKEN`
- [ ] Retorna `401 Unauthorized` para requisições sem header ou com token incorreto
- [ ] Retorna `403 Forbidden` para token expirado ou revogado (se aplicável)

### RF07 — Rejeição de requisições não autenticadas

- [ ] Requisição sem header `Authorization` retorna `401` com mensagem descritiva
- [ ] Requisição com token malformado retorna `401` com mensagem descritiva
- [ ] Nenhum endpoint é acessível sem autenticação válida

### RT03 — Testes automatizados

- [ ] Cobertura de testes para todos os endpoints (RF01–RF05)
- [ ] Testes de autenticação (RF06–RF07) cobrindo cenários válidos e inválidos
- [ ] Suite de testes executável com um único comando (ex: `pytest` ou `npm test`)
- [ ] Todos os testes passam sem erros no ambiente local

### RT04 — Validação de entrada (RNF02)

- [ ] Todos os endpoints retornam `Content-Type: application/json`
- [ ] Payloads inválidos (não-JSON) retornam `400 Bad Request`
- [ ] Campos com tipos incorretos retornam `422 Unprocessable Entity` com detalhes do erro

---

## Release 3 — Entrega Final

> Documentação, deploy e critérios de aceite do MVP.

### RT05 — Documentação de endpoints (RNF05)

- [ ] `README.md` contém exemplos de requisição e resposta para cada endpoint
- [ ] Documentação OpenAPI disponível em `/docs` ou `/openapi.json` (se framework suportar)
- [ ] Todos os campos de request/response estão descritos com tipo e obrigatoriedade

### RT06 — Deploy simplificado (RNF07)

- [ ] Aplicação sobe com no máximo dois comandos a partir de um clone limpo do repositório
- [ ] `Dockerfile` ou `docker-compose.yml` presente e funcional
- [ ] Porta de exposição configurável via variável de ambiente

### RT07 — Versionamento e estrutura (RNF04)

- [ ] Repositório Git com histórico limpo e mensagens de commit descritivas
- [ ] Estrutura de diretórios documentada no `README.md`
- [ ] Arquivo `.gitignore` cobrindo `.env`, `*.db`, `__pycache__`, etc.

### RT08 — Performance (RNF01)

- [ ] Operações de CRUD respondem em menos de 300ms em ambiente local
- [ ] Sem consultas N+1 ou operações bloqueantes desnecessárias
