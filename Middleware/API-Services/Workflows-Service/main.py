from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional
from common.dtos.workflow_dto import (
    WorkflowTriggerReq, WorkflowStatusReq,
    WorkflowResp, WorkflowListResp, WorkflowCtx,
)
from common.dtos.wf_exec_log_dto import (
    WfExecLogReq, WfExecLogResp, WfExecLogListResp, WfExecLogCtx,
)
from common.dtos.airflow_sync_dto import (
    AirflowVarsResp, AirflowSyncResp, AirflowSyncCtx,
)
from common.constants.runtime_constants import RuntimeConstants
from common.logger import get_logger
from common.config import AppConfig
from facades.objects_factory import FacadeObjectsFactory
from facades.workflow.interface import WorkflowFacade
from facades.wf_exec_log.interface import WfExecLogFacade
from facades.airflow_sync.interface import AirflowSyncFacade

logger = get_logger("main")

app = FastAPI(
    title="Workflows Service",
    version="1.0.0",
    description="Workflow orchestration microservice — trigger and monitor Airflow DAGs.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

_facade_factory = FacadeObjectsFactory()


@app.get("/health")
def health():
    return {"status": "healthy"}


# ---- Workflow Endpoints ----

@app.post("/workflows/trigger", response_model=WorkflowResp, tags=["workflows"])
def trigger_workflow(req: WorkflowTriggerReq):
    logger.info("POST /workflows/trigger — dag_id=%s", req.dag_id)
    workflow_facade: WorkflowFacade = _facade_factory.lookup(WorkflowFacade)
    ctx = WorkflowCtx(req=req)
    result = workflow_facade.trigger_workflow(ctx)
    if result == RuntimeConstants.FATAL_ERROR:
        raise HTTPException(status_code=500, detail=ctx.resp.error_message)
    if result == RuntimeConstants.FAILURE:
        raise HTTPException(status_code=400, detail=ctx.resp.error_message)
    return ctx.resp


@app.get("/workflows/status/{dag_id}/{dag_run_id}", response_model=WorkflowResp, tags=["workflows"])
def get_workflow_status(dag_id: str, dag_run_id: str):
    logger.info("GET /workflows/status/%s/%s", dag_id, dag_run_id)
    workflow_facade: WorkflowFacade = _facade_factory.lookup(WorkflowFacade)
    ctx = WorkflowCtx(req=WorkflowStatusReq(dag_id=dag_id, dag_run_id=dag_run_id))
    result = workflow_facade.get_workflow_status(ctx)
    if result == RuntimeConstants.FATAL_ERROR:
        raise HTTPException(status_code=500, detail=ctx.resp.error_message)
    if result == RuntimeConstants.FAILURE:
        raise HTTPException(status_code=404, detail=ctx.resp.error_message)
    return ctx.resp


@app.get("/workflows/list/{dag_id}", response_model=WorkflowListResp, tags=["workflows"])
def list_workflows(dag_id: str):
    logger.info("GET /workflows/list/%s", dag_id)
    workflow_facade: WorkflowFacade = _facade_factory.lookup(WorkflowFacade)
    ctx = WorkflowCtx(req=WorkflowStatusReq(dag_id=dag_id))
    result = workflow_facade.list_workflows(ctx)
    if result == RuntimeConstants.FATAL_ERROR:
        raise HTTPException(status_code=500, detail=ctx.list_resp.error_message)
    if result == RuntimeConstants.FAILURE:
        raise HTTPException(status_code=400, detail=ctx.list_resp.error_message)
    return ctx.list_resp


# ---- WF Exec Log Endpoints ----

@app.post("/wf-exec-log", response_model=WfExecLogResp, tags=["wf-exec-log"])
def create_wf_exec_log(req: WfExecLogReq):
    logger.info("POST /wf-exec-log — wf_id=%s engine=%s", req.wf_id, req.wf_engine)
    facade: WfExecLogFacade = _facade_factory.lookup(WfExecLogFacade)
    ctx = WfExecLogCtx(req=req)
    result = facade.create_wf_exec_log(ctx)
    if result == RuntimeConstants.FATAL_ERROR:
        raise HTTPException(status_code=500, detail=ctx.resp.error_message)
    if result == RuntimeConstants.FAILURE:
        raise HTTPException(status_code=400, detail=ctx.resp.error_message)
    return ctx.resp


@app.post("/wf-exec-log/{log_id}", response_model=WfExecLogResp, tags=["wf-exec-log"])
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
    return ctx.resp


@app.get("/wf-exec-log", response_model=WfExecLogListResp, tags=["wf-exec-log"])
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
    return ctx.list_resp


@app.get("/wf-exec-log/{log_id}", response_model=WfExecLogResp, tags=["wf-exec-log"])
def get_wf_exec_log_by_id(log_id: int):
    logger.info("GET /wf-exec-log/%d", log_id)
    facade: WfExecLogFacade = _facade_factory.lookup(WfExecLogFacade)
    ctx = WfExecLogCtx(req=WfExecLogReq(id=log_id))
    result = facade.get_wf_exec_log_by_id(ctx)
    if result == RuntimeConstants.FATAL_ERROR:
        raise HTTPException(status_code=500, detail=ctx.resp.error_message)
    if result == RuntimeConstants.FAILURE:
        raise HTTPException(status_code=404, detail=ctx.resp.error_message)
    return ctx.resp


# ---- Airflow Sync Endpoints ----


@app.get("/airflow/variables", response_model=AirflowVarsResp, tags=["airflow-sync"])
def get_airflow_variables():
    """Return all Airflow variable/secret definitions with planned values from .env
    and current values from Airflow."""
    logger.info("GET /airflow/variables")
    facade: AirflowSyncFacade = _facade_factory.lookup(AirflowSyncFacade)
    ctx = AirflowSyncCtx()
    result = facade.get_variables(ctx)
    if result == RuntimeConstants.FATAL_ERROR:
        raise HTTPException(status_code=500, detail="Failed to fetch Airflow variables")
    return ctx.vars_resp


@app.get("/airflow/sync-status", tags=["airflow-sync"])
def get_airflow_sync_status():
    """Return the last Airflow variable sync timestamp, or null if never synced."""
    logger.info("GET /airflow/sync-status")
    facade: AirflowSyncFacade = _facade_factory.lookup(AirflowSyncFacade)
    ctx = AirflowSyncCtx()
    facade.get_sync_status(ctx)
    return {"last_synced_at": ctx.last_synced_at}


@app.post("/airflow/sync-variables", response_model=AirflowSyncResp, tags=["airflow-sync"])
def sync_airflow_variables():
    """Read all AIRFLOW_VAR_* and AIRFLOW_SECRET_* from .env and push to Airflow."""
    logger.info("POST /airflow/sync-variables")
    facade: AirflowSyncFacade = _facade_factory.lookup(AirflowSyncFacade)
    ctx = AirflowSyncCtx()
    result = facade.sync_variables(ctx)
    if result == RuntimeConstants.FATAL_ERROR:
        raise HTTPException(status_code=500, detail="Failed to sync Airflow variables")
    return ctx.sync_resp


logger.info("Workflows Service started — Airflow at %s", AppConfig.AIRFLOW_BASE_URL)
