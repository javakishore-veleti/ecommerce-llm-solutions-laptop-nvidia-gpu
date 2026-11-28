from abc import ABC, abstractmethod
from src.common.dtos.subscription_dto import SubscriptionCtx


class SubscriptionDao(ABC):

    @abstractmethod
    def find_all_subscriptions(self, ctx: SubscriptionCtx) -> int:
        pass

    @abstractmethod
    def find_subscriptions_by_customer_type(self, ctx: SubscriptionCtx) -> int:
        pass

    @abstractmethod
    def find_subscription_by_code(self, ctx: SubscriptionCtx) -> int:
        pass
