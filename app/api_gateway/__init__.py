from flask import Flask

from .health.controller import health_blueprint
from .users.controller import users_blueprint


def register_controllers(app: Flask) -> None:
    app.register_blueprint(health_blueprint)
    app.register_blueprint(users_blueprint)
