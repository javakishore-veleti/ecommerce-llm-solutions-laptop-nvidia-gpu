from pydantic import BaseModel
from typing import Optional, List, Dict, Any


class PipelineStep(BaseModel):
    seq: int
    name: str
    workflow_id: Optional[str] = None
    description: Optional[str] = None
    type: Optional[str] = None
    endpoint_id: Optional[int] = None


class DatasetRecord(BaseModel):
    id: int = 0
    name: str = ""
    display_name: str = ""
    description: Optional[str] = None
    category: str = ""
    sub_category: Optional[str] = None
    db_schema: Optional[str] = None
    db_table: Optional[str] = None
    total_rows: int = 0
    pipeline_steps: List[PipelineStep] = []
    config_json: Optional[Dict[str, Any]] = None

    # Raw data import phase
    raw_data_import_status: str = "data_never_imported"
    raw_data_import_endpoint_id: Optional[int] = None
    raw_data_import_endpoint_name: Optional[str] = None
    raw_data_import_endpoint_location: Optional[str] = None

    # Raw data persist phase
    raw_data_persist_status: str = "data_never_persisted"
    raw_data_persist_endpoint_id: Optional[int] = None
    raw_data_persist_endpoint_name: Optional[str] = None
    raw_data_persist_endpoint_location: Optional[str] = None

    # Vector DB index phase
    vector_db_index_status: str = "index_never_created"
    vector_db_index_name: Optional[str] = None
    vector_db_endpoint_id: Optional[int] = None
    vector_db_endpoint_name: Optional[str] = None
    vector_db_endpoint_location: Optional[str] = None

    # Datalake phase
    datalake_status: str = "data_never_exported"
    datalake_endpoint_id: Optional[int] = None
    datalake_endpoint_name: Optional[str] = None
    datalake_endpoint_location: Optional[str] = None

    created_at: Optional[str] = None
    updated_at: Optional[str] = None
    error_message: Optional[str] = None


class DatasetListResp(BaseModel):
    datasets: List[DatasetRecord] = []
    error_message: Optional[str] = None


class DatasetPhaseStatusReq(BaseModel):
    datazone_type: str
    status: str
    total_rows: Optional[int] = None
    endpoint_id: Optional[int] = None


class DatasetPhaseStatusResp(BaseModel):
    dataset_name: str = ""
    datazone_type: str = ""
    status: str = ""
    error_message: Optional[str] = None


class DatasetCtx:
    def __init__(self, category: str = None, name: str = None):
        self.category = category
        self.name = name
        self.record = DatasetRecord()
        self.list_resp = DatasetListResp()
        self.phase_req: Optional[DatasetPhaseStatusReq] = None
        self.phase_resp = DatasetPhaseStatusResp()
