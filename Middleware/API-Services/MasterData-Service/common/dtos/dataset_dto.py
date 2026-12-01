from pydantic import BaseModel
from typing import Optional, List, Dict, Any


class PipelineStep(BaseModel):
    seq: int
    name: str
    workflow_id: Optional[str] = None
    description: Optional[str] = None
    type: Optional[str] = None


class DatasetRecord(BaseModel):
    id: int = 0
    name: str = ""
    display_name: str = ""
    description: Optional[str] = None
    category: str = ""
    sub_category: Optional[str] = None
    status: str = "active"
    source_endpoint_id: Optional[int] = None
    destination_endpoint_id: Optional[int] = None
    storage_endpoint_id: Optional[int] = None
    db_schema: Optional[str] = None
    db_table: Optional[str] = None
    total_rows: int = 0
    pipeline_steps: List[PipelineStep] = []
    config_json: Optional[Dict[str, Any]] = None
    source_endpoint_name: Optional[str] = None
    source_location: Optional[str] = None
    destination_endpoint_name: Optional[str] = None
    destination_location: Optional[str] = None
    storage_endpoint_name: Optional[str] = None
    storage_location: Optional[str] = None
    created_at: Optional[str] = None
    updated_at: Optional[str] = None
    error_message: Optional[str] = None


class DatasetListResp(BaseModel):
    datasets: List[DatasetRecord] = []
    error_message: Optional[str] = None


class DatasetCtx:
    def __init__(self, category: str = None, name: str = None):
        self.category = category
        self.name = name
        self.record = DatasetRecord()
        self.list_resp = DatasetListResp()
