from src.facades.product.interface import ProductFacade
from src.facades.product.impl import ProductFacadeImpl
from src.facades.subscription.interface import SubscriptionFacade
from src.facades.subscription.impl import SubscriptionFacadeImpl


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
            ProductFacade: ProductFacadeImpl(),
            SubscriptionFacade: SubscriptionFacadeImpl(),
        }

    def lookup(self, interface_cls):
        impl = self._registry.get(interface_cls)
        if impl is None:
            raise ValueError(f"No facade registered for {interface_cls.__name__}")
        return impl
