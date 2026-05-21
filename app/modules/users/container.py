from dependency_injector import containers, providers

from app.modules.users.application.user_usecase import UserUseCase
from app.modules.users.infrastructure.user_repository import UserRepository


class UsersContainer(containers.DeclarativeContainer):
    repository = providers.Factory(UserRepository)
    use_case = providers.Factory(UserUseCase, repository=repository)
