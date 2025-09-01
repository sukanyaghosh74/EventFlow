from pydantic import BaseModel
from datetime import datetime
from typing import Any, Dict

class AlertOut(BaseModel):
    id: int
    rule_id: int
    triggered_at: datetime
    payload: Dict[str, Any]
    status: str

    class Config:
        orm_mode = True

class AlertRuleIn(BaseModel):
    name: str
    metric: str
    operator: str
    threshold: float
    window_seconds: int
    enabled: bool = True

class AlertRuleOut(AlertRuleIn):
    id: int

    class Config:
        orm_mode = True
