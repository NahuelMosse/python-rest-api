from unittest.mock import create_autospec
from uuid import uuid4
from datetime import datetime, timezone

from app.modules.users.application.user_usecase import UserUseCase
from app.modules.users.domain.user import User
from app.modules.users.domain.user_repository import AbstractUserRepository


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


def test_get_all_returns_all_users():
    repo = create_autospec(AbstractUserRepository)
    users = [_make_user(), _make_user()]
    repo.find_all.return_value = users

    result = UserUseCase(repo).get_all()

    assert result == users
    repo.find_all.assert_called_once()


def test_get_returns_user_when_found():
    repo = create_autospec(AbstractUserRepository)
    user = _make_user()
    repo.find_by_id.return_value = user

    result = UserUseCase(repo).get(user.id)

    assert result == user
    repo.find_by_id.assert_called_once_with(user.id)


def test_get_returns_none_when_not_found():
    repo = create_autospec(AbstractUserRepository)
    repo.find_by_id.return_value = None

    result = UserUseCase(repo).get(uuid4())

    assert result is None


def test_create_delegates_to_repository():
    repo = create_autospec(AbstractUserRepository)
    user = _make_user()
    repo.create.return_value = user

    result = UserUseCase(repo).create("Juan", "Perez", "12345", "juan@example.com")

    assert result == user
    repo.create.assert_called_once_with("Juan", "Perez", "12345", "juan@example.com")


def test_update_delegates_to_repository():
    repo = create_autospec(AbstractUserRepository)
    user = _make_user()
    repo.update.return_value = user

    result = UserUseCase(repo).update(user.id, nombre="Carlos")

    assert result == user
    repo.update.assert_called_once_with(user.id, nombre="Carlos")


def test_update_returns_none_when_not_found():
    repo = create_autospec(AbstractUserRepository)
    repo.update.return_value = None

    result = UserUseCase(repo).update(uuid4(), nombre="Carlos")

    assert result is None


def test_delete_returns_true_when_deleted():
    repo = create_autospec(AbstractUserRepository)
    repo.delete.return_value = True

    result = UserUseCase(repo).delete(uuid4())

    assert result is True


def test_delete_returns_false_when_not_found():
    repo = create_autospec(AbstractUserRepository)
    repo.delete.return_value = False

    result = UserUseCase(repo).delete(uuid4())

    assert result is False
