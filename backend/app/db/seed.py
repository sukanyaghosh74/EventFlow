from app.db.session import SessionLocal
from app.db.models import AlertRule
from datetime import datetime

def seed():
    db = SessionLocal()
    if db.query(AlertRule).count() == 0:
        db.add(AlertRule(
            name="High event rate",
            metric="event_rate",
            operator="gt",
            threshold=1000,
            window_seconds=60,
            enabled=True
        ))
        db.add(AlertRule(
            name="Error rate spike",
            metric="error_rate",
            operator="gt",
            threshold=0.05,
            window_seconds=60,
            enabled=True
        ))
        db.commit()
    db.close()

if __name__ == "__main__":
    seed()
