from fastapi import APIRouter, HTTPException, Query
from typing import Optional
from common.dtos.workflow_dto import (
    WorkflowTriggerReq, WorkflowStatusReq,
    WorkflowResp, WorkflowListResp, WorkflowCtx,
)
from common.dtos.wf_exec_log_dto import (
    WfExecLogReq, WfExecLogResp, WfExecLogListResp, WfExecLogCtx,
)
from common.constants.runtime_constants import RuntimeConstants
from common.logger import get_logger
from facades.objects_factory import FacadeObjectsFactory
from facades.workflow.interface import WorkflowFacade
from facades.wf_exec_log.interface import WfExecLogFacade

logger = get_logger("api.routes")

router = APIRouter()

_facade_factory = FacadeObjectsFactory()


# ---- Workflow Endpoints (Airflow DAG trigger/status) ----

@router.post("/workflows/trigger", response_model=WorkflowResp, tags=["workflows"],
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


@router.get("/workflows/status/{dag_id}/{dag_run_id}", response_model=WorkflowResp, tags=["workflows"],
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


@router.get("/workflows/list/{dag_id}", response_model=WorkflowListResp, tags=["workflows"],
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


# ---- WF Exec Log Endpoints (engine-agnostic workflow execution logging) ----

@router.post("/wf-exec-log", response_model=WfExecLogResp, tags=["wf-exec-log"],
             summary="Create a workflow execution log entry",
             description="Logs the start of a workflow execution. Engine-agnostic: works with Airflow, Prefect, Dagster, or any orchestrator.")
def create_wf_exec_log(req: WfExecLogReq):
    logger.info("POST /wf-exec-log — wf_id=%s engine=%s", req.wf_id, req.wf_engine)
    facade: WfExecLogFacade = _facade_factory.lookup(WfExecLogFacade)
    ctx = WfExecLogCtx(req=req)
    result = facade.create_wf_exec_log(ctx)

    if result == RuntimeConstants.FATAL_ERROR:
        raise HTTPException(status_code=500, detail=ctx.resp.error_message)
    if result == RuntimeConstants.FAILURE:
        raise HTTPException(status_code=400, detail=ctx.resp.error_message)

    logger.info("POST /wf-exec-log — SUCCESS — id=%s", ctx.resp.id)
    return ctx.resp


@router.post("/wf-exec-log/{log_id}", response_model=WfExecLogResp, tags=["wf-exec-log"],
             summary="Update a workflow execution log entry",
             description="Updates status, final_status, runtime_data, comments for an existing wf_exec_log entry. Uses POST to support complex input payloads.")
def update_wf_exec_log(log_id: int, req: WfExecLogReq):
    logger.info("POST /wf-exec-log/%d — status=%s", log_id, req.status)
    req.id = log_id
    facade: WfExecLogFacade = _facade_factory.lookup(WfExecLogFacade)
    ctx = WfExecLogCtx(req=req)
    result = facade.update_wf_exec_log(ctx)

    if result == RuntimeConstants.FATAL_ERROR:
        raise HTTPException(status_code=500, detail=ctx.resp.error_message)
    if result == RuntimeConstants.FAILURE:
        raise HTTPException(status_code=404, detail=ctx.resp.error_message)

    logger.info("PUT /wf-exec-log/%d — SUCCESS", log_id)
    return ctx.resp


@router.get("/wf-exec-log", response_model=WfExecLogListResp, tags=["wf-exec-log"],
            summary="Get recent workflow execution logs",
            description="Returns up to 100 most recent wf_exec_log entries with optional filtering by category, status, engine.")
def get_recent_wf_exec_logs(
    dataset_category: Optional[str] = Query(None),
    dataset_sub_category: Optional[str] = Query(None),
    status: Optional[str] = Query(None),
    wf_engine: Optional[str] = Query(None),
    wf_id: Optional[str] = Query(None),
    started_at_from: Optional[str] = Query(None),
    started_at_to: Optional[str] = Query(None),
    limit: int = Query(100, ge=1, le=500),
):
    logger.info("GET /wf-exec-log — category=%s", dataset_category)
    facade: WfExecLogFacade = _facade_factory.lookup(WfExecLogFacade)
    ctx = WfExecLogCtx(req=WfExecLogReq(
        dataset_category_filter=dataset_category,
        dataset_sub_category_filter=dataset_sub_category,
        status_filter=status,
        wf_engine=wf_engine,
        wf_id=wf_id,
        started_at_from=started_at_from,
        started_at_to=started_at_to,
        limit=limit,
    ))
    result = facade.get_recent_wf_exec_logs(ctx)

    if result == RuntimeConstants.FATAL_ERROR:
        raise HTTPException(status_code=500, detail=ctx.list_resp.error_message)
    if result == RuntimeConstants.FAILURE:
        raise HTTPException(status_code=400, detail=ctx.list_resp.error_message)

    logger.info("GET /wf-exec-log — SUCCESS — count=%d", len(ctx.list_resp.logs))
    return ctx.list_resp


@router.get("/wf-exec-log/{log_id}", response_model=WfExecLogResp, tags=["wf-exec-log"],
            summary="Get workflow execution log by ID",
            description="Returns the full detail for a specific wf_exec_log entry.")
def get_wf_exec_log_by_id(log_id: int):
    logger.info("GET /wf-exec-log/%d", log_id)
    facade: WfExecLogFacade = _facade_factory.lookup(WfExecLogFacade)
    ctx = WfExecLogCtx(req=WfExecLogReq(id=log_id))
    result = facade.get_wf_exec_log_by_id(ctx)

    if result == RuntimeConstants.FATAL_ERROR:
        raise HTTPException(status_code=500, detail=ctx.resp.error_message)
    if result == RuntimeConstants.FAILURE:
        raise HTTPException(status_code=404, detail=ctx.resp.error_message)

    logger.info("GET /wf-exec-log/%d — SUCCESS", log_id)
    return ctx.resp
