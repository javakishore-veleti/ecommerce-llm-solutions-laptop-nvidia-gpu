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
# All variable values are owned by the backend (.env), not sent from the UI.


class AirflowVarInfo(BaseModel):
    key: str
    description: str
    required: bool
    is_secret: bool
    planned_value: str | None = None
    airflow_value: str | None = None
    exists_in_airflow: bool = False


class AirflowVarsResp(BaseModel):
    variables: list[AirflowVarInfo] = []
    airflow_reachable: bool = False
    last_synced_at: str | None = None


class AirflowSyncResp(BaseModel):
    synced: int = 0
    failed: int = 0
    details: list[dict] = []
    synced_at: str | None = None


def _get_pg_connection():
    import psycopg2
    conn = psycopg2.connect(
        host=AppConfig.POSTGRES_HOST,
        port=AppConfig.POSTGRES_PORT,
        dbname=AppConfig.POSTGRES_DB,
        user=AppConfig.POSTGRES_USER,
        password=AppConfig.POSTGRES_PASSWORD,
    )
    with conn.cursor() as cur:
        cur.execute(f"SET search_path TO {AppConfig.POSTGRES_SCHEMA}, public")
    conn.commit()
    return conn


def _get_last_synced_at() -> str | None:
    if AppConfig.DB_TYPE != "postgres":
        return None
    try:
        conn = _get_pg_connection()
        with conn.cursor() as cur:
            cur.execute("SELECT synced_at FROM airflow_sync_history ORDER BY synced_at DESC LIMIT 1")
            row = cur.fetchone()
        conn.close()
        if row:
            return row[0].isoformat()
    except Exception as e:
        logger.warning("Could not read last_synced_at: %s", e)
    return None


def _record_sync(synced: int, failed: int) -> str | None:
    if AppConfig.DB_TYPE != "postgres":
        return None
    try:
        conn = _get_pg_connection()
        with conn.cursor() as cur:
            cur.execute(
                "INSERT INTO airflow_sync_history (synced_count, failed_count) VALUES (%s, %s) RETURNING synced_at",
                (synced, failed),
            )
            row = cur.fetchone()
        conn.commit()
        conn.close()
        if row:
            return row[0].isoformat()
    except Exception as e:
        logger.warning("Could not record sync history: %s", e)
    return None


@app.get("/airflow/variables", response_model=AirflowVarsResp, tags=["airflow-sync"])
def get_airflow_variables():
    """Return all Airflow variable/secret definitions with planned values from .env
    and current values from Airflow."""
    logger.info("GET /airflow/variables")
    base_url = AppConfig.AIRFLOW_BASE_URL.rstrip("/")
    auth = (AppConfig.AIRFLOW_USERNAME, AppConfig.AIRFLOW_PASSWORD)

    env_vars = AppConfig.get_airflow_variables()
    env_secrets = AppConfig.get_airflow_secrets()
    resp = AirflowVarsResp()

    with httpx.Client(timeout=15.0) as client:
        try:
            h = client.get(f"{base_url}/health", auth=auth)
            resp.airflow_reachable = h.status_code == 200
        except Exception:
            resp.airflow_reachable = False

        # Variables
        for key, meta in AppConfig.AIRFLOW_VAR_METADATA.items():
            info = AirflowVarInfo(
                key=key,
                description=meta["description"],
                required=meta["required"],
                is_secret=False,
                planned_value=env_vars.get(key),
            )
            if resp.airflow_reachable:
                try:
                    r = client.get(f"{base_url}/api/v1/variables/{key}", auth=auth)
                    if r.status_code == 200:
                        info.airflow_value = r.json().get("value")
                        info.exists_in_airflow = True
                except Exception:
                    pass
            resp.variables.append(info)

        # Secrets
        for key, meta in AppConfig.AIRFLOW_SECRET_METADATA.items():
            info = AirflowVarInfo(
                key=key,
                description=meta["description"],
                required=meta["required"],
                is_secret=True,
                planned_value=env_secrets.get(key),
            )
            if resp.airflow_reachable:
                try:
                    r = client.get(f"{base_url}/api/v1/variables/{key}", auth=auth)
                    if r.status_code == 200:
                        info.airflow_value = r.json().get("value")
                        info.exists_in_airflow = True
                except Exception:
                    pass
            resp.variables.append(info)

    resp.last_synced_at = _get_last_synced_at()
    logger.info("GET /airflow/variables — reachable=%s found=%d last_synced=%s",
                resp.airflow_reachable, sum(1 for v in resp.variables if v.exists_in_airflow), resp.last_synced_at)
    return resp


@app.post("/airflow/sync-variables", response_model=AirflowSyncResp, tags=["airflow-sync"])
def sync_airflow_variables():
    """Read all AIRFLOW_VAR_* and AIRFLOW_SECRET_* from .env and push to Airflow."""
    all_vars = {**AppConfig.get_airflow_variables(), **AppConfig.get_airflow_secrets()}
    logger.info("POST /airflow/sync-variables — %d variables from .env", len(all_vars))
    base_url = AppConfig.AIRFLOW_BASE_URL.rstrip("/")
    auth = (AppConfig.AIRFLOW_USERNAME, AppConfig.AIRFLOW_PASSWORD)

    resp = AirflowSyncResp()
    with httpx.Client(timeout=30.0) as client:
        for key, value in all_vars.items():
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

    resp.synced_at = _record_sync(resp.synced, resp.failed)
    logger.info("POST /airflow/sync-variables — synced=%d failed=%d synced_at=%s", resp.synced, resp.failed, resp.synced_at)
    return resp


logger.info("Workflows Service started — Airflow at %s", AppConfig.AIRFLOW_BASE_URL)
