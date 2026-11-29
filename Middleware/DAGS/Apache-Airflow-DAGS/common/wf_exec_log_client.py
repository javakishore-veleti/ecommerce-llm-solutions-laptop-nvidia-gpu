"""Client for calling the Workflows-Service wf-exec-log API from Airflow DAGs."""
import json
import logging
import os
from datetime import datetime
from typing import Optional, Dict, Any

import requests
from airflow.models import Variable

logger = logging.getLogger(__name__)

WORKFLOWS_SERVICE_URL = Variable.get("WORKFLOWS_SERVICE_URL", default_var=os.getenv("WORKFLOWS_SERVICE_URL", "http://host.docker.internal:8004"))


def log_wf_start(
    wf_id: str,
    wf_engine: str = "airflow",
    dataset_category: Optional[str] = None,
    dataset_sub_category: Optional[str] = None,
    purpose: Optional[str] = None,
    input_data: Optional[Dict[str, Any]] = None,
) -> Optional[int]:
    """Call POST /wf-exec-log to log workflow start. Returns the log ID or None on failure."""
    try:
        payload = {
            "wf_id": wf_id,
            "wf_engine": wf_engine,
            "dataset_category": dataset_category,
            "dataset_sub_category": dataset_sub_category,
            "status": "running",
            "purpose": purpose,
            "input_data_json": input_data,
        }
        resp = requests.post(f"{WORKFLOWS_SERVICE_URL}/wf-exec-log", json=payload, timeout=10)
        if resp.status_code == 200:
            data = resp.json()
            log_id = data.get("id")
            logger.info("wf_exec_log created — id=%s wf_id=%s", log_id, wf_id)
            return log_id
        logger.warning("wf_exec_log create failed — status=%d body=%s", resp.status_code, resp.text)
    except Exception as e:
        logger.warning("wf_exec_log create call failed (non-fatal) — %s", e)
    return None


def log_wf_complete(
    log_id: Optional[int],
    final_status: str = "completed",
    runtime_data: Optional[Dict[str, Any]] = None,
    comments: Optional[Dict[str, Any]] = None,
) -> None:
    """Call POST /wf-exec-log/{id} to update workflow status to completed/failed."""
    if log_id is None:
        return
    try:
        payload = {
            "status": final_status,
            "final_status": final_status,
            "runtime_data_json": runtime_data,
            "comments_json": comments,
        }
        resp = requests.post(f"{WORKFLOWS_SERVICE_URL}/wf-exec-log/{log_id}", json=payload, timeout=10)
        if resp.status_code == 200:
            logger.info("wf_exec_log updated — id=%d final_status=%s", log_id, final_status)
        else:
            logger.warning("wf_exec_log update failed — status=%d", resp.status_code)
    except Exception as e:
        logger.warning("wf_exec_log update call failed (non-fatal) — %s", e)
