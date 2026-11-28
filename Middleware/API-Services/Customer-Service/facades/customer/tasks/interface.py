from abc import ABC, abstractmethod
from common.dtos.customer_dto import CustomerCtx


class CustomerCrudTask(ABC):

    @abstractmethod
    def execute(self, ctx: CustomerCtx) -> int:
        pass
