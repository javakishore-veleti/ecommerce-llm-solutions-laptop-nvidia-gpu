from fastapi import FastAPI
from api.routes import router
from common.logger import get_logger
from common.config import AppConfig

logger = get_logger("main")

app = FastAPI(
    title="Workflows Service",
    version="1.0.0",
    description="Workflow orchestration microservice — trigger and monitor Airflow DAGs.",
)
app.include_router(router)

logger.info("Workflows Service started — Airflow at %s", AppConfig.AIRFLOW_BASE_URL)


@app.get("/health")
def health():
    return {"status": "healthy"}
