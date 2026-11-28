from fastapi import FastAPI
from api.routes import router
from common.logger import get_logger
from common.config import AppConfig

logger = get_logger("main")

app = FastAPI(
    title="Customer Service",
    version="1.0.0",
    description="Customer management microservice — profiles, subscriptions, and segments.",
)
app.include_router(router)

logger.info("Customer Service started — DB_TYPE=%s", AppConfig.DB_TYPE)


@app.get("/health")
def health():
    return {"status": "healthy"}
