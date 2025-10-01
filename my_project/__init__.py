from importlib.metadata import version

from .lib.my_project_core import Calculator

__version__ = version("my_project")

__all__ = ["Calculator", "__version__"]


def hello() -> str:
    return "Hello from my_project!"
