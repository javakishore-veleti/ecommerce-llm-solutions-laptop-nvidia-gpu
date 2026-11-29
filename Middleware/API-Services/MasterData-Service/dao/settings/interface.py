from abc import ABC, abstractmethod
from common.dtos.settings_dto import SettingsCtx


class SettingsDao(ABC):

    @abstractmethod
    def find_recent_settings(self, ctx: SettingsCtx) -> int:
        pass

    @abstractmethod
    def find_settings_by_id(self, ctx: SettingsCtx) -> int:
        pass

    @abstractmethod
    def create_settings(self, ctx: SettingsCtx) -> int:
        pass

    @abstractmethod
    def find_distinct_purposes(self, ctx: SettingsCtx) -> int:
        pass
