from abc import ABC, abstractmethod
from common.dtos.settings_dto import SettingsCtx


class SettingsTask(ABC):

    @abstractmethod
    def execute(self, ctx: SettingsCtx) -> int:
        pass
