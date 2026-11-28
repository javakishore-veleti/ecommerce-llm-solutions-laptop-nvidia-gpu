from fastapi import APIRouter, HTTPException
from common.dtos.customer_dto import CustomerReq, CustomerResp, CustomerListResp, CustomerCtx
from common.constants.runtime_constants import RuntimeConstants
from common.logger import get_logger
from facades.objects_factory import FacadeObjectsFactory
from facades.customer.interface import CustomerFacade

logger = get_logger("api.routes")

router = APIRouter(prefix="/customers", tags=["customers"])

_facade_factory = FacadeObjectsFactory()


@router.get("", response_model=CustomerListResp,
            summary="Get all customers",
            description="Returns all customer profiles.")
def get_all_customers():
    logger.info("GET /customers")
    customer_facade: CustomerFacade = _facade_factory.lookup(CustomerFacade)
    ctx = CustomerCtx(req=CustomerReq())
    result = customer_facade.get_all_customers(ctx)

    if result == RuntimeConstants.FATAL_ERROR:
        raise HTTPException(status_code=500, detail=ctx.list_resp.error_message)
    if result == RuntimeConstants.FAILURE:
        raise HTTPException(status_code=400, detail=ctx.list_resp.error_message)

    logger.info("GET /customers — SUCCESS — count=%d", len(ctx.list_resp.customers))
    return ctx.list_resp


@router.get("/{customer_id}", response_model=CustomerResp,
            summary="Get customer by ID",
            description="Returns customer profile with their active subscriptions.")
def get_customer_by_id(customer_id: int):
    logger.info("GET /customers/%d", customer_id)
    customer_facade: CustomerFacade = _facade_factory.lookup(CustomerFacade)
    ctx = CustomerCtx(req=CustomerReq(customer_id=customer_id))
    result = customer_facade.get_customer_by_id(ctx)

    if result == RuntimeConstants.FATAL_ERROR:
        raise HTTPException(status_code=500, detail=ctx.resp.error_message)
    if result == RuntimeConstants.FAILURE:
        raise HTTPException(status_code=404, detail=ctx.resp.error_message)

    logger.info("GET /customers/%d — SUCCESS", customer_id)
    return ctx.resp


@router.post("", response_model=CustomerResp,
             summary="Create a new customer",
             description="Creates a new customer profile with the given details.")
def create_customer(req: CustomerReq):
    logger.info("POST /customers — username=%s", req.username)
    customer_facade: CustomerFacade = _facade_factory.lookup(CustomerFacade)
    ctx = CustomerCtx(req=req)
    result = customer_facade.create_customer(ctx)

    if result == RuntimeConstants.FATAL_ERROR:
        raise HTTPException(status_code=500, detail=ctx.resp.error_message)
    if result == RuntimeConstants.FAILURE:
        raise HTTPException(status_code=400, detail=ctx.resp.error_message)

    logger.info("POST /customers — SUCCESS — username=%s", req.username)
    return ctx.resp
