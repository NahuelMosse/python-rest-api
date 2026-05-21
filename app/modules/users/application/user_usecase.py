from uuid import UUID

from app.modules.users.domain.user import User
from app.modules.users.domain.user_repository import AbstractUserRepository


class UserUseCase:
    def __init__(self, repository: AbstractUserRepository):
        self.repository = repository

    def get_all(self) -> list[User]:
        return self.repository.find_all()

    def get(self, user_id: UUID) -> User | None:
        return self.repository.find_by_id(user_id)

    def create(self, nombre: str, apellido: str, legajo: str, email: str) -> User:
        return self.repository.create(nombre, apellido, legajo, email)

    def update(self, user_id: UUID, **kwargs) -> User | None:
        return self.repository.update(user_id, **kwargs)

    def delete(self, user_id: UUID) -> bool:
        return self.repository.delete(user_id)
