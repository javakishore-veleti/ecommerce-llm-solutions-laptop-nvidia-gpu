from abc import ABC, abstractmethod
from common.dtos.settings_dto import SettingsCtx


class SettingsFacade(ABC):

    @abstractmethod
    def get_recent_settings(self, ctx: SettingsCtx) -> int:
        pass

    @abstractmethod
    def get_settings_by_id(self, ctx: SettingsCtx) -> int:
        pass

    @abstractmethod
    def create_settings(self, ctx: SettingsCtx) -> int:
        pass
