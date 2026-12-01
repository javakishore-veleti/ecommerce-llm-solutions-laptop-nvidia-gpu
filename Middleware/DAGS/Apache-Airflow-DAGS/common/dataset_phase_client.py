"""Client for calling MasterData-Service PATCH /datasets/{name}/phase-status from Airflow DAGs."""
import logging
import os
from typing import Optional

import requests
from airflow.models import Variable

logger = logging.getLogger(__name__)

MASTERDATA_SERVICE_URL = Variable.get(
    "MASTERDATA_SERVICE_URL",
    default_var=os.getenv("MASTERDATA_SERVICE_URL", "http://host.docker.internal:8003"),
)


def update_dataset_phase(
    dataset_name: str,
    datazone_type: str,
    status: str,
    total_rows: Optional[int] = None,
    endpoint_id: Optional[int] = None,
) -> None:
    """Call PATCH /datasets/{dataset_name}/phase-status to update a phase status.

    Non-fatal: logs warnings on failure but does not raise.
    """
    try:
        payload = {"datazone_type": datazone_type, "status": status}
        if total_rows is not None:
            payload["total_rows"] = total_rows
        if endpoint_id is not None:
            payload["endpoint_id"] = endpoint_id
        url = f"{MASTERDATA_SERVICE_URL}/datasets/{dataset_name}/phase-status"
        resp = requests.patch(url, json=payload, timeout=10)
        if resp.status_code == 200:
            logger.info("dataset phase updated — %s/%s → %s", dataset_name, datazone_type, status)
        else:
            logger.warning("dataset phase update failed — status=%d body=%s", resp.status_code, resp.text[:200])
    except Exception as e:
        logger.warning("dataset phase update call failed (non-fatal) — %s", e)
