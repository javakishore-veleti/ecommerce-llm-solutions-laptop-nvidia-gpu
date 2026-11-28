from abc import ABC, abstractmethod
from src.common.dtos.auth_dto import AuthCtx


class AuthFacade(ABC):

    @abstractmethod
    def login(self, ctx: AuthCtx) -> int:
        pass

    @abstractmethod
    def register(self, ctx: AuthCtx) -> int:
        pass
