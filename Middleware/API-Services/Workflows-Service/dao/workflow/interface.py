from abc import ABC, abstractmethod
from common.dtos.workflow_dto import WorkflowCtx


class WorkflowDao(ABC):

    @abstractmethod
    def trigger_dag(self, ctx: WorkflowCtx) -> int:
        pass

    @abstractmethod
    def get_dag_run_status(self, ctx: WorkflowCtx) -> int:
        pass

    @abstractmethod
    def list_dag_runs(self, ctx: WorkflowCtx) -> int:
        pass
