import httpx
from facades.airflow_sync.tasks.interface import AirflowSyncTask
from common.dtos.airflow_sync_dto import AirflowSyncCtx
from common.constants.runtime_constants import RuntimeConstants
from common.config import AppConfig
from common.logger import get_logger
from dao.objects_factory import DaoObjectsFactory
from dao.airflow_sync.interface import AirflowSyncDao

logger = get_logger("tasks.sync_variables")


class SyncVariablesTask(AirflowSyncTask):

    def __init__(self):
        self._dao: AirflowSyncDao = DaoObjectsFactory().lookup(AirflowSyncDao)

    def execute(self, ctx: AirflowSyncCtx) -> int:
        all_vars = {**AppConfig.get_airflow_variables(), **AppConfig.get_airflow_secrets()}
        logger.info("SyncVariablesTask — start — %d variables from .env", len(all_vars))
        base_url = AppConfig.AIRFLOW_BASE_URL.rstrip("/")
        auth = (AppConfig.AIRFLOW_USERNAME, AppConfig.AIRFLOW_PASSWORD)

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
                        ctx.sync_resp.synced += 1
                        ctx.sync_resp.details.append({"key": key, "status": "synced"})
                    else:
                        ctx.sync_resp.failed += 1
                        ctx.sync_resp.details.append({"key": key, "status": "failed", "error": r.text[:200]})
                        logger.warning("Failed to sync %s — %d %s", key, r.status_code, r.text[:200])
                except Exception as e:
                    ctx.sync_resp.failed += 1
                    ctx.sync_resp.details.append({"key": key, "status": "failed", "error": str(e)[:200]})
                    logger.error("Error syncing %s — %s", key, str(e))

        self._dao.record_sync(ctx)

        logger.info("SyncVariablesTask — end — synced=%d failed=%d synced_at=%s",
                     ctx.sync_resp.synced, ctx.sync_resp.failed, ctx.sync_resp.synced_at)
        return RuntimeConstants.SUCCESS
