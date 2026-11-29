from pydantic import BaseModel
from typing import Optional, List, Dict, Any


class WfExecLogReq(BaseModel):
    id: Optional[int] = None
    wf_id: Optional[str] = None
    wf_engine: Optional[str] = "airflow"
    dataset_category: Optional[str] = None
    dataset_sub_category: Optional[str] = None
    status: Optional[str] = None
    final_status: Optional[str] = None
    purpose: Optional[str] = None
    input_data_json: Optional[Dict[str, Any]] = None
    runtime_data_json: Optional[Dict[str, Any]] = None
    comments_json: Optional[Dict[str, Any]] = None
    # search filters
    status_filter: Optional[str] = None
    dataset_category_filter: Optional[str] = None
    dataset_sub_category_filter: Optional[str] = None
    started_at_from: Optional[str] = None
    started_at_to: Optional[str] = None
    limit: int = 100


class WfExecLogResp(BaseModel):
    id: Optional[int] = None
    wf_id: Optional[str] = None
    wf_engine: Optional[str] = None
    dataset_category: Optional[str] = None
    dataset_sub_category: Optional[str] = None
    started_at: Optional[str] = None
    final_status_dt: Optional[str] = None
    final_status: Optional[str] = None
    status: Optional[str] = None
    purpose: Optional[str] = None
    input_data_json: Optional[Dict[str, Any]] = None
    runtime_data_json: Optional[Dict[str, Any]] = None
    comments_json: Optional[Dict[str, Any]] = None
    error_message: Optional[str] = None


class WfExecLogListResp(BaseModel):
    logs: List[WfExecLogResp] = []
    error_message: Optional[str] = None


class WfExecLogCtx:
    def __init__(self, req: WfExecLogReq):
        self.req = req
        self.resp = WfExecLogResp()
        self.list_resp = WfExecLogListResp()
