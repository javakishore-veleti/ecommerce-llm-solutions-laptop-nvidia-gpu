from fastapi import FastAPI
from src.api.routes import router
from src.common.logger import get_logger
from src.common.config import AppConfig

logger = get_logger("main")

app = FastAPI(title="Auth Service", version="1.0.0")
app.include_router(router)

logger.info("Auth Service started — DB_TYPE=%s", AppConfig.DB_TYPE)


@app.get("/health")
def health():
    return {"status": "healthy"}
