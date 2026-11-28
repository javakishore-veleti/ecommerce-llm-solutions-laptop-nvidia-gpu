from pydantic import BaseModel
from typing import Optional


class AuthReq(BaseModel):
    username: str
    password: str


class AuthResp(BaseModel):
    access_token: Optional[str] = None
    token_type: str = "bearer"
    error_message: Optional[str] = None


class AuthCtx:
    def __init__(self, req: AuthReq):
        self.req = req
        self.resp = AuthResp()
        self.user_row: dict = {}
