from abc import ABC, abstractmethod
from common.dtos.customer_dto import CustomerCtx


class CustomerFacade(ABC):

    @abstractmethod
    def get_all_customers(self, ctx: CustomerCtx) -> int:
        pass

    @abstractmethod
    def get_customer_by_id(self, ctx: CustomerCtx) -> int:
        pass

    @abstractmethod
    def create_customer(self, ctx: CustomerCtx) -> int:
        pass
