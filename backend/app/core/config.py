import os
from pydantic import BaseSettings

class Settings(BaseSettings):
    DB_URL: str = os.getenv("DB_URL", "postgresql+psycopg2://eventflow:eventflow@db:5432/eventflow")
    KAFKA_BOOTSTRAP_SERVERS: str = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "kafka:9092")
    REDIS_URL: str = os.getenv("REDIS_URL", "redis://redis:6379/0")
    INGEST_API_KEY: str = os.getenv("EVENTFLOW_INGEST_API_KEY", "changeme")
    JWT_SECRET: str = os.getenv("JWT_SECRET", "supersecret")
    ALERT_WEBHOOK_URL: str = os.getenv("ALERT_WEBHOOK_URL", "")
    ADMIN_USERNAME: str = os.getenv("ADMIN_USERNAME", "admin")
    ADMIN_PASSWORD: str = os.getenv("ADMIN_PASSWORD", "admin")
    ENV: str = os.getenv("ENV", "dev")
    class Config:
        env_file = ".env"

settings = Settings()
