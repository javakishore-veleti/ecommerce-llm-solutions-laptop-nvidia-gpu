from abc import ABC, abstractmethod
from src.common.dtos.product_dto import ProductCtx


class ProductDao(ABC):

    @abstractmethod
    def find_all_products(self, ctx: ProductCtx) -> int:
        pass

    @abstractmethod
    def find_product_by_code(self, ctx: ProductCtx) -> int:
        pass

    @abstractmethod
    def find_bundle_items(self, ctx: ProductCtx) -> int:
        pass
