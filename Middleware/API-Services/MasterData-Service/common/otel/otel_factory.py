from common.otel.otel_facade_interface import OtelFacade
from common.otel.otel_facade_impl import OtelFacadeImpl


class OtelFactory:
    _instance = None
    _otel_facade: OtelFacade = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._otel_facade = OtelFacadeImpl()
        return cls._instance

    def lookup(self) -> OtelFacade:
        return self._otel_facade
