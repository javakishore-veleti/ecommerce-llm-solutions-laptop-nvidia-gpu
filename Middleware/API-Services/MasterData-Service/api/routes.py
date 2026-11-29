from fastapi import APIRouter, HTTPException, Query
from typing import Optional
from common.dtos.product_dto import ProductReq, ProductResp, ProductListResp, ProductCtx
from common.dtos.subscription_dto import SubscriptionReq, SubscriptionResp, SubscriptionListResp, SubscriptionCtx
from common.dtos.settings_dto import SettingsReq, SettingsResp, SettingsListResp, SettingsCtx
from common.constants.runtime_constants import RuntimeConstants
from common.logger import get_logger
from facades.objects_factory import FacadeObjectsFactory
from facades.product.interface import ProductFacade
from facades.subscription.interface import SubscriptionFacade
from facades.settings.interface import SettingsFacade

logger = get_logger("api.routes")

router = APIRouter()

_facade_factory = FacadeObjectsFactory()


# ---- Product Endpoints ----

@router.get("/products", response_model=ProductListResp, tags=["products"],
            summary="Get all products",
            description="Returns all active products including Single and Bundled types.")
def get_all_products():
    logger.info("GET /products")
    product_facade: ProductFacade = _facade_factory.lookup(ProductFacade)
    ctx = ProductCtx(req=ProductReq())
    result = product_facade.get_all_products(ctx)

    if result == RuntimeConstants.FATAL_ERROR:
        raise HTTPException(status_code=500, detail=ctx.list_resp.error_message)
    if result == RuntimeConstants.FAILURE:
        raise HTTPException(status_code=400, detail=ctx.list_resp.error_message)

    logger.info("GET /products — SUCCESS — count=%d", len(ctx.list_resp.products))
    return ctx.list_resp


@router.get("/products/bundled", response_model=ProductListResp, tags=["products"],
            summary="Get all bundled products",
            description="Returns only products with product_level=Bundled, including their bundle items.")
def get_all_bundled_products():
    logger.info("GET /products/bundled")
    product_facade: ProductFacade = _facade_factory.lookup(ProductFacade)
    ctx = ProductCtx(req=ProductReq(product_level="Bundled"))
    result = product_facade.get_all_products(ctx)

    if result == RuntimeConstants.FATAL_ERROR:
        raise HTTPException(status_code=500, detail=ctx.list_resp.error_message)
    if result == RuntimeConstants.FAILURE:
        raise HTTPException(status_code=400, detail=ctx.list_resp.error_message)

    logger.info("GET /products/bundled — SUCCESS — count=%d", len(ctx.list_resp.products))
    return ctx.list_resp


@router.get("/products/{product_code}", response_model=ProductResp, tags=["products"],
            summary="Get product details by product code",
            description="Returns product details including bundle items if product_level is Bundled.")
def get_product_by_code(product_code: str):
    logger.info("GET /products/%s", product_code)
    product_facade: ProductFacade = _facade_factory.lookup(ProductFacade)
    ctx = ProductCtx(req=ProductReq(product_code=product_code))
    result = product_facade.get_product_by_code(ctx)

    if result == RuntimeConstants.FATAL_ERROR:
        raise HTTPException(status_code=500, detail=ctx.resp.error_message)
    if result == RuntimeConstants.FAILURE:
        raise HTTPException(status_code=404, detail=ctx.resp.error_message)

    logger.info("GET /products/%s — SUCCESS", product_code)
    return ctx.resp


@router.get("/products/country/{country_code}", response_model=ProductListResp, tags=["products"],
            summary="Get products by country",
            description="Returns all products available in the specified country (US, CA, MX).")
def get_products_by_country(country_code: str):
    logger.info("GET /products/country/%s", country_code)
    product_facade: ProductFacade = _facade_factory.lookup(ProductFacade)
    ctx = ProductCtx(req=ProductReq(product_code=country_code))
    result = product_facade.get_all_products(ctx)

    if result == RuntimeConstants.FATAL_ERROR:
        raise HTTPException(status_code=500, detail=ctx.list_resp.error_message)
    if result == RuntimeConstants.FAILURE:
        raise HTTPException(status_code=400, detail=ctx.list_resp.error_message)

    logger.info("GET /products/country/%s — SUCCESS — count=%d", country_code, len(ctx.list_resp.products))
    return ctx.list_resp


# ---- Subscription Endpoints ----

@router.get("/subscriptions", response_model=SubscriptionListResp, tags=["subscriptions"],
            summary="Get all subscriptions",
            description="Returns the master list of all subscriptions across all customer types.")
def get_all_subscriptions():
    logger.info("GET /subscriptions")
    sub_facade: SubscriptionFacade = _facade_factory.lookup(SubscriptionFacade)
    ctx = SubscriptionCtx(req=SubscriptionReq())
    result = sub_facade.get_all_subscriptions(ctx)

    if result == RuntimeConstants.FATAL_ERROR:
        raise HTTPException(status_code=500, detail=ctx.list_resp.error_message)
    if result == RuntimeConstants.FAILURE:
        raise HTTPException(status_code=400, detail=ctx.list_resp.error_message)

    logger.info("GET /subscriptions — SUCCESS — count=%d", len(ctx.list_resp.subscriptions))
    return ctx.list_resp


