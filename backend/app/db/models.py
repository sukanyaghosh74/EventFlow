from sqlalchemy import Column, Integer, String, DateTime, JSON, Float, Boolean, ForeignKey, UniqueConstraint
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime

Base = declarative_base()

class Event(Base):
    __tablename__ = "events"
    id = Column(Integer, primary_key=True, index=True)
    received_at = Column(DateTime, default=datetime.utcnow, index=True)
    event_time = Column(DateTime, index=True)
    source = Column(String, index=True)
    type = Column(String, index=True)
    payload = Column(JSON)
    vendor_event_id = Column(String, index=True)
    normalized_fields = Column(JSON)
    __table_args__ = (UniqueConstraint("source", "vendor_event_id", name="uq_event_source_vendorid"),)

    @classmethod
    def from_normalized(cls, data: dict):
        return cls(
            event_time=data["event_time"],
            source=data["source"],
            type=data["type"],
            payload=data["payload"],
            vendor_event_id=data["vendor_event_id"],
            normalized_fields=data.get("normalized_fields", {})
        )

class Aggregate(Base):
    __tablename__ = "aggregates"
    id = Column(Integer, primary_key=True)
    bucket_start = Column(DateTime, index=True)
    bucket_interval = Column(String)
    event_count = Column(Integer)
    event_rate = Column(Float)
    metadata = Column(JSON)

class AlertRule(Base):
    __tablename__ = "alert_rules"
    id = Column(Integer, primary_key=True)
    name = Column(String)
    metric = Column(String)
    operator = Column(String)
    threshold = Column(Float)
    window_seconds = Column(Integer)
    enabled = Column(Boolean, default=True)

class Alert(Base):
    __tablename__ = "alerts"
    id = Column(Integer, primary_key=True)
    rule_id = Column(Integer, ForeignKey("alert_rules.id"))
    triggered_at = Column(DateTime, default=datetime.utcnow)
    payload = Column(JSON)
    status = Column(String)
    rule = relationship("AlertRule")
