from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.schemas.report import EventRateReport, TopEventsReport, ExportFormat
from app.utils.export import export_events
from app.db.models import Event
from datetime import datetime
from typing import Optional

router = APIRouter()

@router.get("/event-rate", response_model=EventRateReport)
def event_rate(
    start: datetime = Query(...),
    end: datetime = Query(...),
    interval: str = Query("1m"),
    db: Session = Depends(get_db)
):
    # Use TimescaleDB time_bucket if available, else fallback to manual bucketing
    # For brevity, use simple SQL here
    q = f"""
    SELECT date_trunc('{interval}', event_time) as bucket, count(*) as count
    FROM events
    WHERE event_time BETWEEN :start AND :end
    GROUP BY bucket
    ORDER BY bucket
    """
    result = db.execute(q, {"start": start, "end": end}).fetchall()
    return EventRateReport(
        buckets=[{"bucket": r[0], "count": r[1]} for r in result]
    )

@router.get("/top-events", response_model=TopEventsReport)
def top_events(
    start: datetime = Query(...),
    end: datetime = Query(...),
    limit: int = Query(10),
    db: Session = Depends(get_db)
):
    q = """
    SELECT type, count(*) as count
    FROM events
    WHERE event_time BETWEEN :start AND :end
    GROUP BY type
    ORDER BY count DESC
    LIMIT :limit
    """
    result = db.execute(q, {"start": start, "end": end, "limit": limit}).fetchall()
    return TopEventsReport(
        top_events=[{"type": r[0], "count": r[1]} for r in result]
    )

@router.get("/export")
def export_report(
    format: ExportFormat = Query(...),
    start: datetime = Query(...),
    end: datetime = Query(...),
    db: Session = Depends(get_db)
):
    if format not in ["csv", "xlsx"]:
        raise HTTPException(status_code=400, detail="Invalid format")
    return export_events(db, start, end, format)

@router.get("/occupancy-like-metrics")
def occupancy_metrics(
    db: Session = Depends(get_db)
):
    # Example: return number of unique sources and event types in last 24h
    q = """
    SELECT count(DISTINCT source), count(DISTINCT type)
    FROM events
    WHERE event_time > now() - interval '24 hours'
    """
    result = db.execute(q).fetchone()
    return {
        "unique_sources": result[0],
        "unique_types": result[1]
    }
