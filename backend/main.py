from fastapi import FastAPI
from backend.api.v1.auth import router as auth_router

app = FastAPI(
    title="SafeSense AI API",
    version="0.1.0"
)

# Authentication routes
app.include_router(auth_router, prefix="/api/v1")


@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "service": "safesense-ai-api"
    }