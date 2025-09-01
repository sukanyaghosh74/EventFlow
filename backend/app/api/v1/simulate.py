from fastapi import APIRouter, BackgroundTasks, Query, HTTPException, status, Header
from app.core.config import settings
from app.kafka.producer import simulate_events
from typing import Optional

router = APIRouter()

def verify_api_key(x_eventflow_apikey: str = Header(...)):
    if x_eventflow_apikey != settings.INGEST_API_KEY:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid API key")

@router.post("/", status_code=202)
def start_simulation(
    background_tasks: BackgroundTasks,
    n: int = Query(10, ge=1, le=10000),
    rate: int = Query(1, ge=1, le=1000),
    x_eventflow_apikey: str = Header(..., alias="X-EVENTFLOW-APIKEY")
):
    verify_api_key(x_eventflow_apikey)
    background_tasks.add_task(simulate_events, n, rate)
    return {"status": f"Started simulation of {n} events at {rate} events/sec"}
