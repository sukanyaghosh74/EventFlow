from aiokafka import AIOKafkaProducer
import asyncio
import json
from app.core.config import settings

producer = None

async def get_producer():
    global producer
    if producer is None:
        producer = AIOKafkaProducer(
            bootstrap_servers=settings.KAFKA_BOOTSTRAP_SERVERS,
            value_serializer=lambda v: json.dumps(v).encode("utf-8")
        )
        await producer.start()
    return producer

async def publish_event(event: dict):
    prod = await get_producer()
    await prod.send_and_wait("events-in", event)

def simulate_events(n: int, rate: int):
    import time, random
    loop = asyncio.get_event_loop()
    async def _simulate():
        for i in range(n):
            event = {
                "ts": time.time(),
                "t_id": f"sim-{i}",
                "type": random.choice(["click", "view", "purchase"]),
                "props": {"user": f"user{i%10}", "amount": random.random()*100}
            }
            await publish_event(event)
            await asyncio.sleep(1.0 / rate)
    loop.run_until_complete(_simulate())
