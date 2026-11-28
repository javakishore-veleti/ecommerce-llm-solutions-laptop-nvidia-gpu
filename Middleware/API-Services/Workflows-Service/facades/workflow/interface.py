from abc import ABC, abstractmethod
from common.dtos.workflow_dto import WorkflowCtx


class WorkflowFacade(ABC):

    @abstractmethod
    def trigger_workflow(self, ctx: WorkflowCtx) -> int:
        pass

    @abstractmethod
    def get_workflow_status(self, ctx: WorkflowCtx) -> int:
        pass

    @abstractmethod
    def list_workflows(self, ctx: WorkflowCtx) -> int:
        pass
