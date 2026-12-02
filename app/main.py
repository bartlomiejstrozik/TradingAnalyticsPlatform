from fastapi import FastAPI

app = FastAPI(
    title="Trading Analytics Platform",
    description="Backend for financial market and portfolio analytics.",
    version="0.1.0",
)


@app.get("/")
def root() -> dict[str, str]:
    return {"message": "Trading Analytics Platform"}


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}
