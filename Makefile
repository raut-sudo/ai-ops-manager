.PHONY: help install dev lint format check test test-cov test-unit test-integration clean docker-build docker-up docker-down migrate seed

help:
	@echo "Available commands:"
	@echo "  make install          Install dependencies"
	@echo "  make dev              Run development server"
	@echo "  make lint             Run ruff linter"
	@echo "  make format           Format code with ruff"
	@echo "  make check            Run ruff check and format"
	@echo "  make test             Run all tests"
	@echo "  make test-cov         Run tests with coverage"
	@echo "  make test-unit        Run unit tests only"
	@echo "  make test-integration Run integration tests only"
	@echo "  make clean            Clean up cache and build files"
	@echo "  make docker-build     Build Docker images"
	@echo "  make docker-up        Start Docker containers"
	@echo "  make docker-down      Stop Docker containers"
	@echo "  make migrate          Run database migrations"
	@echo "  make seed             Seed database with catalog data"

install:
	cd backend && uv venv && uv sync

dev:
	cd backend && uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

lint:
	cd backend && ruff check .

format:
	cd backend && ruff format .

check: lint format
	@echo "✓ Code quality checks passed"

test:
	cd backend && pytest

test-cov:
	cd backend && pytest --cov=app --cov-report=html --cov-report=term-missing

test-unit:
	cd backend && pytest tests/unit -v

test-integration:
	cd backend && pytest tests/integration -v

clean:
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type d -name .pytest_cache -exec rm -rf {} +
	find . -type d -name .ruff_cache -exec rm -rf {} +
	find . -type d -name .mypy_cache -exec rm -rf {} +
	find . -type d -name htmlcov -exec rm -rf {} +
	find . -type f -name .coverage -delete
	find . -type f -name "*.pyc" -delete

docker-build:
	docker compose build

docker-up:
	docker compose up -d

docker-down:
	docker compose down

docker-logs:
	docker compose logs -f

migrate:
	cd backend && alembic upgrade head

seed:
	cd backend && python scripts/seed_catalog.py

# Development setup
setup: install
	cd backend && pre-commit install
	make docker-build
	@echo "✓ Setup complete! Run 'make docker-up' to start services."
