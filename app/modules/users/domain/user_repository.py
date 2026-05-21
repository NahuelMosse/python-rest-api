from abc import ABC, abstractmethod
from uuid import UUID

from app.modules.users.domain.user import User


class AbstractUserRepository(ABC):
    @abstractmethod
    def find_all(self) -> list[User]: ...

    @abstractmethod
    def find_by_id(self, user_id: UUID) -> User | None: ...

    @abstractmethod
    def create(self, nombre: str, apellido: str, legajo: str, email: str) -> User: ...

    @abstractmethod
    def update(self, user_id: UUID, **kwargs) -> User | None: ...

    @abstractmethod
    def delete(self, user_id: UUID) -> bool: ...
