from pydantic import BaseModel
from typing import List, Dict, Literal

class EventRateReport(BaseModel):
    buckets: List[Dict[str, int]]

class TopEventsReport(BaseModel):
    top_events: List[Dict[str, int]]

ExportFormat = Literal["csv", "xlsx"]