@router.get("/subscriptions/customer-type/{customer_type}", response_model=SubscriptionListResp,
            tags=["subscriptions"],
            summary="Get subscriptions by customer type",
            description="Returns subscriptions available for a specific customer type: Individual, Business, Fleet, Partner, CompanyEmployee, PartnerEmployee.")
def get_subscriptions_by_customer_type(customer_type: str):
    logger.info("GET /subscriptions/customer-type/%s", customer_type)
    sub_facade: SubscriptionFacade = _facade_factory.lookup(SubscriptionFacade)
    ctx = SubscriptionCtx(req=SubscriptionReq(customer_type=customer_type))
    result = sub_facade.get_subscriptions_by_customer_type(ctx)

    if result == RuntimeConstants.FATAL_ERROR:
        raise HTTPException(status_code=500, detail=ctx.list_resp.error_message)
    if result == RuntimeConstants.FAILURE:
        raise HTTPException(status_code=400, detail=ctx.list_resp.error_message)

    logger.info("GET /subscriptions/customer-type/%s — SUCCESS — count=%d", customer_type, len(ctx.list_resp.subscriptions))
    return ctx.list_resp


@router.get("/subscriptions/{subscription_code}", response_model=SubscriptionResp, tags=["subscriptions"],
            summary="Get subscription by code",
            description="Returns subscription details for a specific subscription code.")
def get_subscription_by_code(subscription_code: str):
    logger.info("GET /subscriptions/%s", subscription_code)
    sub_facade: SubscriptionFacade = _facade_factory.lookup(SubscriptionFacade)
    ctx = SubscriptionCtx(req=SubscriptionReq(subscription_code=subscription_code))
    result = sub_facade.get_subscription_by_code(ctx)

    if result == RuntimeConstants.FATAL_ERROR:
        raise HTTPException(status_code=500, detail=ctx.resp.error_message)
    if result == RuntimeConstants.FAILURE:
        raise HTTPException(status_code=404, detail=ctx.resp.error_message)

    logger.info("GET /subscriptions/%s — SUCCESS", subscription_code)
    return ctx.resp


# ---- Settings Endpoints ----

@router.get("/settings", response_model=SettingsListResp, tags=["settings"],
            summary="Get recent settings entries",
            description="Returns up to 100 most recent settings entries with optional filtering by purpose, status, and date ranges.")
def get_recent_settings(
    purpose: Optional[str] = Query(None),
    status: Optional[str] = Query(None),
    created_on_from: Optional[str] = Query(None),
    created_on_to: Optional[str] = Query(None),
    updated_on_from: Optional[str] = Query(None),
    updated_on_to: Optional[str] = Query(None),
    latest_status_dt_from: Optional[str] = Query(None),
    latest_status_dt_to: Optional[str] = Query(None),
    limit: int = Query(100, ge=1, le=500),
):
    logger.info("GET /settings")
    settings_facade: SettingsFacade = _facade_factory.lookup(SettingsFacade)
    ctx = SettingsCtx(req=SettingsReq(
        purpose=purpose,
        status_filter=status,
        created_on_from=created_on_from,
        created_on_to=created_on_to,
        updated_on_from=updated_on_from,
        updated_on_to=updated_on_to,
        latest_status_dt_from=latest_status_dt_from,
        latest_status_dt_to=latest_status_dt_to,
        limit=limit,
    ))
    result = settings_facade.get_recent_settings(ctx)

    if result == RuntimeConstants.FATAL_ERROR:
        raise HTTPException(status_code=500, detail=ctx.list_resp.error_message)
    if result == RuntimeConstants.FAILURE:
        raise HTTPException(status_code=400, detail=ctx.list_resp.error_message)

    logger.info("GET /settings — SUCCESS — count=%d", len(ctx.list_resp.settings))
    return ctx.list_resp


@router.get("/settings/{settings_id}", response_model=SettingsResp, tags=["settings"],
            summary="Get settings entry by ID",
            description="Returns the full detail for a specific settings entry.")
def get_settings_by_id(settings_id: str):
    logger.info("GET /settings/%s", settings_id)
    settings_facade: SettingsFacade = _facade_factory.lookup(SettingsFacade)
    ctx = SettingsCtx(req=SettingsReq(id=settings_id))
    result = settings_facade.get_settings_by_id(ctx)

    if result == RuntimeConstants.FATAL_ERROR:
        raise HTTPException(status_code=500, detail=ctx.resp.error_message)
    if result == RuntimeConstants.FAILURE:
        raise HTTPException(status_code=404, detail=ctx.resp.error_message)

    logger.info("GET /settings/%s — SUCCESS", settings_id)
    return ctx.resp


@router.post("/settings", response_model=SettingsResp, tags=["settings"],
             summary="Create a settings entry",
             description="Creates a new settings entry for tracking an operation like Airflow secrets sync, ChromaDB collection creation, etc.")
def create_settings(req: SettingsReq):
    logger.info("POST /settings — purpose=%s", req.purpose)
    settings_facade: SettingsFacade = _facade_factory.lookup(SettingsFacade)
    ctx = SettingsCtx(req=req)
    result = settings_facade.create_settings(ctx)

    if result == RuntimeConstants.FATAL_ERROR:
        raise HTTPException(status_code=500, detail=ctx.resp.error_message)
    if result == RuntimeConstants.FAILURE:
        raise HTTPException(status_code=400, detail=ctx.resp.error_message)

    logger.info("POST /settings — SUCCESS — id=%s", ctx.resp.id)
    return ctx.resp
