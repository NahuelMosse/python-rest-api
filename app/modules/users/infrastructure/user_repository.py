from uuid import UUID

from app.database import db
from app.modules.users.domain.user import User
from app.modules.users.domain.user_repository import AbstractUserRepository
from app.modules.users.infrastructure.user_model import UserModel


class UserRepository(AbstractUserRepository):
    def find_all(self) -> list[User]:
        return [self._to_domain(m) for m in UserModel.query.all()]

    def find_by_id(self, user_id: UUID) -> User | None:
        model = db.session.get(UserModel, user_id)
        return self._to_domain(model) if model else None

    def create(self, nombre: str, apellido: str, legajo: str, email: str) -> User:
        model = UserModel(nombre=nombre, apellido=apellido, legajo=legajo, email=email)
        db.session.add(model)
        db.session.commit()
        return self._to_domain(model)

    def update(self, user_id: UUID, **kwargs) -> User | None:
        model = db.session.get(UserModel, user_id)
        if not model:
            return None
        for key, value in kwargs.items():
            setattr(model, key, value)
        db.session.commit()
        return self._to_domain(model)

    def delete(self, user_id: UUID) -> bool:
        model = db.session.get(UserModel, user_id)
        if not model:
            return False
        db.session.delete(model)
        db.session.commit()
        return True

    def _to_domain(self, model: UserModel) -> User:
        return User(
            id=model.id,
            nombre=model.nombre,
            apellido=model.apellido,
            legajo=model.legajo,
            email=model.email,
            created_at=model.created_at,
        )
