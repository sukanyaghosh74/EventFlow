from fastapi import APIRouter, Depends, HTTPException, status, Header
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.db.models import Alert, AlertRule
from app.schemas.alert import AlertOut, AlertRuleIn, AlertRuleOut
from app.core.config import settings
from typing import List

router = APIRouter()

def verify_admin(x_eventflow_apikey: str = Header(...)):
    if x_eventflow_apikey != settings.INGEST_API_KEY:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid API key")

@router.get("/", response_model=List[AlertOut])
def list_alerts(db: Session = Depends(get_db)):
    alerts = db.query(Alert).order_by(Alert.triggered_at.desc()).limit(100).all()
    return [AlertOut.from_orm(a) for a in alerts]

@router.post("/rules", response_model=AlertRuleOut, status_code=201)
def create_rule(
    rule: AlertRuleIn,
    db: Session = Depends(get_db),
    x_eventflow_apikey: str = Header(..., alias="X-EVENTFLOW-APIKEY")
):
    verify_admin(x_eventflow_apikey)
    db_rule = AlertRule(**rule.dict())
    db.add(db_rule)
    db.commit()
    db.refresh(db_rule)
    return AlertRuleOut.from_orm(db_rule)

@router.get("/rules", response_model=List[AlertRuleOut])
def list_rules(db: Session = Depends(get_db)):
    rules = db.query(AlertRule).all()
    return [AlertRuleOut.from_orm(r) for r in rules]

@router.post("/test", status_code=202)
def test_alert_webhook(
    db: Session = Depends(get_db),
    x_eventflow_apikey: str = Header(..., alias="X-EVENTFLOW-APIKEY")
):
    # Simulate firing a test alert
    from app.tasks.alerting import fire_test_alert
    fire_test_alert.delay()
    return {"status": "test alert triggered"}
