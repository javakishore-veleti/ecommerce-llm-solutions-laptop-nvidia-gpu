from pydantic import BaseModel
from typing import Optional, List, Dict


class SettingsReq(BaseModel):
    id: Optional[str] = None
    purpose: Optional[str] = None
    source: Optional[str] = None
    target: Optional[str] = None
    optional_fields: Optional[Dict[str, str]] = None
    status: Optional[str] = None
    created_by: Optional[str] = None
    # search filters
    status_filter: Optional[str] = None
    created_on_from: Optional[str] = None
    created_on_to: Optional[str] = None
    updated_on_from: Optional[str] = None
    updated_on_to: Optional[str] = None
    latest_status_dt_from: Optional[str] = None
    latest_status_dt_to: Optional[str] = None
    limit: int = 100


class SettingsResp(BaseModel):
    id: Optional[str] = None
    purpose: Optional[str] = None
    source: Optional[str] = None
    target: Optional[str] = None
    optional_fields: Optional[Dict[str, str]] = None
    status: Optional[str] = None
    latest_status: Optional[str] = None
    latest_status_dt: Optional[str] = None
    first_status_dt: Optional[str] = None
    created_on: Optional[str] = None
    updated_on: Optional[str] = None
    created_by: Optional[str] = None
    updated_by: Optional[str] = None
    error_message: Optional[str] = None


class SettingsListResp(BaseModel):
    settings: List[SettingsResp] = []
    purposes: List[str] = []
    error_message: Optional[str] = None


class SettingsCtx:
    def __init__(self, req: SettingsReq):
        self.req = req
        self.resp = SettingsResp()
        self.list_resp = SettingsListResp()
