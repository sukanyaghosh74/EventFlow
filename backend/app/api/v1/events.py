from fastapi import APIRouter, Header, HTTPException, status, Depends, UploadFile, File
from typing import List, Optional
from app.core.config import settings
from app.schemas.event import EventIn, EventOut, EventBatchIn
from app.utils.normalization import normalize_event, detect_vendor
from app.db.session import get_db
from app.db.models import Event
from app.kafka.producer import publish_event
from app.utils.idempotency import is_duplicate_event
from sqlalchemy.orm import Session
import csv
import io

router = APIRouter()

def verify_api_key(x_eventflow_apikey: str = Header(...)):
    if x_eventflow_apikey != settings.INGEST_API_KEY:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid API key")

@router.post("/", response_model=EventOut, status_code=202)
async def ingest_event(
    event: EventIn,
    db: Session = Depends(get_db),
    x_eventflow_apikey: str = Header(..., alias="X-EVENTFLOW-APIKEY")
):
    verify_api_key(x_eventflow_apikey)
    vendor = detect_vendor(event.dict())
    normalized = normalize_event(event.dict(), vendor)
    if is_duplicate_event(db, normalized):
        raise HTTPException(status_code=409, detail="Duplicate event")
    db_event = Event.from_normalized(normalized)
    db.add(db_event)
    db.commit()
    db.refresh(db_event)
    await publish_event(normalized)
    return EventOut.from_orm(db_event)

@router.post("/batch", response_model=List[EventOut], status_code=202)
async def ingest_batch(
    batch: Optional[EventBatchIn] = None,
    file: Optional[UploadFile] = File(None),
    db: Session = Depends(get_db),
    x_eventflow_apikey: str = Header(..., alias="X-EVENTFLOW-APIKEY")
):
    verify_api_key(x_eventflow_apikey)
    events = []
    if file:
        content = await file.read()
        reader = csv.DictReader(io.StringIO(content.decode()))
        for row in reader:
            vendor = detect_vendor(row)
            normalized = normalize_event(row, vendor)
            if not is_duplicate_event(db, normalized):
                db_event = Event.from_normalized(normalized)
                db.add(db_event)
                db.commit()
                db.refresh(db_event)
                await publish_event(normalized)
                events.append(EventOut.from_orm(db_event))
    elif batch:
        for event in batch.events:
            vendor = detect_vendor(event)
            normalized = normalize_event(event, vendor)
            if not is_duplicate_event(db, normalized):
                db_event = Event.from_normalized(normalized)
                db.add(db_event)
                db.commit()
                db.refresh(db_event)
                await publish_event(normalized)
                events.append(EventOut.from_orm(db_event))
    else:
        raise HTTPException(status_code=400, detail="No events provided")
    return events
