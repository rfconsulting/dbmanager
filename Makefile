"""Makefile - Comandos comunes para desarrollo."""

.PHONY: help install dev test lint format clean run

help:
	@echo "DBManager - Disponible comandos:"
	@echo ""
	@echo "  make install    - Instala dependencias"
	@echo "  make dev        - Instala con extras de desarrollo"
	@echo "  make test       - Ejecuta tests"
	@echo "  make test-cov   - Tests con cobertura"
	@echo "  make lint       - Valida código (flake8, mypy, pylint)"
	@echo "  make format     - Formatea código (black)"
	@echo "  make clean      - Limpia archivos generados"
	@echo "  make run        - Ejecuta CLI"
	@echo ""

install:
	pip install -r requirements.txt

dev:
	pip install -e ".[dev]"

test:
	pytest tests/unit -v

test-cov:
	pytest --cov=dbmanager --cov-report=html --cov-report=term

test-integration:
	pytest tests/integration -v -m integration

lint:
	black --check dbmanager tests
	flake8 dbmanager tests
	mypy dbmanager

format:
	black dbmanager tests

clean:
	rm -rf build/ dist/ *.egg-info
	rm -rf .pytest_cache .mypy_cache .coverage htmlcov
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete

run:
	python -m dbmanager.cli.main

.DEFAULT_GOAL := help
