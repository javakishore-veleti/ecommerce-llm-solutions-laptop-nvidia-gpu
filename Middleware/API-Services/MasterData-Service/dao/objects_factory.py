from dao.product.interface import ProductDao
from dao.product.impl import ProductDaoImpl
from dao.subscription.interface import SubscriptionDao
from dao.subscription.impl import SubscriptionDaoImpl
from dao.settings.interface import SettingsDao
from dao.settings.impl import SettingsDaoImpl
from dao.app_end_point_def.interface import AppEndPointDefDao
from dao.app_end_point_def.impl import AppEndPointDefDaoImpl
from dao.dataset_ingest.interface import DatasetIngestDao
from dao.dataset_ingest.impl import DatasetIngestDaoImpl
from dao.dataset.interface import DatasetDao
from dao.dataset.impl import DatasetDaoImpl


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
            SettingsDao: SettingsDaoImpl(),
            AppEndPointDefDao: AppEndPointDefDaoImpl(),
            DatasetIngestDao: DatasetIngestDaoImpl(),
            DatasetDao: DatasetDaoImpl(),
        }

    def lookup(self, interface_cls):
        impl = self._registry.get(interface_cls)
        if impl is None:
            raise ValueError(f"No DAO registered for {interface_cls.__name__}")
        return impl
