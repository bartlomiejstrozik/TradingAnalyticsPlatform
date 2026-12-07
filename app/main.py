from fastapi import FastAPI

from app.api.v1.instruments import router as instruments_router

app = FastAPI(
    title="Trading Analytics Platform",
    description="Backend for financial market and portfolio analytics.",
    version="0.1.0",
)

app.include_router(
    instruments_router,
    prefix="/api/v1",
)


@app.get("/")
def root() -> dict[str, str]:
    return {"message": "Trading Analytics Platform"}


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}
