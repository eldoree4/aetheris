"""Dependency injection container."""
from typing import Any, Dict, Callable

class Container:
    def __init__(self):
        self._bindings: Dict[str, Callable] = {}

    def bind(self, abstract: str, concrete: Callable):
        self._bindings[abstract] = concrete

    def resolve(self, abstract: str) -> Any:
        if abstract not in self._bindings:
            raise KeyError(f"No binding for {abstract}")
        return self._bindings[abstract]()
