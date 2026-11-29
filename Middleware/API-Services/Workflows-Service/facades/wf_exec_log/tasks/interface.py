from abc import ABC, abstractmethod
from common.dtos.wf_exec_log_dto import WfExecLogCtx


class WfExecLogTask(ABC):

    @abstractmethod
    def execute(self, ctx: WfExecLogCtx) -> int:
        pass
