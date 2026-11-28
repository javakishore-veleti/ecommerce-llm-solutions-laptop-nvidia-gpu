from abc import ABC, abstractmethod
from src.common.dtos.product_dto import ProductCtx


class ProductTask(ABC):

    @abstractmethod
    def execute(self, ctx: ProductCtx) -> int:
        pass
