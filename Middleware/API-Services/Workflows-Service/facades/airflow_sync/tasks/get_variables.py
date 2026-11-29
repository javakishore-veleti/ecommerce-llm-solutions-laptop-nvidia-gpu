import httpx
from facades.airflow_sync.tasks.interface import AirflowSyncTask
from common.dtos.airflow_sync_dto import AirflowSyncCtx, AirflowVarInfo
from common.constants.runtime_constants import RuntimeConstants
from common.config import AppConfig
from common.logger import get_logger
from dao.objects_factory import DaoObjectsFactory
from dao.airflow_sync.interface import AirflowSyncDao

logger = get_logger("tasks.get_variables")


class GetVariablesTask(AirflowSyncTask):

    def __init__(self):
        self._dao: AirflowSyncDao = DaoObjectsFactory().lookup(AirflowSyncDao)

    def execute(self, ctx: AirflowSyncCtx) -> int:
        logger.info("GetVariablesTask — start")
        base_url = AppConfig.AIRFLOW_BASE_URL.rstrip("/")
        auth = (AppConfig.AIRFLOW_USERNAME, AppConfig.AIRFLOW_PASSWORD)

        env_vars = AppConfig.get_airflow_variables()
        env_secrets = AppConfig.get_airflow_secrets()

        with httpx.Client(timeout=15.0) as client:
            try:
                h = client.get(f"{base_url}/health", auth=auth)
                ctx.vars_resp.airflow_reachable = h.status_code == 200
            except Exception:
                ctx.vars_resp.airflow_reachable = False

            for key, meta in AppConfig.AIRFLOW_VAR_METADATA.items():
                info = AirflowVarInfo(
                    key=key,
                    description=meta["description"],
                    required=meta["required"],
                    is_secret=False,
                    planned_value=env_vars.get(key),
                )
                if ctx.vars_resp.airflow_reachable:
                    try:
                        r = client.get(f"{base_url}/api/v1/variables/{key}", auth=auth)
                        if r.status_code == 200:
                            info.airflow_value = r.json().get("value")
                            info.exists_in_airflow = True
                    except Exception:
                        pass
                ctx.vars_resp.variables.append(info)

            for key, meta in AppConfig.AIRFLOW_SECRET_METADATA.items():
                info = AirflowVarInfo(
                    key=key,
                    description=meta["description"],
                    required=meta["required"],
                    is_secret=True,
                    planned_value=env_secrets.get(key),
                )
                if ctx.vars_resp.airflow_reachable:
                    try:
                        r = client.get(f"{base_url}/api/v1/variables/{key}", auth=auth)
                        if r.status_code == 200:
                            info.airflow_value = r.json().get("value")
                            info.exists_in_airflow = True
                    except Exception:
                        pass
                ctx.vars_resp.variables.append(info)

        self._dao.get_last_synced_at(ctx)
        ctx.vars_resp.last_synced_at = ctx.last_synced_at

        logger.info("GetVariablesTask — end — reachable=%s found=%d",
                     ctx.vars_resp.airflow_reachable,
                     sum(1 for v in ctx.vars_resp.variables if v.exists_in_airflow))
        return RuntimeConstants.SUCCESS
