from app.celery_app import celery
from app.db.session import SessionLocal
from app.db.models import AlertRule, Alert, Aggregate
from app.core.config import settings
import requests
from datetime import datetime, timedelta

@celery.task
def alerting_task():
    db = SessionLocal()
    now = datetime.utcnow()
    rules = db.query(AlertRule).filter(AlertRule.enabled == True).all()
    for rule in rules:
        # Only event_rate supported for MVP
        if rule.metric == "event_rate":
            window_start = now - timedelta(seconds=rule.window_seconds)
            aggs = db.query(Aggregate).filter(
                Aggregate.bucket_start >= window_start
            ).all()
            if not aggs:
                continue
            avg_rate = sum(a.event_rate for a in aggs) / len(aggs)
            triggered = False
            if rule.operator == "gt" and avg_rate > rule.threshold:
                triggered = True
            elif rule.operator == "lt" and avg_rate < rule.threshold:
                triggered = True
            if triggered:
                alert = Alert(
                    rule_id=rule.id,
                    triggered_at=now,
                    payload={"avg_rate": avg_rate},
                    status="triggered"
                )
                db.add(alert)
                db.commit()
                if settings.ALERT_WEBHOOK_URL:
                    try:
                        requests.post(settings.ALERT_WEBHOOK_URL, json={"alert": alert.payload})
                    except Exception:
                        pass
    db.close()

@celery.task
def fire_test_alert():
    if settings.ALERT_WEBHOOK_URL:
        requests.post(settings.ALERT_WEBHOOK_URL, json={"alert": "test"})
