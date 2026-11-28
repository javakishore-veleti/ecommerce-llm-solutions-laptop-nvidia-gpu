from abc import ABC, abstractmethod
from common.dtos.auth_dto import AuthCtx


class AuthTask(ABC):

    @abstractmethod
    def execute(self, ctx: AuthCtx) -> int:
        pass
