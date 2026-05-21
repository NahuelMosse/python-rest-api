from uuid import UUID

from dependency_injector.wiring import Provide, inject
from flask import Blueprint, jsonify, request
from sqlalchemy.exc import IntegrityError

from app.modules.users.application.user_usecase import UserUseCase
from app.modules.users.container import UsersContainer

users_blueprint = Blueprint("users", __name__)


@users_blueprint.get("/users")
@inject
def list_users(use_case: UserUseCase = Provide[UsersContainer.use_case]):
    return jsonify([u.to_dict() for u in use_case.get_all()])


@users_blueprint.get("/users/<uuid:user_id>")
@inject
def get_user(user_id: UUID, use_case: UserUseCase = Provide[UsersContainer.use_case]):
    user = use_case.get(user_id)
    if not user:
        return {"error": "Usuario no encontrado"}, 404
    return user.to_dict()


@users_blueprint.post("/users")
@inject
def create_user(use_case: UserUseCase = Provide[UsersContainer.use_case]):
    data = request.get_json() or {}
    required = ["nombre", "apellido", "legajo", "email"]
    missing = [f for f in required if not data.get(f)]
    if missing:
        return {"error": f"Campos requeridos: {', '.join(missing)}"}, 400
    try:
        user = use_case.create(
            nombre=data["nombre"],
            apellido=data["apellido"],
            legajo=data["legajo"],
            email=data["email"],
        )
        return user.to_dict(), 201
    except IntegrityError:
        return {"error": "Legajo o email ya existente"}, 409


@users_blueprint.put("/users/<uuid:user_id>")
@inject
def update_user(user_id: UUID, use_case: UserUseCase = Provide[UsersContainer.use_case]):
    data = request.get_json() or {}
    allowed = {"nombre", "apellido", "legajo", "email"}
    updates = {k: v for k, v in data.items() if k in allowed}
    try:
        user = use_case.update(user_id, **updates)
        if not user:
            return {"error": "Usuario no encontrado"}, 404
        return user.to_dict()
    except IntegrityError:
        return {"error": "Legajo o email ya existente"}, 409


@users_blueprint.delete("/users/<uuid:user_id>")
@inject
def delete_user(user_id: UUID, use_case: UserUseCase = Provide[UsersContainer.use_case]):
    if not use_case.delete(user_id):
        return {"error": "Usuario no encontrado"}, 404
    return "", 204
