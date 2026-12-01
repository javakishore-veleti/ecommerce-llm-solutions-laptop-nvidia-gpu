import json
from datetime import datetime, timezone
import requests
from dao.workflow.interface import WorkflowDao
from common.dtos.workflow_dto import WorkflowCtx, WorkflowResp
from common.constants.runtime_constants import RuntimeConstants
from common.config import AppConfig
from common.logger import get_logger

logger = get_logger("dao.workflow")


class WorkflowDaoImpl(WorkflowDao):

    def _airflow_session(self):
        s = requests.Session()
        s.auth = (AppConfig.AIRFLOW_USERNAME, AppConfig.AIRFLOW_PASSWORD)
        s.headers.update({"Content-Type": "application/json"})
        return s

    def trigger_dag(self, ctx: WorkflowCtx) -> int:
        dag_id = ctx.req.dag_id
        logger.info("WorkflowDao.trigger_dag — dag_id=%s", dag_id)
        try:
            session = self._airflow_session()
            url = f"{AppConfig.AIRFLOW_BASE_URL}/api/v1/dags/{dag_id}/dagRuns"
            payload = {
                "conf": ctx.req.conf or {},
            }
            resp = session.post(url, json=payload, timeout=15)
            if resp.status_code in (200, 201):
                data = resp.json()
                ctx.resp.dag_id = data.get("dag_id", dag_id)
                ctx.resp.dag_run_id = data.get("dag_run_id")
                ctx.resp.state = data.get("state")
                ctx.resp.execution_date = data.get("execution_date") or data.get("logical_date")
                logger.info("WorkflowDao.trigger_dag — success — run_id=%s state=%s",
                            ctx.resp.dag_run_id, ctx.resp.state)
                return RuntimeConstants.SUCCESS
            else:
                error_detail = resp.text[:500]
                logger.error("WorkflowDao.trigger_dag — Airflow returned %d: %s", resp.status_code, error_detail)
                ctx.resp.error_message = f"Airflow returned {resp.status_code}: {error_detail}"
                return RuntimeConstants.FAILURE
        except requests.ConnectionError as e:
            logger.error("WorkflowDao.trigger_dag — connection error: %s", e)
            ctx.resp.error_message = f"Cannot connect to Airflow at {AppConfig.AIRFLOW_BASE_URL}"
            return RuntimeConstants.FATAL_ERROR
        except Exception as e:
            logger.error("WorkflowDao.trigger_dag — error: %s", e)
            ctx.resp.error_message = str(e)
            return RuntimeConstants.FATAL_ERROR

    def get_dag_run_status(self, ctx: WorkflowCtx) -> int:
        dag_id = ctx.req.dag_id
        dag_run_id = ctx.req.dag_run_id
        logger.info("WorkflowDao.get_dag_run_status — dag_id=%s run_id=%s", dag_id, dag_run_id)
        try:
            session = self._airflow_session()
            url = f"{AppConfig.AIRFLOW_BASE_URL}/api/v1/dags/{dag_id}/dagRuns/{dag_run_id}"
            resp = session.get(url, timeout=10)
            if resp.status_code == 200:
                data = resp.json()
                ctx.resp.dag_id = data.get("dag_id", dag_id)
                ctx.resp.dag_run_id = data.get("dag_run_id", dag_run_id)
                ctx.resp.state = data.get("state")
                ctx.resp.execution_date = data.get("execution_date") or data.get("logical_date")
                return RuntimeConstants.SUCCESS
            elif resp.status_code == 404:
                ctx.resp.error_message = f"DAG run not found: {dag_id}/{dag_run_id}"
                return RuntimeConstants.FAILURE
            else:
                ctx.resp.error_message = f"Airflow returned {resp.status_code}"
                return RuntimeConstants.FAILURE
        except Exception as e:
            logger.error("WorkflowDao.get_dag_run_status — error: %s", e)
            ctx.resp.error_message = str(e)
            return RuntimeConstants.FATAL_ERROR

    def list_dag_runs(self, ctx: WorkflowCtx) -> int:
        dag_id = ctx.req.dag_id
        logger.info("WorkflowDao.list_dag_runs — dag_id=%s", dag_id)
        try:
            session = self._airflow_session()
            url = f"{AppConfig.AIRFLOW_BASE_URL}/api/v1/dags/{dag_id}/dagRuns"
            resp = session.get(url, params={"limit": 25, "order_by": "-execution_date"}, timeout=10)
            if resp.status_code == 200:
                data = resp.json()
                runs = data.get("dag_runs", [])
                ctx.list_resp.workflows = [
                    WorkflowResp(
                        dag_id=r.get("dag_id"),
                        dag_run_id=r.get("dag_run_id"),
                        state=r.get("state"),
                        execution_date=r.get("execution_date") or r.get("logical_date"),
                    )
                    for r in runs
                ]
                return RuntimeConstants.SUCCESS
            else:
                ctx.list_resp.error_message = f"Airflow returned {resp.status_code}"
                return RuntimeConstants.FAILURE
        except Exception as e:
            logger.error("WorkflowDao.list_dag_runs — error: %s", e)
            ctx.list_resp.error_message = str(e)
            return RuntimeConstants.FATAL_ERROR
