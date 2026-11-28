from pydantic import BaseModel
from typing import Optional, List, Dict, Any


class WorkflowTriggerReq(BaseModel):
    dag_id: str
    conf: Optional[Dict[str, Any]] = None


class WorkflowStatusReq(BaseModel):
    dag_id: str
    dag_run_id: Optional[str] = None


class WorkflowResp(BaseModel):
    dag_id: Optional[str] = None
    dag_run_id: Optional[str] = None
    state: Optional[str] = None
    execution_date: Optional[str] = None
    error_message: Optional[str] = None


class WorkflowListResp(BaseModel):
    workflows: List[WorkflowResp] = []
    error_message: Optional[str] = None


class WorkflowCtx:
    def __init__(self, req):
        self.req = req
        self.resp = WorkflowResp()
        self.list_resp = WorkflowListResp()
