from flask import Flask

from .api_gateway import register_controllers
from .bootstrap import load_models, setup_containers
from .database import init_database
from .environment import environment

containers = setup_containers()


def create_app() -> Flask:
    load_models()
    flask_app = Flask(
        __name__,
        static_folder="../static",
        static_url_path="",
    )
    init_database(flask_app, environment.database_url)
    register_controllers(flask_app)

    @flask_app.route("/")
    def index():
        return flask_app.send_static_file("index.html")

    return flask_app


app = create_app()
