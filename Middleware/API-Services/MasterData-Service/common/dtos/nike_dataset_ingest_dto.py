from pydantic import BaseModel
from typing import Optional


class NikeDatasetIngestRow(BaseModel):
    style_color: str = ""
    product_name: str = ""
    country_code: str = ""
    country_name: str = ""
    gtin: str = ""
    nike_size: str = ""
    stock_level: str = ""
    price: Optional[float] = None
    currency: str = ""
    url: str = ""
    scraped_at: Optional[str] = None


class NikeDatasetIngestBatchReq(BaseModel):
    rows: list[NikeDatasetIngestRow]
    file_name: str
    csv_row_offset: int
    total_rows_in_file: int


class NikeDatasetIngestBatchResp(BaseModel):
    rows_upserted: int = 0
    total_rows_imported: int = 0
    file_name: str = ""
    last_csv_row_number: int = 0
    status: str = ""
    error_message: Optional[str] = None


class NikeDatasetIngestStatusResp(BaseModel):
    total_rows_in_file: int = 0
    rows_imported: int = 0
    last_csv_row_number: int = 0
    batch_size: int = 0
    completed_files: list[str] = []
    current_file: Optional[str] = None
    status: str = "never_started"
    error_message: Optional[str] = None


class NikeDatasetIngestCtx:
    def __init__(self, req: Optional[NikeDatasetIngestBatchReq] = None):
        self.req = req
        self.batch_resp = NikeDatasetIngestBatchResp()
        self.status_resp = NikeDatasetIngestStatusResp()
