from pydantic import BaseModel
from typing import Optional, List


class AppEndPointDefReq(BaseModel):
    id: Optional[int] = None
    name: Optional[str] = None
    description: Optional[str] = None
    end_point_type: Optional[str] = None
    source_location: Optional[str] = None
    destination_location: Optional[str] = None
    category: Optional[str] = None
    sub_category: Optional[str] = None
    primary_tag: Optional[str] = None
    secondary_tag: Optional[str] = None
    third_tag: Optional[str] = None
    other_tags_json_list: Optional[List[str]] = None
    # search filters
    name_filter: Optional[str] = None
    category_filter: Optional[str] = None
    end_point_type_filter: Optional[str] = None
    created_at_from: Optional[str] = None
    created_at_to: Optional[str] = None
    updated_at_from: Optional[str] = None
    updated_at_to: Optional[str] = None
    limit: int = 100


class AppEndPointDefResp(BaseModel):
    id: Optional[int] = None
    name: Optional[str] = None
    description: Optional[str] = None
    end_point_type: Optional[str] = None
    source_location: Optional[str] = None
    destination_location: Optional[str] = None
    category: Optional[str] = None
    sub_category: Optional[str] = None
    primary_tag: Optional[str] = None
    secondary_tag: Optional[str] = None
    third_tag: Optional[str] = None
    other_tags_json_list: Optional[List[str]] = None
    created_at: Optional[str] = None
    updated_at: Optional[str] = None
    error_message: Optional[str] = None


class AppEndPointDefListResp(BaseModel):
    endpoints: List[AppEndPointDefResp] = []
    error_message: Optional[str] = None


class AppEndPointDefCtx:
    def __init__(self, req: AppEndPointDefReq):
        self.req = req
        self.resp = AppEndPointDefResp()
        self.list_resp = AppEndPointDefListResp()
