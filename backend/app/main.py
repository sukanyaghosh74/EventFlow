import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1 import events, reports, alerts, auth, stream, simulate
from app.core.logging import setup_logging
from app.core.metrics import setup_metrics
from app.core.config import settings

setup_logging()
setup_metrics()

app = FastAPI(
    title="EventFlow",
    version="1.0.0",
    description="EventFlow: Real-time Event Ingestion, Processing, and Analytics"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/v1/auth", tags=["auth"])
app.include_router(events.router, prefix="/v1/events", tags=["events"])
app.include_router(reports.router, prefix="/v1/reports", tags=["reports"])
app.include_router(alerts.router, prefix="/v1/alerts", tags=["alerts"])
app.include_router(stream.router, prefix="/v1/stream", tags=["stream"])
app.include_router(simulate.router, prefix="/v1/simulate", tags=["simulate"])

@app.get("/health", tags=["health"])
def health():
    return {"status": "ok"}

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
