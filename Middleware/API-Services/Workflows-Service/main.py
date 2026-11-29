from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional
from pydantic import BaseModel
from common.dtos.workflow_dto import (
    WorkflowTriggerReq, WorkflowStatusReq,
    WorkflowResp, WorkflowListResp, WorkflowCtx,
)
from common.dtos.wf_exec_log_dto import (
    WfExecLogReq, WfExecLogResp, WfExecLogListResp, WfExecLogCtx,
)
from common.constants.runtime_constants import RuntimeConstants
from common.logger import get_logger
from common.config import AppConfig
from facades.objects_factory import FacadeObjectsFactory
from facades.workflow.interface import WorkflowFacade
from facades.wf_exec_log.interface import WfExecLogFacade
import httpx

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

class AirflowSyncReq(BaseModel):
    variables: dict[str, str]


class AirflowSyncResp(BaseModel):
    synced: int = 0
    failed: int = 0
    details: list[dict] = []


@app.post("/airflow/sync-variables", response_model=AirflowSyncResp, tags=["airflow-sync"])
def sync_airflow_variables(req: AirflowSyncReq):
    logger.info("POST /airflow/sync-variables — %d variables", len(req.variables))
    base_url = AppConfig.AIRFLOW_BASE_URL.rstrip("/")
    auth = (AppConfig.AIRFLOW_USERNAME, AppConfig.AIRFLOW_PASSWORD)

    resp = AirflowSyncResp()
    with httpx.Client(timeout=30.0) as client:
        for key, value in req.variables.items():
            try:
                r = client.patch(
                    f"{base_url}/api/v1/variables/{key}",
                    json={"key": key, "value": value},
                    auth=auth,
                )
                if r.status_code == 404:
                    r = client.post(
                        f"{base_url}/api/v1/variables",
                        json={"key": key, "value": value},
                        auth=auth,
                    )
                if r.status_code in (200, 204):
                    resp.synced += 1
                    resp.details.append({"key": key, "status": "synced"})
                else:
                    resp.failed += 1
                    resp.details.append({"key": key, "status": "failed", "error": r.text[:200]})
                    logger.warning("Failed to sync %s — %d %s", key, r.status_code, r.text[:200])
            except Exception as e:
                resp.failed += 1
                resp.details.append({"key": key, "status": "failed", "error": str(e)[:200]})
                logger.error("Error syncing %s — %s", key, str(e))

    logger.info("POST /airflow/sync-variables — synced=%d failed=%d", resp.synced, resp.failed)
    return resp


class AirflowVarStatus(BaseModel):
    key: str
    value: str | None = None
    exists_in_airflow: bool = False


class AirflowVarsStatusResp(BaseModel):
    variables: list[AirflowVarStatus] = []
    airflow_reachable: bool = False


@app.post("/airflow/check-variables", response_model=AirflowVarsStatusResp, tags=["airflow-sync"])
def check_airflow_variables(keys: list[str]):
    logger.info("POST /airflow/check-variables — %d keys", len(keys))
    base_url = AppConfig.AIRFLOW_BASE_URL.rstrip("/")
    auth = (AppConfig.AIRFLOW_USERNAME, AppConfig.AIRFLOW_PASSWORD)
    resp = AirflowVarsStatusResp()

    with httpx.Client(timeout=15.0) as client:
        try:
            h = client.get(f"{base_url}/health", auth=auth)
            resp.airflow_reachable = h.status_code == 200
        except Exception:
            resp.airflow_reachable = False

        for key in keys:
            var_status = AirflowVarStatus(key=key)
            if resp.airflow_reachable:
                try:
                    r = client.get(f"{base_url}/api/v1/variables/{key}", auth=auth)
                    if r.status_code == 200:
                        data = r.json()
                        var_status.value = data.get("value")
                        var_status.exists_in_airflow = True
                except Exception:
                    pass
            resp.variables.append(var_status)

    logger.info("POST /airflow/check-variables — reachable=%s found=%d",
                resp.airflow_reachable, sum(1 for v in resp.variables if v.exists_in_airflow))
    return resp


logger.info("Workflows Service started — Airflow at %s", AppConfig.AIRFLOW_BASE_URL)
