import importlib
import pkgutil

import app.modules as _modules_pkg
from dependency_injector import containers as di_containers


def load_models() -> None:
    for _, name, _ in pkgutil.walk_packages(_modules_pkg.__path__, "app.modules."):
        if name.endswith("_model"):
            importlib.import_module(name)


def setup_containers() -> dict:
    instances = {}
    for _, modname, _ in pkgutil.walk_packages(_modules_pkg.__path__, "app.modules."):
        if not modname.endswith(".container"):
            continue
        mod = importlib.import_module(modname)
        module_name = modname.split(".")[2]
        for attr in vars(mod).values():
            if (
                isinstance(attr, type)
                and issubclass(attr, di_containers.DeclarativeContainer)
                and attr is not di_containers.DeclarativeContainer
            ):
                inst = attr()
                inst.wire(modules=[f"app.api_gateway.{module_name}.controller"])
                instances[module_name] = inst
    return instances
