from fastapi import APIRouter, HTTPException
from common.dtos.workflow_dto import (
    WorkflowTriggerReq, WorkflowStatusReq,
    WorkflowResp, WorkflowListResp, WorkflowCtx,
)
from common.constants.runtime_constants import RuntimeConstants
from common.logger import get_logger
from facades.objects_factory import FacadeObjectsFactory
from facades.workflow.interface import WorkflowFacade

logger = get_logger("api.routes")

router = APIRouter(prefix="/workflows", tags=["workflows"])

_facade_factory = FacadeObjectsFactory()


@router.post("/trigger", response_model=WorkflowResp,
             summary="Trigger an Airflow DAG",
             description="Triggers a DAG run with optional configuration parameters.")
def trigger_workflow(req: WorkflowTriggerReq):
    logger.info("POST /workflows/trigger — dag_id=%s", req.dag_id)
    workflow_facade: WorkflowFacade = _facade_factory.lookup(WorkflowFacade)
    ctx = WorkflowCtx(req=req)
    result = workflow_facade.trigger_workflow(ctx)

    if result == RuntimeConstants.FATAL_ERROR:
        raise HTTPException(status_code=500, detail=ctx.resp.error_message)
    if result == RuntimeConstants.FAILURE:
        raise HTTPException(status_code=400, detail=ctx.resp.error_message)

    logger.info("POST /workflows/trigger — SUCCESS — dag_id=%s", req.dag_id)
    return ctx.resp


@router.get("/status/{dag_id}/{dag_run_id}", response_model=WorkflowResp,
            summary="Get DAG run status",
            description="Returns the current status of a specific DAG run.")
def get_workflow_status(dag_id: str, dag_run_id: str):
    logger.info("GET /workflows/status/%s/%s", dag_id, dag_run_id)
    workflow_facade: WorkflowFacade = _facade_factory.lookup(WorkflowFacade)
    ctx = WorkflowCtx(req=WorkflowStatusReq(dag_id=dag_id, dag_run_id=dag_run_id))
    result = workflow_facade.get_workflow_status(ctx)

    if result == RuntimeConstants.FATAL_ERROR:
        raise HTTPException(status_code=500, detail=ctx.resp.error_message)
    if result == RuntimeConstants.FAILURE:
        raise HTTPException(status_code=404, detail=ctx.resp.error_message)

    logger.info("GET /workflows/status/%s/%s — SUCCESS", dag_id, dag_run_id)
    return ctx.resp


@router.get("/list/{dag_id}", response_model=WorkflowListResp,
            summary="List DAG runs",
            description="Returns all runs for a specific DAG.")
def list_workflows(dag_id: str):
    logger.info("GET /workflows/list/%s", dag_id)
    workflow_facade: WorkflowFacade = _facade_factory.lookup(WorkflowFacade)
    ctx = WorkflowCtx(req=WorkflowStatusReq(dag_id=dag_id))
    result = workflow_facade.list_workflows(ctx)

    if result == RuntimeConstants.FATAL_ERROR:
        raise HTTPException(status_code=500, detail=ctx.list_resp.error_message)
    if result == RuntimeConstants.FAILURE:
        raise HTTPException(status_code=400, detail=ctx.list_resp.error_message)

    logger.info("GET /workflows/list/%s — SUCCESS — count=%d", dag_id, len(ctx.list_resp.workflows))
    return ctx.list_resp
