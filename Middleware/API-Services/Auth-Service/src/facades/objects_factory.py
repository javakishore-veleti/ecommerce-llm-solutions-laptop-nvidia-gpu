from src.facades.auth.interface import AuthFacade
from src.facades.auth.impl import AuthFacadeImpl


class FacadeObjectsFactory:
    _instance = None
    _registry: dict = {}

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._init_registry()
        return cls._instance

    def _init_registry(self):
        self._registry = {
            AuthFacade: AuthFacadeImpl(),
        }

    def lookup(self, interface_cls):
        impl = self._registry.get(interface_cls)
        if impl is None:
            raise ValueError(f"No facade registered for {interface_cls.__name__}")
        return impl
