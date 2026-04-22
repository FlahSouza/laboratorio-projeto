PYTHON  ?= python3
VENV    := .venv
BIN     := $(VENV)/bin

.DEFAULT_GOAL := help

.PHONY: help install run test coverage

help:
	@echo ""
	@echo "  install   Cria o ambiente virtual e instala as dependências"
	@echo "  run       Inicia a API com hot-reload em http://localhost:8000"
	@echo "  test      Executa a suite de testes"
	@echo "  coverage  Executa os testes com relatório de cobertura"
	@echo ""

install:
	$(PYTHON) -m venv $(VENV)
	$(BIN)/pip install --upgrade pip -q
	$(BIN)/pip install -r requirements.txt

run:
	$(BIN)/uvicorn app.main:app --reload

test:
	$(BIN)/pytest -v

coverage:
	$(BIN)/pytest --cov=app --cov-report=term-missing
