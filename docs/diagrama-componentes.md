```mermaid
flowchart TD
    Client(["🖥️ Cliente HTTP"])

    subgraph API ["Camada API (FastAPI)"]
        Router["TaskRouter\n/tasks"]
        AuthMiddleware["AuthMiddleware\nBearer Token"]
    end

    subgraph Service ["Camada Service"]
        TaskService["TaskService\nRegras de negócio"]
        PriorityAdvisor["PriorityAdvisor\nSugere prioridade"]
    end

    subgraph Repository ["Camada Repository"]
        TaskRepository["TaskRepository\nCRUD"]
    end

    subgraph Infra ["Infraestrutura"]
        DB[("SQLite\ntasks.db")]
        Env["📄 .env\nAPI_TOKEN / DB_PATH"]
    end

    Client -->|"HTTP Request"| AuthMiddleware
    AuthMiddleware -->|"401 se inválido"| Client
    AuthMiddleware -->|"Autorizado"| Router
    Router -->|"Chama"| TaskService
    TaskService -->|"Consulta"| PriorityAdvisor
    PriorityAdvisor -->|"Sugestão de prioridade"| TaskService
    TaskService -->|"Persiste / Consulta"| TaskRepository
    TaskRepository -->|"SQL"| DB
    AuthMiddleware -.->|"Lê token"| Env
    TaskRepository -.->|"Lê caminho"| Env
```
