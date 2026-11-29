from abc import ABC, abstractmethod
from common.dtos.wf_exec_log_dto import WfExecLogCtx


class WfExecLogFacade(ABC):

    @abstractmethod
    def create_wf_exec_log(self, ctx: WfExecLogCtx) -> int:
        pass

    @abstractmethod
    def update_wf_exec_log(self, ctx: WfExecLogCtx) -> int:
        pass

    @abstractmethod
    def get_recent_wf_exec_logs(self, ctx: WfExecLogCtx) -> int:
        pass

    @abstractmethod
    def get_wf_exec_log_by_id(self, ctx: WfExecLogCtx) -> int:
        pass
