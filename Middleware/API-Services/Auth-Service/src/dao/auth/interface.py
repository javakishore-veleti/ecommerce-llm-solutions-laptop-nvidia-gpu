from abc import ABC, abstractmethod
from src.common.dtos.auth_dto import AuthCtx


class AuthDao(ABC):

    @abstractmethod
    def find_user_by_username(self, ctx: AuthCtx) -> int:
        pass

    @abstractmethod
    def save_user(self, ctx: AuthCtx) -> int:
        pass
