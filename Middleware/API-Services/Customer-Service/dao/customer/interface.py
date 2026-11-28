from abc import ABC, abstractmethod
from common.dtos.customer_dto import CustomerCtx


class CustomerDao(ABC):

    @abstractmethod
    def find_all_customers(self, ctx: CustomerCtx) -> int:
        pass

    @abstractmethod
    def find_customer_by_id(self, ctx: CustomerCtx) -> int:
        pass

    @abstractmethod
    def find_customer_by_username(self, ctx: CustomerCtx) -> int:
        pass

    @abstractmethod
    def save_customer(self, ctx: CustomerCtx) -> int:
        pass

    @abstractmethod
    def find_customer_subscriptions(self, ctx: CustomerCtx) -> int:
        pass
