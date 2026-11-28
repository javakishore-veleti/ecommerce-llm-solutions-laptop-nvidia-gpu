from fastapi import APIRouter, HTTPException
from src.common.dtos.auth_dto import AuthReq, AuthResp, AuthCtx
from src.common.constants.runtime_constants import RuntimeConstants
from src.common.logger import get_logger
from src.facades.objects_factory import FacadeObjectsFactory
from src.facades.auth.interface import AuthFacade

logger = get_logger("api.routes")

router = APIRouter(prefix="/auth", tags=["auth"])

_facade_factory = FacadeObjectsFactory()


@router.post("/login", response_model=AuthResp)
def login(req: AuthReq):
    logger.info("POST /auth/login — username=%s", req.username)
    auth_facade: AuthFacade = _facade_factory.lookup(AuthFacade)
    ctx = AuthCtx(req=req)
    result = auth_facade.login(ctx)

    if result == RuntimeConstants.FATAL_ERROR:
        logger.error("Login FATAL_ERROR — username=%s error=%s", req.username, ctx.resp.error_message)
        raise HTTPException(status_code=500, detail=ctx.resp.error_message)
    if result == RuntimeConstants.FAILURE:
        logger.warning("Login FAILURE — username=%s error=%s", req.username, ctx.resp.error_message)
        raise HTTPException(status_code=401, detail=ctx.resp.error_message)

    logger.info("Login SUCCESS — username=%s", req.username)
    return ctx.resp


@router.post("/register", response_model=AuthResp)
def register(req: AuthReq):
    logger.info("POST /auth/register — username=%s", req.username)
    auth_facade: AuthFacade = _facade_factory.lookup(AuthFacade)
    ctx = AuthCtx(req=req)
    result = auth_facade.register(ctx)

    if result == RuntimeConstants.FATAL_ERROR:
        logger.error("Register FATAL_ERROR — username=%s error=%s", req.username, ctx.resp.error_message)
        raise HTTPException(status_code=500, detail=ctx.resp.error_message)
    if result == RuntimeConstants.FAILURE:
        logger.warning("Register FAILURE — username=%s error=%s", req.username, ctx.resp.error_message)
        raise HTTPException(status_code=400, detail=ctx.resp.error_message)

    logger.info("Register SUCCESS — username=%s", req.username)
    return ctx.resp
