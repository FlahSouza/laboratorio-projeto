# Capitulo 1 - Prompts para codex/copilot
## Prompt 1 - `.gitignore``

```text
Contexto: Estou iniciando uma API Python com FastAPI em um repositorio de produto.
Objetivo: Gere um arquivo .gitignore para Python, ambiente virtual, cache de testes e configurações locais do editor.
Estilo: Organize por sessões com comentários.
Resposta: Forneça apenas o conteudo do arquivo .gitignore

### Prompt 2 -  README Inicial

Contexto: MVP de micro-API para gstão de tarefas com priorizaçao assistida por IA
Objetivo: Escrever um README inicial com objetivo, stack, como rodar localmente e roadmap de releases.
Estilo: Markdown simples, direto e profissional.
Resposta: Forneça o README completo.

## Prompt 3 - Endpoint de healthcheck

Contexto: Projeto em Python 3.11 com FastAPI
Objetivo: Criar app/Main.py com uma instancia de FastAPI e Endpoint GET /health retornando status ok e timestamp.
Estilo: Tipagem e codigo limpo.
REsposta:Forneça apenas o codigo de app/main.py

## Prompt 4 - Revisão Critica

Analise o código gerado para app/main.py e responda:
1) Quais riscos técnicos existem?
2) O que pode quebrar em Produção?
3) Quais testes minimos devo criar agora?
Resposta curta em checklist

## Prompt 5 - Mensagem de commit
Contexto: Adicionei estrutura inicial, README, .gitignore e endpoint /health
Objetivo: Gerar uma mensagem de commit no padrão Conventional Commits.
Resposta: Apenas uma linha de commit



# Capitulo 2
## Prompt 1 - Escopo MVP

Contexto: MVP de Micro-API de tarefas para o uso de equipe interna.
Objetivo: Gerar documento de escopo com objetivo, requisitos funcionais, não funcionais e fora de escopo.
Estilo: Linguagem tecnica, direta, em Markdown
Resposta: Forneça o conteudo completo de docs/escopo-mvp.md

## Prompt 2 - Backlog por Releases

Contexto: O produto será entregue em 3 releases, core, qualidade e entrega final
Objetivo: Criar backlog minimo com IDs RF/RT e criterios de aceite
Estilo: Checklist Markdown
Resposta: Conteudo de docs/backlog.md

##Prompt 3 - Arquitetura Mermaid

Contexto: FastAPI com camadas API, Service, Repository e componente PriorityAdvisor.
Objetivo: Gerar diagrama Mermaid de componentes e fluxo de dados.
Estilo: Simples, Legivel e versionavel
Resposta: Apenas bloco Mermaid com o arquivo no repositorio.

##Prompt 4 - Conventional Commits

Contexto: Adicionei docs/escopo-mpv.md, docs/diagrama-componentes.md e docs/backlog.md
Objetivo: Sugerir 3 mensagens de commit no padrao Conventional Commits.
Resposta: Apenas 3 linhas de commit.

##Prompt 5 - Revisao de Planejamento

1) O que está grande demais para a release inicial?
2) O que esta faltando para testabilidade?
3) Quais os 3 riscos tecnicos devo mitigar antes da implementação?
Resposta em bullets curtos


#Capitulo 3

##Prompt 1 - Modelo Pydantic

Contexto: Api de Tarefas em FastAPI, para uso interno de equipe.
Objetivo: Gerar modelos TaskCreate, TaskUpdate e TaskOut com tipagem e validacoes.
Estilo: Pydantic v2, codigo limpo e docstrings curtas.
Resposta: Apenas codigo de app/models/task.py.

##Prompt 2 - Repositorio inicial

Contexto: Preciso de perscistencia inicial enxuta para viabilizar a primeira release
Objetivo: Criar TaskRepository em memoria com create, list, get_by_id, update e delete
Estilo: Python tipado, sem dependencias externas
Resposta: Código completo de app/repositories/task_repositoy.py.

##Promt 3 - Service com regra de Prioridade

Contexto: A prioridade da tarefa pode ser sugerida automaticamente.
Objetivo: Criar TaskService que use TaskRepository e PriorityAdvisor.
Estilo: Separar regra de negocio da camada de API.
Resposta: Codigo de app/services/task_service.py.

##Prompt 4 - PriorityAdvisor com Fallback

Contexto: Quero rodar SEM custo de API quando não houver chave.
objetivo: Implementar PriorityAdvisor com heuristica local e chamada opcional a LLM quando OPENAI_API_KEY existir.
Estilo: Falha segura, timeout e fallback obrigatório.
Resposta: Codigo de app/services/priority_advisor.py

##Promt 5 - Rotas CRUD

Contexto: FastAPI com TaskService pronto.
Objetivo: Criar rotas POST/GET/PUT/DELETE para tarefas com status HTTP corretos e tratamento de 404.
Estilo: Router separado em app/api/task_routes.py
Resposta: Apenas o codigo do arquivo.

##Prompt 6 Revisao Tecnica

Revise os arquivos do core da API e responda:
1) Quais pontos de acoplamentos estao altos?
2) Onde Faltam validacoes?
3) Quais 5 testes devo priorizar na proxima release?
Resposta em checklist

Capituko 4 

##Prompt 1 - Teste do Service


Contexto: Tenho TaskService com CRUD de tarefas.
Objetivo: Gerar suite Pytest cobrindo criacao, listagem, atualizacao, exclusao e caso de erro por ID inexistente.
Estilo: Testes claros, nomes descritivos e fixtures simples.
Resposta: Codigo completo test/test_task_service.py.

##Prompt 2 - Teste do PriorityAvisor

Contexto: PriorityAdvisor possui heuristica local e fallback quando chamada externa falha.
Objetivo: GErar testes para os tres niveis de prioridade e para fallback.
Estilo: Usar monkeypatch quando necessario.
Resposta: Codigo de tests/test_priority_advisor.py.

##Prompt 3 - Teste da APi

Contexto: API FastAPI com endpoint GRUD de /tasks.
Objetivo: Criar testes de rota TestClient para status 200, 201, 204 e 404.
Estilo: Isolar dependencia de repositorio para evitar estado global entre testes.
Resposta: Codigo de tests/test_task_routes.py. 


##Prompt 4 - README final tecnico

Contexto: MVP de Micro-API de tarefas com prioridade assistida por IA.
Objetivo: Gerar README completo com instalacao, execucao, testes, arquitetura, uso da IA, limitaceos e proximos passos.
Estilo: Markdown profissional e objeitvo.
Resposta: README inteiro.

##Prompt 5 - Revesiao de Qualidade

Com base no codigo e nos testes atuais, gere um checklist com:
- Riscos tecnicos restantes
- Gaps de cobertura de teste
- Melhorias prioritarias para a proxima release.
Resposta em bullets curtos


Capitulo 5

##Prompt 1 - Makefile

Contexto: Projeto FastAPI com comandos de instalar dependencias, executar api e rodar testes.
Objetivo: Gerar Makefile com targets install, run e test.
Estilo: Simples e portavel.
Resposta: Conteudo completo de Makefile 

##Prompt 2 - .env.example

Contexto: O projeto usa integraçao opcional de LLM
Objetivo: Criar arquivo .env.example com variaveis necessarias e valores placeholder seguros.
Estilo: Minimalista.
Resposta: Apenas conteudo do arquivo 

##Prompt 3 - Revisao de README
Analise meu README e responda:
1) O que falta para ser reproduzivel em maquina limpa?
2) Quais sessoes estao fracas para onboardng tecnico?
3) Como melhorar a secao de uso da IA?
Resposta: Lista Completa

##Prompt 4 - Checklist de RElease

Contexto: Vou publicar a versao v1.0.0 no Github
Objetivo: Gerar checklist final com os itens tecnicos e de documentacao para release.
Estilo: Checkbox Markdown
Resposta: Lista Completa.


##Prompt 5 - Script de demo tecnica
Conxtexto: Preciso apresentar o MVP em 5 minutos para stakeholders tecnicos.
Objetivo: Criar roteiro com tempos por bloco e comandos para mostrar no terminal.
Estilo: Direto, sem marketing.
Resposta: Roteiro em markdown em um arquivo em docs, mas esse arquivo nao pode subir para o github.