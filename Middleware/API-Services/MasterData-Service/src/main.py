from fastapi import FastAPI
from src.api.routes import router
from src.common.logger import get_logger
from src.common.config import AppConfig

logger = get_logger("main")

app = FastAPI(
    title="MasterData Service",
    version="1.0.0",
    description="Master data microservice for products, subscriptions, and reference data.",
)
app.include_router(router)

logger.info("MasterData Service started — DB_TYPE=%s", AppConfig.DB_TYPE)


@app.get("/health")
def health():
    return {"status": "healthy"}
