from src.dao.product.interface import ProductDao
from src.dao.product.impl import ProductDaoImpl
from src.dao.subscription.interface import SubscriptionDao
from src.dao.subscription.impl import SubscriptionDaoImpl


class DaoObjectsFactory:
    _instance = None
    _registry: dict = {}

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._init_registry()
        return cls._instance

    def _init_registry(self):
        self._registry = {
            ProductDao: ProductDaoImpl(),
            SubscriptionDao: SubscriptionDaoImpl(),
        }

    def lookup(self, interface_cls):
        impl = self._registry.get(interface_cls)
        if impl is None:
            raise ValueError(f"No DAO registered for {interface_cls.__name__}")
        return impl
