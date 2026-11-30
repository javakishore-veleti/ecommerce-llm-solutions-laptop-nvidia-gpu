from abc import ABC, abstractmethod
from common.dtos.app_end_point_def_dto import AppEndPointDefCtx


class AppEndPointDefTask(ABC):

    @abstractmethod
    def execute(self, ctx: AppEndPointDefCtx) -> int:
        pass
