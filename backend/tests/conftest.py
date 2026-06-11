"""Pytest configuration and shared fixtures."""
import pytest


@pytest.fixture(scope="session")
def event_loop():
    """Session-scoped event loop for async tests."""
    import asyncio

    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()


@pytest.fixture
def app():
    """FastAPI test app fixture."""
    from app.main import app

    return app


@pytest.fixture
def client(app):
    """FastAPI test client fixture."""
    from fastapi.testclient import TestClient

    return TestClient(app)
