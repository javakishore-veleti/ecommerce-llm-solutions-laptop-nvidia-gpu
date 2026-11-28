from abc import ABC, abstractmethod
from common.dtos.workflow_dto import WorkflowCtx


class WorkflowTask(ABC):

    @abstractmethod
    def execute(self, ctx: WorkflowCtx) -> int:
        pass
