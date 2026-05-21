import importlib
import pkgutil

from flask import Flask

import app.modules
from .api_gateway import register_controllers
from .database import init_database
from .enviroment import enviroment
from .modules.users.container import UsersContainer


def _load_models():
    for _, name, _ in pkgutil.walk_packages(app.modules.__path__, "app.modules."):
        if name.endswith("_model"):
            importlib.import_module(name)


def create_app() -> Flask:
    _load_models()
    flask_app = Flask(__name__)
    init_database(flask_app, enviroment.database_url)

    UsersContainer().wire(modules=["app.api_gateway.users.controller"])

    register_controllers(flask_app)
    return flask_app


app = create_app()
