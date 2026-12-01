from facades.product.interface import ProductFacade
from facades.product.impl import ProductFacadeImpl
from facades.subscription.interface import SubscriptionFacade
from facades.subscription.impl import SubscriptionFacadeImpl
from facades.settings.interface import SettingsFacade
from facades.settings.impl import SettingsFacadeImpl
from facades.app_end_point_def.interface import AppEndPointDefFacade
from facades.app_end_point_def.impl import AppEndPointDefFacadeImpl
from facades.dataset_ingest.interface import DatasetIngestFacade
from facades.dataset_ingest.impl import DatasetIngestFacadeImpl
from facades.dataset.interface import DatasetFacade
from facades.dataset.impl import DatasetFacadeImpl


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
            SettingsFacade: SettingsFacadeImpl(),
            AppEndPointDefFacade: AppEndPointDefFacadeImpl(),
            DatasetIngestFacade: DatasetIngestFacadeImpl(),
            DatasetFacade: DatasetFacadeImpl(),
        }

    def lookup(self, interface_cls):
        impl = self._registry.get(interface_cls)
        if impl is None:
            raise ValueError(f"No facade registered for {interface_cls.__name__}")
        return impl
