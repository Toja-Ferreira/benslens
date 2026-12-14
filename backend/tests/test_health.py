from collections.abc import Iterator
from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine

from app.main import app, get_engine


@pytest.fixture(autouse=True)
def reset() -> Iterator[None]:
    yield
    app.dependency_overrides.clear()


def get_health(url: str) -> tuple[int, object]:
    app.dependency_overrides[get_engine] = lambda: create_engine(url)
    response = TestClient(app).get("/health")
    return response.status_code, response.json()


def test_healthy() -> None:
    assert get_health("sqlite://") == (200, {"status": "ok"})


def test_database_unreachable(tmp_path: Path) -> None:
    missing = tmp_path / "no" / "such.db"
    assert get_health(f"sqlite:///{missing}") == (503, {"detail": "database unreachable"})
