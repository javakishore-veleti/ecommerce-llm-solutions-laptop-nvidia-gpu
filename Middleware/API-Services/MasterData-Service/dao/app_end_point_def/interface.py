from abc import ABC, abstractmethod
from common.dtos.app_end_point_def_dto import AppEndPointDefCtx


class AppEndPointDefDao(ABC):

    @abstractmethod
    def find_recent_app_end_point_defs(self, ctx: AppEndPointDefCtx) -> int:
        pass

    @abstractmethod
    def find_app_end_point_def_by_id(self, ctx: AppEndPointDefCtx) -> int:
        pass

    @abstractmethod
    def create_app_end_point_def(self, ctx: AppEndPointDefCtx) -> int:
        pass
