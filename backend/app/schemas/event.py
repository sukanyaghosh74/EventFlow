from pydantic import BaseModel, Field
from typing import Any, Dict, List, Optional
from datetime import datetime

class EventIn(BaseModel):
    event_time: Optional[datetime]
    source: Optional[str]
    type: Optional[str]
    payload: Dict[str, Any]
    vendor_event_id: Optional[str]

class EventOut(BaseModel):
    id: int
    received_at: datetime
    event_time: datetime
    source: str
    type: str
    payload: Dict[str, Any]
    vendor_event_id: str

    class Config:
        orm_mode = True

class EventBatchIn(BaseModel):
    events: List[Dict[str, Any]]
