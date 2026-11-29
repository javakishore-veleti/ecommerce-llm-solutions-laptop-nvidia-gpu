from facades.workflow.interface import WorkflowFacade
from facades.workflow.impl import WorkflowFacadeImpl
from facades.wf_exec_log.interface import WfExecLogFacade
from facades.wf_exec_log.impl import WfExecLogFacadeImpl
from facades.airflow_sync.interface import AirflowSyncFacade
from facades.airflow_sync.impl import AirflowSyncFacadeImpl


class FacadeObjectsFactory:
    _instance = None
    _registry: dict = {}

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._init_registry()
        return cls._instance

    def _init_registry(self):
        self._registry = {
            WorkflowFacade: WorkflowFacadeImpl(),
            WfExecLogFacade: WfExecLogFacadeImpl(),
            AirflowSyncFacade: AirflowSyncFacadeImpl(),
        }

    def lookup(self, interface_cls):
        impl = self._registry.get(interface_cls)
        if impl is None:
            raise ValueError(f"No facade registered for {interface_cls.__name__}")
        return impl
