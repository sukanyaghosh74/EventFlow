from app.celery_app import celery
from app.db.session import SessionLocal
from app.db.models import Aggregate, Event
from sqlalchemy import func
from datetime import datetime, timedelta

@celery.task
def compute_hourly_aggregates():
    db = SessionLocal()
    now = datetime.utcnow()
    start = now - timedelta(hours=1)
    result = db.query(
        func.date_trunc("hour", Event.event_time).label("bucket"),
        func.count().label("count")
    ).filter(
        Event.event_time >= start,
        Event.event_time < now
    ).group_by("bucket").all()
    for row in result:
        agg = Aggregate(
            bucket_start=row.bucket,
            bucket_interval="1h",
            event_count=row.count,
            event_rate=row.count / 3600,
            metadata={}
        )
        db.add(agg)
    db.commit()
    db.close()
