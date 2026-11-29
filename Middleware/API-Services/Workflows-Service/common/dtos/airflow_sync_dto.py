from pydantic import BaseModel
from typing import Optional


class AirflowVarInfo(BaseModel):
    key: str
    description: str
    required: bool
    is_secret: bool
    planned_value: str | None = None
    airflow_value: str | None = None
    exists_in_airflow: bool = False


class AirflowSyncReq(BaseModel):
    pass


class AirflowVarsResp(BaseModel):
    variables: list[AirflowVarInfo] = []
    airflow_reachable: bool = False
    last_synced_at: str | None = None


class AirflowSyncResp(BaseModel):
    synced: int = 0
    failed: int = 0
    details: list[dict] = []
    synced_at: str | None = None


class AirflowSyncCtx:
    def __init__(self, req: AirflowSyncReq | None = None):
        self.req = req or AirflowSyncReq()
        self.vars_resp = AirflowVarsResp()
        self.sync_resp = AirflowSyncResp()
        self.last_synced_at: str | None = None
