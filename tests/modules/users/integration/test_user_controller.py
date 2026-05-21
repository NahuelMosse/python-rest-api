from unittest.mock import MagicMock
from uuid import uuid4
from datetime import datetime, timezone

import pytest

from app import containers, create_app
from app.modules.users.application.user_usecase import UserUseCase
from app.modules.users.domain.user import User


def _make_user(**kwargs) -> User:
    defaults = dict(
        id=uuid4(),
        nombre="Juan",
        apellido="Perez",
        legajo="12345",
        email="juan@example.com",
        created_at=datetime.now(timezone.utc),
    )
    return User(**{**defaults, **kwargs})


@pytest.fixture
def client():
    return create_app().test_client()


@pytest.fixture
def mock_use_case():
    return MagicMock(spec=UserUseCase)


def test_list_users_returns_200(client, mock_use_case):
    user = _make_user()
    mock_use_case.get_all.return_value = [user]

    with containers["users"].use_case.override(mock_use_case):
        response = client.get("/users")

    assert response.status_code == 200
    data = response.get_json()
    assert len(data) == 1
    assert data[0]["legajo"] == user.legajo


def test_get_user_returns_200_when_found(client, mock_use_case):
    user = _make_user()
    mock_use_case.get.return_value = user

    with containers["users"].use_case.override(mock_use_case):
        response = client.get(f"/users/{user.id}")

    assert response.status_code == 200
    assert response.get_json()["email"] == user.email


def test_get_user_returns_404_when_not_found(client, mock_use_case):
    mock_use_case.get.return_value = None

    with containers["users"].use_case.override(mock_use_case):
        response = client.get(f"/users/{uuid4()}")

    assert response.status_code == 404


def test_create_user_returns_201(client, mock_use_case):
    user = _make_user()
    mock_use_case.create.return_value = user

    with containers["users"].use_case.override(mock_use_case):
        response = client.post("/users", json={
            "nombre": "Juan",
            "apellido": "Perez",
            "legajo": "12345",
            "email": "juan@example.com",
        })

    assert response.status_code == 201
    assert response.get_json()["legajo"] == "12345"


def test_create_user_returns_400_when_missing_fields(client, mock_use_case):
    with containers["users"].use_case.override(mock_use_case):
        response = client.post("/users", json={"nombre": "Juan"})

    assert response.status_code == 400
    assert "apellido" in response.get_json()["error"]


def test_update_user_returns_200(client, mock_use_case):
    user = _make_user(apellido="Garcia")
    mock_use_case.update.return_value = user

    with containers["users"].use_case.override(mock_use_case):
        response = client.put(f"/users/{user.id}", json={"apellido": "Garcia"})

    assert response.status_code == 200
    assert response.get_json()["apellido"] == "Garcia"


def test_update_user_returns_404_when_not_found(client, mock_use_case):
    mock_use_case.update.return_value = None

    with containers["users"].use_case.override(mock_use_case):
        response = client.put(f"/users/{uuid4()}", json={"nombre": "Carlos"})

    assert response.status_code == 404


def test_delete_user_returns_204(client, mock_use_case):
    mock_use_case.delete.return_value = True

    with containers["users"].use_case.override(mock_use_case):
        response = client.delete(f"/users/{uuid4()}")

    assert response.status_code == 204


def test_delete_user_returns_404_when_not_found(client, mock_use_case):
    mock_use_case.delete.return_value = False

    with containers["users"].use_case.override(mock_use_case):
        response = client.delete(f"/users/{uuid4()}")

    assert response.status_code == 404
