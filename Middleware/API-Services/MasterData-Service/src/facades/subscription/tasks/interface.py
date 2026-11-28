from abc import ABC, abstractmethod
from src.common.dtos.subscription_dto import SubscriptionCtx


class SubscriptionTask(ABC):

    @abstractmethod
    def execute(self, ctx: SubscriptionCtx) -> int:
        pass
