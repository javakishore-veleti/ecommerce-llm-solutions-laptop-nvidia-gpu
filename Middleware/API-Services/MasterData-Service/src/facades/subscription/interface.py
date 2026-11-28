from abc import ABC, abstractmethod
from src.common.dtos.subscription_dto import SubscriptionCtx


class SubscriptionFacade(ABC):

    @abstractmethod
    def get_all_subscriptions(self, ctx: SubscriptionCtx) -> int:
        pass

    @abstractmethod
    def get_subscriptions_by_customer_type(self, ctx: SubscriptionCtx) -> int:
        pass

    @abstractmethod
    def get_subscription_by_code(self, ctx: SubscriptionCtx) -> int:
        pass
