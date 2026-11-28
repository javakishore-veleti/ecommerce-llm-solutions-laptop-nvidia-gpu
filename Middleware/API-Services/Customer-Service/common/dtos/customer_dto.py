from pydantic import BaseModel
from typing import Optional, List


class CustomerSubscriptionResp(BaseModel):
    id: Optional[int] = None
    customer_id: Optional[int] = None
    subscription_id: Optional[int] = None
    subscription_code: Optional[str] = None
    product_id: Optional[int] = None
    product_code: Optional[str] = None
    status: Optional[str] = None
    effective_start_datetime: Optional[str] = None
    effective_end_datetime: Optional[str] = None


class CustomerReq(BaseModel):
    customer_id: Optional[int] = None
    username: Optional[str] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    email: Optional[str] = None
    customer_type: Optional[str] = None  # Individual, Business, Fleet, Partner, CompanyEmployee, PartnerEmployee


class CustomerResp(BaseModel):
    customer_id: Optional[int] = None
    username: Optional[str] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    email: Optional[str] = None
    customer_type: Optional[str] = None
    status: Optional[str] = None
    created_at: Optional[str] = None
    updated_at: Optional[str] = None
    subscriptions: Optional[List[CustomerSubscriptionResp]] = None
    error_message: Optional[str] = None


class CustomerListResp(BaseModel):
    customers: List[CustomerResp] = []
    error_message: Optional[str] = None


class CustomerCtx:
    def __init__(self, req: CustomerReq):
        self.req = req
        self.resp = CustomerResp()
        self.list_resp = CustomerListResp()
