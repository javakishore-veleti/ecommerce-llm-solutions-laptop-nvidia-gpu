from pydantic import BaseModel
from typing import Optional, List


class SubscriptionReq(BaseModel):
    subscription_code: Optional[str] = None
    customer_type: Optional[str] = None  # Individual, Business, Fleet, Partner, CompanyEmployee, PartnerEmployee


class SubscriptionResp(BaseModel):
    subscription_id: Optional[int] = None
    subscription_name: Optional[str] = None
    subscription_code: Optional[str] = None
    customer_type: Optional[str] = None
    status: Optional[str] = None
    effective_start_datetime: Optional[str] = None
    effective_end_datetime: Optional[str] = None
    error_message: Optional[str] = None


class SubscriptionListResp(BaseModel):
    subscriptions: List[SubscriptionResp] = []
    error_message: Optional[str] = None


class SubscriptionCtx:
    def __init__(self, req: SubscriptionReq):
        self.req = req
        self.resp = SubscriptionResp()
        self.list_resp = SubscriptionListResp()
