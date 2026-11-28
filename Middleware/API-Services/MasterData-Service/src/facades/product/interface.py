from abc import ABC, abstractmethod
from src.common.dtos.product_dto import ProductCtx


class ProductFacade(ABC):

    @abstractmethod
    def get_all_products(self, ctx: ProductCtx) -> int:
        pass

    @abstractmethod
    def get_product_by_code(self, ctx: ProductCtx) -> int:
        pass
