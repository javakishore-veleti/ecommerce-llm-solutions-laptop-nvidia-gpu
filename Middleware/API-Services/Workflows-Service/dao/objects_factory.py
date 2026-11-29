from dao.workflow.interface import WorkflowDao
from dao.workflow.impl import WorkflowDaoImpl
from dao.wf_exec_log.interface import WfExecLogDao
from dao.wf_exec_log.impl import WfExecLogDaoImpl
from dao.airflow_sync.interface import AirflowSyncDao
from dao.airflow_sync.impl import AirflowSyncDaoImpl


class DaoObjectsFactory:
    _instance = None
    _registry: dict = {}

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._init_registry()
        return cls._instance

    def _init_registry(self):
        self._registry = {
            WorkflowDao: WorkflowDaoImpl(),
            WfExecLogDao: WfExecLogDaoImpl(),
            AirflowSyncDao: AirflowSyncDaoImpl(),
        }

    def lookup(self, interface_cls):
        impl = self._registry.get(interface_cls)
        if impl is None:
            raise ValueError(f"No DAO registered for {interface_cls.__name__}")
        return impl
