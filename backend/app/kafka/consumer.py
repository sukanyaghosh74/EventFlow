import asyncio
from aiokafka import AIOKafkaConsumer
import json
from app.core.config import settings
from app.utils.normalization import normalize_event, detect_vendor
from app.db.session import SessionLocal
from app.db.models import Event
from app.utils.idempotency import is_duplicate_event
from app.utils.websocket import manager

async def consume_events():
    consumer = AIOKafkaConsumer(
        "events-in",
        bootstrap_servers=settings.KAFKA_BOOTSTRAP_SERVERS,
        value_deserializer=lambda v: json.loads(v.decode("utf-8")),
        group_id="eventflow-consumer"
    )
    await consumer.start()
    try:
        async for msg in consumer:
            event = msg.value
            vendor = detect_vendor(event)
            normalized = normalize_event(event, vendor)
            db = SessionLocal()
            if not is_duplicate_event(db, normalized):
                db_event = Event.from_normalized(normalized)
                db.add(db_event)
                db.commit()
                db.refresh(db_event)
                # Broadcast to WebSocket clients
                await manager.broadcast(normalized)
            db.close()
    finally:
        await consumer.stop()
