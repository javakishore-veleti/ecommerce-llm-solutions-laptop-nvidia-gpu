from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.routes import router
from common.logger import get_logger
from common.config import AppConfig

logger = get_logger("main")

app = FastAPI(
    title="Customer Service",
    version="1.0.0",
    description="Customer management microservice — profiles, subscriptions, and segments.",
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(router)

logger.info("Customer Service started — DB_TYPE=%s", AppConfig.DB_TYPE)


@app.get("/health")
def health():
    return {"status": "healthy"}
