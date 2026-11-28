from pydantic import BaseModel
from typing import Optional, List


class ProductBundleItem(BaseModel):
    contains_product_id: int
    contains_product_code: Optional[str] = None
    status: str = "Active"
    effective_start_datetime: Optional[str] = None
    effective_end_datetime: Optional[str] = None


class ProductReq(BaseModel):
    product_code: Optional[str] = None
    product_level: Optional[str] = None  # Single or Bundled


class ProductResp(BaseModel):
    product_id: Optional[int] = None
    product_name: Optional[str] = None
    product_code: Optional[str] = None
    product_level: Optional[str] = None  # Single or Bundled
    status: Optional[str] = None
    effective_start_datetime: Optional[str] = None
    effective_end_datetime: Optional[str] = None
    bundle_items: Optional[List[ProductBundleItem]] = None
    error_message: Optional[str] = None


class ProductListResp(BaseModel):
    products: List[ProductResp] = []
    error_message: Optional[str] = None


class ProductCtx:
    def __init__(self, req: ProductReq):
        self.req = req
        self.resp = ProductResp()
        self.list_resp = ProductListResp()
